import React, { useState, useEffect } from 'react';
import { 
  ShieldCheck, ArrowRightLeft, TrendingUp, AlertTriangle, 
  Info, ChevronRight, LayoutGrid, BarChart3, Wallet, Target
} from 'lucide-react';

const SimulateurPage = () => {
  const [montant, setMontant] = useState(100000);
  const [horizon, setHorizon] = useState(30);
  const [coursActuel, setCoursActuel] = useState(3.1250);
  const [appetitRisque, setAppetitRisque] = useState('equilibre');
  const [verdict, setVerdict] = useState('');
  const [loading, setLoading] = useState(false);
  const [showVerdict, setShowVerdict] = useState(false);
  const [marketData, setMarketData] = useState({ tmm: 0.08, euribor: 0.038, volatility: 0.05 });
  const [riskAnalysis, setRiskAnalysis] = useState(null);

  const scenarios = [
    { label: "Appréciation Forte (-3%)", move: -0.03, color: "bg-red-50 text-red-700 border-red-100" },
    { label: "Appréciation Légère (-1%)", move: -0.01, color: "bg-orange-50 text-orange-700 border-orange-100" },
    { label: "Stabilité (0%)", move: 0, color: "bg-gray-50 text-gray-700 border-gray-100" },
    { label: "Dépréciation Légère (+1%)", move: 0.01, color: "bg-green-50 text-green-700 border-green-100" },
    { label: "Dépréciation Forte (+3%)", move: 0.03, color: "bg-emerald-50 text-emerald-700 border-emerald-100" },
  ];

  useEffect(() => {
    const fetchMarketData = async () => {
      try {
        const res = await fetch('/api/risk/market-data');
        const data = await res.json();
        setMarketData(data);
      } catch (err) {
        console.error("Failed to fetch market data", err);
      }
    };
    fetchMarketData();
  }, []);

  useEffect(() => {
    const fetchAnalysis = async () => {
      try {
        const res = await fetch(`/api/risk/analyze?amount=${montant}&deadline=${horizon}&rate=${coursActuel}`);
        const data = await res.json();
        setRiskAnalysis(data);
      } catch (err) {
        console.error("Failed to fetch risk analysis", err);
      }
    };
    fetchAnalysis();
  }, [montant, horizon, coursActuel]);

  const calculatePL = (move) => {
    const nouveauCours = coursActuel * (1 + move);
    const difference = (nouveauCours - coursActuel) * montant;
    return {
      cours: nouveauCours.toFixed(4),
      pl: difference.toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: 0 })
    };
  };

  // Calcul du Tunnel (Idée A)
  const getCollarBounds = () => {
    const volatility = 0.025; // 2.5% de volatilité estimée
    return {
      floor: coursActuel * (1 - volatility),
      cap: coursActuel * (1 + volatility)
    };
  };

  const collar = getCollarBounds();

  const handleGetVerdict = async () => {
    setLoading(true);
    setShowVerdict(true);
    setVerdict('');
    
    try {
      const response = await fetch('/api/rag/final-decision', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          profile: 'importateur', // Par défaut pour le simulateur
          amount_eur: montant,
          deadline_days: horizon,
          additional_context: `Appétit au risque: ${appetitRisque}. Cours actuel: ${coursActuel}`
        })
      });

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let content = "";

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        
        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');
        
        for (const line of lines) {
          if (line.startsWith('data: ')) {
            const data = line.replace('data: ', '');
            if (data.trim() === '[DONE]') break;
            try {
              const parsed = JSON.parse(data);
              if (parsed.type === 'error') content += `\n❌ ${parsed.message}`;
            } catch {
              content += data;
              setVerdict(content);
            }
          }
        }
      }
    } catch (err) {
      setVerdict("Erreur lors de la récupération du verdict. Vérifiez la connexion au serveur.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-10">
      {/* Header */}
      <div className="mb-10 text-center md:text-left">
        <h1 className="text-4xl font-black text-attijari-dark mb-2 tracking-tight">Simulateur Stratégique</h1>
        <p className="text-gray-500 font-medium italic">Optimisation de la marge commerciale par l'ingénierie financière</p>
      </div>

      {/* Market Bar */}
      <div className="mb-8 flex flex-wrap gap-4 items-center animate-in fade-in duration-1000">
         <div className="flex items-center gap-2 bg-white px-4 py-2 rounded-full border border-gray-100 shadow-sm">
            <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
            <span className="text-[10px] font-black text-gray-400 uppercase tracking-widest">Market Live</span>
         </div>
         <div className="bg-gray-50 px-4 py-2 rounded-full text-[11px] font-bold text-attijari-dark">
            TMM (TN) : <span className="text-attijari-orange">{(marketData.tmm * 100).toFixed(2)}%</span>
         </div>
         <div className="bg-gray-50 px-4 py-2 rounded-full text-[11px] font-bold text-attijari-dark">
            EURIBOR (EU) : <span className="text-expert-blue">{(marketData.euribor * 100).toFixed(2)}%</span>
         </div>
         <div className="bg-gray-50 px-4 py-2 rounded-full text-[11px] font-bold text-attijari-dark">
            VOLATILITÉ : <span className="text-purple-600">{(marketData.volatility * 100).toFixed(2)}%</span>
         </div>
         <div className="ml-auto text-[9px] font-bold text-gray-300 uppercase">Dernier relevé : {marketData.timestamp || 'Auto-Sync'}</div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* Controls - Sidebar Left */}
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-white p-8 rounded-[40px] shadow-sm border border-gray-100">
            <h3 className="text-lg font-bold text-attijari-dark mb-6 flex items-center gap-2">
              <LayoutGrid className="text-attijari-orange" size={20} /> Paramètres
            </h3>
            
            <div className="space-y-6">
              <div>
                <label className="block text-[10px] font-black text-gray-400 uppercase tracking-widest mb-3">Montant de l'Exposition (EUR)</label>
                <div className="relative">
                  <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-gray-400">
                    <Wallet size={16} />
                  </div>
                  <input 
                    type="number" 
                    value={montant}
                    onChange={(e) => setMontant(Number(e.target.value))}
                    className="w-full bg-gray-50 border-none rounded-2xl py-4 pl-12 font-bold text-attijari-dark focus:ring-2 focus:ring-attijari-orange"
                  />
                </div>
              </div>

              <div>
                <label className="block text-[10px] font-black text-gray-400 uppercase tracking-widest mb-3">Horizon Temporel (Échéance)</label>
                <div className="space-y-4">
                  <div className="flex items-center justify-between text-attijari-dark mb-1">
                    <span className="text-sm font-black">{horizon} jours</span>
                    <span className="text-[10px] text-gray-400 font-bold uppercase">{Math.round(horizon/30)} mois approx.</span>
                  </div>
                  <input 
                    type="range" 
                    min="7" 
                    max="365" 
                    value={horizon}
                    onChange={(e) => setHorizon(Number(e.target.value))}
                    className="w-full h-1.5 bg-gray-100 rounded-lg appearance-none cursor-pointer accent-attijari-orange"
                  />
                  <div className="grid grid-cols-3 gap-2">
                    {[30, 90, 180].map(d => (
                      <button 
                        key={d}
                        onClick={() => setHorizon(d)}
                        className={`py-2 rounded-lg text-[9px] font-black uppercase transition-all ${horizon === d ? 'bg-expert-blue text-white' : 'bg-gray-50 text-gray-400'}`}
                      >
                        {d === 30 ? '1 Mois' : d === 90 ? '3 Mois' : '6 Mois'}
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              <div>
                <label className="block text-[10px] font-black text-gray-400 uppercase tracking-widest mb-3">Profil de Risque</label>
                <div className="grid grid-cols-3 gap-2">
                  {['prudent', 'equilibre', 'auditieux'].map(p => (
                    <button 
                      key={p}
                      onClick={() => setAppetitRisque(p)}
                      className={`py-3 rounded-xl text-[10px] font-black uppercase transition-all ${appetitRisque === p ? 'bg-attijari-dark text-white' : 'bg-gray-50 text-gray-400'}`}
                    >
                      {p}
                    </button>
                  ))}
                </div>
              </div>

              <div className="p-4 bg-orange-50 rounded-2xl border border-orange-100 flex gap-3">
                <AlertTriangle className="text-attijari-orange flex-shrink-0" size={18} />
                <p className="text-[11px] text-orange-800 font-medium leading-relaxed">
                  Votre exposition actuelle de {montant.toLocaleString()} EUR représente un risque de variation de +/- { (montant * 0.05).toLocaleString() } TND sur votre marge.
                </p>
              </div>
            </div>
          </div>

          <div className="bg-attijari-dark p-8 rounded-[40px] text-white shadow-xl">
             <div className="flex items-center gap-2 mb-4">
                <Target className="text-attijari-orange" size={20} />
                <h3 className="font-bold text-lg">Objectif Couverture</h3>
             </div>
             <p className="text-white/60 text-sm mb-6 leading-relaxed">
               Sur la base de votre profil <strong>{appetitRisque}</strong>, nous recommandons une couverture à hauteur de <strong>{appetitRisque === 'prudent' ? '100%' : appetitRisque === 'equilibre' ? '60%' : '30%'}</strong> du montant total.
             </p>
             <div className="space-y-3">
                <div className="flex justify-between text-xs font-bold">
                  <span>Part Couverte</span>
                  <span className="text-attijari-orange">{appetitRisque === 'prudent' ? '100k' : appetitRisque === 'equilibre' ? '60k' : '30k'} €</span>
                </div>
                <div className="h-2 w-full bg-white/10 rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-attijari-orange transition-all duration-500" 
                    style={{ width: appetitRisque === 'prudent' ? '100%' : appetitRisque === 'equilibre' ? '60%' : '30%' }}
                  ></div>
                </div>
             </div>
          </div>
        </div>

        {/* Analysis Area - Right */}
        <div className="lg:col-span-8 space-y-8">
          
          {/* Idée B - Matrice de Sensibilité */}
          <div className="bg-white p-8 rounded-[40px] shadow-sm border border-gray-100">
            <div className="flex items-center justify-between mb-8">
              <h3 className="text-xl font-bold text-attijari-dark">Analyse de Sensibilité (Impact Marge)</h3>
              <span className="text-[10px] font-black bg-gray-100 px-3 py-1 rounded-full text-gray-500 uppercase">Idée B</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
              {scenarios.map((sc, idx) => {
                const res = calculatePL(sc.move);
                return (
                  <div key={idx} className={`p-4 rounded-3xl border ${sc.color} transition-all hover:scale-105 cursor-default`}>
                    <p className="text-[9px] font-black uppercase mb-1 opacity-70 tracking-tighter">{sc.label}</p>
                    <p className="text-lg font-black mb-1 leading-none">{res.pl} <span className="text-[10px]">TND</span></p>
                    <p className="text-[10px] font-bold opacity-60">Cours: {res.cours}</p>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Idée A - Stratégie Tunnel */}
          <div className="bg-expert-blue p-10 rounded-[48px] text-white shadow-2xl relative overflow-hidden">
             <div className="relative z-10">
                <div className="flex items-center justify-between mb-10">
                  <div>
                    <h3 className="text-2xl font-black text-white">Stratégie "Zero-Cost Collar" (Tunnel)</h3>
                    <p className="text-white/50 text-xs font-bold uppercase tracking-widest mt-1">Protection Institutionnelle - Idée A</p>
                  </div>
                  <ShieldCheck size={48} className="text-attijari-orange" />
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-10">
                  <div className="bg-white/5 p-6 rounded-3xl border border-white/10 backdrop-blur-sm">
                    <p className="text-[10px] font-black text-white/40 uppercase mb-2">Plancher (Floor)</p>
                    <p className="text-2xl font-black text-white">{collar.floor.toFixed(4)} <span className="text-xs text-white/50 font-medium italic">TND/EUR</span></p>
                    <p className="text-[10px] text-red-300 mt-2 font-bold">Protection garantie</p>
                  </div>
                  <div className="flex items-center justify-center">
                    <ArrowRightLeft size={32} className="text-white/20" />
                  </div>
                  <div className="bg-white/5 p-6 rounded-3xl border border-white/10 backdrop-blur-sm">
                     <p className="text-[10px] font-black text-white/40 uppercase mb-2">Plafond (Cap)</p>
                     <p className="text-2xl font-black text-white">{collar.cap.toFixed(4)} <span className="text-xs text-white/50 font-medium italic">TND/EUR</span></p>
                     <p className="text-[10px] text-green-300 mt-2 font-bold">Participation limitée</p>
                  </div>
                </div>

                <div className="space-y-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                       <div className="bg-white/5 p-4 rounded-2xl border border-white/5">
                          <p className="text-[9px] font-black text-white/40 uppercase mb-1">Prime Call (Vente)</p>
                          <p className="text-lg font-black">{riskAnalysis?.options?.call_premium_unit || '0.0125'} <span className="text-[10px] text-white/40">TND</span></p>
                       </div>
                       <div className="bg-white/5 p-4 rounded-2xl border border-white/5">
                          <p className="text-[9px] font-black text-white/40 uppercase mb-1">Prime Put (Achat)</p>
                          <p className="text-lg font-black">{riskAnalysis?.options?.put_premium_unit || '0.0125'} <span className="text-[10px] text-white/40">TND</span></p>
                       </div>
                    </div>
                    <div className="flex items-start gap-4">
                      <div className="w-8 h-8 rounded-full bg-attijari-orange flex items-center justify-center text-xs font-black flex-shrink-0">1</div>
                      <p className="text-xs font-medium leading-relaxed text-white/80">
                        Cette stratégie consiste à acheter une option de vente (Put) au taux de <strong>{collar.floor.toFixed(4)}</strong> et à vendre une option d'achat (Call) au taux de <strong>{collar.cap.toFixed(4)}</strong>.
                      </p>
                   </div>
                   <div className="flex items-start gap-4">
                      <div className="w-8 h-8 rounded-full bg-white/10 flex items-center justify-center text-xs font-black flex-shrink-0">2</div>
                      <p className="text-xs font-medium leading-relaxed text-white/80">
                        <strong>Coût de mise en place : 0.000 TND</strong>. La prime reçue pour la vente du Call compense exactement la prime payée pour l'achat du Put.
                      </p>
                   </div>
                   <div className="flex items-start gap-4">
                      <div className="w-8 h-8 rounded-full bg-white/10 flex items-center justify-center text-xs font-black flex-shrink-0">3</div>
                      <p className="text-xs font-medium leading-relaxed text-white/80">
                        En cas d'appréciation massive du Dinar, vous restez protégé au taux plancher. En contrepartie, vous renoncez aux gains au-delà du plafond.
                      </p>
                   </div>
                </div>

                <button 
                   onClick={handleGetVerdict}
                   disabled={loading}
                   className="mt-12 group bg-white text-expert-blue px-10 py-5 rounded-2xl font-black text-sm uppercase tracking-widest hover:bg-attijari-orange hover:text-white transition-all flex items-center gap-3 disabled:opacity-50"
                >
                  {loading ? "Calcul du verdict..." : "Obtenir le Verdict Final"} <ChevronRight size={18} className="group-hover:translate-x-1 transition-transform" />
                </button>
             </div>

             {/* Decorative Background Elements */}
             <div className="absolute top-0 right-0 -mr-20 -mt-20 w-80 h-80 bg-attijari-orange opacity-10 rounded-full blur-[100px]"></div>
             <div className="absolute bottom-0 left-0 -ml-20 -mb-20 w-80 h-80 bg-white opacity-5 rounded-full blur-[100px]"></div>
          </div>

          {/* Verdict Section */}
          {showVerdict && (
            <div className="bg-white p-10 rounded-[48px] shadow-xl border border-orange-100 animate-in fade-in slide-in-from-bottom-8 duration-700">
               <div className="flex items-center justify-between mb-8">
                  <div className="flex items-center gap-4">
                     <div className="p-3 bg-attijari-dark rounded-2xl text-attijari-orange">
                       <ShieldCheck size={24} />
                     </div>
                     <div>
                       <h3 className="text-2xl font-black text-attijari-dark tracking-tight">Verdict Stratégique du CFO</h3>
                       <p className="text-gray-400 text-[10px] font-black uppercase tracking-widest">Analyse High-Confidence / Risk-Aware</p>
                     </div>
                  </div>
                  {loading && (
                     <div className="flex gap-2">
                        <div className="w-2 h-2 bg-attijari-orange rounded-full animate-bounce"></div>
                        <div className="w-2 h-2 bg-attijari-orange rounded-full animate-bounce delay-100"></div>
                        <div className="w-2 h-2 bg-attijari-orange rounded-full animate-bounce delay-200"></div>
                     </div>
                  )}
               </div>
               
               <div className="prose prose-sm max-w-none text-gray-600 font-medium leading-relaxed whitespace-pre-wrap">
                  {verdict || "Initialisation de l'analyse multicritères..."}
               </div>

               {!loading && (
                 <button 
                   onClick={() => setShowVerdict(false)}
                   className="mt-10 text-[10px] font-black uppercase tracking-widest text-gray-400 hover:text-attijari-dark transition-all"
                 >
                   Fermer l'analyse
                 </button>
               )}
            </div>
          )}

          {/* Quick Stats Summary */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
             <div className="bg-gray-50 p-6 rounded-3xl flex items-center gap-4">
                <div className="w-12 h-12 bg-white rounded-2xl flex items-center justify-center text-attijari-dark shadow-sm">
                  <BarChart3 size={24} />
                </div>
                <div>
                   <p className="text-[10px] font-black text-gray-400 uppercase">Volatilité Implicite</p>
                   <p className="text-lg font-black text-attijari-dark">2.48% (30j)</p>
                </div>
             </div>
             <div className="bg-gray-50 p-6 rounded-3xl flex items-center gap-4">
                <div className="w-12 h-12 bg-white rounded-2xl flex items-center justify-center text-attijari-dark shadow-sm">
                  <Info size={24} />
                </div>
                <div>
                   <p className="text-[10px] font-black text-gray-400 uppercase">Marge de Sécurité</p>
                   <p className="text-lg font-black text-attijari-dark">+/- 0.0820 TND</p>
                </div>
             </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SimulateurPage;

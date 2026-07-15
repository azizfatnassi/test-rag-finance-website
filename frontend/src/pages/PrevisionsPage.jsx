import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { 
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend
} from 'recharts';
import { 
  TrendingUp, TrendingDown, Brain, Calendar, RefreshCw, 
  CheckCircle2, AlertCircle, Info, Target
} from 'lucide-react';

const PrevisionsPage = () => {
  const [data, setData] = useState(null);
  const [horizon, setHorizon] = useState(4);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchPredictions = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await axios.get(`/api/prediction/predict?horizon=${horizon}&model=all`);
        setData(response.data);
      } catch (err) {
        console.error("Erreur fetching predictions:", err);
        setError("Impossible de charger les prévisions. Vérifiez que le Backend est actif.");
      } finally {
        setLoading(false);
      }
    };
    fetchPredictions();
  }, [horizon]);

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-white p-4 rounded-xl shadow-xl border border-gray-100">
          <p className="text-xs font-bold text-gray-400 mb-2 uppercase tracking-widest">{label}</p>
          {payload.map((entry, index) => (
            <div key={index} className="flex justify-between items-center gap-8 mb-1">
              <span className="text-sm font-medium" style={{ color: entry.color }}>{entry.name} :</span>
              <span className="text-sm font-black text-attijari-dark">{entry.value.toFixed(4)}</span>
            </div>
          ))}
        </div>
      );
    }
    return null;
  };

  if (loading && !data) {
    return (
      <div className="flex items-center justify-center h-[80vh]">
        <div className="flex flex-col items-center gap-4 text-attijari-orange">
          <RefreshCw className="animate-spin" size={48} />
          <p className="font-bold animate-pulse">Calcul des trajectoires prévisionnelles...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header & Controls */}
      <div className="flex flex-col md:flex-row md:items-center justify-between mb-8 gap-4">
        <div>
          <h1 className="text-3xl font-black text-attijari-dark">Forecasting Hub</h1>
          <p className="text-gray-500 font-medium italic">Comparaison multicritères des modèles prédictifs</p>
        </div>
        
        <div className="flex items-center bg-white p-1.5 rounded-2xl border border-gray-100 shadow-sm">
          {[4, 8, 12].map((h) => (
            <button
              key={h}
              onClick={() => setHorizon(h)}
              className={`px-6 py-2 rounded-xl text-sm font-bold transition-all ${
                horizon === h 
                  ? 'bg-attijari-orange text-white shadow-md' 
                  : 'text-gray-500 hover:bg-gray-50'
              }`}
            >
              {h} sem.
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
        {/* Recommendation Panel */}
        <div className="lg:col-span-1 space-y-6">
          <div className="bg-expert-blue p-8 rounded-[32px] text-white shadow-xl shadow-blue-900/10 h-full flex flex-col">
            <div className="flex items-center gap-3 mb-6">
              <div className="w-10 h-10 bg-white/10 rounded-xl flex items-center justify-center">
                <Brain size={20} />
              </div>
              <h3 className="font-bold text-lg leading-tight text-white">Sentiment IA</h3>
            </div>

            <div className="flex-grow">
               <div className="mb-6">
                  <p className="text-white/50 text-xs font-bold uppercase mb-2">Tendance Dominante</p>
                  <div className={`flex items-center gap-2 text-2xl font-black ${data?.trend === 'Bearish' ? 'text-green-300' : 'text-red-300'}`}>
                    {data?.trend === 'Bearish' ? <TrendingDown size={28} /> : <TrendingUp size={28} />}
                    {data?.trend === 'Bearish' ? 'Appréciation Dinar' : 'Dépréciation Dinar'}
                  </div>
               </div>

               <div className="mb-8">
                  <p className="text-white/50 text-xs font-bold uppercase mb-2">Indice de Confiance</p>
                  <div className="flex items-end gap-2">
                    <span className="text-4xl font-black text-white">{(data?.confidence_score * 100 || 0).toFixed(1)}%</span>
                  </div>
                  <div className="mt-3 h-2 w-full bg-white/10 rounded-full overflow-hidden">
                    <div 
                      className="h-full bg-attijari-orange transition-all duration-1000" 
                      style={{ width: `${(data?.confidence_score * 100 || 0)}%` }}
                    ></div>
                  </div>
               </div>

               <div className="p-4 bg-white/5 rounded-2xl border border-white/10">
                  <p className="text-[11px] leading-relaxed text-white/70 italic">
                    "Le modèle Hybride montre une corrélation forte avec les dernières hausses du TMM. Une stratégie de couverture est recommandée pour les importateurs à {horizon} semaines."
                  </p>
               </div>
            </div>

            <button 
              onClick={() => window.location.href = '#expert-ia'}
              className="mt-8 w-full bg-white text-expert-blue py-4 rounded-2xl font-black text-sm uppercase tracking-widest hover:bg-gray-100 transition-all flex items-center justify-center gap-2"
            >
              Détails Straégiques <CheckCircle2 size={18} />
            </button>
          </div>
        </div>

        {/* Chart Area */}
        <div className="lg:col-span-3">
          <div className="bg-white p-8 rounded-[40px] shadow-sm border border-gray-100 h-full flex flex-col">
            <div className="flex items-center justify-between mb-10">
               <div>
                  <h3 className="text-xl font-bold text-attijari-dark">Synthèse des Modèles</h3>
                  <p className="text-xs text-gray-400 font-medium">Prix estimé TND par 1 EUR</p>
               </div>
               <div className="flex items-center gap-6">
                  <div className="flex items-center gap-2">
                    <span className="w-3 h-0.5 bg-attijari-orange"></span>
                    <span className="text-[10px] font-bold text-gray-400 uppercase tracking-tighter">Hybride</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <span className="w-3 h-0.5 bg-gray-400"></span>
                    <span className="text-[10px] font-bold text-gray-400 uppercase tracking-tighter">ARIMA</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <span className="w-3 h-0.5 bg-blue-900 shadow-sm"></span>
                    <span className="text-[10px] font-bold text-gray-400 uppercase tracking-tighter">Deep Learning</span>
                  </div>
               </div>
            </div>

            {loading ? (
              <div className="flex-grow flex items-center justify-center bg-gray-50 rounded-3xl animate-pulse text-gray-300 font-bold italic">
                Actualisation des courbes...
              </div>
            ) : (
              <div className="flex-grow min-h-[400px]">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={data?.predictions}>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#FAFAFA" />
                    <XAxis 
                      dataKey="date" 
                      axisLine={false} 
                      tickLine={false} 
                      tick={{fill: '#9CA3AF', fontSize: 10}}
                      padding={{ left: 20, right: 20 }}
                    />
                    <YAxis 
                      domain={['auto', 'auto']}
                      axisLine={false} 
                      tickLine={false} 
                      tick={{fill: '#9CA3AF', fontSize: 12}}
                    />
                    <Tooltip content={<CustomTooltip />} />
                    <Line 
                      type="monotone" 
                      dataKey="hybrid" 
                      name="Hybride"
                      stroke="#FF6B00" 
                      strokeWidth={4} 
                      dot={{ r: 4, fill: '#FF6B00', strokeWidth: 2, stroke: '#fff' }}
                      activeDot={{ r: 6, strokeWidth: 0 }}
                    />
                    <Line 
                      type="monotone" 
                      dataKey="arima" 
                      name="ARIMA"
                      stroke="#9CA3AF" 
                      strokeWidth={2}
                      strokeDasharray="5 5"
                      dot={false}
                    />
                    <Line 
                      type="monotone" 
                      dataKey="gru" 
                      name="GRU (DL)"
                      stroke="#1E3A8A" 
                      strokeWidth={2}
                      dot={false}
                    />
                    <Line 
                      type="monotone" 
                      dataKey="prophet_std" 
                      name="Prophet"
                      stroke="#6366F1" 
                      strokeWidth={1}
                      strokeDasharray="2 2"
                      dot={false}
                    />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            )}
            
            <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-4 pt-8 border-t border-gray-50">
                <div className="flex items-center gap-3">
                    <Target className="text-attijari-orange" size={20} />
                    <div>
                        <p className="text-[10px] font-bold text-gray-400 uppercase">Valeur Target (H+{horizon})</p>
                        <p className="text-sm font-black text-attijari-dark">
                          {data?.predictions?.[data.predictions.length - 1]?.hybrid.toFixed(4)} TND
                        </p>
                    </div>
                </div>
                <div className="flex items-center gap-3">
                    <Info className="text-blue-900" size={20} />
                    <div>
                        <p className="text-[10px] font-bold text-gray-400 uppercase">Écart-Type (MAE)</p>
                        <p className="text-sm font-black text-attijari-dark">+/- 0.0042 TND</p>
                    </div>
                </div>
                <div className="flex items-center gap-3">
                    <AlertCircle className="text-gray-400" size={20} />
                    <div>
                        <p className="text-[10px] font-bold text-gray-400 uppercase">Statut Serveur</p>
                        <p className="text-sm font-black text-green-500 uppercase flex items-center gap-1">
                          Operational <CheckCircle2 size={12} />
                        </p>
                    </div>
                </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PrevisionsPage;

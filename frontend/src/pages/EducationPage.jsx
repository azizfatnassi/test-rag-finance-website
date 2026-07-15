import React from 'react';
import { 
  BookOpen, Lightbulb, GraduationCap, Scale, 
  ArrowUpRight, FileText, Globe, Landmark, 
  HelpCircle, ChevronRight 
} from 'lucide-react';

const EducationPage = () => {
  const articles = [
    {
      title: "Comprendre le TMM",
      desc: "Le Taux Moyen du Marché Monétaire est le pivot de la politique monétaire en Tunisie. Apprenez comment il influence vos crédits et le cours du Dinar.",
      icon: <Landmark className="text-attijari-orange" />,
      tag: "Macro-Économie"
    },
    {
      title: "Change à Terme vs Option",
      desc: "Choisir entre la certitude d'un prix fixe et la flexibilité d'une option. Un guide pour optimiser votre trésorerie import/export.",
      icon: <ArrowUpRight className="text-expert-blue" />,
      tag: "Stratégie"
    },
    {
      title: "L'Inflation et la Devise",
      desc: "Pourquoi une inflation élevée déprécie-t-elle souvent la monnaie nationale ? Analyse des mécanismes de parité de pouvoir d'achat.",
      icon: <Scale className="text-green-600" />,
      tag: "Théorie"
    }
  ];

  const glossary = [
    { term: "Forward (CTA)", definition: "Contrat de change à terme permettant de bloquer un cours aujourd'hui pour une transaction future." },
    { term: "Spot", definition: "Le cours de change immédiat sur le marché interbancaire." },
    { term: "Volatilité Implicite", definition: "Mesure de l'amplitude attendue des variations de prix d'un actif." },
    { term: "Hedging", definition: "Opération de couverture destinée à réduire le risque de pertes financières." }
  ];

  return (
    <div className="max-w-7xl mx-auto px-4 py-10">
      {/* Hero Section */}
      <div className="bg-expert-blue rounded-[48px] p-12 text-white relative overflow-hidden mb-12 shadow-2xl shadow-blue-900/20">
        <div className="relative z-10 max-w-2xl">
          <div className="flex items-center gap-3 mb-6">
            <GraduationCap size={32} className="text-attijari-orange" />
            <span className="text-xs font-black uppercase tracking-widest text-white/50">Academy Finance Insights</span>
          </div>
          <h1 className="text-5xl font-black mb-6 leading-tight">Devenez Maître de votre Risque de Change.</h1>
          <p className="text-lg text-white/70 font-medium mb-10 leading-relaxed italic">
            "L'ignorance du marché coûte plus cher que la pire des protections." - Explorez nos guides pour piloter votre entreprise avec sérénité.
          </p>
          <div className="flex gap-4">
            <button className="bg-white text-expert-blue px-8 py-4 rounded-2xl font-black text-sm uppercase tracking-widest hover:bg-attijari-orange hover:text-white transition-all">
              Explorer les Guides
            </button>
            <button className="bg-white/10 text-white border border-white/20 px-8 py-4 rounded-2xl font-black text-sm uppercase tracking-widest hover:bg-white/20 transition-all">
              Glossaire complet
            </button>
          </div>
        </div>
        <div className="absolute top-0 right-0 -mr-20 -mt-20 w-96 h-96 bg-attijari-orange opacity-20 rounded-full blur-[120px]"></div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-12">
        {/* Main Content - Articles */}
        <div className="lg:col-span-2 space-y-12">
           <div>
              <div className="flex items-center justify-between mb-8">
                 <h2 className="text-2xl font-black text-attijari-dark">Articles à la une</h2>
                 <button className="text-attijari-orange font-bold text-sm flex items-center gap-1 hover:underline">
                    Tout voir <ChevronRight size={16} />
                 </button>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                 {articles.map((art, idx) => (
                   <div key={idx} className="group bg-white p-8 rounded-[32px] border border-gray-100 shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all">
                      <div className="w-12 h-12 bg-gray-50 rounded-2xl flex items-center justify-center mb-6 group-hover:bg-attijari-orange group-hover:text-white transition-colors">
                        {art.icon}
                      </div>
                      <span className="text-[10px] font-black text-gray-400 uppercase tracking-widest block mb-2">{art.tag}</span>
                      <h3 className="text-xl font-bold text-attijari-dark mb-4">{art.title}</h3>
                      <p className="text-gray-500 text-sm leading-relaxed mb-6">
                        {art.desc}
                      </p>
                      <button className="text-attijari-dark font-black text-xs uppercase flex items-center gap-2 group-hover:text-attijari-orange transition-colors">
                        Lire l'article <ArrowUpRight size={14} />
                      </button>
                   </div>
                 ))}
              </div>
           </div>

           <div className="bg-gray-900 rounded-[40px] p-12 text-white overflow-hidden relative">
              <div className="relative z-10">
                <h2 className="text-3xl font-black mb-4">Bibliothèque de Documents</h2>
                <p className="text-white/50 text-sm mb-10 max-w-md italic font-medium">
                  Téléchargez les circulaires de la BCT et nos rapports de recherche trimestriels.
                </p>
                <div className="space-y-4">
                   {[
                     "Circulaire BCT 2024-04 : Gestion des devises",
                     "Rapport Annuel : Perspectives TND-EUR 2025",
                     "Guide Pratique : Le Change Manuel vs Banque"
                   ].map((doc, idx) => (
                     <div key={idx} className="flex items-center justify-between p-5 bg-white/5 rounded-2xl border border-white/10 hover:bg-white/10 transition-colors cursor-pointer group">
                        <div className="flex items-center gap-4">
                           <FileText size={20} className="text-attijari-orange" />
                           <span className="text-sm font-bold text-white/90">{doc}</span>
                        </div>
                        <ChevronRight size={18} className="text-white/20 group-hover:text-white transition-colors" />
                     </div>
                   ))}
                </div>
              </div>
              <BookOpen size={200} className="absolute -bottom-20 -right-20 text-white/5 rotate-12" />
           </div>
        </div>

        {/* Sidebar - Glossaire & Aide */}
        <div className="space-y-10">
           <div className="bg-white p-10 rounded-[40px] shadow-sm border border-gray-100">
              <h3 className="text-xl font-bold text-attijari-dark mb-8 flex items-center gap-2">
                 <Lightbulb className="text-attijari-orange" size={24} /> Glossaire Flash
              </h3>
              <div className="space-y-8">
                 {glossary.map((it, idx) => (
                   <div key={idx}>
                      <p className="text-xs font-black text-attijari-dark uppercase mb-2 tracking-widest">{it.term}</p>
                      <p className="text-[11px] text-gray-500 leading-relaxed font-medium">
                        {it.definition}
                      </p>
                   </div>
                 ))}
              </div>
           </div>

           <div className="bg-attijari-orange p-10 rounded-[40px] text-white shadow-xl shadow-orange-100">
              <HelpCircle className="mb-6 opacity-50" size={32} />
              <h3 className="text-xl font-bold mb-4">Besoin d'aide ?</h3>
              <p className="text-sm text-white/80 leading-relaxed mb-8 font-medium">
                Nos experts sont disponibles pour une analyse personnalisée de votre trésorerie. 
              </p>
              <button className="w-full bg-attijari-dark text-white py-4 rounded-2xl font-black text-xs uppercase tracking-widest hover:bg-black transition-all">
                Contacter un conseiller
              </button>
           </div>
        </div>
      </div>
    </div>
  );
};

export default EducationPage;

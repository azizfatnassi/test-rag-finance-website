import React from 'react';
import { TrendingUp, ArrowRight, Brain, Activity, ShieldCheck } from 'lucide-react';

const HomePage = ({ onNavigate }) => {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      {/* Hero Section */}
      <div className="mb-16">
        <h1 className="text-5xl font-black text-attijari-dark mb-6 leading-tight">
          Prévoyez le <span className="text-attijari-orange">marché</span>,<br /> 
          maîtrisez vos <span className="text-attijari-orange">risques</span>.
        </h1>
        <p className="text-xl text-gray-500 max-w-2xl mb-8">
          Plateforme de forecasting hybride TND/EUR assistée par intelligence artificielle. 
          Prenez des décisions de couverture basées sur des données macro-économiques réelles.
        </p>
        <div className="flex gap-4">
          <button 
            onClick={() => onNavigate('expert-ia')}
            className="bg-attijari-orange text-white px-8 py-4 rounded-2xl font-bold text-lg shadow-xl shadow-orange-200 hover:scale-105 transition-all flex items-center gap-3"
          >
            Consulter l'Expert IA <Brain />
          </button>
          <button 
            onClick={() => onNavigate('previsions')}
            className="bg-white border-2 border-gray-100 text-attijari-dark px-8 py-4 rounded-2xl font-bold text-lg hover:bg-gray-50 transition-all flex items-center gap-3"
          >
            Voir les prévisions <TrendingUp />
          </button>
        </div>
      </div>

      {/* Stats Quick Overview */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16">
        <div className="bg-white p-8 rounded-3xl shadow-sm border border-gray-100">
          <div className="w-12 h-12 bg-orange-50 rounded-xl flex items-center justify-center text-attijari-orange mb-6">
            <Activity size={24} />
          </div>
          <h3 className="text-lg font-bold text-attijari-dark mb-2">Taux Actuel</h3>
          <p className="text-3xl font-black text-attijari-dark">3.3421 <span className="text-sm font-medium text-gray-400 font-mono">TND/EUR</span></p>
          <p className="text-red-500 text-sm font-bold flex items-center mt-2">
            +0.12% <TrendingUp size={16} className="ml-1" />
          </p>
        </div>

        <div className="bg-white p-8 rounded-3xl shadow-sm border border-gray-100">
          <div className="w-12 h-12 bg-blue-50 rounded-xl flex items-center justify-center text-blue-600 mb-6">
            <Brain size={24} />
          </div>
          <h3 className="text-lg font-bold text-attijari-dark mb-2">Tendance IA</h3>
          <p className="text-3xl font-black text-attijari-dark">Baissière</p>
          <p className="text-gray-400 text-sm font-medium mt-2">
            Confiance : 92.4%
          </p>
        </div>

        <div className="bg-expert-blue p-8 rounded-3xl shadow-xl shadow-blue-900/10">
          <div className="w-12 h-12 bg-white/10 rounded-xl flex items-center justify-center text-white mb-6">
            <ShieldCheck size={24} />
          </div>
          <h3 className="text-lg font-bold text-white mb-2">Statut de Risque</h3>
          <p className="text-3xl font-black text-white italic">Modéré</p>
          <p className="text-white/50 text-sm font-medium mt-2 underline cursor-pointer hover:text-white" onClick={() => onNavigate('simulateur')}>
            Optimiser ma couverture
          </p>
        </div>
      </div>

      {/* Section CTA vers Indicateurs */}
      <div className="bg-gradient-to-r from-orange-500 to-attijari-orange rounded-[40px] p-12 flex flex-col md:flex-row items-center justify-between text-white overflow-hidden relative">
          <div className="relative z-10">
              <h2 className="text-3xl font-bold mb-4">Analyse Macro-Économique</h2>
              <p className="text-white/80 max-w-lg mb-8 text-lg font-medium">
                  Suivez l'évolution du TMM, de l'inflation et du PIB pour comprendre les forces qui font bouger le Dinar.
              </p>
              <button 
                onClick={() => onNavigate('indicateurs')}
                className="bg-white text-attijari-orange px-8 py-3 rounded-xl font-bold hover:shadow-lg transition-all flex items-center gap-2 group"
              >
                  Explorer les data <ArrowRight className="group-hover:translate-x-1 transition-transform" />
              </button>
          </div>
          {/* Decorative Circle */}
          <div className="absolute -right-20 -top-20 w-80 h-80 bg-white/10 rounded-full blur-3xl opacity-50"></div>
          <div className="absolute -left-20 -bottom-20 w-80 h-80 bg-black/10 rounded-full blur-3xl opacity-30"></div>
      </div>
    </div>
  );
};

export default HomePage;

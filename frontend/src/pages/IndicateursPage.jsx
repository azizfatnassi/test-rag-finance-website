import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { 
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, 
  AreaChart, Area, LineChart, Line 
} from 'recharts';
import { 
  TrendingUp, TrendingDown, Info, Calendar, RefreshCw, 
  ArrowUpRight, ArrowDownRight, Activity
} from 'lucide-react';

const IndicateursPage = () => {
  const [history, setHistory] = useState([]);
  const [indicators, setIndicators] = useState([]);
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [histRes, indRes, sumRes] = await Promise.all([
          axios.get('/api/history'),
          axios.get('/api/indicators'),
          axios.get('/api/summary')
        ]);
        setHistory(histRes.data.history);
        setIndicators(indRes.data);
        setSummary(sumRes.data);
      } catch (error) {
        console.error("Erreur fetching indicators:", error);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-[80vh]">
        <div className="flex flex-col items-center gap-4 text-attijari-orange">
          <RefreshCw className="animate-spin" size={48} />
          <p className="font-bold animate-pulse">Chargement des données financières...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header & Main KPIs */}
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-black text-attijari-dark">Marché des Changes</h1>
          <p className="text-gray-500 font-medium tracking-tight">Analyse historique TND / EUR</p>
        </div>
        <div className="flex items-center gap-2 bg-white px-4 py-2 rounded-xl border border-gray-100 text-sm font-semibold text-gray-500 shadow-sm">
          <Calendar size={16} /> Dernières 52 semaines
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-10">
        <div className="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm">
          <p className="text-gray-400 text-sm font-bold uppercase mb-2">Moyenne TND/EUR</p>
          <p className="text-2xl font-black text-attijari-dark">{summary?.mean.toFixed(4)}</p>
          <p className="text-xs text-gray-400 mt-1 italic">Sur la période sélectionnée</p>
        </div>
        <div className="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm">
          <p className="text-gray-400 text-sm font-bold uppercase mb-2">Max Annuel</p>
          <p className="text-2xl font-black text-attijari-dark">{summary?.max.toFixed(4)}</p>
          <p className="text-green-500 text-xs font-bold flex items-center gap-1 mt-1">
             Seuil de résistance
          </p>
        </div>
        <div className="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm">
          <p className="text-gray-400 text-sm font-bold uppercase mb-2">Min Annuel</p>
          <p className="text-2xl font-black text-attijari-dark">{summary?.min.toFixed(4)}</p>
          <p className="text-red-500 text-xs font-bold flex items-center gap-1 mt-1">
             Support technique
          </p>
        </div>
        <div className="bg-expert-blue p-6 rounded-3xl shadow-lg border border-transparent">
          <p className="text-white/50 text-sm font-bold uppercase mb-2">Volatilité Ann.</p>
          <p className="text-2xl font-black text-white">{(summary?.volatility_annualized * 100).toFixed(2)}%</p>
          <div className="mt-2 h-1 w-full bg-white/10 rounded-full overflow-hidden">
             <div className="h-full bg-attijari-orange" style={{width: `${summary?.volatility_annualized * 1000}%`}}></div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Chart Section */}
        <div className="lg:col-span-2 bg-white p-8 rounded-[40px] shadow-sm border border-gray-50 flex flex-col h-[500px]">
          <div className="flex items-center justify-between mb-8">
            <h3 className="text-lg font-bold text-attijari-dark flex items-center gap-2">
              <Activity className="text-attijari-orange" size={20} /> Évolution Temporelle
            </h3>
            <div className="flex gap-2">
               <span className="w-3 h-3 rounded-full bg-attijari-orange my-auto"></span>
               <span className="text-xs font-bold text-gray-400 uppercase tracking-widest">Taux Interbancaire</span>
            </div>
          </div>
          <div className="flex-grow">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={history}>
                <defs>
                  <linearGradient id="colorTND" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#FF6B00" stopOpacity={0.2}/>
                    <stop offset="95%" stopColor="#FF6B00" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#F0F0F0" />
                <XAxis 
                  dataKey="date" 
                  axisLine={false} 
                  tickLine={false} 
                  tick={{fill: '#9CA3AF', fontSize: 10}}
                  interval={Math.floor(history.length / 6)}
                />
                <YAxis 
                   domain={['auto', 'auto']}
                   axisLine={false} 
                   tickLine={false} 
                   tick={{fill: '#9CA3AF', fontSize: 12}}
                />
                <Tooltip 
                  contentStyle={{borderRadius: '16px', border: 'none', boxShadow: '0 10px 15px -3px rgb(0 0 0 / 0.1)'}}
                  itemStyle={{color: '#FF6B00', fontWeight: 'bold'}}
                />
                <Area 
                  type="monotone" 
                  dataKey="tnd_eur" 
                  stroke="#FF6B00" 
                  strokeWidth={3}
                  fillOpacity={1} 
                  fill="url(#colorTND)" 
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Indicators List Section */}
        <div className="bg-white p-8 rounded-[40px] shadow-sm border border-gray-50">
          <h3 className="text-lg font-bold text-attijari-dark mb-6 flex items-center gap-2">
            <Info className="text-expert-blue" size={20} /> Macro-Indicateurs
          </h3>
          <div className="space-y-6">
            {indicators.map((ind, idx) => (
              <div key={idx} className="group cursor-default">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-sm font-bold text-gray-400 uppercase tracking-tighter transition-colors group-hover:text-attijari-dark">{ind.name}</span>
                  <span className="text-xs font-medium text-gray-300">Màj: {ind.last_updated}</span>
                </div>
                <div className="flex justify-between items-end">
                  <div className="flex items-baseline gap-1">
                    <span className="text-2xl font-black text-attijari-dark">{ind.current_value}</span>
                    <span className="text-xs font-bold text-gray-400">{ind.unit}</span>
                  </div>
                  <div className={`flex items-center gap-1 text-sm font-black ${ind.variation_pct >= 0 ? 'text-green-500' : 'text-red-500'}`}>
                    {ind.variation_pct >= 0 ? <ArrowUpRight size={16} /> : <ArrowDownRight size={16} />}
                    {Math.abs(ind.variation_pct * 100).toFixed(2)}%
                  </div>
                </div>
                {idx !== indicators.length - 1 && <div className="mt-6 border-b border-gray-50"></div>}
              </div>
            ))}
          </div>
          
          <div className="mt-8 p-4 bg-orange-50 rounded-2xl flex gap-3 items-start">
             <div className="text-attijari-orange mt-1"><Info size={20} /></div>
             <p className="text-[11px] leading-relaxed text-attijari-orange font-medium">
               Ces données sont utilisées par nos modèles de forecasting pour détecter des changements de tendance structurels.
             </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default IndicateursPage;

import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import { 
  BotMessageSquare, User, Send, Brain, ShieldCheck, 
  RefreshCw, TrendingUp, HelpCircle, ArrowRight, Wallet, Clock
} from 'lucide-react';

const ExpertIAPage = () => {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [formVisible, setFormVisible] = useState(true);
  
  // Form State
  const [profile, setProfile] = useState('importateur');
  const [amount, setAmount] = useState(100000);
  const [deadline, setDeadline] = useState(30);
  const [context, setContext] = useState('');

  const chatEndRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e) => {
    if (e) e.preventDefault();
    setLoading(true);
    setFormVisible(false);

    const userMessage = {
      role: 'user',
      content: `Je suis un ${profile}. Je dois traiter ${amount} EUR dans ${deadline} jours. ${context}`
    };
    
    setMessages([userMessage]);

    try {
      // Configuration de la requête POST pour SSE
      const response = await fetch('/api/rag/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          profile: profile,
          amount_eur: amount,
          deadline_days: deadline,
          additional_context: context
        })
      });

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let assistantContent = "";
      
      // Ajouter un message vide pour l'assistant
      setMessages(prev => [...prev, { role: 'assistant', content: '' }]);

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
              // On essaye de voir si c'est du JSON (sources, etc.)
              const parsed = JSON.parse(data);
              if (parsed.type === 'error') {
                 assistantContent += `\n\n❌ Erreur: ${parsed.message}`;
              }
            } catch (e) {
              // C'est du texte brut (token)
              assistantContent += data;
              setMessages(prev => {
                const last = prev[prev.length - 1];
                return [...prev.slice(0, -1), { ...last, content: assistantContent }];
              });
            }
          }
        }
      }
    } catch (error) {
      console.error("Erreur RAG:", error);
      setMessages(prev => [...prev, { role: 'assistant', content: "Désolé, une erreur technique m'empêche de répondre. Vérifiez la connexion Ollama." }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-5xl mx-auto px-4 py-10 min-h-[80vh] flex flex-col">
      {/* Header */}
      <div className="flex items-center justify-between mb-10">
        <div className="flex items-center gap-4">
          <div className="p-3 bg-attijari-orange rounded-2xl text-white shadow-xl shadow-orange-100">
            <BotMessageSquare size={32} />
          </div>
          <div>
            <h1 className="text-3xl font-black text-attijari-dark">Stratégiste IA</h1>
            <p className="text-gray-500 font-medium">Conseils de couverture en temps réel</p>
          </div>
        </div>
        <div className="hidden md:flex gap-2">
            <span className="flex items-center gap-1 text-[10px] font-bold bg-green-50 text-green-600 px-3 py-1 rounded-full border border-green-100 uppercase">
               Phi-3 Online
            </span>
            <span className="flex items-center gap-1 text-[10px] font-bold bg-blue-50 text-expert-blue px-3 py-1 rounded-full border border-blue-100 uppercase">
               RAG Connected
            </span>
        </div>
      </div>

      {formVisible ? (
        /* Form View */
        <div className="bg-white rounded-[40px] shadow-sm border border-gray-100 p-10 animate-in fade-in slide-in-from-bottom-4 duration-500">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-10">
            <div>
              <h3 className="text-xl font-bold text-attijari-dark mb-6 flex items-center gap-2">
                 <ShieldCheck className="text-attijari-orange" /> Votre Situation
              </h3>
              
              <div className="space-y-6">
                <div>
                  <label className="block text-xs font-black text-gray-400 uppercase tracking-widest mb-3">Profil Client</label>
                  <div className="grid grid-cols-2 gap-3">
                    {['importateur', 'exportateur'].map(p => (
                      <button 
                        key={p}
                        onClick={() => setProfile(p)}
                        className={`py-3 rounded-xl font-bold capitalize transition-all ${profile === p ? 'bg-attijari-orange text-white shadow-lg' : 'bg-gray-50 text-gray-500 hover:bg-gray-100'}`}
                      >
                        {p}
                      </button>
                    ))}
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-black text-gray-400 uppercase tracking-widest mb-3">Montant en EUR</label>
                  <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-gray-400">
                      <Wallet size={18} />
                    </div>
                    <input 
                      type="number" 
                      value={amount}
                      onChange={(e) => setAmount(e.target.value)}
                      className="w-full bg-gray-50 border-none rounded-xl py-4 pl-12 pr-4 font-bold text-attijari-dark focus:ring-2 focus:ring-attijari-orange transition-all"
                      placeholder="Ex: 50000"
                    />
                  </div>
                </div>

                <div>
                   <label className="block text-xs font-black text-gray-400 uppercase tracking-widest mb-3">Échéance (Jours)</label>
                   <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-gray-400">
                      <Clock size={18} />
                    </div>
                    <input 
                      type="number" 
                      value={deadline}
                      onChange={(e) => setDeadline(e.target.value)}
                      className="w-full bg-gray-50 border-none rounded-xl py-4 pl-12 pr-4 font-bold text-attijari-dark focus:ring-2 focus:ring-attijari-orange transition-all"
                      placeholder="Ex: 30"
                    />
                  </div>
                </div>
              </div>
            </div>

            <div className="flex flex-col">
               <h3 className="text-xl font-bold text-attijari-dark mb-6 flex items-center gap-2">
                 <Brain className="text-expert-blue" /> Contexte Additionnel
               </h3>
               <textarea 
                 value={context}
                 onChange={(e) => setContext(e.target.value)}
                 className="flex-grow w-full bg-gray-50 border-none rounded-3xl p-6 font-medium text-gray-600 focus:ring-2 focus:ring-expert-blue transition-all"
                 placeholder="Ex: J'anticipe une baisse du TMM ce mois-ci... Quel impact sur ma stratégie ?"
               />
               <button 
                onClick={handleSubmit}
                className="mt-6 w-full bg-attijari-dark text-white py-5 rounded-2xl font-black text-lg hover:bg-black transition-all flex items-center justify-center gap-3 group"
               >
                 Générer la Stratégie <ArrowRight className="group-hover:translate-x-1 transition-transform" />
               </button>
            </div>
          </div>
        </div>
      ) : (
        /* Chat View */
        <div className="flex-grow flex flex-col bg-white rounded-[40px] shadow-sm border border-gray-100 overflow-hidden">
          <div className="flex-grow overflow-y-auto p-8 space-y-6">
            {messages.map((msg, idx) => (
              <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'} animate-in fade-in slide-in-from-bottom-2 duration-300`}>
                <div className={`max-w-[80%] flex gap-4 ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
                  <div className={`w-10 h-10 rounded-xl flex-shrink-0 flex items-center justify-center ${msg.role === 'user' ? 'bg-gray-100 text-gray-500' : 'bg-attijari-orange text-white'}`}>
                    {msg.role === 'user' ? <User size={20} /> : <BotMessageSquare size={20} />}
                  </div>
                  <div className={`p-6 rounded-3xl text-sm leading-relaxed ${msg.role === 'user' ? 'bg-gray-50 text-attijari-dark font-medium' : 'bg-white border border-gray-50 text-gray-700 shadow-sm'}`}>
                    <div className="whitespace-pre-wrap">{msg.content}</div>
                    {msg.content === '' && loading && (
                      <div className="flex gap-1 h-4 items-end">
                        <div className="w-1.5 h-1.5 bg-gray-300 rounded-full animate-bounce"></div>
                        <div className="w-1.5 h-1.5 bg-gray-300 rounded-full animate-bounce delay-100"></div>
                        <div className="w-1.5 h-1.5 bg-gray-300 rounded-full animate-bounce delay-200"></div>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            ))}
            <div ref={chatEndRef} />
          </div>
          
          <div className="p-6 border-t border-gray-50 bg-gray-50/30 flex gap-4">
             <button 
               onClick={() => setFormVisible(true)}
               className="px-6 py-4 bg-white border border-gray-100 rounded-2xl text-xs font-black uppercase tracking-widest text-gray-400 hover:text-attijari-orange transition-all"
             >
               Nouvelle Analyse
             </button>
             <div className="flex-grow relative">
                <input 
                  disabled
                  placeholder="Posez une question complémentaire (bientôt disponible)"
                  className="w-full bg-white border border-gray-100 rounded-2xl py-4 px-6 text-sm text-gray-300 italic"
                />
                <button className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-200">
                  <Send size={20} />
                </button>
             </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default ExpertIAPage;

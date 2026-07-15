import React from 'react';
import { NAV_ITEMS } from '../App';

const Navbar = ({ activePage, onNavigate }) => {
  return (
    <nav className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-gray-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-20">
          {/* Logo & Brand */}
          <div className="flex items-center gap-3 cursor-pointer" onClick={() => onNavigate('accueil')}>
            <div className="w-10 h-10 bg-attijari-orange rounded-xl flex items-center justify-center shadow-lg shadow-orange-200">
              <span className="text-white font-bold text-xl">A</span>
            </div>
            <div className="flex flex-col">
              <span className="text-attijari-dark font-extrabold text-lg leading-tight uppercase tracking-tighter">Attijari</span>
              <span className="text-gray-400 text-xs font-medium tracking-widest uppercase">Predictor v2</span>
            </div>
          </div>

          {/* Navigation Links */}
          <div className="hidden md:flex items-center space-x-1">
            {NAV_ITEMS.map((item) => (
              <button
                key={item.id}
                onClick={() => onNavigate(item.id)}
                className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-semibold transition-all duration-200 ${
                  activePage === item.id 
                    ? item.highlight 
                      ? 'bg-attijari-orange text-white shadow-md' 
                      : 'bg-gray-100 text-attijari-orange'
                    : item.highlight
                      ? 'text-attijari-orange border border-orange-200 hover:bg-orange-50'
                      : 'text-gray-500 hover:bg-gray-50 hover:text-attijari-dark'
                }`}
              >
                <item.icon size={18} />
                {item.label}
              </button>
            ))}
          </div>

          {/* User Status / Settings */}
          <div className="flex items-center gap-4 border-l border-gray-100 pl-6 h-10 my-auto ml-4">
              <div className="w-8 h-8 rounded-full bg-expert-blue flex items-center justify-center text-white text-xs font-bold">
                  AF
              </div>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;

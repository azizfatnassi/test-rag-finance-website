import { useState } from 'react'
import { TrendingUp, BarChart2, Brain, Activity, BookOpen, Home, BotMessageSquare } from 'lucide-react'
import Navbar from './components/Navbar'
import HomePage from './pages/HomePage'
import IndicateursPage from './pages/IndicateursPage'
import PrevisionsPage from './pages/PrevisionsPage'
import SimulateurPage from './pages/SimulateurPage'
import ExpertIAPage from './pages/ExpertIAPage'
import EducationPage from './pages/EducationPage'

export const NAV_ITEMS = [
  { id: 'accueil',     label: 'Accueil',      icon: Home },
  { id: 'indicateurs', label: 'Indicateurs',  icon: BarChart2 },
  { id: 'previsions',  label: 'Prévisions',   icon: TrendingUp },
  { id: 'simulateur',  label: 'Simulateur',   icon: Activity },
  { id: 'expert-ia',   label: 'Expert IA',    icon: BotMessageSquare, highlight: true },
  { id: 'education',   label: 'Éducation',    icon: BookOpen },
]

function App() {
  const [activePage, setActivePage] = useState('accueil')

  const renderPage = () => {
    switch (activePage) {
      case 'accueil':     return <HomePage onNavigate={setActivePage} />
      case 'indicateurs': return <IndicateursPage />
      case 'previsions':  return <PrevisionsPage />
      case 'simulateur':  return <SimulateurPage />
      case 'expert-ia':   return <ExpertIAPage />
      case 'education':   return <EducationPage />
      default:            return <HomePage onNavigate={setActivePage} />
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar activePage={activePage} onNavigate={setActivePage} />
      <main>
        {renderPage()}
      </main>
    </div>
  )
}

export default App

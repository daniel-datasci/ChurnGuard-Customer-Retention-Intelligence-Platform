import React, { useState } from 'react';
import '../styles/layout.css';

interface LayoutProps {
  children: React.ReactNode;
  currentPage: string;
  onNavigate: (page: string) => void;
}

export const Layout: React.FC<LayoutProps> = ({ children, currentPage, onNavigate }) => {
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const pages = [
    { id: 'home', label: 'Home', icon: '🏠' },
    { id: 'dashboard', label: 'Executive Dashboard', icon: '📊' },
    { id: 'customer', label: 'Customer Intelligence', icon: '🔍' },
    { id: 'explorer', label: 'Risk Explorer', icon: '📋' },
    { id: 'survival', label: 'Survival Analysis', icon: '📈' },
    { id: 'insights', label: 'Model Insights', icon: '🤖' },
  ];

  return (
    <div className="layout">
      <aside className={`sidebar ${sidebarOpen ? 'open' : 'closed'}`}>
        <div className="sidebar-header">
          <div className="logo">
            <span className="logo-icon">🛡️</span>
            <div>
              <div className="logo-title">ChurnGuard</div>
              <div className="logo-subtitle">v2.0</div>
            </div>
          </div>
        </div>

        <nav className="sidebar-nav">
          {pages.map(page => (
            <button
              key={page.id}
              className={`nav-item ${currentPage === page.id ? 'active' : ''}`}
              onClick={() => onNavigate(page.id)}
            >
              <span className="nav-icon">{page.icon}</span>
              <span className="nav-label">{page.label}</span>
            </button>
          ))}
        </nav>
      </aside>

      <main className="main-content">
        {children}
      </main>
    </div>
  );
};
import React, { useState } from 'react';

function App() {
  const [activeTab, setActiveTab] = useState('campaigns');

  return (
    <div className="min-h-screen bg-black text-gray-100 font-sans">
      {/* Sidebar / Navigation */}
      <nav className="fixed top-0 left-0 h-full w-64 bg-gray-900 border-r border-gray-800 flex flex-col">
        <div className="p-6 flex items-center gap-3 border-b border-gray-800">
          <div className="w-8 h-8 rounded bg-red-600 flex items-center justify-center font-bold text-white shadow-[0_0_15px_rgba(220,38,38,0.5)]">
            V
          </div>
          <h1 className="text-xl font-bold tracking-wider text-transparent bg-clip-text bg-gradient-to-r from-red-500 to-orange-500">
            VULCAN
          </h1>
        </div>
        
        <div className="flex-1 py-6 px-4 flex flex-col gap-2">
          <button 
            onClick={() => setActiveTab('dashboard')}
            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-200 ${activeTab === 'dashboard' ? 'bg-red-900/30 text-red-400 border border-red-900/50' : 'hover:bg-gray-800 text-gray-400 hover:text-gray-200'}`}
          >
            Dashboard
          </button>
          <button 
            onClick={() => setActiveTab('campaigns')}
            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-200 ${activeTab === 'campaigns' ? 'bg-red-900/30 text-red-400 border border-red-900/50' : 'hover:bg-gray-800 text-gray-400 hover:text-gray-200'}`}
          >
            Campaigns
          </button>
          <button 
            onClick={() => setActiveTab('targets')}
            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-200 hover:bg-gray-800 text-gray-400 hover:text-gray-200`}
          >
            Targets
          </button>
          <button 
            onClick={() => setActiveTab('reports')}
            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-200 hover:bg-gray-800 text-gray-400 hover:text-gray-200`}
          >
            Reports
          </button>
        </div>
        
        <div className="p-4 border-t border-gray-800">
          <div className="flex items-center gap-3">
            <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></div>
            <span className="text-sm text-gray-400">System Online</span>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="ml-64 p-8">
        <header className="flex justify-between items-center mb-10">
          <div>
            <h2 className="text-3xl font-bold tracking-tight text-white">Campaign Management</h2>
            <p className="text-gray-400 mt-1">Monitor and launch your security assessments.</p>
          </div>
          <button className="bg-red-600 hover:bg-red-500 text-white px-6 py-2.5 rounded-lg font-medium transition-colors shadow-[0_0_20px_rgba(220,38,38,0.3)] hover:shadow-[0_0_25px_rgba(220,38,38,0.5)]">
            + New Campaign
          </button>
        </header>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-10">
          {[
            { label: 'Active Campaigns', value: '3', color: 'text-blue-400' },
            { label: 'Passwords Cracked', value: '1,204', color: 'text-green-400' },
            { label: 'Avg Speed (H/s)', value: '45.2M', color: 'text-orange-400' },
            { label: 'Pending Targets', value: '12', color: 'text-purple-400' }
          ].map((stat, i) => (
            <div key={i} className="bg-gray-900 border border-gray-800 rounded-xl p-6 transition-transform hover:-translate-y-1 hover:border-gray-700">
              <h3 className="text-sm font-medium text-gray-400">{stat.label}</h3>
              <p className={`text-3xl font-bold mt-2 ${stat.color}`}>{stat.value}</p>
            </div>
          ))}
        </div>

        {/* Active Campaigns Table */}
        <div className="bg-gray-900 border border-gray-800 rounded-xl overflow-hidden">
          <div className="p-6 border-b border-gray-800 flex justify-between items-center">
            <h3 className="text-xl font-semibold">Active Campaigns</h3>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-left">
              <thead className="bg-gray-900/50 text-gray-400 text-sm border-b border-gray-800">
                <tr>
                  <th className="px-6 py-4 font-medium">Campaign Name</th>
                  <th className="px-6 py-4 font-medium">Target Type</th>
                  <th className="px-6 py-4 font-medium">Status</th>
                  <th className="px-6 py-4 font-medium">Progress</th>
                  <th className="px-6 py-4 font-medium text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-800 text-sm">
                {[
                  { name: 'Operation Red Team Alpha', type: 'SSH Brute', status: 'Running', progress: 45 },
                  { name: 'Hash Dump Decrypt', type: 'SHA-256', status: 'Running', progress: 82 },
                  { name: 'Corporate AD Audit', type: 'NTLM', status: 'Pending', progress: 0 }
                ].map((row, i) => (
                  <tr key={i} className="hover:bg-gray-800/50 transition-colors">
                    <td className="px-6 py-4 font-medium text-gray-200">{row.name}</td>
                    <td className="px-6 py-4">
                      <span className="px-2.5 py-1 rounded bg-gray-800 border border-gray-700 text-xs text-gray-300">
                        {row.type}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center gap-2">
                        <div className={`w-2 h-2 rounded-full ${row.status === 'Running' ? 'bg-green-500 animate-pulse' : 'bg-yellow-500'}`}></div>
                        <span className={row.status === 'Running' ? 'text-green-400' : 'text-yellow-400'}>{row.status}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center gap-3">
                        <div className="flex-1 h-2 bg-gray-800 rounded-full overflow-hidden">
                          <div 
                            className="h-full bg-gradient-to-r from-red-600 to-orange-500" 
                            style={{ width: `${row.progress}%` }}
                          ></div>
                        </div>
                        <span className="text-gray-400 w-8">{row.progress}%</span>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-right">
                      <button className="text-gray-400 hover:text-white transition-colors">View Details</button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;

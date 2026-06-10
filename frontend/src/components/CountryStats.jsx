import React from 'react'
import { useJobStore } from '../services/store'

export default function CountryStats() {
  const countries = useJobStore((state) => state.countries)
  const setFilters = useJobStore((state) => state.setFilters)

  const handleCountryClick = (country) => {
    setFilters({ countries: [country] })
  }

  if (!countries || countries.length === 0) {
    return <p>Loading countries...</p>
  }

  return (
    <div style={{ marginTop: '20px' }}>
      <h3>Job Opportunities by Country (for Relocation)</h3>
      <div style={{ overflowX: 'auto' }}>
        <table style={{
          width: '100%',
          borderCollapse: 'collapse',
          backgroundColor: 'white',
          borderRadius: '8px',
          overflow: 'hidden',
          boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
        }}>
          <thead>
            <tr style={{ backgroundColor: '#007bff', color: 'white' }}>
              <th style={{ padding: '12px', textAlign: 'left' }}>Country</th>
              <th style={{ padding: '12px', textAlign: 'center' }}>Jobs</th>
              <th style={{ padding: '12px', textAlign: 'center' }}>Avg Salary</th>
              <th style={{ padding: '12px', textAlign: 'center' }}>Remote %</th>
              <th style={{ padding: '12px', textAlign: 'center' }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {countries.map((country) => (
              <tr
                key={country.country}
                style={{
                  borderBottom: '1px solid #ddd',
                  '&:hover': { backgroundColor: '#f9f9f9' },
                }}
              >
                <td style={{ padding: '12px' }}>{country.country}</td>
                <td style={{ padding: '12px', textAlign: 'center' }}>
                  {country.jobs_count}
                </td>
                <td style={{ padding: '12px', textAlign: 'center' }}>
                  {country.avg_salary
                    ? `$${Math.round(country.avg_salary).toLocaleString()}`
                    : 'N/A'}
                </td>
                <td style={{ padding: '12px', textAlign: 'center' }}>
                  {country.remote_percentage}%
                </td>
                <td style={{ padding: '12px', textAlign: 'center' }}>
                  <button
                    onClick={() => handleCountryClick(country.country)}
                    style={{
                      padding: '6px 12px',
                      backgroundColor: '#28a745',
                      color: 'white',
                      border: 'none',
                      borderRadius: '4px',
                      cursor: 'pointer',
                    }}
                  >
                    View
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

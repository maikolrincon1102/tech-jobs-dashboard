import React from 'react'
import { useJobStore } from '../services/store'

const STACKS = ['Backend', 'Frontend', 'DevOps', 'Data', 'AI/ML']

export default function Filters() {
  const filters = useJobStore((state) => state.filters)
  const setFilters = useJobStore((state) => state.setFilters)
  const resetFilters = useJobStore((state) => state.resetFilters)
  const countries = useJobStore((state) => state.countries)

  const handleStackToggle = (stack) => {
    const newStacks = filters.stacks.includes(stack)
      ? filters.stacks.filter((s) => s !== stack)
      : [...filters.stacks, stack]
    setFilters({ stacks: newStacks })
  }

  const handleCountryChange = (e) => {
    const value = e.target.value
    setFilters({ countries: value ? [value] : [] })
  }

  const handleRemoteChange = (e) => {
    setFilters({ remote: e.target.checked ? true : null })
  }

  const handleSalaryChange = (e) => {
    setFilters({ salaryMin: e.target.value ? parseInt(e.target.value) : null })
  }

  return (
    <div style={{ padding: '20px', backgroundColor: '#f5f5f5', borderRadius: '8px' }}>
      <h3>Filters</h3>

      <div style={{ marginBottom: '15px' }}>
        <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>Stack</label>
        {STACKS.map((stack) => (
          <label key={stack} style={{ display: 'block', marginBottom: '5px' }}>
            <input
              type="checkbox"
              checked={filters.stacks.includes(stack)}
              onChange={() => handleStackToggle(stack)}
            />
            {stack}
          </label>
        ))}
      </div>

      <div style={{ marginBottom: '15px' }}>
        <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>Country</label>
        <select
          value={filters.countries[0] || ''}
          onChange={handleCountryChange}
          style={{ width: '100%', padding: '8px' }}
        >
          <option value="">All Countries</option>
          {countries.map((c) => (
            <option key={c.country} value={c.country}>
              {c.country} ({c.jobs_count})
            </option>
          ))}
        </select>
      </div>

      <div style={{ marginBottom: '15px' }}>
        <label style={{ display: 'block', marginBottom: '8px' }}>
          <input
            type="checkbox"
            checked={filters.remote === true}
            onChange={handleRemoteChange}
          />
          Remote Only
        </label>
      </div>

      <div style={{ marginBottom: '15px' }}>
        <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>Min Salary</label>
        <input
          type="number"
          value={filters.salaryMin || ''}
          onChange={handleSalaryChange}
          placeholder="e.g. 50000"
          style={{ width: '100%', padding: '8px' }}
        />
      </div>

      <button
        onClick={resetFilters}
        style={{
          width: '100%',
          padding: '10px',
          backgroundColor: '#ff6b6b',
          color: 'white',
          border: 'none',
          borderRadius: '4px',
          cursor: 'pointer',
        }}
      >
        Reset Filters
      </button>
    </div>
  )
}

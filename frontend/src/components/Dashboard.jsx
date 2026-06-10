import React, { useEffect } from 'react'
import Map from './Map'
import Filters from './Filters'
import CountryStats from './CountryStats'
import { useJobStore } from '../services/store'
import { jobsAPI } from '../services/api'

export default function Dashboard() {
  const setJobs = useJobStore((state) => state.setJobs)
  const setStats = useJobStore((state) => state.setStats)
  const setCountries = useJobStore((state) => state.setCountries)
  const setLoading = useJobStore((state) => state.setLoading)
  const setError = useJobStore((state) => state.setError)
  const filters = useJobStore((state) => state.filters)
  const loading = useJobStore((state) => state.loading)
  const error = useJobStore((state) => state.error)

  useEffect(() => {
    fetchData()
  }, [filters])

  const fetchData = async () => {
    setLoading(true)
    setError(null)

    try {
      const params = {
        limit: 200,
        country: filters.countries.length > 0 ? filters.countries.join(',') : undefined,
        stack: filters.stacks.length > 0 ? filters.stacks.join(',') : undefined,
        remote: filters.remote !== null ? filters.remote : undefined,
        salary_min: filters.salaryMin,
      }

      // Remove undefined values
      Object.keys(params).forEach((key) => params[key] === undefined && delete params[key])

      const [jobsRes, statsRes, countriesRes] = await Promise.all([
        jobsAPI.getJobs(params),
        jobsAPI.getStats(),
        jobsAPI.getCountries(),
      ])

      setJobs(jobsRes.data)
      setStats(statsRes.data)
      setCountries(countriesRes.data)
    } catch (err) {
      setError(err.message || 'Failed to fetch data')
      console.error('Error fetching data:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleSync = async () => {
    try {
      await jobsAPI.syncJobs()
      fetchData()
    } catch (err) {
      setError('Failed to sync jobs')
      console.error('Error syncing:', err)
    }
  }

  return (
    <div style={{ padding: '20px', maxWidth: '1400px', margin: '0 auto' }}>
      <div style={{ marginBottom: '30px' }}>
        <h1>🌍 Tech Jobs Dashboard</h1>
        <p>Find tech jobs worldwide and decide where to relocate</p>
        <button
          onClick={handleSync}
          style={{
            padding: '10px 20px',
            backgroundColor: '#007bff',
            color: 'white',
            border: 'none',
            borderRadius: '4px',
            cursor: 'pointer',
            marginRight: '10px',
          }}
        >
          Sync Latest Jobs
        </button>
      </div>

      {error && (
        <div style={{
          padding: '15px',
          backgroundColor: '#f8d7da',
          color: '#721c24',
          borderRadius: '4px',
          marginBottom: '20px',
        }}>
          ⚠️ {error}
        </div>
      )}

      {loading && (
        <div style={{
          padding: '15px',
          backgroundColor: '#d1ecf1',
          color: '#0c5460',
          borderRadius: '4px',
          marginBottom: '20px',
        }}>
          Loading...
        </div>
      )}

      <div style={{ display: 'grid', gridTemplateColumns: '250px 1fr', gap: '20px', marginBottom: '30px' }}>
        <Filters />
        <Map />
      </div>

      <CountryStats />
    </div>
  )
}

import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'

export const api = axios.create({
  baseURL: API_BASE,
  timeout: 10000,
})

export const jobsAPI = {
  getJobs: (params = {}) => api.get('/jobs', { params }),
  getStats: () => api.get('/jobs/stats'),
  getCountries: () => api.get('/jobs/countries'),
  syncJobs: () => api.post('/jobs/sync'),
}

export default api 
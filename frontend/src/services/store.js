import { create } from 'zustand'

export const useJobStore = create((set) => ({
  jobs: [],
  stats: null,
  countries: [],
  filters: {
    countries: [],
    stacks: [],
    remote: null,
    salaryMin: null,
  },
  loading: false,
  error: null,

  setJobs: (jobs) => set({ jobs }),
  setStats: (stats) => set({ stats }),
  setCountries: (countries) => set({ countries }),
  setFilters: (filters) => set((state) => ({
    filters: { ...state.filters, ...filters }
  })),
  setLoading: (loading) => set({ loading }),
  setError: (error) => set({ error }),

  resetFilters: () => set({
    filters: {
      countries: [],
      stacks: [],
      remote: null,
      salaryMin: null,
    }
  }),
}))

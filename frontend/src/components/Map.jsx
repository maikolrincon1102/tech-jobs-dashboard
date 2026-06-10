import React, { useEffect, useRef } from 'react'
import { MapContainer, TileLayer, Marker, Popup, useMap } from 'react-leaflet'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'
import { useJobStore } from '../services/store'

// Fix leaflet marker icons
delete L.Icon.Default.prototype._getIconUrl
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
})

export default function Map() {
  const jobs = useJobStore((state) => state.jobs)
  const mapRef = useRef(null)

  const filteredJobs = jobs.filter((job) => {
    if (!job.lat || !job.lng) return false
    return true
  })

  const center = filteredJobs.length > 0
    ? [
        filteredJobs.reduce((sum, j) => sum + j.lat, 0) / filteredJobs.length,
        filteredJobs.reduce((sum, j) => sum + j.lng, 0) / filteredJobs.length,
      ]
    : [20, 0]

  return (
    <div style={{ height: '600px', width: '100%', borderRadius: '8px', overflow: 'hidden' }}>
      <MapContainer center={center} zoom={2} style={{ height: '100%', width: '100%' }} ref={mapRef}>
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        />
        {filteredJobs.map((job) => (
          <Marker key={job.id} position={[job.lat, job.lng]}>
            <Popup>
              <div style={{ maxWidth: '250px' }}>
                <h4>{job.title}</h4>
                <p><strong>{job.company}</strong></p>
                <p>{job.location}</p>
                <p><strong>Stack:</strong> {job.stack}</p>
                {job.salary_min && (
                  <p><strong>Salary:</strong> ${job.salary_min.toLocaleString()} - ${job.salary_max?.toLocaleString()}</p>
                )}
                <p><strong>Type:</strong> {job.employment_type}</p>
                <a href={job.url} target="_blank" rel="noopener noreferrer" style={{ display: 'block', marginTop: '10px', color: '#0066cc' }}>
                  View Job
                </a>
              </div>
            </Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  )
}

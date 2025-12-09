import React from 'react'
import { Radar } from 'react-chartjs-2'
import { Chart as ChartJS, RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend } from 'chart.js'
ChartJS.register(RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend)

export default function AromaRadar({predictions}){
  const labels = predictions.map(p=>p.label)
  const dataVals = predictions.map(p=> Math.round(p.score*100) )
  const data = {
    labels: labels,
    datasets: [{
      label: 'Aroma Strength (%)',
      data: dataVals,
      fill: true,
      tension: 0.2,
    }]
  }
  return (
    <div className='bg-white p-4 rounded shadow'>
      <h3 className='font-semibold mb-2'>Aroma Profile</h3>
      {predictions.length? <Radar data={data} /> : <div className='text-gray-500'>No predictions yet. Click "Predict Aroma".</div>}
    </div>
  )
}

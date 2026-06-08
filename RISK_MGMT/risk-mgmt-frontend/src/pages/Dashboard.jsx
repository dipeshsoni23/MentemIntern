import { useState, useEffect } from 'react'
import API from '../api/axios'

export default function Dashboard() {
    const [data, setData] = useState(null)

    useEffect(() => {
        // Dashboard data fetch karo
        API.get('/dashboard/')
            .then(res => setData(res.data))
            .catch(err => console.log(err))
    }, [])

    if (!data) return <p>Loading...</p>

    return (
        <div className="p-6">
            <h1 className="text-2xl font-bold mb-6">Dashboard</h1>

            {/* Total Risks */}
            <div className="grid grid-cols-4 gap-4 mb-6">
                <div className="bg-blue-500 text-white p-4 rounded-lg">
                    <h3 className="text-lg">Total Risks</h3>
                    <p className="text-3xl font-bold">{data.total_risks}</p>
                </div>

                <div className="bg-red-500 text-white p-4 rounded-lg">
                    <h3 className="text-lg">Open</h3>
                    <p className="text-3xl font-bold">{data.by_status.open}</p>
                </div>

                <div className="bg-yellow-500 text-white p-4 rounded-lg">
                    <h3 className="text-lg">In Progress</h3>
                    <p className="text-3xl font-bold">{data.by_status.in_progress}</p>
                </div>

                <div className="bg-green-500 text-white p-4 rounded-lg">
                    <h3 className="text-lg">Closed</h3>
                    <p className="text-3xl font-bold">{data.by_status.closed}</p>
                </div>
            </div>

            {/* Priority Cards */}
            <div className="grid grid-cols-4 gap-4">
                <div className="bg-gray-200 p-4 rounded-lg">
                    <h3>Low</h3>
                    <p className="text-2xl font-bold">{data.by_priority.low}</p>
                </div>
                <div className="bg-yellow-200 p-4 rounded-lg">
                    <h3>Medium</h3>
                    <p className="text-2xl font-bold">{data.by_priority.medium}</p>
                </div>
                <div className="bg-orange-200 p-4 rounded-lg">
                    <h3>High</h3>
                    <p className="text-2xl font-bold">{data.by_priority.high}</p>
                </div>
                <div className="bg-red-200 p-4 rounded-lg">
                    <h3>Critical</h3>
                    <p className="text-2xl font-bold">{data.by_priority.critical}</p>
                </div>
            </div>
        </div>
    )
}
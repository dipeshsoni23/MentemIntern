import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import API from '../api/axios'

export default function RiskList() {
    const [risks, setRisks]     = useState([])
    const [search, setSearch]   = useState('')
    const [status, setStatus]   = useState('')
    const navigate              = useNavigate()

    useEffect(() => {
        fetchRisks()
    }, [status])

    const fetchRisks = async () => {
        try {
            let url = '/risks/search?'
            if (status) url += `status=${status}&`
            if (search) url += `title=${search}`

            const res = await API.get(url)
            setRisks(res.data)
        } catch (err) {
            console.log(err)
        }
    }

    return (
        <div className="p-6">
            <div className="flex justify-between mb-4">
                <h1 className="text-2xl font-bold">All Risks</h1>
                <button
                    onClick={() => navigate('/risks/create')}
                    className="bg-blue-500 text-white px-4 py-2 rounded"
                >
                    + Create Risk
                </button>
            </div>

            {/* Filters */}
            <div className="flex gap-4 mb-4">
                <input
                    type="text"
                    placeholder="Search by title..."
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                    className="border p-2 rounded w-64"
                />
                <select
                    value={status}
                    onChange={(e) => setStatus(e.target.value)}
                    className="border p-2 rounded"
                >
                    <option value="">All Status</option>
                    <option value="Open">Open</option>
                    <option value="Assigned">Assigned</option>
                    <option value="In Progress">In Progress</option>
                    <option value="Resolved">Resolved</option>
                    <option value="Closed">Closed</option>
                </select>
                <button
                    onClick={fetchRisks}
                    className="bg-gray-500 text-white px-4 py-2 rounded"
                >
                    Search
                </button>
            </div>

            {/* Risks Table */}
            <table className="w-full border-collapse border">
                <thead className="bg-gray-100">
                    <tr>
                        <th className="border p-2">ID</th>
                        <th className="border p-2">Title</th>
                        <th className="border p-2">Priority</th>
                        <th className="border p-2">Status</th>
                        <th className="border p-2">Category</th>
                        <th className="border p-2">Action</th>
                    </tr>
                </thead>
                <tbody>
                    {risks.map(risk => (
                        <tr key={risk.id} className="hover:bg-gray-50">
                            <td className="border p-2">{risk.id}</td>
                            <td className="border p-2">{risk.title}</td>
                            <td className="border p-2">
                                <span className={`px-2 py-1 rounded text-white text-sm
                                    ${risk.priority === 'Critical' ? 'bg-red-500' :
                                      risk.priority === 'High' ? 'bg-orange-500' :
                                      risk.priority === 'Medium' ? 'bg-yellow-500' :
                                      'bg-green-500'}`}>
                                    {risk.priority}
                                </span>
                            </td>
                            <td className="border p-2">{risk.status}</td>
                            <td className="border p-2">{risk.category}</td>
                            <td className="border p-2">
                                <button
                                    onClick={() => navigate(`/risks/${risk.id}`)}
                                    className="bg-blue-500 text-white px-2 py-1 rounded text-sm"
                                >
                                    View
                                </button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    )
}
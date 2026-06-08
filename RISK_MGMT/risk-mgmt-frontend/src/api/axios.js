import axios from 'axios'

// Base URL — tumhara FastAPI server
const API = axios.create({
    baseURL: 'http://127.0.0.1:8000'
})

// Har request mein token automatically lagao
API.interceptors.request.use((config) => {
    const token = localStorage.getItem('token')
    if (token) {
        config.headers.Authorization = `Bearer ${token}`
    }
    return config
})

export default API
import { createContext, useState, useContext } from 'react'

const AuthContext = createContext()

export function AuthProvider({ children }) {
    const [token, setToken] = useState(
        localStorage.getItem('token') || null
    )
    const [user, setUser] = useState(null)

    // Login function
    const login = (newToken) => {
        localStorage.setItem('token', newToken)
        setToken(newToken)
    }

    // Logout function
    const logout = () => {
        localStorage.removeItem('token')
        setToken(null)
        setUser(null)
    }

    return (
        <AuthContext.Provider value={{ token, user, login, logout }}>
            {children}
        </AuthContext.Provider>
    )
}

export const useAuth = () => useContext(AuthContext)
import { createContext } from 'react'

export interface User {
  id: number
  chat_id: number
  username?: string
  full_name?: string
  role: 'admin' | 'manager' | 'master' | 'storekeeper'
}

interface AuthContextType {
  user: User | null
  setUser: (user: User | null) => void
}

export const AuthContext = createContext<AuthContextType>({
  user: null,
  setUser: () => {},
})


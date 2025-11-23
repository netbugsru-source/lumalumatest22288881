/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // iOS 18 Dark Theme
        background: '#000000',
        surface: '#1C1C1E',
        surfaceSecondary: '#2C2C2E',
        surfaceTertiary: '#3A3A3C',
        text: '#FFFFFF',
        textSecondary: '#EBEBF5',
        textTertiary: '#EBEBF599',
        accent: '#007AFF',
        accentDark: '#0051D5',
        success: '#34C759',
        warning: '#FF9500',
        danger: '#FF3B30',
      },
      fontFamily: {
        sans: ['-apple-system', 'BlinkMacSystemFont', 'SF Pro Display', 'SF Pro Text', 'sans-serif'],
      },
    },
  },
  plugins: [],
}


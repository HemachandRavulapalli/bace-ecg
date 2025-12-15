/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    darkMode: 'class',
    theme: {
        extend: {
            colors: {
                primary: "#0EA5A4",
                secondary: "#2563EB",
                background: "#F8FAFC",
                card: "#FFFFFF",
                textPrimary: "#0F172A",
                textSecondary: "#475569",
                border: "#E2E8F0",
                success: "#22C55E",
                warning: "#F59E0B",
            },
            fontFamily: {
                sans: ['Inter', 'system-ui', 'sans-serif'],
            },
        },
    },
    plugins: [],
}

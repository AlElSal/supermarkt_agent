/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                primary: 'var(--primary)',
                secondary: 'var(--secondary)',
                accent: 'var(--accent)',
                background: 'var(--background)',
                'card-bg': 'var(--card-bg)',
                'text-main': 'var(--text-main)',
                'text-muted': 'var(--text-muted)',
                border: 'var(--border)',
            }
        },
    },
    plugins: [],
}

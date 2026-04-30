/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: ["class"],
  content: ["./src/**/*.{js,jsx,ts,tsx}", "./public/index.html"],
  theme: {
    extend: {
      fontFamily: {
        serif: ['"Cormorant Garamond"', 'serif'],
        sans: ['"Outfit"', 'system-ui', 'sans-serif'],
        script: ['"Pinyon Script"', 'cursive'],
      },
      borderRadius: {
        lg: 'var(--radius)',
        md: 'calc(var(--radius) - 2px)',
        sm: 'calc(var(--radius) - 4px)',
      },
      colors: {
        background: 'hsl(var(--background))',
        foreground: 'hsl(var(--foreground))',
        card: { DEFAULT: 'hsl(var(--card))', foreground: 'hsl(var(--card-foreground))' },
        popover: { DEFAULT: 'hsl(var(--popover))', foreground: 'hsl(var(--popover-foreground))' },
        primary: { DEFAULT: 'hsl(var(--primary))', foreground: 'hsl(var(--primary-foreground))' },
        secondary: { DEFAULT: 'hsl(var(--secondary))', foreground: 'hsl(var(--secondary-foreground))' },
        muted: { DEFAULT: 'hsl(var(--muted))', foreground: 'hsl(var(--muted-foreground))' },
        accent: { DEFAULT: 'hsl(var(--accent))', foreground: 'hsl(var(--accent-foreground))' },
        destructive: { DEFAULT: 'hsl(var(--destructive))', foreground: 'hsl(var(--destructive-foreground))' },
        border: 'hsl(var(--border))',
        input: 'hsl(var(--input))',
        ring: 'hsl(var(--ring))',
        ink: {
          950: '#0E0205',
          900: '#140306',
          800: '#21060B',
          700: '#2C0A12',
        },
        burgundy: {
          DEFAULT: '#5C1123',
          deep: '#3D0A17',
          light: '#8C1A35',
          glow: '#B72E4F',
        },
        gold: {
          DEFAULT: '#D4AF37',
          light: '#F3E5AB',
          deep: '#A07A1F',
        },
        ivory: {
          DEFAULT: '#FDFBF7',
          muted: '#EBE5D9',
          dim: '#C9C0AE',
        },
      },
      keyframes: {
        'accordion-down': { from: { height: '0' }, to: { height: 'var(--radix-accordion-content-height)' } },
        'accordion-up': { from: { height: 'var(--radix-accordion-content-height)' }, to: { height: '0' } },
        'fade-up': {
          '0%': { opacity: '0', transform: 'translateY(28px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        'fade-in': {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        'float-up': {
          '0%': { transform: 'translateY(110vh) translateX(0) scale(0.6)', opacity: '0' },
          '10%': { opacity: '0.8' },
          '90%': { opacity: '0.6' },
          '100%': { transform: 'translateY(-20vh) translateX(40px) scale(1.1)', opacity: '0' },
        },
        'ripple-grow': {
          '0%': { transform: 'translate(-50%, -50%) scale(0.6)', opacity: '0.55' },
          '100%': { transform: 'translate(-50%, -50%) scale(2.2)', opacity: '0' },
        },
        'shimmer': {
          '0%': { backgroundPosition: '-200% 0' },
          '100%': { backgroundPosition: '200% 0' },
        },
        'pulse-glow': {
          '0%, 100%': { boxShadow: '0 0 25px rgba(212,175,55,0.35)' },
          '50%': { boxShadow: '0 0 55px rgba(212,175,55,0.75)' },
        },
        'spin-slow': {
          to: { transform: 'rotate(360deg)' },
        },
        'gradient-pan': {
          '0%, 100%': { backgroundPosition: '0% 50%' },
          '50%': { backgroundPosition: '100% 50%' },
        },
      },
      animation: {
        'accordion-down': 'accordion-down 0.2s ease-out',
        'accordion-up': 'accordion-up 0.2s ease-out',
        'fade-up': 'fade-up 0.9s cubic-bezier(0.22, 1, 0.36, 1) both',
        'fade-in': 'fade-in 1.2s ease-out both',
        'float-up': 'float-up 14s linear infinite',
        'ripple-grow': 'ripple-grow 7s ease-out infinite',
        'shimmer': 'shimmer 4s linear infinite',
        'pulse-glow': 'pulse-glow 3.5s ease-in-out infinite',
        'spin-slow': 'spin-slow 8s linear infinite',
        'gradient-pan': 'gradient-pan 18s ease-in-out infinite',
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

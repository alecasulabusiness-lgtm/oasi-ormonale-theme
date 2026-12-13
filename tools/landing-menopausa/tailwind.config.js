// Stessa configurazione che la landing usava con il Tailwind via CDN: utility con !important, senza preflight,
// così il CSS del tema non la scavalca e la landing non cambia gli stili del resto del sito.
module.exports = {
  important: true,
  corePlugins: { preflight: false },
  content: ['../../sections/oasi-landing-menopausa.liquid'],
  theme: {
    extend: {
      colors: {
        primary: '#a64d79',
        primaryDark: '#752f52',
        primaryLight: '#d675a4',
        darkBg: '#1c1c1c',
        surface: 'rgba(20, 20, 20, 0.4)',
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
        serif: ['Playfair Display', 'serif'],
      },
    },
  },
};

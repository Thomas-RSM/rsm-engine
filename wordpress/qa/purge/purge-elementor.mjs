import { PurgeCSS } from 'purgecss'; import fs from 'fs';
const r = await new PurgeCSS().purge({
  content: ['clean/*.html'], css: ['frontend.css'],
  keyframes: false, fontFace: false, variables: false,
  safelist: { standard: [/invisible/, /animated/, /lazy/, /sticky/, /motion/, /dialog/, /lightbox/, /swiper/, /active/, /open/, /elementor-device/, /loading/, /e-transform/, /fade/, /show/, /hidden/, /visible/, /^e-n-/, /^rtl$/, /^elementor-kit/, /screen-only/, /^e-swiper/, /^elementor-widget-wrap$/, /^fad$/, /^infinite$/, /^default$/] }
});
fs.writeFileSync('frontend.purged.css', r[0].css); console.log(fs.statSync('frontend.css').size, r[0].css.length);

import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ router }) {

    // Яндекс метрика из .env-файла
    const ymId = import.meta.env.VITE_YM_ID

    if (typeof window !== 'undefined' && ymId) {
      router.onAfterRouteChange = (to) => {
        // @ts-ignore
        if (typeof ym === 'function') {
          // @ts-ignore
          ym(Number(ymId), 'hit', to)
        }
      }
    }
  }
} satisfies Theme

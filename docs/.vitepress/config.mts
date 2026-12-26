import { defineConfig } from 'vitepress'
import sidebar from './sidebar.json' with { type: 'json' }

export default defineConfig({
  lang: 'ru-RU',
  title: 'Хроменко Алексей',
  description: 'ИТ-менеджер проектов и разработки — портфолио проектов и кейсов',
  cleanUrls: true,
  appearance: 'dark',
  markdown: {
    // Obsidian считает одиночный перенос строки переносом в абзаце
    // («**Период:** …» / «**Контекст:** …» на соседних строках).
    // markdown-it по умолчанию склеивает их в одну строку — включаем breaks.
    breaks: true,
  },
  head: [
    ['meta', { name: 'author', content: 'Хроменко Алексей' }],
    ['link', { rel: 'icon', href: '/favicon.svg', type: 'image/svg+xml' }],
  ],
  themeConfig: {
    siteTitle: 'Хроменко Алексей',
    nav: [
      { text: 'Портфолио', link: '/' },
      { text: 'Telegram', link: 'https://t.me/alexkhromenko' },
      { text: 'Email', link: 'mailto:alex.khromenko@gmail.com' },
      { text: 'GitHub', link: 'https://github.com/khromenko' },
    ],
    sidebar,
    outline: {
      level: [2, 3],
      label: 'На этой странице',
    },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: 'Поиск', buttonAriaLabel: 'Поиск' },
          modal: {
            noResultsText: 'Ничего не найдено',
            resetButtonTitle: 'Сбросить',
            footer: { selectText: 'выбрать', navigateText: 'перейти', closeText: 'закрыть' },
          },
        },
      },
    },
    socialLinks: [{ icon: 'github', link: 'https://github.com/khromenko' }],
    docFooter: { prev: 'Назад', next: 'Далее' },
    outlineTitle: 'На этой странице',
    returnToTopLabel: 'Наверх',
    sidebarMenuLabel: 'Меню',
    darkModeSwitchLabel: 'Оформление',
    lightModeSwitchTitle: 'Светлая тема',
    darkModeSwitchTitle: 'Тёмная тема',
    notFound: {
      title: 'Страница не найдена',
      quote: 'Проверьте адрес или перейдите в начало — к оглавлению портфолио.',
      linkLabel: 'К портфолио',
      linkText: 'К портфолио',
    },
  },
})

import { defineConfig, loadEnv } from 'vitepress'
import sidebar from './sidebar.json' with { type: 'json' }

export default defineConfig( ({mode}) => {

  // Яндекс метрика - загружаем переменные из .env в зависимости от режима (development / production)
  const env = loadEnv(mode, process.cwd(), '')
  const ymId = env.VITE_YM_ID

  return {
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
      ymId ? [
        'script', {},
        `
        <!-- Yandex.Metrika counter -->
        <script type="text/javascript">
            (function(m,e,t,r,i,k,a){
                m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
                m[i].l=1*new Date();
                for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
                k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
            })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=${ymId}', 'ym');

            ym(${ymId}, 'init', {ssr:true, webvisor:true, clickmap:true, referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
        </script>
        <noscript><div><img src="https://mc.yandex.ru/watch/${ymId}" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
        <!-- /Yandex.Metrika counter -->
        `
      ] : []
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
  }
})

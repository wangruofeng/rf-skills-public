(() => {
  const config = document.currentScript.dataset;
  const home = new URL(config.home, location.origin);
  const page = new URL(config.page, home);
  const protectedPage = 'protected' in config;
  const key = 'hidden-page:' + page.pathname;
  const url = new URL(location.href);
  const toggle = url.searchParams.get('admin');
  const onHome = !protectedPage && [home.pathname, home.pathname + 'index.html'].includes(url.pathname);

  function enabled() {
    try {
      return localStorage.getItem(key) === '1';
    } catch {
      return false;
    }
  }

  if ((onHome && toggle === '1') || toggle === '0') {
    try {
      if (toggle === '1') localStorage.setItem(key, '1');
      else localStorage.removeItem(key);
    } catch {
      // 无法使用存储时不主动开启。
    }
    url.searchParams.delete('admin');
    history.replaceState(history.state, '', url);
    if (toggle === '1' && enabled()) {
      location.replace(page.href);
      return;
    }
  }

  function sync() {
    const visible = enabled();
    if (protectedPage) {
      document.documentElement.hidden = !visible;
      if (!visible) location.replace(home.href);
      return;
    }
    for (const link of document.querySelectorAll('[data-hidden-entry]')) {
      link.hidden = !visible;
      link.href = page.href;
    }
  }

  sync();
  if (protectedPage) {
    window.addEventListener('pagehide', () => { document.documentElement.hidden = true; });
  }
  window.addEventListener('storage', sync);
  window.addEventListener('pageshow', sync);
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) sync();
  });
})();

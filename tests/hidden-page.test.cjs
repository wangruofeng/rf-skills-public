const { test } = require('node:test')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')

const code = fs.readFileSync(path.join(__dirname,
  '../skills/rf-hidden-page/assets/hidden-page.js'), 'utf8')

function load(url, store, protectedPage = false) {
  const location = new URL(url, 'https://example.com')
  const entry = { hidden: true }
  const events = {}
  const document = {
    documentElement: { hidden: protectedPage },
    currentScript: { dataset: { home: '/', page: 'data-insights/',
      ...(protectedPage ? { protected: '' } : {}) } },
    querySelectorAll: () => [entry],
    addEventListener() {}
  }
  location.replace = href => { location.href = href }
  vm.runInNewContext(code, {
    URL, document, location,
    history: { replaceState: (_, __, next) => { location.href = next.href } },
    window: { addEventListener: (name, callback) => { events[name] = callback } },
    localStorage: {
      getItem: key => store.get(key),
      setItem: (key, value) => store.set(key, value),
      removeItem: key => store.delete(key)
    }
  })
  return { location, entry, events, root: document.documentElement }
}

test('direct visits cannot enable the link, and closing propagates to other tabs', () => {
  const store = new Map()
  assert.equal(load('/data-insights/?admin=1', store, true).location.pathname, '/')
  assert.equal(load('/?admin=1', store).location.pathname, '/data-insights/')
  assert.equal(load('/', store).entry.hidden, false)
  const panel = load('/data-insights/', store, true)
  assert.equal(panel.root.hidden, false)
  const home = load('/?admin=0&lang=en', store)
  assert.equal(home.entry.hidden, true)
  assert.equal(home.location.search, '?lang=en')
  panel.events.storage()
  assert.equal(panel.root.hidden, true)
  assert.equal(panel.location.pathname, '/')
})

test('unavailable storage keeps the link hidden', () => {
  assert.equal(load('/?admin=1', null).entry.hidden, true)
})

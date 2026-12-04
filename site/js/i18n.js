/* Trilingual text switching: kk / ru / en.
 * English text is inline in index.html; this script swaps it for the chosen language.
 * Public API: window.I18n = { SUPPORTED, resolveLang, setLang, current }
 */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var DEFAULT_LANG = "en";
  var STORAGE_KEY = "lang";
  var cache = {};
  var currentLang = DEFAULT_LANG;
  var requestId = 0;

  function isSupported(lang) {
    return SUPPORTED.indexOf(lang) !== -1;
  }

  /** Pick the language: ?lang= → saved choice → browser language → English. */
  function resolveLang(search, stored, navLang) {
    var fromUrl = new URLSearchParams(search || "").get("lang");
    if (isSupported(fromUrl)) return fromUrl;
    if (isSupported(stored)) return stored;
    var fromNav = (navLang || "").slice(0, 2).toLowerCase();
    if (isSupported(fromNav)) return fromNav;
    return DEFAULT_LANG;
  }

  function readStored() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function writeStored(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked: keep session-only */ }
  }

  function load(lang) {
    if (cache[lang]) return Promise.resolve(cache[lang]);
    return fetch("i18n/" + lang + ".json", { cache: "no-cache" })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (data) {
        cache[lang] = data;
        return data;
      });
  }

  function apply(lang, strings) {
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var value = strings[el.getAttribute("data-i18n")];
      if (typeof value === "string") el.textContent = value;
    });
    document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var parts = pair.split(":");
        var value = strings[parts[1]];
        if (parts.length === 2 && typeof value === "string") el.setAttribute(parts[0], value);
      });
    });
    document.documentElement.lang = lang;
    document.querySelectorAll("button[data-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lang") === lang));
    });
    currentLang = lang;
  }

  function updateUrl(lang) {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState(null, "", url.toString());
    } catch (e) { /* non-critical */ }
  }

  function showNotice(show) {
    var notice = document.getElementById("i18n-notice");
    if (notice) notice.hidden = !show;
  }

  /** Switch the whole page to `lang`. The last call wins if several overlap. */
  function setLang(lang, options) {
    var persist = !(options && options.persist === false);
    if (!isSupported(lang)) lang = DEFAULT_LANG;
    var myRequest = ++requestId;
    return load(lang).then(function (strings) {
      if (myRequest !== requestId) return;
      apply(lang, strings);
      showNotice(false);
      if (persist) {
        writeStored(lang);
        updateUrl(lang);
      }
      document.dispatchEvent(new CustomEvent("langchange", { detail: { lang: lang } }));
    }).catch(function () {
      if (myRequest !== requestId) return;
      showNotice(true);
    });
  }

  function init() {
    document.querySelectorAll("button[data-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        setLang(btn.getAttribute("data-lang"));
      });
    });
    var lang = resolveLang(window.location.search, readStored(), navigator.language);
    if (lang === DEFAULT_LANG) {
      document.querySelectorAll("button[data-lang]").forEach(function (btn) {
        btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lang") === DEFAULT_LANG));
      });
      return;
    }
    setLang(lang, { persist: false });
  }

  window.I18n = {
    SUPPORTED: SUPPORTED.slice(),
    resolveLang: resolveLang,
    setLang: setLang,
    current: function () { return currentLang; }
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

/* Page behaviour: mobile menu, contact form validation and reveal-on-scroll animations. */
(function () {
  "use strict";

  function initMenu() {
    var toggle = document.getElementById("menu-toggle");
    var nav = document.getElementById("site-nav");
    if (!toggle || !nav) return;

    function setOpen(open) {
      document.body.classList.toggle("menu-open", open);
      toggle.setAttribute("aria-expanded", String(open));
    }

    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setOpen(false);
    });
  }

  /* ---------- Contact form ---------- */

  // English fallback used only if the translation files cannot be loaded.
  var FALLBACK = {
    "form.error.nameRequired": "Please enter your name.",
    "form.error.emailInvalid": "Please enter a valid email address.",
    "form.error.messageLength": "The message must be between 10 and 1000 characters."
  };
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  /** Returns { field: i18nKey } for every invalid field; empty object when valid. */
  function validateContact(values) {
    var errors = {};
    if (!values.name) errors.name = "form.error.nameRequired";
    if (!EMAIL_RE.test(values.email)) errors.email = "form.error.emailInvalid";
    if (values.message.length < 10 || values.message.length > 1000) errors.message = "form.error.messageLength";
    return errors;
  }

  function translate(key) {
    var value = window.I18n && window.I18n.t(key);
    return typeof value === "string" ? value : FALLBACK[key];
  }

  function showError(field, key) {
    var input = document.getElementById("cf-" + field);
    var out = document.getElementById("cf-" + field + "-error");
    if (key) {
      out.setAttribute("data-i18n", key);
      out.textContent = translate(key);
      input.setAttribute("aria-invalid", "true");
    } else {
      out.removeAttribute("data-i18n");
      out.textContent = "";
      input.removeAttribute("aria-invalid");
    }
  }

  function buildMailto(address, values) {
    var subject = "Portfolio contact from " + values.name;
    var body = values.message + "\n\n— " + values.name + " <" + values.email + ">";
    return "mailto:" + address + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  }

  function initContactForm() {
    var form = document.getElementById("contact-form");
    if (!form) return;
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var values = {
        name: form.elements.name.value.trim(),
        email: form.elements.email.value.trim(),
        message: form.elements.message.value.trim()
      };
      var errors = validateContact(values);
      ["name", "email", "message"].forEach(function (field) { showError(field, errors[field]); });
      var firstInvalid = form.querySelector("[aria-invalid='true']");
      if (firstInvalid) {
        firstInvalid.focus();
        return;
      }
      var url = buildMailto(form.getAttribute("data-contact-email"), values);
      // Tests replace window.__mailtoHook to observe the URL without leaving the page.
      (window.__mailtoHook || function (u) { window.location.assign(u); })(url);
    });
  }

  function initReveal() {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) return;
    var items = document.querySelectorAll(".section:not(.hero) .container");
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    items.forEach(function (el) {
      el.classList.add("reveal");
      observer.observe(el);
    });
  }

  function init() {
    document.documentElement.classList.remove("no-js");
    document.documentElement.classList.add("js");
    initMenu();
    initContactForm();
    initReveal();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

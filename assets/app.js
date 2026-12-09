/* getnanobanana3 — small shared behaviours: nav, copy buttons, prompt filters, cost calculator */
(function () {
  "use strict";

  /* ---------------------------------------------------------------- nav */
  var toggle = document.querySelector(".nav-toggle");
  var list = document.getElementById("nav-list");
  if (toggle && list) {
    toggle.addEventListener("click", function () {
      var open = list.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---------------------------------------------------------------- copy */
  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "-1000px";
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return fallbackCopy(text); });
    }
    return Promise.resolve(fallbackCopy(text));
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-copy]");
    if (!btn) return;
    var sel = btn.getAttribute("data-copy");
    var src = sel ? document.querySelector(sel) : null;
    if (!src) src = btn.closest(".code") ? btn.closest(".code").querySelector("code") : null;
    var text = src ? src.textContent : "";
    copyText(text).then(function (ok) {
      var old = btn.textContent;
      btn.textContent = ok ? "Copied" : "Select all";
      btn.classList.add("done");
      if (!ok && src) {
        var range = document.createRange();
        range.selectNodeContents(src);
        var s = window.getSelection();
        s.removeAllRanges();
        s.addRange(range);
      }
      setTimeout(function () {
        btn.textContent = old;
        btn.classList.remove("done");
      }, 1800);
    });
  });

  /* --------------------------------------------------- prompt expansion */
  document.addEventListener("click", function (e) {
    var box = e.target.closest(".prompt-text");
    if (!box) return;
    box.classList.toggle("open");
    box.setAttribute("title", box.classList.contains("open") ? "Click to collapse" : "Click to read the whole prompt");
  });

  /* ------------------------------------------------------- prompt filters */
  var chips = Array.prototype.slice.call(document.querySelectorAll("[data-filter]"));
  if (chips.length) {
    var cards = Array.prototype.slice.call(document.querySelectorAll("[data-tags]"));
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var want = chip.getAttribute("data-filter");
        chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
        cards.forEach(function (card) {
          var tags = (card.getAttribute("data-tags") || "").split(/\s+/);
          var show = want === "all" || tags.indexOf(want) !== -1;
          card.style.display = show ? "" : "none";
        });
        var count = document.getElementById("filter-count");
        if (count) {
          var n = cards.filter(function (c) { return c.style.display !== "none"; }).length;
          count.textContent = n + (n === 1 ? " prompt" : " prompts");
        }
      });
    });
  }

  /* ------------------------------------------------------------ calculator */
  var calc = document.getElementById("cost-calc");
  if (!calc) return;

  var TOKENS = { "1k": 1120, "2k": 1680, "4k": 3780, "8k": 11340 };
  var LABEL = { "1k": "1K", "2k": "2K", "4k": "4K", "8k": "8K" };
  var IMG_RATE = 30 / 1e6;      // USD per image token, standard
  var TXT_RATE = 7.5 / 1e6;     // USD per text/thinking token, standard
  var SVG_OVERHEAD = { none: 0, light: 5000, heavy: 20000 };

  var $ = function (id) { return calc.querySelector("#" + id); };
  var res = $("res"), count = $("count"), mode = $("mode"), layers = $("layers"), overhead = $("overhead");

  function money(v) {
    if (v === 0) return "$0";
    if (v < 1) return "$" + v.toFixed(4).replace(/0+$/, "").replace(/\.$/, "");
    return "$" + v.toFixed(2);
  }

  function render() {
    var r = res.value;
    var n = parseInt(count.value, 10);
    var batch = mode.value === "batch";
    var layerCount = parseInt(layers.value, 10);
    var factor = batch ? 0.5 : 1;
    var tokens = TOKENS[r] * (1 + layerCount);
    var imgCost = tokens * IMG_RATE * factor;
    var txtTokens = SVG_OVERHEAD[overhead.value] || 0;
    var txtCost = txtTokens * TXT_RATE * factor;
    var perImage = imgCost + txtCost;
    var total = perImage * n;

    $("count-val").textContent = n;
    $("layers-val").textContent = layerCount === 0 ? "0" : layerCount;
    $("total").innerHTML = money(total);
    $("per-image").textContent = money(perImage);
    $("tokens").textContent = tokens.toLocaleString("en-US") + " img" + (txtTokens ? " + " + txtTokens.toLocaleString("en-US") + " txt" : "");
    $("images").textContent = n.toLocaleString("en-US");

    var savings = batch ? total : 0;
    if (!batch) {
      var batchTotal = perImage * n * 0.5;
      savings = total - batchTotal;
      $("saving-label").textContent = "Batch would save";
      $("saving").textContent = money(savings);
    } else {
      $("saving-label").textContent = "Batch discount";
      $("saving").textContent = "\u221250%";
    }

    // comparison bars: one image, no layers, same billing mode
    var max = 0, vals = {};
    Object.keys(TOKENS).forEach(function (k) {
      var v = TOKENS[k] * IMG_RATE * factor;
      vals[k] = v;
      if (v > max) max = v;
    });
    Object.keys(TOKENS).forEach(function (k) {
      var row = calc.querySelector('[data-bar="' + k + '"]');
      if (!row) return;
      row.querySelector("i").style.width = (vals[k] / max * 100).toFixed(1) + "%";
      row.querySelector(".v").textContent = money(vals[k]);
      row.classList.toggle("on", k === r);
      row.setAttribute("aria-label", LABEL[k] + " image: " + money(vals[k]));
    });
  }

  [res, count, mode, layers, overhead].forEach(function (el) {
    if (el) el.addEventListener("input", render);
    if (el) el.addEventListener("change", render);
  });
  render();
})();

/* =====================================================================
   getnanobanana3 — the layered SVG studio
   Edit the layers of a generated SVG: select, retype, drag, recolor,
   restack, export SVG/PNG. No upload, no API key, no library.
   ===================================================================== */
(function () {
  "use strict";

  var root = document.getElementById("studio");
  if (!root) return;

  var stage = document.getElementById("stage");
  var statusEl = document.getElementById("studio-status");
  var svg = null;
  var ORIGINAL = stage.innerHTML;
  var NS = "http://www.w3.org/2000/svg";

  var selected = null;
  var history = [ORIGINAL];
  var histIdx = 0;
  var pending = null;          // debounce timer for text input
  var lastSizeValue = 100;

  /* ------------------------------------------------------------ helpers */
  function $(sel, ctx) { return (ctx || root).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || root).querySelectorAll(sel)); }

  function status(msg, good) {
    if (!statusEl) return;
    statusEl.textContent = msg;
    statusEl.style.color = good === false ? "var(--danger)" : "var(--muted)";
    clearTimeout(status._t);
    status._t = setTimeout(function () {
      statusEl.textContent = "Edits stay in this browser — nothing is uploaded.";
      statusEl.style.color = "";
    }, 4200);
  }

  function commit() {
    var snap = stage.innerHTML;
    if (history[histIdx] === snap) return;
    history = history.slice(0, histIdx + 1);
    history.push(snap);
    if (history.length > 40) history.shift();
    histIdx = history.length - 1;
    updateHistoryButtons();
  }

  function redo(e) {
    if (pending) { clearTimeout(pending); pending = null; }
    redoImpl();
  }

  function redoImpl() {
    if (histIdx < history.length - 1) {
      histIdx++;
      stage.innerHTML = history[histIdx];
      reinit();
      status("Redo");
    }
  }

  function undo() {
    if (histIdx > 0) {
      histIdx--;
      stage.innerHTML = history[histIdx];
      reinit();
      status("Undo");
    }
  }

  function resetAll() {
    stage.innerHTML = ORIGINAL;
    history = [ORIGINAL];
    histIdx = 0;
    reinit();
    status("Back to the original poster.");
  }

  function updateHistoryButtons() {
    var u = $('[data-act="undo"]'), r = $('[data-act="redo"]');
    if (u) u.disabled = histIdx <= 0;
    if (r) r.disabled = histIdx >= history.length - 1;
  }

  /* -------------------------------------------------------- text model */
  function directTspans(el) {
    return Array.prototype.filter.call(el.childNodes, function (n) {
      return n.nodeType === 1 && n.tagName.toLowerCase() === "tspan";
    });
  }

  function textLines(el) {
    var ts = directTspans(el);
    if (ts.length) return ts.map(function (t) { return t.textContent; });
    var raw = (el.textContent || "").replace(/\s+/g, " ").trim();
    return raw ? [raw] : [""];
  }

  function setTextLines(el, lines) {
    var ts = directTspans(el);
    if (ts.length) {
      var tpl = ts[ts.length - 1];
      lines.forEach(function (line, i) {
        var t = ts[i];
        if (!t) { t = tpl.cloneNode(true); el.appendChild(t); }
        t.textContent = line;
      });
      for (var i = lines.length; i < ts.length; i++) ts[i].parentNode.removeChild(ts[i]);
    } else if (lines.length <= 1) {
      el.textContent = lines[0] || "";
    } else {
      var size = parseFloat(el.getAttribute("font-size") || "") || 24;
      var x = el.getAttribute("x") || "0";
      while (el.firstChild) el.removeChild(el.firstChild);
      lines.forEach(function (line, i) {
        var ts = document.createElementNS(NS, "tspan");
        ts.setAttribute("x", x);
        ts.setAttribute("dy", i === 0 ? "0" : String(Math.round(size * 1.05)));
        ts.textContent = line;
        el.appendChild(ts);
      });
    }
  }

  function isText(el) { return el && el.tagName && el.tagName.toLowerCase() === "text"; }

  /* ------------------------------------------------------ selection */
  function clearSelection() {
    $$("[data-selected]", stage).forEach(function (n) { n.removeAttribute("data-selected"); });
    selected = null;
  }

  function select(el) {
    clearSelection();
    if (!el) return;
    selected = el;
    el.setAttribute("data-selected", "");
    syncInspector();
  }

  function closestText(node) {
    while (node && node !== stage) {
      if (isText(node)) return node;
      node = node.parentNode;
    }
    return null;
  }

  function closestLayer(node) {
    while (node && node !== stage) {
      if (node.nodeType === 1 && node.tagName.toLowerCase() === "g" &&
          node.parentNode === svg) return node;
      node = node.parentNode;
    }
    return null;
  }

  /* ------------------------------------------------------ layers panel */
  function layerName(el) {
    var id = el.getAttribute("id") || "";
    var base = id.replace(/^layer-/, "").replace(/[-_]/g, " ").trim();
    if (!base) {
      if (el.tagName.toLowerCase() === "text") return "text";
      return "group";
    }
    return base;
  }

  function topGroups() {
    if (!svg) return [];
    var kids = Array.prototype.filter.call(svg.children, function (n) {
      return n.tagName && n.tagName.toLowerCase() === "g";
    });
    if (kids.length) return kids;
    return $$("g", svg).filter(function (g) {
      return !g.parentNode || g.parentNode === svg;
    });
  }

  function buildLayers() {
    var list = $("#layers");
    if (!list) return;
    list.innerHTML = "";
    var groups = topGroups();
    groups.forEach(function (g) {
      list.appendChild(layerRow(g, "group"));
      if (g.getAttribute("id") === "layer-typography" || g.getAttribute("id") === "layer-title" ||
          g.getAttribute("id") === "layer-subtitles") {
        $$("text", g).forEach(function (t) {
          list.appendChild(layerRow(t, "text"));
        });
      }
    });
    if (!groups.length) {
      $$("text", svg).slice(0, 12).forEach(function (t) { list.appendChild(layerRow(t, "text")); });
    }
    var count = $("#layer-count");
    if (count) count.textContent = String(groups.length);
    updateHistoryButtons();
  }

  function layerRow(el, type) {
    var li = document.createElement("li");
    li.className = "layer-row" + (el.getAttribute("display") === "none" ? " hidden" : "") +
      (el === selected ? " on" : "");
    var eye = document.createElement("button");
    eye.type = "button";
    eye.className = "eye";
    eye.setAttribute("aria-label", "Show or hide layer");
    eye.textContent = el.getAttribute("display") === "none" ? "\u2715" : "\u25CF";
    eye.addEventListener("click", function (ev) {
      ev.stopPropagation();
      if (el.getAttribute("display") === "none") el.removeAttribute("display");
      else el.setAttribute("display", "none");
      li.classList.toggle("hidden");
      eye.textContent = el.getAttribute("display") === "none" ? "\u2715" : "\u25CF";
      commit();
    });
    var name = document.createElement("span");
    name.className = "lname";
    name.textContent = layerName(el);
    var kind = document.createElement("span");
    kind.className = "ltype";
    kind.textContent = type;
    li.appendChild(eye);
    li.appendChild(name);
    li.appendChild(kind);
    li.addEventListener("click", function () { select(el); });
    return li;
  }

  /* ------------------------------------------------------ inspector */
  function elName(el) {
    var id = el.getAttribute("id");
    if (id) return id;
    return el.tagName.toLowerCase();
  }

  function rgbToHex(rgb) {
    if (!rgb) return "#111114";
    if (rgb.charAt(0) === "#") {
      if (rgb.length === 4) {
        return "#" + rgb[1] + rgb[1] + rgb[2] + rgb[2] + rgb[3] + rgb[3];
      }
      return rgb.slice(0, 7);
    }
    var m = rgb.match(/\d+/g);
    if (!m) return "#111114";
    return "#" + m.slice(0, 3).map(function (x) {
      var h = parseInt(x, 10).toString(16);
      return h.length === 1 ? "0" + h : h;
    }).join("");
  }

  function currentFill(el) {
    var f = el.getAttribute("fill");
    if (f && f.charAt(0) === "#") return f;
    var cs = getComputedStyle(el).fill;
    return rgbToHex(cs);
  }

  function syncInspector() {
    var empty = $("#empty"), props = $("#props"), tf = $("#text-fields"), gf = $("#group-fields");
    if (!selected) {
      if (empty) { empty.hidden = false; empty.textContent = "Click anything in the poster\u2026"; }
      if (props) props.hidden = true;
      return;
    }
    if (empty) empty.hidden = true;
    if (props) props.hidden = false;
    var nameEl = $("#sel-name");
    if (nameEl) nameEl.textContent = elName(selected);
    var text = isText(selected);
    if (tf) tf.hidden = !text;
    if (gf) gf.hidden = text;
    if (text) {
      var txt = $("#txt");
      if (txt) txt.value = textLines(selected).join("\n");
      var fam = (selected.getAttribute("font-family") || "").toLowerCase();
      var fontSel = $("#font");
      if (fontSel) {
        var idx = 0;
        if (fam.indexOf("helvetica") !== -1 || fam.indexOf("arial") !== -1) idx = 1;
        else if (fam.indexOf("georgia") !== -1) idx = 2;
        else if (fam.indexOf("mono") !== -1) idx = 3;
        fontSel.value = String(idx);
      }
      var weight = $("#weight");
      var w = selected.getAttribute("font-weight");
      if (!w) {
        var tsp = directTspans(selected)[0];
        w = tsp ? tsp.getAttribute("font-weight") : null;
      }
      if (weight) weight.value = w ? String(w) : "400";
      $("#fill").value = currentFill(selected);
      $("#fill-hex").value = currentFill(selected).toUpperCase();
      var lsv = selected.getAttribute("letter-spacing") || "0";
      $("#ls").value = String(Math.round(parseFloat(lsv) || 0));
      $("#ls-val").textContent = (Math.round(parseFloat(lsv) || 0)) + "px";
      $("#size").value = "100";
      lastSizeValue = 100;
      $("#size-val").textContent = "100%";
      var anchor = selected.getAttribute("text-anchor") || "start";
      $$("#align [data-align]").forEach(function (b) {
        b.classList.toggle("on", b.getAttribute("data-align") === anchor);
      });
    }
  }

  /* ------------------------------------------------------ text editing */
  function applyText() {
    if (!selected || !isText(selected)) return;
    var val = $("#txt").value;
    var lines = val.split("\n").map(function (l) { return l.replace(/\s+$/, ""); });
    if (lines.length > 1 && lines[lines.length - 1] === "") lines.pop();
    setTextLines(selected, lines);
    commit();
    syncInspector();
  }

  function beginInlineEdit(el) {
    var lines = textLines(el);
    var rect = el.getBoundingClientRect();
    var srect = stage.getBoundingClientRect();
    var ta = document.createElement("textarea");
    ta.className = "inline-edit";
    ta.value = lines.join("\n");
    var lh = rect.height / Math.max(1, lines.length);
    ta.style.left = (rect.left - srect.left - 6) + "px";
    ta.style.top = (rect.top - srect.top - 4) + "px";
    ta.style.width = Math.max(40, rect.width + 14) + "px";
    ta.style.height = Math.max(lh, 18) * lines.length + 10 + "px";
    ta.style.fontSize = Math.max(9, lh * 0.74) + "px";
    ta.style.fontFamily = getComputedStyle(el).fontFamily;
    ta.style.fontWeight = getComputedStyle(el).fontWeight;
    ta.style.letterSpacing = getComputedStyle(el).letterSpacing;
    ta.style.textAlign = (el.getAttribute("text-anchor") === "middle") ? "center" :
      (el.getAttribute("text-anchor") === "end" ? "right" : "left");
    stage.appendChild(ta);
    ta.focus();
    ta.select();
    var done = function (save) {
      if (!ta.parentNode) return;
      if (save) {
        var next = ta.value.split("\n").map(function (l) { return l.replace(/\s+$/, ""); });
        if (next.length > 1 && next[next.length - 1] === "") next.pop();
        setTextLines(el, next);
        commit();
      }
      ta.parentNode.removeChild(ta);
      syncInspector();
      buildLayers();
    };
    ta.addEventListener("blur", function () { done(true); });
    ta.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); done(true); }
      else if (e.key === "Escape") { e.preventDefault(); done(false); }
    });
  }

  /* ------------------------------------------------------ drag */
  var drag = null;

  function toSvgPoint(evt) {
    var pt = svg.createSVGPoint();
    pt.x = evt.clientX;
    pt.y = evt.clientY;
    var m = svg.getScreenCTM();
    if (!m) return { x: 0, y: 0 };
    var out = pt.matrixTransform(m.inverse());
    return { x: out.x, y: out.y };
  }

  function onDown(e) {
    if (!svg) return;
    var t = e.target;
    if (t.closest && t.closest(".inline-edit")) return;
    var text = closestText(t);
    var target = text || closestLayer(t);
    if (!target) { clearSelection(); syncInspector(); buildLayers(); return; }
    select(target);
    buildLayers();
    var p = toSvgPoint(e);
    if (!target.__baseTransform) {
      target.__baseTransform = target.getAttribute("transform") || "";
      target.__tx = 0;
      target.__ty = 0;
    }
    drag = { el: target, sx: p.x, sy: p.y, moved: false, base: target.__baseTransform, x0: target.__tx, y0: target.__ty };
    e.preventDefault();
    if (stage.setPointerCapture && e.pointerId !== undefined) {
      try { stage.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ }
    }
  }

  function onMove(e) {
    if (!drag) return;
    var p = toSvgPoint(e);
    var dx = p.x - drag.sx, dy = p.y - drag.sy;
    if (!drag.moved && Math.abs(dx) + Math.abs(dy) < 2.2) return;
    drag.moved = true;
    var tx = drag.x0 + dx, ty = drag.y0 + dy;
    drag.el.__tx = tx;
    drag.el.__ty = ty;
    var tr = drag.base ? drag.base + " " : "";
    drag.el.setAttribute("transform", tr + "translate(" + tx.toFixed(2) + " " + ty.toFixed(2) + ")");
    drag.el.setAttribute("data-dragging", "");
  }

  function onUp() {
    if (!drag) return;
    var moved = drag.moved;
    var el = drag.el;
    drag = null;
    if (el) el.removeAttribute("data-dragging");
    if (moved) commit();
    if (stage.releasePointerCapture && el) {
      try { stage.releasePointerCapture(); } catch (err) { /* ignore */ }
    }
  }

  /* ------------------------------------------------------ colour maths */
  function hexToRgb(hex) {
    var h = hex.replace("#", "");
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
  }

  function rgbToHsl(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var max = Math.max(r, g, b), min = Math.min(r, g, b);
    var h = 0, s = 0, l = (max + min) / 2;
    if (max !== min) {
      var d = max - min;
      s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
      if (max === r) h = (g - b) / d + (g < b ? 6 : 0);
      else if (max === g) h = (b - r) / d + 2;
      else h = (r - g) / d + 4;
      h /= 6;
    }
    return [h * 360, s, l];
  }

  function hslToHex(h, s, l) {
    h = ((h % 360) + 360) % 360 / 360;
    s = Math.min(1, Math.max(0, s));
    l = Math.min(1, Math.max(0, l));
    var r, g, b;
    if (s === 0) { r = g = b = l; }
    else {
      var q = l < 0.5 ? l * (1 + s) : l + s - l * s;
      var p = 2 * l - q;
      var hue = function (t) {
        if (t < 0) t += 1;
        if (t > 1) t -= 1;
        if (t < 1 / 6) return p + (q - p) * 6 * t;
        if (t < 1 / 2) return q;
        if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
        return p;
      };
      r = hue(h + 1 / 3); g = hue(h); b = hue(h - 1 / 3);
    }
    var to = function (v) {
      var n = Math.round(v * 255).toString(16);
      return n.length === 1 ? "0" + n : n;
    };
    return "#" + to(r) + to(g) + to(b);
  }

  var BASE = "#1626C7";

  function mapColor(origHex, newHex) {
    if (!origHex) return newHex;
    var o = hexToRgb(origHex), n = hexToRgb(newHex), b = hexToRgb(BASE);
    var oh = rgbToHsl(o[0], o[1], o[2]);
    var nh = rgbToHsl(n[0], n[1], n[2]);
    var bh = rgbToHsl(b[0], b[1], b[2]);
    var hue = nh[0] + (oh[0] - bh[0]);
    var sat = bh[1] < 0.02 ? nh[1] : oh[1] * (nh[1] / Math.max(bh[1], 0.02));
    var light = oh[2] + (nh[2] - bh[2]);
    return hslToHex(hue, sat, light);
  }

  function recolor(newHex) {
    if (!svg) return;
    $$("stop", svg).forEach(function (stop) {
      var c = stop.getAttribute("stop-color");
      if (!stop.__orig) stop.__orig = c;
      if (!stop.__orig) return;
      if (!/[0-9a-f]{6}/i.test(stop.__orig)) return;
      stop.setAttribute("stop-color", mapColor(stop.__orig, newHex));
    });
    $$("*", svg).forEach(function (el) {
      if (el.tagName.toLowerCase() === "stop") return;
      ["fill", "stroke"].forEach(function (attr) {
        var v = el.getAttribute(attr);
        if (!v) return;
        if (!el.__origFill) el.__origFill = v;
        if (el.__origFill.toLowerCase() === BASE.toLowerCase()) {
          el.setAttribute(attr, newHex);
        }
      });
    });
    commit();
  }

  /* ------------------------------------------------------ backdrop */
  var DARK_BGS = [];

  function setBackdrop(id) {
    var g = svg.querySelector("#studio-backdrop-grad");
    var floor = svg.querySelector("#studio-floor-grad");
    if (!g || !floor) { status("This SVG has no studio backdrop layer.", false); return; }
    var presets = {
      studio: ["#FFFFFF", "#F5F3EE", "#E3DFD6", "#ECE8DF", "#D5CFC3"],
      paper: ["#FDFBF4", "#F6F0E1", "#E9E0CC", "#F0E9DA", "#DED4BE"],
      night: ["#2A2A32", "#17171C", "#0B0B0E", "#1A1A1F", "#0A0A0C"],
      cobalt: ["#5966F2", "#2B3AE0", "#0E1995", "#2433C9", "#0B1275"]
    };
    var p = presets[id] || presets.studio;
    var stops = g.querySelectorAll("stop");
    stops.forEach(function (s, i) { if (p[i]) s.setAttribute("stop-color", p[i]); });
    var fs = floor.querySelectorAll("stop");
    fs.forEach(function (s, i) { if (p[3 + i]) s.setAttribute("stop-color", p[3 + i]); });
    var dark = id === "night" || id === "cobalt";
    $$("#layer-typography text", svg).forEach(function (t) {
      if (!t.__origFill) t.__origFill = t.getAttribute("fill") || "#111114";
      t.setAttribute("fill", dark ? "#F7F3E8" : t.__origFill);
    });
    $$("#backdrops [data-bg]").forEach(function (b) {
      b.classList.toggle("on", b.getAttribute("data-bg") === id);
    });
    commit();
  }

  /* ------------------------------------------------------ presets */
  var FONTS = [
    "Didot, 'Bodoni MT', 'Playfair Display', 'Times New Roman', serif",
    "'Helvetica Neue', Helvetica, Arial, sans-serif",
    "Georgia, 'Times New Roman', serif",
    "ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace"
  ];

  function applyFont(idx) {
    if (!selected || !isText(selected)) { status("Select a text layer first.", false); return; }
    var css = FONTS[idx] || FONTS[0];
    selected.setAttribute("font-family", css);
    directTspans(selected).forEach(function (t) { t.setAttribute("font-family", css); });
    commit();
  }

  function applyWeight(w) {
    if (!selected || !isText(selected)) return;
    selected.setAttribute("font-weight", w);
    directTspans(selected).forEach(function (t) { t.setAttribute("font-weight", w); });
    commit();
  }

  function applyFill(hex) {
    if (!selected) return;
    selected.setAttribute("fill", hex);
    if (isText(selected)) commit();
  }

  function applyAlign(a) {
    if (!selected || !isText(selected)) return;
    var vb = svg.viewBox && svg.viewBox.baseVal;
    var x = "0";
    if (vb && vb.width) {
      x = a === "start" ? (vb.x + vb.width * 0.06) : (a === "end" ? (vb.x + vb.width * 0.94) : (vb.x + vb.width / 2));
      x = String(Math.round(x));
    }
    selected.setAttribute("text-anchor", a);
    if (x !== "0") selected.setAttribute("x", x);
    directTspans(selected).forEach(function (t) { t.setAttribute("text-anchor", a); if (x !== "0") t.setAttribute("x", x); });
    commit();
    syncInspector();
  }

  function applyScale(pct) {
    if (!selected || !isText(selected)) return;
    var ratio = pct / lastSizeValue;
    lastSizeValue = pct;
    if (Math.abs(ratio - 1) < 0.0001) return;
    var scale = function (el) {
      var raw = el.getAttribute("font-size");
      var cur = parseFloat(raw || "") || parseFloat(getComputedStyle(el).fontSize) || 16;
      el.setAttribute("font-size", (cur * ratio).toFixed(2).replace(/\.00$/, ""));
    };
    scale(selected);
    directTspans(selected).forEach(scale);
    commit();
  }

  function applyTracking(px) {
    if (!selected || !isText(selected)) return;
    selected.setAttribute("letter-spacing", px);
    directTspans(selected).forEach(function (t) { t.setAttribute("letter-spacing", px); });
    commit();
  }

  function setTitleStyle(opts) {
    var title = svg.querySelector("#magazine-title");
    if (!title) return;
    if (opts.font !== undefined) {
      title.setAttribute("font-family", FONTS[opts.font]);
    }
    if (opts.size !== undefined) {
      title.setAttribute("font-size", String(opts.size));
    }
    if (opts.tracking !== undefined) title.setAttribute("letter-spacing", String(opts.tracking));
    if (opts.weight !== undefined) title.setAttribute("font-weight", String(opts.weight));
  }

  function applyLook(id) {
    if (id === "editorial") {
      setBackdrop("studio"); recolor(BASE); setTitleStyle({ font: 0, size: 184, tracking: 26, weight: 700 });
    } else if (id === "brutalist") {
      setBackdrop("paper"); recolor("#13130E"); setTitleStyle({ font: 1, size: 210, tracking: 0, weight: 900 });
    } else if (id === "quiet") {
      setBackdrop("paper"); recolor("#D9CFBB"); setTitleStyle({ font: 2, size: 150, tracking: 40, weight: 400 });
    } else if (id === "night") {
      setBackdrop("night"); recolor("#E2551E"); setTitleStyle({ font: 3, size: 150, tracking: 8, weight: 500 });
    }
    $$("#looks [data-look]").forEach(function (b) {
      b.classList.toggle("on", b.getAttribute("data-look") === id);
    });
    commit();
  }

  /* ------------------------------------------------------ export */
  var EDIT_ATTRS = ["data-selected", "data-dragging", "data-editable", "data-base-transform",
    "data-tx", "data-ty", "data-layer"];

  function cleanSvgString() {
    var clone = svg.cloneNode(true);
    Array.prototype.forEach.call(clone.querySelectorAll("*"), function (n) {
      EDIT_ATTRS.forEach(function (a) { n.removeAttribute(a); });
    });
    EDIT_ATTRS.forEach(function (a) { clone.removeAttribute(a); });
    clone.removeAttribute("class");
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(clone);
  }

  function download(blob, filename) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }

  function exportSvg() {
    download(new Blob([cleanSvgString()], { type: "image/svg+xml;charset=utf-8" }),
      "nanobanana3-poster.svg");
    status("SVG exported with its layers and live text intact.", true);
  }

  function exportPng() {
    var vb = svg.viewBox && svg.viewBox.baseVal;
    var w = (vb && vb.width) || parseFloat(svg.getAttribute("width")) || 800;
    var h = (vb && vb.height) || parseFloat(svg.getAttribute("height")) || 1060;
    var scale = 2;
    if (Math.max(w, h) * scale > 6000) scale = 6000 / Math.max(w, h);
    var cw = Math.round(w * scale), ch = Math.round(h * scale);
    var src = cleanSvgString();
    var blob = new Blob([src], { type: "image/svg+xml;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var img = new Image();
    img.onload = function () {
      var c = document.createElement("canvas");
      c.width = cw; c.height = ch;
      var ctx = c.getContext("2d");
      ctx.drawImage(img, 0, 0, cw, ch);
      URL.revokeObjectURL(url);
      c.toBlob(function (b) {
        if (b) {
          download(b, "nanobanana3-poster.png");
          status("PNG exported at " + cw + "\u00d7" + ch + "px.", true);
        } else {
          status("PNG export failed in this browser.", false);
        }
      }, "image/png");
    };
    img.onerror = function () {
      URL.revokeObjectURL(url);
      status("This SVG could not be rasterised (external assets?).", false);
    };
    img.src = url;
  }

  function copySvg() {
    var text = cleanSvgString();
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () {
        status("SVG markup copied to your clipboard.", true);
      }, function () { status("Clipboard blocked by the browser.", false); });
    } else {
      status("Clipboard needs https — download the SVG instead.", false);
    }
  }

  /* ------------------------------------------------------ share link */
  function encodeState() {
    var t = svg.querySelector("#magazine-title");
    var s1 = svg.querySelector("#subtitle-warmth");
    var s2 = svg.querySelector("#subtitle-bold");
    var state = {
      v: 1,
      t: t ? textLines(t) : null,
      s1: s1 ? textLines(s1) : null,
      s2: s2 ? textLines(s2) : null,
      f: t ? (t.getAttribute("font-family") || "").slice(0, 24) : null,
      fs: t ? parseFloat(t.getAttribute("font-size") || "184") : null,
      ls: t ? parseFloat(t.getAttribute("letter-spacing") || "26") : null
    };
    return btoa(encodeURIComponent(JSON.stringify(state))).replace(/=+$/, "");
  }

  function applyStateFromHash() {
    var m = location.hash.match(/p=([A-Za-z0-9%]+)/);
    if (!m) return;
    try {
      var state = JSON.parse(decodeURIComponent(atob(m[1])));
      if (!state || state.v !== 1) return;
      var set = function (id, lines) {
        var el = svg.querySelector(id);
        if (el && lines && lines.length) setTextLines(el, lines);
      };
      set("#magazine-title", state.t);
      set("#subtitle-warmth", state.s1);
      set("#subtitle-bold", state.s2);
      var t = svg.querySelector("#magazine-title");
      if (t && state.fs) t.setAttribute("font-size", String(state.fs));
      if (t && state.ls !== null && state.ls !== undefined) t.setAttribute("letter-spacing", String(state.ls));
      if (t && state.f) {
        FONTS.forEach(function (css) { if (css.slice(0, 24) === state.f) t.setAttribute("font-family", css); });
      }
      commit();
      status("Loaded a shared version of this poster.", true);
    } catch (e) { /* ignore malformed hash */ }
  }

  function shareLink() {
    var link = location.origin + location.pathname + "#p=" + encodeState();
    var done = function () {
      status("Share link copied — the text, font and size travel with it.", true);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(link).then(done, function () { window.prompt("Copy this link:", link); });
    } else {
      window.prompt("Copy this link:", link);
    }
  }

  /* ------------------------------------------------------ upload */
  function sanitize(raw) {
    var doc = new DOMParser().parseFromString(raw, "image/svg+xml");
    if (doc.querySelector("parsererror")) return null;
    var s = doc.documentElement;
    if (!s || s.tagName.toLowerCase() !== "svg") return null;
    ["script", "foreignObject", "iframe", "embed", "object", "link", "meta"].forEach(function (tag) {
      Array.prototype.forEach.call(doc.getElementsByTagName(tag), function (n) {
        if (n.parentNode) n.parentNode.removeChild(n);
      });
    });
    Array.prototype.forEach.call(doc.querySelectorAll("*"), function (n) {
      Array.prototype.slice.call(n.attributes).forEach(function (attr) {
        var name = attr.name.toLowerCase();
        if (name.indexOf("on") === 0) { n.removeAttribute(attr.name); return; }
        if (name === "href" || name === "xlink:href") {
          var v = (attr.value || "").trim();
          if (!(v.charAt(0) === "#" || /^data:image\//i.test(v))) n.removeAttribute(attr.name);
        }
      });
    });
    Array.prototype.forEach.call(doc.querySelectorAll("style"), function (st) {
      st.textContent = (st.textContent || "")
        .replace(/@import[^;]+;/gi, "")
        .replace(/url\(\s*['"]?https?:[^)]*\)/gi, "none");
    });
    return s;
  }

  function loadSvgText(raw) {
    var s = sanitize(raw);
    if (!s) { status("That file is not a usable SVG.", false); return; }
    if (!s.getAttribute("viewBox") && s.getAttribute("width") && s.getAttribute("height")) {
      s.setAttribute("viewBox", "0 0 " + parseFloat(s.getAttribute("width")) + " " + parseFloat(s.getAttribute("height")));
    }
    s.setAttribute("role", "img");
    s.setAttribute("aria-label", "Uploaded layered SVG being edited");
    stage.innerHTML = "";
    stage.appendChild(document.importNode(s, true));
    reinit();
    ORIGINAL = stage.innerHTML;
    history = [ORIGINAL];
    histIdx = 0;
    updateHistoryButtons();
    status("Loaded your SVG — click any text or group and edit it.");
  }

  /* ------------------------------------------------------ wiring */
  function reinit() {
    svg = stage.querySelector("svg");
    if (!svg) return;
    svg.setAttribute("id", "poster-svg");
    selected = null;
    drag = null;
    buildLayers();
    syncInspector();
    updateHistoryButtons();
  }

  function bind() {
    stage.addEventListener("pointerdown", onDown);
    document.addEventListener("pointermove", onMove);
    document.addEventListener("pointerup", onUp);
    document.addEventListener("pointercancel", onUp);

    stage.addEventListener("dblclick", function (e) {
      var text = closestText(e.target);
      if (!text) return;
      e.preventDefault();
      select(text);
      beginInlineEdit(text);
    });

    document.addEventListener("keydown", function (e) {
      var tag = (e.target.tagName || "").toLowerCase();
      if (tag === "input" || tag === "textarea" || tag === "select") return;
      var mod = e.metaKey || e.ctrlKey;
      if (mod && e.key.toLowerCase() === "z") {
        e.preventDefault();
        if (e.shiftKey) redoImpl(); else undo();
        return;
      }
      if (e.key === "Escape") { clearSelection(); syncInspector(); buildLayers(); return; }
      if (selected && e.key.indexOf("Arrow") === 0) {
        e.preventDefault();
        var step = e.shiftKey ? 10 : 1;
        if (!selected.__baseTransform) {
          selected.__baseTransform = selected.getAttribute("transform") || "";
          selected.__tx = 0;
          selected.__ty = 0;
        }
        if (e.key === "ArrowLeft") selected.__tx -= step;
        if (e.key === "ArrowRight") selected.__tx += step;
        if (e.key === "ArrowUp") selected.__ty -= step;
        if (e.key === "ArrowDown") selected.__ty += step;
        var tr = selected.__baseTransform ? selected.__baseTransform + " " : "";
        selected.setAttribute("transform", tr + "translate(" + selected.__tx + " " + selected.__ty + ")");
        commit();
      }
    });

    root.addEventListener("click", function (e) {
      var b = e.target.closest("[data-act]");
      if (!b) return;
      var act = b.getAttribute("data-act");
      if (act === "undo") undo();
      else if (act === "redo") redoImpl();
      else if (act === "reset") resetAll();
      else if (act === "download-svg") exportSvg();
      else if (act === "download-png") exportPng();
      else if (act === "share") shareLink();
      else if (act === "copy-svg") copySvg();
    });

    $$("#looks [data-look]").forEach(function (b) {
      b.addEventListener("click", function () { applyLook(b.getAttribute("data-look")); });
    });

    var PALETTES = ["#1626C7", "#13130E", "#6E1223", "#1F4B3A", "#D9CFBB", "#E2551E"];
    var palette = $("#palette");
    if (palette) {
      PALETTES.forEach(function (hex, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "swatch" + (i === 0 ? " on" : "");
        b.style.background = hex;
        b.setAttribute("aria-label", "Coat colour " + hex);
        b.setAttribute("data-hex", hex);
        b.addEventListener("click", function () {
          $$(".swatch", palette).forEach(function (s) { s.classList.remove("on"); });
          b.classList.add("on");
          recolor(hex);
        });
        palette.appendChild(b);
      });
    }

    $$("#backdrops [data-bg]").forEach(function (b) {
      b.addEventListener("click", function () { setBackdrop(b.getAttribute("data-bg")); });
    });
    var bgRow = $$("#backdrops [data-bg]");
    if (bgRow.length) bgRow[0].classList.add("on");

    var txt = $("#txt"), font = $("#font"), weight = $("#weight"),
        size = $("#size"), ls = $("#ls"), fill = $("#fill"), fillHex = $("#fill-hex"),
        align = $("#align");

    if (txt) {
      txt.addEventListener("input", function () {
        if (pending) clearTimeout(pending);
        pending = setTimeout(applyText, 320);
      });
      txt.addEventListener("blur", function () {
        if (pending) { clearTimeout(pending); pending = null; applyText(); }
      });
    }
    if (font) font.addEventListener("change", function () { applyFont(parseInt(font.value, 10)); });
    if (weight) weight.addEventListener("change", function () { applyWeight(weight.value); });
    if (size) size.addEventListener("input", function () {
      $("#size-val").textContent = size.value + "%";
      applyScale(parseInt(size.value, 10));
    });
    if (ls) ls.addEventListener("input", function () {
      $("#ls-val").textContent = ls.value + "px";
      applyTracking(ls.value);
    });
    if (fill) fill.addEventListener("input", function () {
      fillHex.value = fill.value.toUpperCase();
      applyFill(fill.value);
    });
    if (fillHex) fillHex.addEventListener("change", function () {
      var v = fillHex.value.trim();
      if (/^#?[0-9a-f]{6}$/i.test(v) || /^#?[0-9a-f]{3}$/i.test(v)) {
        if (v.charAt(0) !== "#") v = "#" + v;
        fill.value = v;
        applyFill(v);
      }
    });
    if (align) {
      $$("[data-align]", align).forEach(function (b) {
        b.addEventListener("click", function () { applyAlign(b.getAttribute("data-align")); });
      });
    }
    var stack = $("#stack");
    if (stack) {
      $$("[data-stack]", stack).forEach(function (b) {
        b.addEventListener("click", function () {
          if (!selected) return;
          var dir = b.getAttribute("data-stack");
          var parent = selected.parentNode;
          if (!parent) return;
          if (dir === "up" && selected.nextElementSibling) {
            parent.insertBefore(selected.nextElementSibling, selected);
          } else if (dir === "down" && selected.previousElementSibling) {
            parent.insertBefore(selected, selected.previousElementSibling);
          }
          commit();
        });
      });
    }
    var upload = $("#upload-svg");
    if (upload) {
      upload.addEventListener("change", function () {
        var f = upload.files && upload.files[0];
        if (!f) return;
        if (f.size > 4 * 1024 * 1024) { status("That SVG is larger than 4 MB.", false); return; }
        var reader = new FileReader();
        reader.onload = function () { loadSvgText(String(reader.result)); };
        reader.readAsText(f);
        upload.value = "";
      });
    }
  }

  /* ------------------------------------------------------ start */
  reinit();
  bind();
  applyStateFromHash();
  updateHistoryButtons();
})();

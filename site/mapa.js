{
  const viewport = document.getElementById("map-view");
  const image = viewport.querySelector("img");
  const zoomIn = document.getElementById("map-zoom-in");
  const zoomOut = document.getElementById("map-zoom-out");
  const zoomFit = document.getElementById("map-zoom-fit");
  const level = document.getElementById("map-zoom-level");
  const step = 1.3;
  let scale = 1;
  let drag = null;

  function zoom(next, x = viewport.clientWidth / 2, y = viewport.clientHeight / 2) {
    if (!viewport.offsetWidth) return;
    const maximum = Math.max(1, Number(image.getAttribute("width")) / viewport.offsetWidth);
    const previousWidth = image.offsetWidth;
    const anchorX = viewport.scrollLeft + x;
    const anchorY = viewport.scrollTop + y;

    scale = Math.max(1, Math.min(maximum, next));
    image.style.setProperty("--map-width", `${scale * 100}%`);
    viewport.classList.toggle("is-zoomed", scale > 1);

    const ratio = image.offsetWidth / previousWidth;
    viewport.scrollLeft = scale === 1 ? 0 : anchorX * ratio - x;
    viewport.scrollTop = scale === 1 ? 0 : anchorY * ratio - y;
    level.value = `${Math.round(scale * 100)}%`;
    zoomOut.disabled = zoomFit.disabled = scale === 1;
    zoomIn.disabled = scale >= maximum;
  }

  zoomIn.addEventListener("click", () => zoom(scale * step));
  zoomOut.addEventListener("click", () => zoom(scale / step));
  zoomFit.addEventListener("click", () => zoom(1));
  new ResizeObserver(() => zoom(scale)).observe(viewport);

  viewport.addEventListener("wheel", event => {
    if (!event.ctrlKey || !event.deltaY) return;
    event.preventDefault();
    const bounds = viewport.getBoundingClientRect();
    zoom(scale * (event.deltaY < 0 ? step : 1 / step), event.clientX - bounds.left, event.clientY - bounds.top);
  }, { passive: false });

  viewport.addEventListener("pointerdown", event => {
    if (scale <= 1 || event.pointerType !== "mouse" || event.button !== 0 || event.target !== image) return;
    drag = {
      x: event.clientX,
      y: event.clientY,
      left: viewport.scrollLeft,
      top: viewport.scrollTop,
    };
    viewport.setPointerCapture(event.pointerId);
    viewport.classList.add("is-dragging");
  });
  viewport.addEventListener("pointermove", event => {
    if (!drag) return;
    viewport.scrollLeft = drag.left + drag.x - event.clientX;
    viewport.scrollTop = drag.top + drag.y - event.clientY;
  });
  viewport.addEventListener("lostpointercapture", () => {
    drag = null;
    viewport.classList.remove("is-dragging");
  });
}

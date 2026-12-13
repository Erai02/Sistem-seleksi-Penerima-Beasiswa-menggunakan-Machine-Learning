const radar = document.getElementById('criteria-radar');
const rows = radar.closest('figure').querySelectorAll('[data-axis]');
const axes = Array.from(rows, (row, index) => ({
  angle: 2 * Math.PI * index / rows.length - Math.PI / 2,
  label: row.dataset.axis,
  score: Number(row.dataset.score),
}));

function drawRadar(ctx, axes) {
  ctx.translate(400, 400);
  ctx.scale(2, 2);
  ctx.lineJoin = 'round';
  const point = (axis, radius) => [Math.cos(axis.angle) * radius, Math.sin(axis.angle) * radius];
  const step = 29;

  function polygon(radius) {
    ctx.beginPath();
    for (const axis of axes) ctx.lineTo(...point(axis, radius(axis)));
    ctx.closePath();
  }

  for (let level = 5; level > 0; level--) {
    polygon(() => level * step);
    ctx.fillStyle = level % 2 ? '#f2f7f4' : '#ffffff';
    ctx.fill();
    ctx.strokeStyle = '#afc6bc';
    ctx.stroke();
  }
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.font = 'bold 19px system-ui';
  for (const axis of axes) {
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(...point(axis, 5 * step));
    ctx.stroke();
    ctx.fillStyle = '#155d48';
    ctx.fillText(axis.label, ...point(axis, 174), 48);
  }

  polygon(axis => axis.score * step);
  ctx.fillStyle = 'rgba(24, 151, 105, 0.24)';
  ctx.fill();
  ctx.lineWidth = 3;
  ctx.strokeStyle = '#116348';
  ctx.stroke();
  for (const axis of axes) {
    ctx.beginPath();
    ctx.arc(...point(axis, axis.score * step), 5, 0, Math.PI * 2);
    ctx.fillStyle = '#ffffff';
    ctx.fill();
    ctx.stroke();
  }
}

const context = radar.getContext('2d');
if (context && axes.length >= 3) {
  drawRadar(context, axes);
} else {
  radar.hidden = true;
}

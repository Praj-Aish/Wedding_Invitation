import { useEffect, useRef, useState } from "react";
import { Sparkles } from "lucide-react";
import { COUPLE } from "@/lib/constants";

export default function ScratchCard() {
  const canvasRef = useRef(null);
  const wrapRef = useRef(null);
  const [revealed, setRevealed] = useState(false);
  const [progress, setProgress] = useState(0);
  const drawingRef = useRef(false);
  const lastRef = useRef({ x: 0, y: 0 });

  useEffect(() => {
    const canvas = canvasRef.current;
    const wrap = wrapRef.current;
    if (!canvas || !wrap) return;

    const setSize = () => {
      const rect = wrap.getBoundingClientRect();
      const dpr = window.devicePixelRatio || 1;
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      canvas.style.width = `${rect.width}px`;
      canvas.style.height = `${rect.height}px`;
      const ctx = canvas.getContext("2d");
      ctx.scale(dpr, dpr);

      // Cover layer — burgundy with gold pattern
      const grad = ctx.createLinearGradient(0, 0, rect.width, rect.height);
      grad.addColorStop(0, "#3D0A17");
      grad.addColorStop(0.5, "#5C1123");
      grad.addColorStop(1, "#8C1A35");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, rect.width, rect.height);

      // Subtle gold flecks
      for (let i = 0; i < 90; i++) {
        ctx.fillStyle = `rgba(212,175,55,${0.08 + Math.random() * 0.18})`;
        ctx.beginPath();
        ctx.arc(
          Math.random() * rect.width,
          Math.random() * rect.height,
          Math.random() * 1.6,
          0,
          Math.PI * 2
        );
        ctx.fill();
      }

      // Text
      ctx.fillStyle = "#F3E5AB";
      ctx.font = "italic 600 28px 'Cormorant Garamond', serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText("Scratch to Reveal ✨", rect.width / 2, rect.height / 2 - 10);
      ctx.font = "400 11px 'Outfit', sans-serif";
      ctx.fillStyle = "rgba(253, 251, 247, 0.7)";
      ctx.fillText(
        "DRAG TO UNCOVER #PandA",
        rect.width / 2,
        rect.height / 2 + 18
      );
    };

    setSize();
    window.addEventListener("resize", setSize);
    return () => window.removeEventListener("resize", setSize);
  }, []);

  const getPos = (e) => {
    const canvas = canvasRef.current;
    const rect = canvas.getBoundingClientRect();
    const t = e.touches ? e.touches[0] : e;
    return { x: t.clientX - rect.left, y: t.clientY - rect.top };
  };

  const scratchAt = (x, y) => {
    const ctx = canvasRef.current.getContext("2d");
    ctx.globalCompositeOperation = "destination-out";
    ctx.beginPath();
    ctx.lineWidth = 38;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.moveTo(lastRef.current.x, lastRef.current.y);
    ctx.lineTo(x, y);
    ctx.stroke();
    lastRef.current = { x, y };
  };

  const checkProgress = () => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    const w = canvas.width;
    const h = canvas.height;
    // Sample
    const step = Math.max(1, Math.floor((w * h) / 5000 / dpr));
    const data = ctx.getImageData(0, 0, w, h).data;
    let cleared = 0;
    let total = 0;
    for (let i = 3; i < data.length; i += 4 * step) {
      total += 1;
      if (data[i] < 32) cleared += 1;
    }
    const pct = (cleared / total) * 100;
    setProgress(pct);
    if (pct > 55 && !revealed) setRevealed(true);
  };

  const start = (e) => {
    drawingRef.current = true;
    lastRef.current = getPos(e);
  };
  const move = (e) => {
    if (!drawingRef.current) return;
    e.preventDefault();
    const { x, y } = getPos(e);
    scratchAt(x, y);
  };
  const end = () => {
    if (!drawingRef.current) return;
    drawingRef.current = false;
    checkProgress();
  };

  const revealAll = () => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext("2d");
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    setRevealed(true);
    setProgress(100);
  };

  return (
    <div
      data-testid="scratch-card"
      ref={wrapRef}
      className="relative w-full max-w-md mx-auto h-72 md:h-80 rounded-3xl overflow-hidden border border-gold/35 shadow-[0_18px_60px_rgba(0,0,0,0.55)]"
    >
      {/* Hidden reveal layer */}
      <div className="absolute inset-0 bg-gradient-to-br from-ink-800 via-burgundy-deep to-ink-900 flex flex-col items-center justify-center px-6 text-center">
        <div className="text-[0.6rem] uppercase tracking-[0.4em] text-gold mb-3">
          Save the date
        </div>
        <div className="font-serif text-4xl md:text-5xl gold-text leading-none">
          {COUPLE.weddingDateLabel}
        </div>
        <div className="mt-3 text-ivory-muted text-sm tracking-wide">
          {COUPLE.muhurta} · {COUPLE.venue}
        </div>
        <div className="mt-5 font-serif italic text-2xl hashtag-glow">
          #PandA ❤️
        </div>
      </div>

      <canvas
        ref={canvasRef}
        data-testid="scratch-canvas"
        onMouseDown={start}
        onMouseMove={move}
        onMouseUp={end}
        onMouseLeave={end}
        onTouchStart={start}
        onTouchMove={move}
        onTouchEnd={end}
        className={`absolute inset-0 cursor-crosshair touch-none transition-opacity duration-700 ${
          revealed ? "opacity-0 pointer-events-none" : "opacity-100"
        }`}
      />

      {!revealed && (
        <button
          type="button"
          onClick={revealAll}
          data-testid="scratch-reveal-button"
          className="absolute bottom-3 right-3 z-10 text-[0.6rem] uppercase tracking-[0.32em] px-3 py-1.5 rounded-full border border-gold/50 text-gold bg-ink-900/60 hover:bg-burgundy/40"
        >
          <Sparkles size={11} className="inline mr-1 -mt-0.5" /> Reveal
        </button>
      )}
    </div>
  );
}

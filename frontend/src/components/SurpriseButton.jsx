import { useState } from "react";
import { Gift, X } from "lucide-react";

export default function SurpriseButton() {
  const [open, setOpen] = useState(false);

  return (
    <>
      <button
        type="button"
        onClick={() => setOpen(true)}
        data-testid="surprise-button"
        className="btn-gold group"
      >
        <Gift size={14} className="text-gold group-hover:rotate-12 transition-transform" />
        Tap for a Surprise
      </button>

      {open && (
        <div
          className="lightbox-backdrop"
          data-testid="surprise-modal"
          onClick={() => setOpen(false)}
        >
          {/* Confetti dots */}
          {Array.from({ length: 60 }).map((_, i) => {
            const left = Math.random() * 100;
            const delay = Math.random() * 0.6;
            const dur = 1.6 + Math.random() * 1.6;
            const size = 6 + Math.random() * 8;
            const color =
              i % 3 === 0 ? "#D4AF37" : i % 3 === 1 ? "#B72E4F" : "#F3E5AB";
            return (
              <span
                key={i}
                aria-hidden="true"
                className="absolute top-0"
                style={{
                  left: `${left}%`,
                  width: size,
                  height: size,
                  background: color,
                  borderRadius: i % 2 ? "50%" : "2px",
                  animation: `float-drift ${dur}s ease-in ${delay}s forwards`,
                  transform: "translateY(-110vh)",
                  filter: "drop-shadow(0 0 8px rgba(212,175,55,0.5))",
                }}
              />
            );
          })}

          <div
            className="relative glass-card px-10 py-12 text-center max-w-lg mx-auto animate-fade-up"
            style={{ animationDuration: "0.7s" }}
            onClick={(e) => e.stopPropagation()}
            data-testid="surprise-content"
          >
            <button
              type="button"
              onClick={() => setOpen(false)}
              className="absolute top-3 right-3 p-2 text-ivory-dim hover:text-gold"
              aria-label="Close"
              data-testid="surprise-close"
            >
              <X size={16} />
            </button>
            <div className="text-[0.65rem] uppercase tracking-[0.4em] text-gold mb-3">
              A little something
            </div>
            <h3 className="font-serif text-4xl md:text-5xl gold-text leading-tight">
              Welcome to #PandA 💫
            </h3>
            <p className="mt-5 font-serif italic text-lg text-ivory-muted">
              Two souls, one story — and you’re part of it.
            </p>
            <p className="mt-2 text-sm text-ivory-dim tracking-wide">
              See you on 13 May 2026 ❤️
            </p>
          </div>
        </div>
      )}
    </>
  );
}

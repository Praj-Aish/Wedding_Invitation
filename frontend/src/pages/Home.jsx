import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { MapPin, Calendar, Clock, Sparkles, Heart, ArrowRight, Image } from "lucide-react";
import { COUPLE, HERO_IMAGE } from "@/lib/constants";
import Countdown from "@/components/Countdown";
import ScratchCard from "@/components/ScratchCard";
import SurpriseButton from "@/components/SurpriseButton";
import Reveal from "@/components/Reveal";
import RSVPForm from "@/components/RSVPForm";
import MessageWall from "@/components/MessageWall";

const details = [
  { icon: Calendar, label: "Date", value: COUPLE.weddingDateLabel },
  { icon: Sparkles, label: "Dhaare Muhurta", value: COUPLE.muhurta },
  { icon: Clock, label: "Reception", value: COUPLE.reception },
  { icon: MapPin, label: "Venue", value: COUPLE.venue },
];

export default function Home() {
  // Smooth scroll if URL has hash
  useEffect(() => {
    if (window.location.hash) {
      const el = document.querySelector(window.location.hash);
      if (el) setTimeout(() => el.scrollIntoView({ behavior: "smooth" }), 300);
    }
  }, []);

  return (
    <div data-testid="home-page" className="relative">
      {/* HERO */}
      <section className="relative min-h-screen flex flex-col items-center justify-center px-5 pt-28 pb-20 text-center overflow-hidden">
        <div
          aria-hidden="true"
          className="absolute inset-0 -z-10 opacity-50"
          style={{
            backgroundImage: `url(${HERO_IMAGE})`,
            backgroundSize: "cover",
            backgroundPosition: "center",
            filter: "saturate(0.85) brightness(0.55)",
          }}
        />
        <div
          aria-hidden="true"
          className="absolute inset-0 -z-10 bg-gradient-to-b from-ink-900/60 via-ink-900/40 to-ink-900"
        />

        <div className="animate-fade-in">
          <p className="text-[0.65rem] md:text-xs uppercase tracking-[0.5em] text-gold mb-6">
            We are getting married
          </p>
        </div>

        <h1
          data-testid="hero-title"
          className="font-serif font-light tracking-tight text-ivory leading-[0.95] text-5xl sm:text-6xl md:text-7xl lg:text-8xl animate-fade-up"
        >
          {COUPLE.groom}
          <span className="block my-2 md:my-3">
            <span className="inline-block font-script text-gold-light text-3xl md:text-5xl align-middle mx-2">
              &amp;
            </span>
          </span>
          <span className="italic gold-text">{COUPLE.bride}</span>
        </h1>

        <p
          className="mt-6 font-serif italic text-xl md:text-2xl text-ivory-muted animate-fade-up"
          style={{ animationDelay: "180ms" }}
        >
          Our Journey Together
        </p>

        <p
          data-testid="hero-hashtag"
          className="mt-4 font-serif italic text-3xl md:text-5xl hashtag-glow animate-fade-up"
          style={{ animationDelay: "260ms" }}
        >
          #PandA
        </p>

        <div
          className="mt-3 ornament-divider w-72 mx-auto animate-fade-up"
          style={{ animationDelay: "320ms" }}
        >
          <Heart size={12} className="text-gold/80" />
        </div>

        <p
          className="mt-3 text-base md:text-lg uppercase tracking-[0.4em] text-ivory-dim animate-fade-up"
          style={{ animationDelay: "360ms" }}
        >
          {COUPLE.weddingDateLabel}
        </p>

        <div
          className="mt-12 md:mt-16 w-full animate-fade-up"
          style={{ animationDelay: "440ms" }}
        >
          <Countdown />
        </div>

        <div
          className="mt-10 flex flex-wrap items-center justify-center gap-4 animate-fade-up"
          style={{ animationDelay: "520ms" }}
        >
          <Link to="/story" className="btn-gold" data-testid="hero-cta-story">
            Our Story <ArrowRight size={14} />
          </Link>
          <Link to="/gallery" className="btn-ghost-gold" data-testid="hero-cta-gallery">
            Gallery <Image size={14} />
          </Link>
        </div>
      </section>

      {/* SCRATCH + SURPRISE (now ABOVE Save the Date) */}
      <section className="relative px-5 md:px-10 py-20 md:py-28" data-testid="interactive-section">
        <div className="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
          <Reveal>
            <p className="text-[0.65rem] uppercase tracking-[0.5em] text-gold mb-3">
              A little magic
            </p>
            <h2 className="font-serif font-light text-4xl md:text-5xl text-ivory leading-tight">
              Scratch to <span className="italic gold-text">reveal</span> a moment of
              <span className="italic gold-text"> #PandA</span>
            </h2>
            <p className="mt-5 font-sans text-base md:text-lg text-ivory-muted leading-relaxed max-w-md">
              A small ritual before the big day. Run your finger across the burgundy
              veil and uncover the date, the time, and the hashtag that started it all.
            </p>

            <div className="mt-8 flex flex-wrap items-center gap-4">
              <SurpriseButton />
              <span className="text-xs text-ivory-dim italic">
                ✦ A welcome from us, just for you
              </span>
            </div>
          </Reveal>

          <Reveal delay={150}>
            <ScratchCard />
          </Reveal>
        </div>
      </section>

      {/* DETAILS / SAVE THE DATE */}
      <section id="details" className="relative px-5 md:px-10 py-24 md:py-32" data-testid="details-section">
        <Reveal className="text-center mb-14">
          <p className="text-[0.65rem] uppercase tracking-[0.5em] text-gold mb-3">
            The Celebration
          </p>
          <h2 className="font-serif font-light text-4xl md:text-6xl text-ivory">
            Save the <span className="italic gold-text">Date</span>
          </h2>
          <div className="ornament-divider w-72 mx-auto mt-6">
            <span className="font-serif italic text-gold text-sm">#PandA</span>
          </div>
        </Reveal>

        <div className="max-w-6xl mx-auto grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 md:gap-6">
          {details.map((d, i) => (
            <Reveal key={d.label} delay={i * 100}>
              <div
                data-testid={`detail-card-${d.label.toLowerCase().replace(/\s+/g, "-")}`}
                className="glass-card relative h-full p-7 md:p-8 group"
              >
                <span className="absolute top-3 right-3 text-[0.55rem] uppercase tracking-[0.32em] text-gold/60">
                  #PandA
                </span>
                <div className="w-11 h-11 rounded-full border border-gold/40 flex items-center justify-center text-gold mb-5 group-hover:bg-burgundy/40 group-hover:border-gold transition">
                  <d.icon size={18} />
                </div>
                <p className="text-[0.6rem] uppercase tracking-[0.4em] text-ivory-dim">
                  {d.label}
                </p>
                <p className="mt-2 font-serif text-2xl md:text-3xl text-ivory leading-snug">
                  {d.value}
                </p>
              </div>
            </Reveal>
          ))}
        </div>

        <Reveal delay={200} className="mt-10 text-center">
          <a
            href={COUPLE.locationUrl}
            target="_blank"
            rel="noreferrer"
            data-testid="view-location-button"
            className="btn-gold"
          >
            <MapPin size={14} /> View Location
          </a>
        </Reveal>
      </section>

      {/* RSVP */}
      <section id="rsvp" className="relative px-5 md:px-10 py-20 md:py-24" data-testid="rsvp-section">
        <Reveal className="text-center max-w-2xl mx-auto mb-12">
          <p className="text-[0.65rem] uppercase tracking-[0.5em] text-gold mb-3">
            Kindly respond
          </p>
          <h2 className="font-serif font-light text-4xl md:text-6xl text-ivory">
            <span className="italic gold-text">RSVP</span>
          </h2>
          <p className="mt-5 font-serif italic text-lg text-ivory-muted">
            Your presence turns a day into a memory. Let us know you’re coming ❤️
          </p>
        </Reveal>
        <div className="max-w-3xl mx-auto">
          <Reveal>
            <RSVPForm />
          </Reveal>
        </div>
      </section>

      {/* GUEST MESSAGE WALL */}
      <section id="wishes" className="relative px-5 md:px-10 py-20 md:py-24" data-testid="wishes-section">
        <Reveal className="text-center max-w-2xl mx-auto mb-12">
          <p className="text-[0.65rem] uppercase tracking-[0.5em] text-gold mb-3">
            Guest Wishes
          </p>
          <h2 className="font-serif font-light text-4xl md:text-6xl text-ivory">
            Leave a note for <span className="italic gold-text">#PandA</span>
          </h2>
          <p className="mt-5 font-serif italic text-lg text-ivory-muted">
            Blessings, memories, little poems — anything your heart wants to say.
          </p>
        </Reveal>
        <div className="max-w-6xl mx-auto">
          <Reveal>
            <MessageWall />
          </Reveal>
        </div>
      </section>
    </div>
  );
}

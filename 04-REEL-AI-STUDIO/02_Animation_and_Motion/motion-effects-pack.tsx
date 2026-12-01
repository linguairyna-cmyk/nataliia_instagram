import React from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

/**
 * Motion Effects Pack — 12 reusable Remotion overlays
 *
 * Usage:
 * <AbsoluteFill>
 *   <YourVideo />
 *   <GlassVocabulary />
 * </AbsoluteFill>
 *
 * These are visual overlays. They do not edit the source footage.
 * For true "text behind head", render the effect between the background
 * footage and a separately segmented foreground-person layer.
 */

type EffectProps = {
  startFrame?: number;
  durationInFrames?: number;
};

type WordItem = { word: string; translation?: string; definition?: string };
type CardItem = { title: string; subtitle?: string; value?: string };

const DEFAULT_WORDS: WordItem[] = [
  { word: "GET THE HANG OF", translation: "освоїтися", definition: "to learn how to do something" },
  { word: "THOROUGH", translation: "ґрунтовний", definition: "complete and careful" },
  { word: "ON THE WHOLE", translation: "загалом", definition: "considering everything" },
];

const DEFAULT_CARDS: CardItem[] = [
  { title: "VOCABULARY", subtitle: "Today's expression", value: "GET THE HANG OF" },
  { title: "CAMBRIDGE C1", subtitle: "Target level", value: "ADVANCED" },
  { title: "SPEAKING", subtitle: "Fluency practice", value: "01:30" },
];

const clamp = (n: number, min: number, max: number) => Math.min(max, Math.max(min, n));

function useProgress({ startFrame = 0, durationInFrames = 90 }: EffectProps = {}) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - startFrame;
  const progress = clamp(local / Math.max(1, durationInFrames), 0, 1);
  const enter = spring({
    frame: Math.max(0, local),
    fps,
    config: { damping: 16, stiffness: 110, mass: 0.7 },
  });
  const opacity = interpolate(local, [-8, 0, durationInFrames - 12, durationInFrames], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return { frame, local, progress, enter, opacity };
}

const glass: React.CSSProperties = {
  background: "linear-gradient(135deg, rgba(255,255,255,.24), rgba(255,255,255,.07))",
  border: "1px solid rgba(255,255,255,.42)",
  boxShadow: "0 12px 42px rgba(0,0,0,.22), inset 0 1px 0 rgba(255,255,255,.25)",
  backdropFilter: "blur(18px)",
  WebkitBackdropFilter: "blur(18px)",
  color: "white",
  borderRadius: 22,
  padding: "18px 22px",
  fontFamily: "Inter, Arial, sans-serif",
};

const label: React.CSSProperties = {
  fontSize: 13,
  letterSpacing: 2,
  fontWeight: 800,
  opacity: 0.72,
};

const title: React.CSSProperties = {
  fontSize: 30,
  lineHeight: 1.05,
  fontWeight: 850,
  textShadow: "0 3px 18px rgba(0,0,0,.22)",
};

// 1. Glass Vocabulary — translucent vocabulary cards around the frame.
export const GlassVocabulary: React.FC<EffectProps & { words?: WordItem[] }> = ({
  words = DEFAULT_WORDS,
  ...timing
}) => {
  const { enter, opacity, frame } = useProgress(timing);
  const positions = [
    { left: "5%", top: "18%", rotate: -5 },
    { right: "5%", top: "38%", rotate: 4 },
    { left: "8%", bottom: "15%", rotate: 3 },
  ];
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity }}>
      {words.slice(0, 3).map((w, i) => {
        const p = positions[i];
        const { rotate, ...placement } = p;
        const drift = Math.sin((frame + i * 23) / 17) * 8;
        return (
          <div key={w.word} style={{
            ...glass, position: "absolute", width: 300, maxWidth: "38%",
            ...placement, transform: `translateY(${(1 - enter) * 45 + drift}px) rotate(${rotate}deg) scale(${0.88 + enter * 0.12})`,
          }}>
            <div style={label}>ENGLISH / C1 VOCABULARY</div>
            <div style={{ ...title, fontSize: 23, marginTop: 10 }}>{w.word}</div>
            {w.translation && <div style={{ marginTop: 9, fontSize: 19 }}>{w.translation}</div>}
            {w.definition && <div style={{ marginTop: 7, fontSize: 14, opacity: .8 }}>{w.definition}</div>}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// 2. Text Behind Head — place this overlay behind a segmented foreground layer.
export const TextBehindHead: React.FC<EffectProps & { text?: string; accent?: string }> = ({
  text = "SPEAK NATURALLY", accent = "#D9C5FF", ...timing
}) => {
  const { enter, opacity } = useProgress(timing);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity, pointerEvents: "none" }}>
      <div style={{
        color: accent, fontSize: "11vw", fontWeight: 950, letterSpacing: -5,
        whiteSpace: "nowrap", textTransform: "uppercase",
        transform: `translateY(${(1 - enter) * 100}px) scale(${.9 + enter * .1})`,
        textShadow: "0 8px 40px rgba(0,0,0,.35)",
      }}>{text}</div>
    </AbsoluteFill>
  );
};

// 3. Orbit Cards — floating cards travel around an elliptical orbit.
export const OrbitCards: React.FC<EffectProps & { cards?: CardItem[] }> = ({
  cards = DEFAULT_CARDS, ...timing
}) => {
  const { frame, opacity, enter } = useProgress(timing);
  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
      {cards.slice(0, 5).map((c, i) => {
        const a = (frame / 24) + (i * Math.PI * 2) / Math.min(cards.length, 5);
        const x = 50 + Math.cos(a) * 34;
        const y = 50 + Math.sin(a) * 23;
        return (
          <div key={c.title} style={{
            ...glass, position: "absolute", left: `${x}%`, top: `${y}%`,
            width: 230, transform: `translate(-50%,-50%) scale(${enter * .12 + .88}) rotate(${Math.sin(a) * 5}deg)`,
          }}>
            <div style={label}>{c.title}</div>
            <div style={{ fontSize: 21, fontWeight: 800, marginTop: 8 }}>{c.value || c.subtitle}</div>
            {c.subtitle && <div style={{ opacity: .75, marginTop: 5, fontSize: 14 }}>{c.subtitle}</div>}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// 4. Spotlight — radial spotlight and subtle neon halo behind the subject.
export const Spotlight: React.FC<EffectProps & { color?: string }> = ({
  color = "#8B5CF6", ...timing
}) => {
  const { frame, opacity, enter } = useProgress(timing);
  const pulse = 0.92 + Math.sin(frame / 10) * 0.05;
  return (
    <AbsoluteFill style={{
      opacity: opacity * enter,
      pointerEvents: "none",
      background: `radial-gradient(ellipse 32% 43% at 50% 48%, ${color}55 0%, ${color}22 42%, transparent 75%)`,
    }}>
      <div style={{
        position: "absolute", width: "48%", height: "60%", left: "26%", top: "18%",
        borderRadius: "50%", filter: "blur(42px)",
        background: color, opacity: .18 * pulse,
        transform: `scale(${pulse})`,
      }} />
    </AbsoluteFill>
  );
};

// 5. Dictionary Pop-up — definition panel with a spring entrance.
export const DictionaryPopup: React.FC<EffectProps & {
  word?: string; phonetic?: string; meaning?: string; example?: string;
}> = ({
  word = "METICULOUS", phonetic = "/məˈtɪk.jə.ləs/",
  meaning = "showing great attention to detail", example = "She is meticulous about pronunciation.",
  ...timing
}) => {
  const { enter, opacity } = useProgress(timing);
  return (
    <AbsoluteFill style={{ opacity, justifyContent: "flex-end", alignItems: "center", paddingBottom: "12%", pointerEvents: "none" }}>
      <div style={{ ...glass, width: "78%", transform: `translateY(${(1 - enter) * 90}px) scale(${.94 + enter * .06})` }}>
        <div style={label}>CAMBRIDGE-STYLE DICTIONARY</div>
        <div style={{ ...title, marginTop: 8 }}>{word}</div>
        <div style={{ opacity: .72, marginTop: 5, fontSize: 17 }}>{phonetic}</div>
        <div style={{ marginTop: 13, fontSize: 21 }}>{meaning}</div>
        <div style={{ marginTop: 10, fontSize: 16, fontStyle: "italic", opacity: .8 }}>{example}</div>
      </div>
    </AbsoluteFill>
  );
};

// 6. Progress Tracker — animated progress bar and milestone.
export const ProgressTracker: React.FC<EffectProps & { progress?: number; caption?: string }> = ({
  progress = 78, caption = "YOUR CAE PREPARATION", ...timing
}) => {
  const { enter, opacity, frame } = useProgress(timing);
  const width = interpolate(frame, [0, 45], [0, progress], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ opacity, justifyContent: "flex-end", padding: "0 8% 9%", pointerEvents: "none" }}>
      <div style={{ ...glass, transform: `translateY(${(1 - enter) * 35}px)` }}>
        <div style={{ ...label, marginBottom: 12 }}>{caption}</div>
        <div style={{ height: 13, borderRadius: 20, background: "rgba(255,255,255,.2)", overflow: "hidden" }}>
          <div style={{ width: `${width}%`, height: "100%", borderRadius: 20, background: "linear-gradient(90deg,#A78BFA,#F0ABFC)" }} />
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", marginTop: 9, fontWeight: 800 }}>
          <span>PROGRESS</span><span>{Math.round(width)}%</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// 7. Dynamic Island — compact notification pill.
export const DynamicIsland: React.FC<EffectProps & { message?: string; icon?: string }> = ({
  message = "New expression saved", icon = "✦", ...timing
}) => {
  const { enter, opacity } = useProgress(timing);
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: "7%", opacity, pointerEvents: "none" }}>
      <div style={{
        ...glass, borderRadius: 40, padding: "13px 23px", display: "flex", alignItems: "center", gap: 13,
        transform: `translateY(${(1 - enter) * -45}px) scale(${.9 + enter * .1})`,
      }}>
        <span style={{ fontSize: 21 }}>{icon}</span>
        <span style={{ fontSize: 17, fontWeight: 700 }}>{message}</span>
      </div>
    </AbsoluteFill>
  );
};

// 8. Word Explosion — words burst outward from the centre.
export const WordExplosion: React.FC<EffectProps & { words?: string[]; color?: string }> = ({
  words = ["FLUENCY", "CONFIDENCE", "PRECISION", "NATURAL", "C1", "SPEAKING"],
  color = "#FDE68A", ...timing
}) => {
  const { frame, opacity } = useProgress(timing);
  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
      {words.slice(0, 10).map((word, i) => {
        const angle = (Math.PI * 2 * i) / Math.min(words.length, 10) - Math.PI / 2;
        const distance = interpolate(frame, [0, 35, 90], [0, 260, 310], { extrapolateRight: "clamp" });
        const x = Math.cos(angle) * distance;
        const y = Math.sin(angle) * distance;
        const scale = spring({ frame: Math.max(0, frame - i * 2), fps: 30, config: { damping: 12 } });
        return (
          <div key={`${word}-${i}`} style={{
            position: "absolute", left: "50%", top: "50%", color, fontSize: 29, fontWeight: 950,
            textShadow: "0 4px 20px rgba(0,0,0,.55)", whiteSpace: "nowrap",
            transform: `translate(-50%,-50%) translate(${x}px,${y}px) scale(${scale}) rotate(${i % 2 ? 8 : -8}deg)`,
          }}>{word}</div>
        );
      })}
    </AbsoluteFill>
  );
};

// 9. Chart Split — title and animated bars in the upper portion of the frame.
export const ChartSplit: React.FC<EffectProps & { values?: number[]; heading?: string }> = ({
  values = [35, 62, 48, 88, 72], heading = "STUDENT PROGRESS", ...timing
}) => {
  const { frame, opacity, enter } = useProgress(timing);
  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none", justifyContent: "flex-start", padding: "8% 8%" }}>
      <div style={{ ...glass, width: "84%", transform: `translateY(${(1 - enter) * -50}px)` }}>
        <div style={label}>{heading}</div>
        <div style={{ display: "flex", alignItems: "flex-end", gap: 14, height: 155, marginTop: 18 }}>
          {values.map((v, i) => {
            const h = interpolate(frame, [i * 5, 35 + i * 5], [0, v], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            return <div key={i} style={{
              flex: 1, height: `${h}%`, minHeight: 3, borderRadius: "9px 9px 2px 2px",
              background: `linear-gradient(180deg,${i % 2 ? "#C4B5FD" : "#67E8F9"},rgba(255,255,255,.3))`,
            }} />;
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// 10. Documentary — monochrome treatment, film frame and lower-third title.
export const Documentary: React.FC<EffectProps & { heading?: string; subheading?: string }> = ({
  heading = "THE ART OF LEARNING", subheading = "A STORY ABOUT LANGUAGE", ...timing
}) => {
  const { enter, opacity } = useProgress(timing);
  return (
    <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
      <div style={{ position: "absolute", inset: 22, border: "1px solid rgba(255,255,255,.7)" }} />
      <div style={{
        position: "absolute", left: "8%", right: "8%", bottom: "13%",
        borderLeft: "5px solid white", paddingLeft: 20,
        transform: `translateX(${(1 - enter) * -70}px)`,
        color: "white", textShadow: "0 3px 18px black",
      }}>
        <div style={{ fontSize: 13, letterSpacing: 4, marginBottom: 10 }}>{subheading}</div>
        <div style={{ fontSize: 43, fontWeight: 900, lineHeight: 1 }}>{heading}</div>
      </div>
      <div style={{ position: "absolute", inset: 0, background: "rgba(0,0,0,.08)" }} />
    </AbsoluteFill>
  );
};

// 11. 3D Hologram — luminous rotating rings and floating label.
export const Hologram: React.FC<EffectProps & { text?: string; color?: string }> = ({
  text = "C1 ADVANCED", color = "#67E8F9", ...timing
}) => {
  const { frame, opacity, enter } = useProgress(timing);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity, pointerEvents: "none" }}>
      <div style={{
        width: 430, height: 190, border: `2px solid ${color}`, borderRadius: "50%",
        boxShadow: `0 0 24px ${color}, inset 0 0 24px ${color}55`,
        transform: `perspective(600px) rotateX(68deg) rotateZ(${frame * 1.3}deg) scale(${enter})`,
      }} />
      <div style={{
        position: "absolute", color, fontSize: 42, fontWeight: 950, letterSpacing: 4,
        textShadow: `0 0 20px ${color}`, transform: `translateY(${Math.sin(frame / 8) * 9}px) scale(${enter})`,
      }}>{text}</div>
    </AbsoluteFill>
  );
};

// 12. Text Orbit — words rotate around a circular path.
export const TextOrbit: React.FC<EffectProps & { text?: string; color?: string }> = ({
  text = "SPEAK • THINK • EXPRESS • IMPROVE • ", color = "white", ...timing
}) => {
  const { frame, opacity, enter } = useProgress(timing);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity, pointerEvents: "none" }}>
      <div style={{
        width: 520, height: 520, border: "1px solid rgba(255,255,255,.35)",
        borderRadius: "50%", position: "relative",
        transform: `rotate(${frame * 1.1}deg) scale(${enter})`,
      }}>
        <div style={{
          position: "absolute", inset: 0, display: "flex", alignItems: "flex-start",
          justifyContent: "center", paddingTop: 0, color, fontSize: 22, fontWeight: 900,
          letterSpacing: 4, textShadow: "0 2px 14px rgba(0,0,0,.7)",
        }}>{text}</div>
      </div>
    </AbsoluteFill>
  );
};

export const MOTION_EFFECTS = {
  "glass-vocabulary": GlassVocabulary,
  "text-behind-head": TextBehindHead,
  "orbit-cards": OrbitCards,
  spotlight: Spotlight,
  "dictionary-popup": DictionaryPopup,
  "progress-tracker": ProgressTracker,
  "dynamic-island": DynamicIsland,
  "word-explosion": WordExplosion,
  "chart-split": ChartSplit,
  documentary: Documentary,
  hologram: Hologram,
  "text-orbit": TextOrbit,
} as const;

export type MotionEffectName = keyof typeof MOTION_EFFECTS;
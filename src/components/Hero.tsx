export function Hero() {
  return (
    <header className="hero" id="top">
      <Sky />
      <div className="intro">
        <svg className="mark" viewBox="0 0 2370 2640" role="img" aria-label="Logo B42">
          <use href="#b42" width="2370" height="2640" />
        </svg>
        <h1>B42 Restaurant</h1>
        <p>Cuisine du monde aux accents mauriciens</p>
        <a className="go" href="#menu">
          Voir la carte
        </a>
      </div>
      <Wave className="sea" fill="#4d6754" step={300} />
      <Wave className="sea b" fill="#35493b" step={200} />
      <Wave className="sea c" fill="#2b3e31" step={300} />
    </header>
  )
}

/** Left %, bottom %, size px, duration s, delay s. Negative delays start the lights mid-flight. */
const LIGHTS = [
  [6, 14, 5, 13, -2], [14, 30, 3, 17, -9], [21, 10, 4, 15, -6], [29, 38, 3, 19, -13],
  [38, 12, 5, 16, -4], [47, 24, 3, 14, -11], [56, 9, 4, 18, -1], [64, 34, 3, 15, -8],
  [72, 16, 5, 17, -14], [80, 40, 3, 13, -5], [87, 12, 4, 19, -10], [94, 28, 4, 16, -3],
]

/** Decorative background: sun glow, two flocks of birds and rising lights. */
function Sky() {
  return (
    <div className="sky" aria-hidden="true">
      <div className="glow" />
      <Flock className="flock" />
      <Flock className="flock far" />
      {LIGHTS.map(([left, bottom, size, duration, delay]) => (
        <i
          key={left}
          style={{
            left: `${left}%`,
            bottom: `${bottom}%`,
            width: size,
            height: size,
            animationDuration: `${duration}s`,
            animationDelay: `${delay}s`,
          }}
        />
      ))}
    </div>
  )
}

function Flock({ className }: { className: string }) {
  return (
    <div className={className}>
      <svg viewBox="0 0 120 60" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round">
        <path d="M78 22q8-9 15 0q7-9 15 0" />
        <path d="M44 12q7-8 13 0q6-8 13 0" />
        <path d="M36 44q7-8 13 0q6-8 13 0" />
      </svg>
    </div>
  )
}

/** A repeating wave, twice as wide as the screen so it can drift without a seam. */
function Wave({ className, fill, step }: { className: string; fill: string; step: number }) {
  let d = `M0 45Q${step / 2} 5 ${step} 45`
  for (let x = step * 2; x <= 2400; x += step) d += `T${x} 45`
  return (
    <svg className={className} viewBox="0 0 2400 100" preserveAspectRatio="none" aria-hidden="true">
      <path fill={fill} d={`${d}V100H0Z`} />
    </svg>
  )
}

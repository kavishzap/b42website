export function Hero() {
  return (
    <header className="hero" id="top">
      <div className="intro">
        <svg className="mark" viewBox="0 0 2370 2640" role="img" aria-label="Logo B42">
          <use href="#b42" width="2370" height="2640" />
        </svg>
        <h1>B42 Restaurant</h1>
        <p>Saveurs mauriciennes et cuisine du monde</p>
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

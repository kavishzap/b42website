type Props = { small: string; large: string; alt: string; sizes: string }

/** A 4:5 photo, loaded only when the visitor scrolls near it. */
export function Photo({ small, large, alt, sizes }: Props) {
  return (
    <span className="photo">
      <img src={large} srcSet={`${small} 600w, ${large} 1040w`} sizes={sizes} width={1040} height={1300} alt={alt} loading="lazy" decoding="async" />
    </span>
  )
}

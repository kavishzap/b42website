import { mapUrl, telUrl } from '../contact'
import restaurant from '../data/restaurant.json'
import { Logo } from './Logo'

const digits = (value: string) => value.replace(/\D/g, '')

function Line({ label, value, href }: { label: string; value: string; href?: string }) {
  return (
    <li>
      <small>{label}</small>
      {!value ? <span className="todo">À compléter</span> : href ? <a href={href}>{value}</a> : <span>{value}</span>}
    </li>
  )
}

export function Footer() {
  const { address, phone, whatsapp, email, facebook, instagram, hours } = restaurant

  return (
    <footer>
      <div className="cols">
        <div className="brand">
          <Logo />
          <p>Restaurant à Beau Vallon, près de Mahébourg, à l’île Maurice. Cuisine du monde aux accents mauriciens.</p>
          <p className="desc-en" lang="en">
            Restaurant in Beau Vallon, near Mahebourg, Mauritius.
          </p>
          <p className="note">Allergie ou régime particulier ? Prévenez notre équipe avant de commander.</p>
        </div>
        <div>
          <h2>Nous trouver</h2>
          <ul>
            <Line label="Adresse" value={address} href={mapUrl} />
            <Line label="Téléphone" value={phone} href={telUrl} />
            {whatsapp && <Line label="WhatsApp" value={whatsapp} href={`https://wa.me/${digits(whatsapp)}`} />}
            <Line label="E-mail" value={email} href={`mailto:${email}`} />
            {facebook && <Line label="Suivez-nous" value="Facebook" href={facebook} />}
            {instagram && <Line label="Suivez-nous" value="Instagram" href={instagram} />}
          </ul>
        </div>
        <div>
          <h2>Horaires</h2>
          <dl className="hours">
            {hours.map(({ days, time }) => (
              <div key={days}>
                <dt>{days}</dt>
                <dd>{time || <span className="todo">À compléter</span>}</dd>
              </div>
            ))}
          </dl>
        </div>
      </div>
      <div className="legal">
        <span>© {new Date().getFullYear()} B42 Restaurant Ltd</span>
        <span>Prix en roupies mauriciennes (Rs)</span>
      </div>
    </footer>
  )
}

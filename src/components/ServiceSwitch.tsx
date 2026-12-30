import type { Service } from '../menu'

const OPTIONS: { value: Service; label: string; icon: string }[] = [
  {
    value: 'lunch',
    label: 'Lunch',
    icon: 'M10 6.2a3.8 3.8 0 1 0 0 7.6 3.8 3.8 0 0 0 0-7.6M10 1.5v1.6M10 16.9v1.6M1.5 10h1.6M16.9 10h1.6M4 4l1.1 1.1M14.9 14.9 16 16M4 16l1.1-1.1M14.9 5.1 16 4',
  },
  { value: 'dinner', label: 'Dinner', icon: 'M16.8 12.1A7.2 7.2 0 0 1 7.9 3.2a7.2 7.2 0 1 0 8.9 8.9Z' },
]

/** Stays at the top of the menu and swaps between the lunch and dinner menus. */
export function ServiceSwitch({ value, onChange }: { value: Service; onChange: (value: Service) => void }) {
  return (
    <fieldset className="switch" lang="en">
      <legend>Choose the lunch or dinner menu</legend>
      <div>
        {OPTIONS.map((option) => (
          <label key={option.value}>
            <input type="radio" name="service" checked={value === option.value} onChange={() => onChange(option.value)} />
            <span>
              <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d={option.icon} />
              </svg>
              {option.label}
            </span>
          </label>
        ))}
      </div>
    </fieldset>
  )
}

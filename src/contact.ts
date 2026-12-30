import restaurant from './data/restaurant.json'

export const mapUrl = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(`B42 ${restaurant.address}`)}`
export const telUrl = `tel:+${restaurant.phone.replace(/\D/g, '')}`

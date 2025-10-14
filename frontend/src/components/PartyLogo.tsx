import { useState } from 'react'

interface PartyLogoProps {
  name: string
  color: string
  logoUrl: string
  size?: 'sm' | 'md' | 'lg'
  className?: string
}

export const PartyLogo = ({ name, color, logoUrl, size = 'md', className = '' }: PartyLogoProps) => {
  const [imageError, setImageError] = useState(false)
  const [imageLoaded, setImageLoaded] = useState(false)

  // Size mappings
  const sizeClasses = {
    sm: 'w-14 h-14 text-lg',
    md: 'w-20 h-20 text-2xl',
    lg: 'w-24 h-24 text-3xl'
  }

  const roundingClasses = {
    sm: 'rounded-xl',
    md: 'rounded-2xl',
    lg: 'rounded-3xl'
  }

  // Get first two letters as fallback
  const initials = name.substring(0, 2).toUpperCase()

  // Handle image load
  const handleImageLoad = () => {
    console.log(`Logo loaded for ${name}: ${logoUrl}`)
    setImageLoaded(true)
  }

  // Handle image error
  const handleImageError = () => {
    console.log(`Logo failed to load for ${name}: ${logoUrl}`)
    setImageError(true)
  }

  return (
    <div className={`relative ${sizeClasses[size]} ${className}`}>
      {/* Background colored square (always visible) */}
      <div
        className={`absolute inset-0 ${roundingClasses[size]} flex items-center justify-center text-white font-bold shadow-sm transition-opacity duration-200`}
        style={{
          backgroundColor: color,
          opacity: imageLoaded && !imageError ? 0 : 1
        }}
      >
        {initials}
      </div>

      {/* Logo image (loaded on top if available) */}
      {!imageError && (
        <img
          src={logoUrl}
          alt={`${name} logo`}
          className={`absolute inset-0 w-full h-full object-contain p-2 ${roundingClasses[size]} transition-opacity duration-200`}
          style={{
            opacity: imageLoaded ? 1 : 0,
            backgroundColor: imageLoaded ? 'white' : 'transparent'
          }}
          onLoad={handleImageLoad}
          onError={handleImageError}
        />
      )}
    </div>
  )
}

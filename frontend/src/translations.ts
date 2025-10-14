import { type Language } from './context/LanguageContext'

export const translations = {
  nl: {
    // Header
    headerSubtitle: 'Jouw gids voor de Tweede Kamerverkiezingen',
    navParties: 'Partijen',
    navAbout: 'Over',

    // Main page
    electionBadge: 'Tweede Kamerverkiezingen 2025',
    mainTitle: 'Ontdek de Visie van',
    mainTitleHighlight: 'Politieke Partijen',
    mainDescription: 'Elke partij heeft een unieke kijk op hoe Nederland er nu uitziet en waar we naartoe moeten. Ontdek hun verhaal en vind de partij die bij jouw visie past.',
    featureAnonymous: 'Volledig anoniem',
    featureIndependent: 'Onafhankelijk platform',
    featureCurrent: 'Actuele informatie',

    // Loading
    loadingTitle: 'Laden van partijen...',
    loadingSubtitle: 'Een moment geduld terwijl we de partijinformatie ophalen',

    // Error
    errorTitle: 'Er is een fout opgetreden',
    errorRetry: 'Opnieuw proberen',

    // Footer
    footerMadeBy: 'Gemaakt door',

    // Party Card
    cardCurrentVision: 'Hoe zij Nederland zien',
    cardFutureVision: 'Hun visie voor de toekomst',
    cardPolicies: 'kernstandpunten',
    cardReadMore: 'Lees meer →',

    // Party Modal
    modalSubtitle: 'Nederlandse politieke partij',
    modalCurrentVision: 'Hoe zij Nederland nu zien',
    modalFutureVision: 'Hun visie voor Nederland',
    modalKeyPolicies: 'Kernstandpunten',
    modalMoreInfo: 'Meer informatie op hun officiële website',
    modalClose: 'Sluiten',
    modalVisitWebsite: 'Bezoek website'
  },
  en: {
    // Header
    headerSubtitle: 'Your guide for the House of Representatives elections',
    navParties: 'Parties',
    navAbout: 'About',

    // Main page
    electionBadge: 'House of Representatives Elections 2025',
    mainTitle: 'Discover the Vision of',
    mainTitleHighlight: 'Political Parties',
    mainDescription: 'Each party has a unique view on how the Netherlands looks now and where we should go. Discover their story and find the party that matches your vision.',
    featureAnonymous: 'Fully anonymous',
    featureIndependent: 'Independent platform',
    featureCurrent: 'Current information',

    // Loading
    loadingTitle: 'Loading parties...',
    loadingSubtitle: 'Please wait while we fetch the party information',

    // Error
    errorTitle: 'An error occurred',
    errorRetry: 'Try again',

    // Footer
    footerMadeBy: 'Made by',

    // Party Card
    cardCurrentVision: 'How they see the Netherlands',
    cardFutureVision: 'Their vision for the future',
    cardPolicies: 'key policies',
    cardReadMore: 'Read more →',

    // Party Modal
    modalSubtitle: 'Dutch political party',
    modalCurrentVision: 'How they see the Netherlands now',
    modalFutureVision: 'Their vision for the Netherlands',
    modalKeyPolicies: 'Key Policies',
    modalMoreInfo: 'More information on their official website',
    modalClose: 'Close',
    modalVisitWebsite: 'Visit website'
  }
}

export const useTranslations = (language: Language) => {
  return translations[language]
}

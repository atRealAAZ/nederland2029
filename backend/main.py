# ruff: noqa: E501
import json
import os
from typing import List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="Nederland 2025 API",
    description="API for Dutch election decision app",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000", 
        "http://localhost:5173", 
        "https://*.vercel.app",   
        "https://nederland2025.app",
        "https://www.nederland2025.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Party(BaseModel):
    id: int
    name: str
    color: str
    logo_url: str
    current_vision: str
    future_vision: str
    key_policies: List[str]
    website_url: str


PARTIES_2025 = [
    Party(
        id=1,
        name="PVV",
        color="#F39200",
        logo_url="/logos/pvv.jpeg",
        current_vision=(
            "Volgens het partijprogramma ziet de Partij voor de Vrijheid (PVV) Nederland als een land dat momenteel onder druk staat door omvangrijke immigratie- en asielinstromen, vermeende islamisering en toenemende onveiligheid in wijken. "
            "De PVV stelt dat Nederland één van de dichtstbevolkte landen van Europa is en dat de bevolkingsgroei de laatste decennia vrijwel uitsluitend door immigratie plaatsvindt. Het programma verwijst naar cijfers en voorbeelden: sinds 2010 zou bijna een half miljoen asielzoekers zijn toegekomen en de opvang van asielzoekers (inclusief Oekraïners) zou honderden miljoenen tot miljarden kosten. Volgens de partij leidt dit tot overlast en criminaliteit bij azc’s, druk op de openbare orde en spanning in stadsdelen. De PVV noemt daarnaast problematische integratie, meertaligheid in bepaalde buurten en zichtbare islamitische culturele kenmerken als signalen dat de Nederlandse identiteit en vrijheden onder druk staan; het programma spreekt expliciet over islamisering als een existentiële bedreiging en verwijst naar een breed ongenoegen bij delen van de bevolking. Economisch en sociaal ziet de PVV Nederland als een rijk land dat volgens het programma verkeerde prioriteiten stelt: veel geld zou naar asielopvang, internationale hulp, EU-bijdragen en klimaatbeleid gaan, waardoor de koopkracht, betaalbaarheid van wonen, energiekosten en zorg voor hardwerkende Nederlanders zouden lijden. Andere thema’s die volgens het programma problematisch zijn: een tekort aan betaalbare woningen (genoemd wordt een schatting van circa 400.000), wachttijden en toegankelijkheid in de zorg, personeelstekorten in de zorg, en bestuurlijke en juridische belemmeringen voor woningbouw en handhaving. Kortom: het programma schetst een Nederland dat volgens de PVV onveiliger, minder beheersbaar en economisch scheefgeprioriteerd is door immigratie, bestuurlijk beleid en internationale verplichtingen."
        ),
        future_vision=(
            "Het PVV-programma schetst een toekomstbeeld van een Nederland waarin 'Nederlanders op 1' staan: een land met strikte migratie- en asielregels, sterke handhaving van orde en veiligheid, en prioriteit voor huisvesting en koopkracht van Nederlandse burgers. Centraal staat een onmiddellijk beleid om de asielinstroom te stoppen: grensweigering van asielzoekers, sluiting van asielzoekerscentra (azc’s), inzet van leger en technologie voor grensbewaking, stop op gezinshereniging en het afdwingen van een opt‑out in EU‑zaken rond asiel en immigratie. Het programma streeft naar massale uitzettingen van criminele vreemdelingen, het intrekken van tijdelijke verblijfsvergunningen (bijvoorbeeld voor grote groepen Syriërs) en beperkingen op dubbele nationaliteit en naturalisatie. Op veiligheid wil de PVV een 'zerotolerance'-aanpak: fors meer politie op straat (onder andere 10.000 extra agenten), strengere straffen, afschaffing van tbs voor bepaalde misdrijven, levenslange straffen daadwerkelijk levenslang en uitbreiding van gevangeniscapaciteit met sobere regimes en verplichte arbeid. Voor wonen wil de PVV een nationaal crisisplan: veel sneller bouwen (binnen- en buitenstedelijk), geen voorrang meer voor statushouders bij sociale huur, 10% verlaging van sociale huren en het behouden van hypotheekrenteaftrek. In de zorg wil de PVV het eigen risico afschaffen, tandartszorg in het basispakket opnemen, regionale ziekenhuizen beschermen en personeelstekorten aanpakken door minder bureaucratie, AI-ondersteuning en financiële prikkels voor meer werk. Financieel wil de partij middelen herverdelen van internationale uitgaven, klimaatprogramma’s en EU-betalingen naar Nederlandse prioriteiten. Het overall doel is een herwonnen controle over grenzen, veiligheid en publieke voorzieningen ten behoeve van Nederlandse inwoners."
        ),
        key_policies=[
        "Totale asielstop en sluiting van azc’s: grensweigering van asielzoekers, stop op gezinshereniging, inzet leger voor bewaking",
        "Strenge migratie- en naturalisatiepolitiek: uitzetting criminele vreemdelingen, beperking dubbele nationaliteit, remigratieregelingen",
        "Hardere veiligheidsaanpak: 10.000 extra politieagenten, strengere straffen, afschaffing TBS voor bepaalde zaken en uitbreiding gevangeniscapaciteit",
        "Huisvestingsprioriteit voor Nederlanders: geen voorrang voor statushouders, nationaal bouwcrisisplan, 10% verlaging sociale huren",
        "Zorg- en koopkrachtmaatregelen: afschaffing eigen risico, tandarts in basispakket, bescherming regionale ziekenhuizen en maatregelen tegen zorgfraude"
        ],
        website_url="https://www.pvv.nl"
    ),
    Party(
        id=2,
        name="GroenLinks-PvdA",
        color="#DC143C",
        logo_url="/logos/gl.png",
        current_vision="Nederland is te ongelijk geworden. Grote bedrijven en rijken profiteren, terwijl gewone mensen achteruitgaan. De klimaatcrisis vraagt urgente actie. Publieke voorzieningen worden wegbezuinigd.",
        future_vision="Een eerlijk Nederland waar iedereen mee telt. Sociale zekerheid, goede publieke voorzieningen, en een groene economie die werkt voor iedereen. Klimaatrechtvaardigheid en solidariteit.",
        key_policies=[
            "Hogere belastingen voor rijken en bedrijven",
            "Massale investeringen in groene energie",
            "Sterke publieke sector en sociale zekerheid",
            "Mensenrechten en internationale solidariteit",
            "Betaalbare woningen voor iedereen"
        ],
        website_url="https://www.groenlinks.nl"
    ),
    Party(
        id=3,
        name="VVD",
        color="#0A4D8C",
        logo_url="/logos/vvd.png",
        current_vision="Nederland staat er economisch goed voor, maar we moeten onze concurrentiepositie behouden. We zien kansen in innovatie en ondernemerschap, maar bureaucratie houdt ons tegen. Koopkracht moet beschermd worden.",
        future_vision="Een Nederland waar ondernemers vrijelijk kunnen innoveren, waar de overheid efficiënt werkt, en waar iedereen kansen krijgt om te groeien. Minder regels, meer ruimte voor initiatief.",
        key_policies=[
            "Lagere belastingen voor bedrijven en ondernemers",
            "Vermindering van bureaucratie en regelgeving",
            "Investeren in onderwijs en innovatie",
            "Sterke defensie en internationale samenwerking",
            "Effectieve immigratie- en integratiebeleid"
        ],
        website_url="https://www.vvd.nl"
    ),
    Party(
        id=4,
        name="NSC",
        color="#00A0A0",
        logo_url="/logos/nsc.svg",
        current_vision="Nederland heeft goede fundamenten maar de politiek is verdeeld en weinig daadkrachtig. We hebben bestuurlijke vernieuwing nodig om de grote uitdagingen aan te pakken.",
        future_vision="Een Nederland met een betrouwbare overheid die zich richt op de hoofdzaken: veiligheid, welvaart en welzijn. Pragmatisch bestuur zonder ideologische verdeeldheid.",
        key_policies=[
            "Bestuurlijke vernieuwing en effectief overheidsbeleid",
            "Beheersbare migratie en goede integratie",
            "Investeren in onderwijs en zorg",
            "Klimaatbeleid dat betaalbaar en realistisch is",
            "Versterken van de rechtsstaat"
        ],
        website_url="https://www.nieuwsociaalcontract.nl"
    ),
    Party(
        id=5,
        name="D66",
        color="#E7007E",
        logo_url="/logos/d66.png",
        current_vision="Nederland heeft veel kansen maar wordt geremd door verouderde structuren. We moeten moderner, democratischer en Europeeser worden. Ongelijkheid neemt toe.",
        future_vision="Een progressief, open Nederland dat voorop loopt in Europa. Meer directe democratie, gelijke kansen voor iedereen, en ambitieus klimaatbeleid. Innovatie en inclusiviteit.",
        key_policies=[
            "Democratische vernieuwing en referenda",
            "Ambitieus klimaat- en duurzaamheidsbeleid",
            "Investeren in onderwijs en wetenschap",
            "Pro-Europese koers en internationale samenwerking",
            "Gelijke rechten en kansen voor iedereen"
        ],
        website_url="https://www.d66.nl"
    ),
    Party(
        id=6,
        name="BBB",
        color="#89C442",
        logo_url="/logos/bbb.png",
        current_vision="Het platteland en de boeren worden over het hoofd gezien. Beleid wordt gemaakt in de Randstad zonder oog voor de gevolgen voor het landelijke gebied. Boeren worden onterecht weggezet als vervuilers.",
        future_vision="Een Nederland waar stad en platteland in balans zijn. Respect voor boeren en de agrarische sector. Beleid dat rekening houdt met alle regio's, niet alleen de grote steden.",
        key_policies=[
            "Beschermen van de agrarische sector",
            "Meer aandacht voor het platteland",
            "Realistische stikstofaanpak",
            "Burgers centraal in plaats van bureaucratie",
            "Betaalbare energie en mobiliteit"
        ],
        website_url="https://www.boerburgerbeweging.nl"
    ),
    Party(
        id=7,
        name="CDA",
        color="#00A74A",
        logo_url="/logos/cda.png",
        current_vision="Nederland heeft sterke fundamenten maar we moeten meer investeren in samenhang en solidariteit. Te veel individualisering bedreigt onze sociale cohesie. Gemeenschappen hebben versterking nodig.",
        future_vision="Een samenleving gebaseerd op christelijke waarden: naastenliefde, verantwoordelijkheid en rentmeesterschap. Sterke gemeenschappen en duurzame ontwikkeling voor toekomstige generaties.",
        key_policies=[
            "Investeren in gezin en gemeenschap",
            "Duurzame landbouw en klimaatbeleid",
            "Behoud van christelijke waarden in beleid",
            "Sterke sociale zekerheid met eigen verantwoordelijkheid",
            "Zorg voor kwetsbare groepen"
        ],
        website_url="https://www.cda.nl"
    ),
    Party(
        id=8,
        name="SP",
        color="#FF0000",
        logo_url="/logos/sp.avif",
        current_vision="Nederland wordt steeds ongelijker. Gewone mensen kunnen nauwelijks rondkomen terwijl rijken en bedrijven steeds rijker worden. De publieke sector wordt kapot bezuinigd.",
        future_vision="Een Nederland voor gewone mensen. Goede zorg, onderwijs en huizen voor iedereen. Bedrijven moeten bijdragen aan de samenleving in plaats van alleen winst maken.",
        key_policies=[
            "Hogere minimumloon en betere arbeidsrechten",
            "Nationalisatie van cruciale sectoren",
            "Stoppen met bezuinigingen op zorg en onderwijs",
            "Maximuminkomen en vermogensbelasting",
            "Betaalbare woningen voor iedereen"
        ],
        website_url="https://www.sp.nl"
    ),
    Party(
        id=9,
        name="DENK",
        color="#00A859",
        logo_url="/logos/denk.svg",
        current_vision="Nederland heeft een probleem met discriminatie en ongelijke behandeling. Migranten en minderheden worden achtergesteld. Er is te weinig aandacht voor diversiteit en inclusie.",
        future_vision="Een Nederland waar iedereen gelijke kansen krijgt, ongeacht afkomst. Een inclusieve samenleving die diversiteit omarmt en discriminatie actief bestrijdt.",
        key_policies=[
            "Bestrijding van discriminatie en racisme",
            "Gelijke kansen voor alle Nederlanders",
            "Erkenning van de multiculturele samenleving",
            "Investeren in achterstandswijken",
            "Internationale verbindingen en diplomatie"
        ],
        website_url="https://www.bewegingdenk.nl"
    ),
    Party(
        id=10,
        name="Partij voor de Dieren",
        color="#006C2B",
        logo_url="/logos/pvdd.svg",
        current_vision="Nederland behandelt dieren slecht en vernietigt de natuur voor korte termijn economische winst. De bio-industrie en intensieve landbouw veroorzaken enorme dierenleed en milieuproblemen.",
        future_vision="Een Nederland waar dieren, natuur en milieu centraal staan. Een plantaardige economie die duurzaam is voor mens, dier en planeet. Respect voor alle levende wezens.",
        key_policies=[
            "Dierenrechten in de Grondwet",
            "Stoppen met de bio-industrie",
            "Bescherming van natuur en biodiversiteit",
            "Transitie naar plantaardige economie",
            "Stoppen met dierproeven"
        ],
        website_url="https://www.partijvoordedieren.nl"
    ),
    Party(
        id=11,
        name="FVD",
        color="#722896",
        logo_url="/logos/fvd.jpeg",
        current_vision="Nederland wordt geregeerd door globalistische elites die de Nederlandse soevereiniteit ondermijnen. Corona-maatregelen hebben onze vrijheden aangetast. De EU dicteert ons beleid.",
        future_vision="Een vrij en soeverein Nederland waar burgers zelf kunnen beslissen. Directe democratie, nationale soevereiniteit en het behoud van Nederlandse waarden en tradities.",
        key_policies=[
            "Nederland uit de EU",
            "Directe democratie en referenda",
            "Behoud van Nederlandse soevereiniteit",
            "Stoppen met klimaatbeleid",
            "Geen lockdowns of verplichte vaccinaties"
        ],
        website_url="https://www.fvd.nl"
    ),
    Party(
        id=12,
        name="SGP",
        color="#0066CC",
        logo_url="/logos/sgp.jpg",
        current_vision="Nederland verliest zijn christelijke wortels en morele kompas. Seculiere ideologieën ondermijnen de Bijbelse normen en waarden die ons land groot hebben gemaakt. Familie en gezag staan onder druk.",
        future_vision="Een Nederland dat wordt geregeerd volgens Gods woord, waar Bijbelse normen en waarden leidend zijn. Respect voor gezag, sterke christelijke gezinnen en een samenleving gebaseerd op Gereformeerde beginselen.",
        key_policies=[
            "Handhaving van christelijke normen en waarden",
            "Bescherming van het gezin en huwelijk",
            "Zondag als rustdag beschermen",
            "Christelijk onderwijs en opvoeding",
            "Respect voor Gods schepping"
        ],
        website_url="https://www.sgp.nl"
    ),
    Party(
        id=13,
        name="ChristenUnie",
        color="#007CBA",
        logo_url="/logos/cu.png",
        current_vision="Nederland heeft veel goeds maar we verliezen onze morele kompas. Familie en gemeenschap staan onder druk. We moeten meer oog hebben voor kwetsbare mensen en toekomstige generaties.",
        future_vision="Een Nederland gebaseerd op Bijbelse waarden: rechtvaardigheid, rentmeesterschap en naastenliefde. Bescherming van het leven, sterke families en duurzame samenleving.",
        key_policies=[
            "Bescherming van het leven van wieg tot graf",
            "Sterke gezinnen en gemeenschappen",
            "Rentmeesterschap van de schepping",
            "Zorg voor de zwakkeren in de samenleving",
            "Eerlijk delen van welvaart"
        ],
        website_url="https://www.christenunie.nl"
    ),
    Party(
        id=14,
        name="Volt",
        color="#502379",
        logo_url="/logos/volt.png",
        current_vision="Nederland kampt met versnipperde politiek en korte termijn denken. We missen een Europese visie en ambitieuze plannen voor de toekomst. Oude partijen bieden geen antwoord op moderne uitdagingen.",
        future_vision="Een progressief Nederland dat voorop loopt in Europa. Ambitieus klimaatbeleid, digitale innovatie, Europese integratie en pragmatische oplossingen voor complexe problemen van de 21e eeuw.",
        key_policies=[
            "Europese federatie en integratie",
            "Ambitieus klimaat- en energiebeleid",
            "Digitalisering en innovatie",
            "Evidence-based beleid en lange termijn denken",
            "Gelijke kansen en inclusiviteit"
        ],
        website_url="https://www.volteuropa.org/nl"
    ),
    Party(
        id=15,
        name="JA21",
        color="#2E8B57",
        logo_url="/logos/ja21.svg",
        current_vision="Nederland heeft goede kanten maar wordt belemmerd door linkse ideologie en inefficiënte overheidsbestuur. We moeten terug naar gezond verstand en realisme in het beleid.",
        future_vision="Een Nederland gebaseerd op conservatief realisme: sterke rechtsstaat, effectief bestuur, behoud van tradities en waarden, en pragmatisch beleid zonder ideologische dogma's.",
        key_policies=[
            "Conservatief realisme in het beleid",
            "Effectieve immigratie en integratie",
            "Sterke rechtsstaat en veiligheid",
            "Realistische klimaataanpak",
            "Behoud van Nederlandse cultuur"
        ],
        website_url="https://www.ja21.nl"
    )
]


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Nederland 2029 API", "status": "running"}


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "healthy"}


def load_party_data_from_database(party_name: str, language: str = "nl") -> dict | None:
    """Load party data from database JSON file if it exists."""
    # Map party names to their JSON file names
    party_file_mapping = {
        "PVV": "pvv",
        "GroenLinks-PvdA": "gl",
        "VVD": "vvd",
        "NSC": "nsc",
        "D66": "d66",
        "BBB": "bbb",
        "CDA": "cda",
        "SP": "sp",
        "DENK": "denk",
        "Partij voor de Dieren": "pvdd",
        "FVD": "fvd",
        "SGP": "sgp",
        "ChristenUnie": "cu",
        "Volt": "volt",
        "JA21": "ja21"
    }

    database_dir = os.path.join(os.path.dirname(__file__), "database", language)
    file_name = party_file_mapping.get(party_name, party_name.lower())

    # Add language suffix for English files
    if language == "en":
        file_path = os.path.join(database_dir, f"{file_name}_summary_en.json")
    else:
        file_path = os.path.join(database_dir, f"{file_name}_summary.json")
    
    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                # The JSON structure is {"PARTY_NAME": {...}} or direct fields
                if isinstance(data, dict):
                    # Check if it has nested structure with party name as key
                    if len(data) == 1:
                        party_key = list(data.keys())[0]
                        # Check if the key matches the party in some way
                        if (party_key.upper() in party_name.upper() or 
                            party_name.upper() in party_key.upper() or
                            any(part.upper() in party_key.upper() for part in party_name.split("-")) or
                            party_key.upper() == "GL" and "GroenLinks" in party_name or
                            party_key.upper() == "PVDD" and "Partij voor de Dieren" in party_name or
                            party_key.upper() == "CU" and "ChristenUnie" in party_name):
                            return data[party_key]
                    # Check if it has direct fields
                    elif "current_vision" in data or "future_vision" in data:
                        return data
                return None
        except (json.JSONDecodeError, IndexError, KeyError):
            return None
    return None


def get_party_with_database_fallback(hardcoded_party: Party, language: str = "nl") -> Party:
    """Get party data from database file, fallback to hardcoded data."""
    database_data = load_party_data_from_database(hardcoded_party.name, language)

    if database_data:
        # Update party with database data while keeping other fields
        return Party(
            id=hardcoded_party.id,
            name=hardcoded_party.name,
            color=hardcoded_party.color,
            logo_url=hardcoded_party.logo_url,
            current_vision=database_data.get("current_vision", hardcoded_party.current_vision),
            future_vision=database_data.get("future_vision", hardcoded_party.future_vision),
            key_policies=database_data.get("key_policies", hardcoded_party.key_policies),
            website_url=hardcoded_party.website_url
        )

    return hardcoded_party


@app.get("/api/parties", response_model=List[Party])
async def get_parties(language: str = "nl") -> List[Party]:
    """Get all parties with database data when available, fallback to hardcoded data."""
    return [get_party_with_database_fallback(party, language) for party in PARTIES_2025]


@app.get("/api/parties/{party_id}", response_model=Party)
async def get_party(party_id: int, language: str = "nl") -> Party:
    """Get specific party with database data when available, fallback to hardcoded data."""
    hardcoded_party = next((p for p in PARTIES_2025 if p.id == party_id), None)
    if hardcoded_party is None:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Party not found")

    return get_party_with_database_fallback(hardcoded_party, language)
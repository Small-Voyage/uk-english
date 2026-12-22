"""The word lists: American spelling → British, lower case.

SPELLINGS holds words that have one British form whatever they mean.
CONTEXTUAL holds words whose British form depends on the sense or is another
word altogether; they are only used when asked for. Words that need an editor
in every case ("license", "practice", "tire", "check", "story", "draft") are
in neither.
"""


def _pairs(text: str) -> dict[str, str]:
    words = text.split()
    return dict(zip(words[::2], words[1::2], strict=True))


def _words(text: str) -> tuple[str, ...]:
    return tuple(text.split())


SPELLINGS: dict[str, str] = _pairs("""
    traveler traveller  travelers travellers  traveling travelling  traveled travelled
    canceled cancelled  canceling cancelling  labeled labelled  labeling labelling
    modeled modelled  modeling modelling  modeler modeller  modelers modellers
    fueled fuelled  fueling fuelling  refueled refuelled  refueling refuelling
    marveled marvelled  marveling marvelling  marvelous marvellous  marvelously marvellously
    snorkeled snorkelled  snorkeling snorkelling  snorkeler snorkeller  snorkelers snorkellers
    channeled channelled  channeling channelling  leveled levelled  leveling levelling
    signaled signalled  signaling signalling  totaled totalled  totaling totalling
    tunneled tunnelled  tunneling tunnelling  funneled funnelled  funneling funnelling
    counseled counselled  counseling counselling  counselor counsellor  counselors counsellors
    dialed dialled  dialing dialling  paneled panelled  paneling panelling
    pedaled pedalled  pedaling pedalling  quarreled quarrelled  quarreling quarrelling
    rivaled rivalled  rivaling rivalling  unrivaled unrivalled  equaled equalled  equaling equalling
    unraveled unravelled  unraveling unravelling  shoveled shovelled  shoveling shovelling
    chiseled chiselled  chiseling chiselling  jeweled jewelled  bejeweled bejewelled
    jeweler jeweller  jewelers jewellers  jewelry jewellery
    woolen woollen  woolens woollens  skillful skilful  skillfully skilfully
    willful wilful  willfully wilfully  fulfill fulfil  fulfills fulfils
    fulfillment fulfilment  enroll enrol  enrolls enrols  enrollment enrolment
    enrollments enrolments  installment instalment  installments instalments
    distill distil  distills distils  instill instil  instills instils

    color colour  colors colours  colored coloured  coloring colouring  colorful colourful
    colorfully colourfully  colorless colourless  discolored discoloured
    multicolored multicoloured  favorite favourite  favorites favourites
    favor favour  favors favours  favored favoured  favoring favouring
    favorable favourable  favorably favourably  favoritism favouritism
    flavor flavour  flavors flavours  flavored flavoured  flavoring flavouring
    flavorings flavourings  flavorful flavourful  flavorless flavourless
    harbor harbour  harbors harbours  harbored harboured  harboring harbouring
    harborside harbourside  harborfront harbourfront
    honor honour  honors honours  honored honoured  honoring honouring
    honorable honourable  honorably honourably  dishonor dishonour
    neighbor neighbour  neighbors neighbours  neighboring neighbouring
    neighborly neighbourly  neighborhood neighbourhood  neighborhoods neighbourhoods
    behavior behaviour  behaviors behaviours  behavioral behavioural
    misbehavior misbehaviour  labor labour  labors labours  labored laboured
    laboring labouring  laborer labourer  laborers labourers
    humor humour  rumor rumour  rumors rumours  rumored rumoured
    armor armour  armored armoured  armory armoury  splendor splendour
    savior saviour  saviors saviours  savor savour  savors savours  savored savoured
    savoring savouring  savory savoury  valor valour  vigor vigour
    endeavor endeavour  endeavors endeavours  odor odour  odors odours
    parlor parlour  parlors parlours  candor candour  clamor clamour  ardor ardour
    demeanor demeanour  fervor fervour  rancor rancour  glamor glamour
    vapor vapour  vapors vapours  tumor tumour  tumors tumours

    center centre  centers centres  centered centred  centering centring
    centerpiece centrepiece  centerpieces centrepieces  epicenter epicentre
    theater theatre  theaters theatres  amphitheater amphitheatre
    amphitheaters amphitheatres
    kilometer kilometre  kilometers kilometres  centimeter centimetre
    centimeters centimetres  millimeter millimetre  millimeters millimetres
    liter litre  liters litres  milliliter millilitre  milliliters millilitres
    fiber fibre  fibers fibres  somber sombre  meager meagre  luster lustre
    specter spectre  specters spectres  scepter sceptre  scepters sceptres
    saber sabre  sabers sabres  ocher ochre  caliber calibre
    maneuver manoeuvre  maneuvers manoeuvres  maneuvered manoeuvred
    maneuvering manoeuvring

    catalog catalogue  catalogs catalogues  cataloged catalogued  cataloging cataloguing
    travelog travelogue  travelogs travelogues
    defense defence  defenses defences  defenseless defenceless
    offense offence  offenses offences  pretense pretence  pretenses pretences

    archeology archaeology  archeological archaeological  archeologist archaeologist
    archeologists archaeologists  paleolithic palaeolithic  paleontology palaeontology
    esthetic aesthetic  esthetics aesthetics  anesthetic anaesthetic
    anesthesia anaesthesia  anemia anaemia  anemic anaemic  leukemia leukaemia
    hemorrhage haemorrhage  pediatric paediatric  pediatrician paediatrician
    orthopedic orthopaedic  gynecologist gynaecologist  diarrhea diarrhoea

    gray grey  grays greys  grayish greyish  cozy cosy  cozier cosier  coziest cosiest
    skeptic sceptic  skeptics sceptics  skeptical sceptical  skepticism scepticism
    aluminum aluminium  sulfur sulphur  sulfurous sulphurous
    toward towards  afterward afterwards
    plow plough  plows ploughs  plowed ploughed  plowing ploughing
    mold mould  molds moulds  molded moulded  molding moulding  moldings mouldings
    moldy mouldy  smolder smoulder  smoldering smouldering
    pajama pyjama  pajamas pyjamas  mustache moustache  mustaches moustaches
    artifact artefact  artifacts artefacts  airplane aeroplane  airplanes aeroplanes
    omelet omelette  omelets omelettes  donut doughnut  donuts doughnuts
    licorice liquorice  aging ageing
""")

CONTEXTUAL: dict[str, str] = _pairs("""
    program programme  programs programmes
    dialog dialogue  dialogs dialogues
    analog analogue
    vacation holiday  vacations holidays
""")

#: Stems of -ize/-ization words that become -ise/-isation. A whitelist,
#: because "size", "seize", "prize", "capsize" and names such as Rize and
#: Belize must stay as they are.
ISE_STEMS: tuple[str, ...] = _words("""
    actual agon alphabet american anonym antagon apolog author brutal bureaucrat
    capital caramel categor central character christian civil colon commercial
    computer conceptual contextual critic crystall custom decentral democrat
    demon digit digital dramat econom emphas energ epitom equal external familiar
    fantas fertil final formal fossil galvan general glamor global harmon hellen
    homogen hospital human hypnot hypothes ideal immobil immortal immun incentiv
    individual industrial initial internal international ion islam italic item
    jeopard legal legitim liberal local magnet marginal material maxim mechan memor
    mesmer minim mobil modern monet monopol moral motor national natural neutral
    normal optim organ ostrac ottoman oxid parallel patron penal personal plural
    polar polit popular pressur prior priorit privat public random rational real
    recogn regular revital revolution roman romantic sanit scandal scrutin secular
    sensual serial social special stabil standard steril stigmat styl subsid summar
    symbol sympath synchron synthes systemat tantal terror theor token trivial urban
    util vandal verbal victim visual vocal western
""")

#: -yze words: the British spelling has an s, never a z.
YSE_STEMS: tuple[str, ...] = (
    "anal", "breathal", "catal", "dial", "electrol", "hydrol", "paral", "psychoanal",
)

#: Names that keep their American spelling. Matched case-sensitively.
PROPER_NAMES: tuple[str, ...] = (
    "Ann Arbor", "Australian Labor Party", "Bar Harbor", "Boston Harbor", "Pearl Harbor",
    "Sag Harbor", "Center for Disease Control", "Centers for Disease Control",
    "Kennedy Center", "Kennedy Space Center", "Lincoln Center", "Rockefeller Center",
    "World Trade Center", "Conde Nast Traveler", "Condé Nast Traveler",
    "National Geographic Traveler", "Department of Defense", "Department of Labor",
    "Labor Day", "World Health Organization",
    "World Trade Organization",
)

"""Fill the content models with the text from the old site, plus draft texts.

Texts marked DRAFT below are suggestions Julie should rewrite in her own words in the admin.
"""

from django.db import migrations

SETTINGS = dict(
    hero_eyebrow="Psykolog i Vester Hassing · Nordjylland",
    hero_title="Et roligt rum til at finde fodfæste igen",
    hero_lead="Jeg tilbyder samtaleterapi, online terapi og parterapi til voksne – i naturskønne omgivelser 20 minutter fra Aalborg.",
    notice_text="Under 2 ugers ventetid for nye klienter",
    about_title="Hej, jeg hedder Julie",
    about_body=(
        "Jeg er uddannet psykolog fra Aalborg Universitet og har de første 10 år arbejdet med terapi og udredning "
        "af voksne i kommunalt regi. I 2023 åbnede jeg min egen praksis.\n\n"
        "Jeg arbejder integrativt med inspiration fra tilknytningsteori og emotionsfokuseret terapi, og trækker på "
        "ACT og medfølelsesfokuseret terapi. Jeg modtager løbende supervision og efteruddannelse.\n\n"
        "Privat er jeg født i 1987, gift, mor til to og bor på landet i Nordjylland."
    ),
    # DRAFT
    about_quote="Jeg tror på, at forandring starter i en tryg relation – hvor der er plads til hele dig, i dit eget tempo.",
    subsidy_text=(
        "Sygeforsikringen “danmark” giver ofte tilskud til psykologhjælp. Også pensions- og forsikringsselskaber "
        "eller din arbejdsgivers sundhedsordning kan dække – jeg kan fakturere direkte."
    ),
    payment_text="Typisk via MobilePay efter samtalen, eller efter aftale.",
    cancellation_text=(
        "Senest kl. 13 dagen før via sms, telefon eller mail. Ved for sent afbud eller udeblivelse betales fuld pris."
    ),
    phone="60 58 99 32",
    email="julierahbekpsykolog@gmail.com",
    phone_hours="",  # Julie to fill in
    street="Hækken 3",
    area="Vester Hassing",
    postcode="9310",
    city="Vodskov",
    cvr="44205122",
)

# DRAFT texts, written in the client's own language.
TOPICS = [
    ("Stress og belastning", "Du har længe kørt på reserverne. Søvnen er dårlig, tankerne kører, og det, der før var let, er blevet uoverskueligt."),
    ("Angst", "Bekymringer og uro fylder mere og mere. Måske undgår du situationer, fordi kroppen slår alarm."),
    ("Depression", "Glæden og energien er forsvundet, og alt føles tungt. Det kan være svært at se en vej ud af det."),
    ("Krise", "Noget uventet har ramt dig – et tab, en skilsmisse, en sygdom eller en anden stor forandring."),
    ("Selvværd", "Du er hård ved dig selv, tvivler på dit eget værd eller har svært ved at mærke, hvad du selv har brug for."),
    ("Livet med kronisk sygdom", "Sygdom fylder i hverdagen og forandrer, hvem du er, og hvad du kan. Det kan være svært at finde fodfæste i."),
    ("Pårørende", "Når en du holder af er fysisk eller psykisk syg, er det let at glemme sig selv. Også pårørende har brug for støtte."),
]

SERVICES = [
    ("Terapi", "Individuelle samtaler, hvor længden af forløbet tilpasses dine behov."),
    ("Online terapi", "Samtaler over video. Du får et link på mail efter booking."),
    ("Parterapi", "Samtaler for par, hvor begge ønsker at arbejde terapeutisk."),
    ("Undersøgelser", "Psykologiske undersøgelser af fx personlighed og ressourcer, primært arbejdsrelateret."),
]

PRICES = [
    ("Individuel terapi", "50 min", "1.100 kr."),
    ("Online terapi", "50 min", "1.100 kr."),
    ("Parterapi", "90 min", "1.700 kr."),
    ("Psykologiske undersøgelser", "", "Efter aftale"),
]

# DRAFT
STEPS = [
    ("Du tager kontakt", "Ring, skriv en sms eller send en mail. Du behøver ikke forklare det hele – et par ord er nok, så finder vi en tid."),
    ("Den første samtale", "Vi lærer hinanden at kende, og du fortæller om det, der fylder. Sammen finder vi ud af, hvad du gerne vil have hjælp til – og om det føles rigtigt for dig."),
    ("Forløbet", "Vi aftaler løbende, hvor ofte vi ses, og hvor mange samtaler der er brug for. Du bestemmer tempoet."),
]

# DRAFT
FAQS = [
    ("Skal jeg have en henvisning fra lægen?",
     "Nej. Du kan kontakte mig direkte. Bemærk dog, at jeg ikke kan modtage klienter med tilskud via sygesikringen – "
     "har du en henvisning med tilskud, kan du finde psykologer med offentligt tilskud på sundhed.dk."),
    ("Kan jeg få tilskud?",
     "Er du medlem af Sygeforsikringen “danmark”, kan du ofte få tilskud til psykologhjælp. Mange pensions- og "
     "forsikringsselskaber og arbejdsgivere har også sundhedsordninger, der dækker. Jeg kan fakturere direkte til dem."),
    ("Hvor mange samtaler skal jeg regne med?",
     "Det er forskelligt og afhænger af dig og det, du kommer med. Nogle har brug for få samtaler, andre for et længere forløb. "
     "Vi taler løbende om, hvad der giver mening for dig."),
    ("Har du tavshedspligt?",
     "Ja. Som autoriseret psykolog har jeg tavshedspligt. Den eneste undtagelse er min skærpede underretningspligt, "
     "hvis jeg vurderer, at nogen kan komme alvorligt til skade, eller hvis der er bekymring for et barns trivsel."),
    ("Skal jeg vælge online eller fysisk terapi?",
     "Begge dele virker. Mange foretrækker at mødes fysisk, men online terapi kan være en god løsning, hvis du har langt "
     "til klinikken, har en travl hverdag eller hellere vil tale hjemmefra."),
    ("Kan jeg tage min partner med?",
     "Ja. I parterapi kommer I begge, og det kræver, at I begge ønsker at arbejde med jeres forhold. "
     "Du er også velkommen til at tage din partner med til en enkelt samtale i dit eget forløb, hvis det giver mening."),
]


def add_content(apps, schema_editor):
    m = lambda name: apps.get_model("core", name)  # noqa: E731
    m("SiteSettings").objects.update_or_create(pk=1, defaults=SETTINGS)
    for i, (title, text) in enumerate(TOPICS):
        m("Topic").objects.create(order=i, title=title, text=text)
    for i, (title, text) in enumerate(SERVICES):
        m("Service").objects.create(order=i, title=title, text=text)
    for i, (name, duration, amount) in enumerate(PRICES):
        m("Price").objects.create(order=i, name=name, duration=duration, amount=amount)
    for i, (title, text) in enumerate(STEPS):
        m("Step").objects.create(order=i, title=title, text=text)
    for i, (q, a) in enumerate(FAQS):
        m("FAQ").objects.create(order=i, question=q, answer=a)


def remove_content(apps, schema_editor):
    for name in ["SiteSettings", "Topic", "Service", "Price", "Step", "FAQ"]:
        apps.get_model("core", name).objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("core", "0001_content_models")]
    operations = [migrations.RunPython(add_content, remove_content)]

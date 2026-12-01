// Hulmane-The-Saga — Complete Character Data
// All 28 State Heroes, 6 Regional Leaders, and Grand Council

window.HEROES = [
  // ============ SOUTH INDIA ============
  {
    id: "andhra-pradesh",
    state: "Andhra Pradesh",
    region: "south",
    hero: {
      name: "Krishnavenu",
      gender: "male",
      title: "The River's Son",
      epithet: "He Who Runs Like the Wind",
      age: 24
    },
    animal: {
      name: "Blackbuck",
      scientificName: "Antilope cervicapra",
      symbolism: "Speed, grace, vigilance"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Outran a wildfire at age 10 to warn his village" },
        { level: 2, name: "Foreleg", milestone: "Defeated three river pirates single-handedly" },
        { level: 3, name: "Half Body", milestone: "Won the River Crossing trial against 200 warriors" },
        { level: 4, name: "Full Body", milestone: "United the five Telugu clans under one banner" }
      ],
      currentLevel: 4
    },
    appearance: "Tall and lean with dark skin that gleams like polished river stone. His hair is tied back in a warrior's knot with indigo thread, a strand of freshwater pearls at his throat. He wears a battle-dhoti and angavastram of deep blue silk with golden Kalamkari borders, and his eyes reflect moonlight like the Krishna River at dusk.",
    personality: "Fiercely loyal and impossibly calm under pressure. He speaks rarely, but every word lands like an arrow. Known for reading terrain the way poets read verse — instinctively, completely. His flaw is a ruthless pragmatism that sometimes sacrifices individuals for the greater good.",
    fightingStyle: "Dual-wielding curved Urumi whip-swords, mimicking the blackbuck's zigzag evasion pattern. He never stands still in combat — opponents describe fighting him as trying to catch flowing water.",
    weapon: "Twin Urumi whip-swords named Vega and Tara",
    backstory: {
      timespan: "200 years",
      summary: "Born during the Great Drought when the Krishna River ran dry for the first time in living memory. His birth coincided with the river's miraculous return — the elders saw him as the river's human vessel. He grew up navigating the treacherous river trade routes, learning to read currents and people with equal skill. By 18, he controlled the most vital trade artery in the south.",
      familyDrama: "His grandmother Yamunai was once the most celebrated warrior in Andhra Pradesh, but Yamunai secretly sold river navigation maps to enemy kingdoms for gold. When the betrayal was discovered, the family was exiled. Krishnavenu spent his childhood in disgrace, driven by the need to restore his family's honor. He has never forgiven his grandmother, who still lives in exile.",
      origin: "The Krishnavenu clan has guarded the river crossings of the Krishna and Godavari for two centuries. They believe the river speaks to those pure enough to listen."
    },
    colors: { primary: "#44ff88", background: "#003a1a", text: "#aaffcc" }
  },
  {
    id: "telangana",
    state: "Telangana",
    region: "south",
    hero: {
      name: "Chittaranga",
      gender: "male",
      title: "The Spotted Blade",
      epithet: "Hunter of Shadows",
      age: 31
    },
    animal: {
      name: "Spotted Deer",
      scientificName: "Axis axis",
      symbolism: "Alertness, camouflage, beauty in danger"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Detected an assassination plot at age 14" },
        { level: 2, name: "Foreleg", milestone: "Survived the Deccan Labyrinth — a trial none had completed in 40 years" },
        { level: 3, name: "Half Body", milestone: "Dismantled a criminal network spanning three kingdoms" },
        { level: 4, name: "Full Body", milestone: "Defeated the previous champion in the Trial of a Hundred Eyes" }
      ],
      currentLevel: 4
    },
    appearance: "Medium height with a wiry, almost delicate build that belies terrifying speed. His skin bears natural freckling that mirrors his deer's spotted coat. He paints his face with white ash dots before battle. Wears light leather armor dyed in forest greens and browns.",
    personality: "Paranoid, perceptive, and devastatingly intelligent. Chittaranga trusts no one fully and maintains a network of informants across three kingdoms. Beneath the suspicion lies a deep loneliness — the cost of seeing threats everywhere is never seeing friends.",
    fightingStyle: "Uses a unique spotted-pattern fighting technique where he strikes from impossible angles, mimicking how spotted deer seemingly vanish into dappled forest light. Specializes in night combat.",
    weapon: "A pair of throwing discs called Chitra and Ranga — they return to his hands after striking",
    backstory: {
      timespan: "500 years",
      summary: "The Telangana hero lineage stretches back five centuries to when the Deccan Plateau was a lawless wasteland. Chittaranga was born in a fortress city built atop ancient ruins. He discovered, at age 12, that he could sense living things through vibrations in the ground — a gift from his spotted deer bond. He rose to power not through brute strength but through an unmatched intelligence network.",
      familyDrama: "His twin sister Chitralekha received an identical tattoo at birth — something thought impossible. The elders decreed only one could become champion. Rather than fight, Chitralekha vanished on the eve of the Trial. Chittaranga won by default but has spent years searching for her, haunted by guilt. Rumors say she now leads a shadow guild in the eastern kingdoms.",
      origin: "The Chittaranga bloodline are descended from the ancient Kakatiya scouts who could track anything across the rocky Deccan."
    },
    colors: { primary: "#44ff88", background: "#003a1a", text: "#aaffcc" }
  },
  {
    id: "tamil-nadu",
    state: "Tamil Nadu",
    region: "south",
    hero: {
      name: "Kurinjiselvan",
      gender: "male",
      title: "The Mountain Bloom",
      epithet: "He Who Flowers Once in Twelve Years",
      age: 28
    },
    animal: {
      name: "Nilgiri Tahr",
      scientificName: "Nilgiritragus hylocrius",
      symbolism: "Perseverance, sure-footedness, rare beauty"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Climbed the sheer face of Doddabetta Peak at age 9" },
        { level: 2, name: "Foreleg", milestone: "Saved an entire village from a landslide by reading the mountain's warnings" },
        { level: 3, name: "Half Body", milestone: "Defeated the Kongu champion in the cliffs above Kodaikanal" },
        { level: 4, name: "Full Body", milestone: "Survived the Kurinji Bloom Trial — 12 days alone on the highest peak" }
      ],
      currentLevel: 4
    },
    appearance: "Compact and muscular with calloused hands from a lifetime of climbing. His dark hair is cut short and practical. His skin is weathered bronze from mountain sun and wind. He wears armor fashioned from mountain goat hide, reinforced with Nilgiri iron, and carries himself with the quiet confidence of someone who has never fallen.",
    personality: "Patient as stone and twice as stubborn. Kurinjiselvan speaks in the Tamil of the hill tribes — poetic, precise, and laden with nature metaphors. He has an uncanny ability to wait for the perfect moment to act. His weakness is pride — he refuses help even when he desperately needs it.",
    fightingStyle: "Mountain combat specialist. Uses the terrain itself as a weapon — rockslides, narrow passes, high-ground advantage. Fights with a style that mimics the Nilgiri Tahr's ability to navigate impossibly steep surfaces.",
    weapon: "A crescent-bladed staff called Kurinji, named after the flower that blooms once every twelve years",
    backstory: {
      timespan: "1000 years",
      summary: "The Tamil mountains have produced warriors for a millennium. Kurinjiselvan was born during a rare bloom of the Kurinji flower — an event that occurs once every twelve years and covers the mountains in purple. The shamans declared him destined. He was raised by the hill tribes in complete isolation, learning the mountain's language before he learned human speech.",
      familyDrama: "His father was a lowland merchant who fell in love with a hill-tribe woman. The tribes considered the union forbidden — mountain blood should not mix with plains blood. When Kurinjiselvan was born, his father was banished. Kurinjiselvan has never met him, though he sends gifts every year through intermediaries. He always returns them unopened.",
      origin: "The Kurinji line traces back to the Sangam-era warriors who believed the mountains were sleeping gods, and their sacred Tahr were the gods' messengers."
    },
    colors: { primary: "#44ff88", background: "#003a1a", text: "#aaffcc" }
  },
  {
    id: "kerala",
    state: "Kerala",
    region: "south",
    hero: {
      name: "Parashurama",
      gender: "male",
      title: "The Axe Reborn",
      epithet: "He Who Reclaimed the Land from the Sea",
      age: 45
    },
    animal: {
      name: "Indian Elephant",
      scientificName: "Elephas maximus indicus",
      symbolism: "Wisdom, memory, unstoppable force"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Footpad", milestone: "Calmed a rampaging temple elephant at age 8 with only his voice" },
        { level: 2, name: "Foreleg", milestone: "Won the Vallam Kali warrior boat race — a trial combining naval and land combat" },
        { level: 3, name: "Half Body", milestone: "Repelled a sea invasion from the western waters" },
        { level: 4, name: "Full Body", milestone: "United the fractious Nair and Ezhava warrior clans" }
      ],
      currentLevel: 4
    },
    appearance: "Massive — nearly six and a half feet tall with shoulders like temple pillars. His skin is dark as teak wood, and he keeps a thick beard streaked with premature grey. He wears the traditional white mundu even in battle, though his is reinforced with chainmail. His arms bear the scars of decades of Kalaripayattu training.",
    personality: "The oldest and arguably wisest of the southern heroes. Parashurama speaks slowly and deliberately, each word weighed like gold on a merchant's scale. He believes in dharma above all else and judges himself more harshly than anyone. His flaw is an inflexibility that borders on stubbornness — he cannot bend, only break.",
    fightingStyle: "Master of Kalaripayattu — India's oldest martial art. Despite his size, he moves with elephantine grace. His fighting combines overwhelming force with precise pressure-point strikes. In battle, he enters a state the Keralites call 'Gaja-Trance' — channeling his elephant's memory of a thousand battles.",
    weapon: "A great axe called Parashu, said to be made from meteorite iron, passed down through forty generations",
    backstory: {
      timespan: "800 years",
      summary: "The Parashurama title is inherited, not personal — each generation's champion takes the name. The current bearer was born to a family of temple elephant keepers in Thrissur. He grew up sleeping beside elephants, learning their language of rumbles and touches. His rise was slow and steady, earning each tattoo stage through decades of patient service and sudden, explosive displays of power.",
      familyDrama: "His son Devadatta was expected to inherit the Parashurama title. But the boy showed no affinity for the elephant bond and instead fled to the sea, becoming a merchant sailor. The elder Parashurama carries the shame of a broken succession. He secretly trains three orphaned children, hoping one will prove worthy.",
      origin: "Kerala legend says the land itself was reclaimed from the ocean by the original Parashurama's axe throw. The lineage has guarded this reclaimed coast ever since."
    },
    colors: { primary: "#44ff88", background: "#003a1a", text: "#aaffcc" }
  },
  {
    id: "karnataka",
    state: "Karnataka",
    region: "south",
    hero: {
      name: "Tungabhadra",
      gender: "male",
      title: "The River King",
      epithet: "Father of the Southern Fortress",
      age: 35
    },
    animal: {
      name: "Indian Elephant",
      scientificName: "Elephas maximus indicus",
      symbolism: "Nurture, strength, community"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Footpad", milestone: "Led a herd of wild elephants away from a flooded village at age 11" },
        { level: 2, name: "Foreleg", milestone: "Built the Hampi defense wall — a feat of engineering and leadership" },
        { level: 3, name: "Half Body", milestone: "Won the Vijayanagara Tournament against warriors from all five southern kingdoms" },
        { level: 4, name: "Full Body", milestone: "Negotiated peace between warring Karnataka factions without a single battle" }
      ],
      currentLevel: 4
    },
    appearance: "Broad-shouldered and tall, with warm brown skin and kind eyes that harden to granite in battle. He wears gold in the Vijayanagara style — armlets, a heavy kanthi necklace, and the brocade kullayi cap. His battle armor is bronze-plated, shaped to echo an elephant's thick hide, and he keeps the kullayi on his head even into combat.",
    personality: "The most beloved of the southern heroes. Tungabhadra leads through love rather than fear — his warriors would die for him not because he commands it, but because he would die for them first. He is a master strategist who prefers building to destroying. His flaw is that he trusts too deeply, and has been betrayed more than once.",
    fightingStyle: "Fights like an elephant charges — slow to anger, but when he moves, nothing stops him. Uses a combination of wrestling and weapon combat. He can read the battlefield the way elephants read the earth — through vibrations, sensing movement before he sees it.",
    weapon: "A war mace called Gajadanda — the Elephant's Trunk — topped with a bronze elephant head",
    backstory: {
      timespan: "600 years",
      summary: "Born on the banks of the Tungabhadra River during a rare alignment of planets that the astrologers called 'The Elephant's Eye.' He was raised in the ruins of the Vijayanagara Empire, playing among fallen pillars and broken statues of gods. His defining moment came when his expedition team tracked the cunning king cobras of the Western Ghats deep into the forest — the snakes kept disappearing into the earth. They discovered a hidden tunnel system leading to a massive ancient temple, buried for centuries and guarded by colonies of serpents. Inside, they found inscriptions in a forgotten script and two artifacts — one bearing a serpent sigil of devastating power. The temple had been deliberately buried by an ancient civilization to hide it from a monster kingdom that sought its golden treasures. Tungabhadra's discovery of this lost temple — and his decision to protect it rather than plunder it — earned him the full-body mark.",
      familyDrama: "His mother was the previous champion who died defending the kingdom from a western invasion. Tungabhadra was only seven. He was raised by his mother's elephant companion — literally growing up in the herd. When he finally returned to human society at fifteen, he understood elephants better than people. The underground temple discovery complicated everything — a monster faction emerged seeking the artifacts, and Tungabhadra had to fight a war both above ground and below, protecting the buried temple while keeping its secrets from those who would weaponize them.",
      origin: "The Tungabhadra line claims descent from the builders of the original Vijayanagara Empire — not the kings, but the architects and engineers who raised the city from nothing. The discovery of the buried temple suggests their ancestors knew of this hidden place and built Vijayanagara as a decoy to draw attention away from the real treasure beneath the Western Ghats."
    },
    extendedStory: {
      title: "The Buried Temple of the Western Ghats",
      chapters: [
        "In the thick forests of the Western Ghats, where sunlight barely penetrates the canopy, Tungabhadra's scouts reported something strange — the great king cobras were vanishing. Not dying, not migrating. Vanishing. One by one, the largest snakes in the forest were slithering toward a specific point and disappearing into the earth.",
        "He assembled a team of trackers and descended into the forest. For days they followed the snake trails, cameras mounted on their equipment. Each time they found a snake, it would lead them deeper before vanishing at the same spot — a barely visible fissure in the rock at the base of an ancient tree.",
        "They dug. What they found was not a burrow but a tunnel — ancient, carved with precision, descending at a gentle angle into darkness. The air that rose from it was warm and carried the scent of sandalwood, impossibly, from deep underground.",
        "The experts went in first. After hours of descent, the tunnel opened into a vast cavern — and there, preserved in perfect darkness for centuries, stood a temple of breathtaking beauty. Its walls were covered in gold leaf. Its pillars were carved with scenes from an unknown mythology. And every surface crawled with snakes — hundreds of them, the guardians of this buried sanctuary.",
        "Two artifacts were found at the temple's heart. One was a stone tablet bearing a serpent sigil of immense power — it hummed when touched, and the snakes grew agitated in its presence. The other was a broken inscription that told the temple's story: a great civilization had built it, a monster kingdom had come to destroy them and seize its power, and in their final hour, the people had buried everything — temple, treasures, knowledge — and set the snakes to guard it forever.",
        "Tungabhadra made the decision that defined him: he sealed the tunnel. The artifacts were too dangerous, the knowledge too powerful. He stationed his most trusted warriors at the entrance, disguised as forest rangers, and let the snakes continue their eternal vigil. The monster kingdom's descendants still search for the temple. They will never find it."
      ]
    },
    colors: { primary: "#44ff88", background: "#003a1a", text: "#aaffcc" }
  },

  // ============ WEST INDIA ============
  {
    id: "maharashtra",
    state: "Maharashtra",
    region: "west",
    hero: {
      name: "Shivagati",
      gender: "male",
      title: "The Mountain Dancer",
      epithet: "Fortress of the Western Ghats",
      age: 27
    },
    animal: {
      name: "Indian Giant Squirrel",
      scientificName: "Ratufa indica",
      symbolism: "Agility, resourcefulness, vibrant energy"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Pawprint", milestone: "Scaled the walls of Raigad Fort at age 7 without ropes" },
        { level: 2, name: "Foreleg", milestone: "Infiltrated and dismantled a smuggling ring operating through the Western Ghats" },
        { level: 3, name: "Half Body", milestone: "Won the Mountain Chase — a 72-hour pursuit across 40 hill forts" },
        { level: 4, name: "Full Body", milestone: "Liberated the Sahyadri Pass from a decade-long occupation" }
      ],
      currentLevel: 4
    },
    appearance: "Small and compact with explosive energy coiled in every muscle. His hair is a wild cascade of dark curls streaked with the russet-orange of the giant squirrel. He wears light, flexible armor dyed in the malabar squirrel's distinctive tri-color — maroon, orange, and cream. His face is sharp-featured with mischievous eyes.",
    personality: "Irrepressible, chaotic, and brilliant. Shivagati treats fortress walls like jungle canopy — obstacles to leap over, not barriers. He laughs in combat and sings while climbing. Beneath the chaos is a fierce tactical mind that sees paths others miss. His flaw is recklessness — he acts before thinking and trusts his reflexes to save him.",
    fightingStyle: "Extreme vertical combat. He fights in three dimensions — running up walls, leaping between pillars, swinging from ropes. His style mirrors the giant squirrel's arboreal acrobatics. Opponents find it nearly impossible to land a hit on someone who is never where he was a moment ago.",
    weapon: "A pair of climbing hooks called Vanara (Monkeys) that double as slashing weapons",
    backstory: {
      timespan: "350 years",
      summary: "Born in a tiny village clinging to the side of a cliff in the Western Ghats. The village had no roads — every journey required climbing. Shivagati could climb before he could walk. He discovered the giant squirrel colonies that lived in the upper canopy and spent years among them, learning their impossible acrobatics. When bandits attacked his village, he used the canopy itself as a battlefield.",
      familyDrama: "His elder brother Ranveer was the expected champion — stronger, bigger, a traditional warrior. When Shivagati's tattoo grew faster than his, it shattered him. He left Maharashtra and now serves as a mercenary in the northern kingdoms, nursing a bitter rivalry. They have not spoken in five years, but family spies report he is gathering power.",
      origin: "The Shivagati clan are the traditional fort-keepers of Maharashtra — they maintain and defend the network of hill forts that are the kingdom's true strength."
    },
    colors: { primary: "#ff8c00", background: "#3a1a00", text: "#ffd580" }
  },
  {
    id: "gujarat",
    state: "Gujarat",
    region: "west",
    hero: {
      name: "Simhavikrama",
      gender: "male",
      title: "The Lion's Roar",
      epithet: "Uncrowned King of the West",
      age: 38
    },
    animal: {
      name: "Asiatic Lion",
      scientificName: "Panthera leo persica",
      symbolism: "Sovereignty, courage, dominance"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Pawprint", milestone: "Faced down a charging lion at age 9 without flinching" },
        { level: 2, name: "Foreleg", milestone: "Conquered the Salt March Trial — 240 miles across the Rann of Kutch" },
        { level: 3, name: "Half Body", milestone: "Defeated the champions of three neighboring kingdoms in a single day" },
        { level: 4, name: "Full Body", milestone: "Broke the siege of Junagadh with a force outnumbered ten to one" }
      ],
      currentLevel: 4
    },
    appearance: "Powerfully built with a golden-brown complexion and a magnificent mane of hair that he refuses to cut — it falls past his shoulders like a lion's ruff. A thick beard frames a jaw that looks carved from sandstone. He wears burnished gold armor over traditional Gujarati garments and carries himself with the absolute authority of a born predator.",
    personality: "Charismatic, commanding, and dangerously ambitious. Simhavikrama believes he is destined to rule not just Gujarat but all of western India. He is generous to his allies and merciless to his enemies. He inspires fanatical loyalty but rules through strength, not love. His flaw is an ego that blinds him to his own cruelty.",
    fightingStyle: "Overwhelming frontal assault. Like a lion, he does not dodge or evade — he simply overpowers. His fighting is raw, brutal, and terrifyingly direct. He roars in combat, and the sound carries his lion-bond's power — lesser warriors have been known to freeze in terror.",
    weapon: "A massive broadsword called Simhagarjana — the Lion's Roar — too heavy for most warriors to even lift",
    backstory: {
      timespan: "400 years",
      summary: "Born into the royal family of the Gir Forest protectorate, Simhavikrama grew up knowing he was destined for power. He was raised alongside lion cubs, sharing their kills and sleeping in their dens. His father was the previous champion — a gentle, wise ruler. Simhavikrama is nothing like his father. He seized power at 22 after winning the Trial of Kings through sheer physical dominance.",
      familyDrama: "His younger brother Mrugendra challenged him for the throne, believing Simhavikrama's authoritarian rule betrayed their father's peaceful legacy. The brothers fought in the Arena of Gir. Simhavikrama won but refused to deliver the killing blow. Mrugendra now leads a resistance movement within Gujarat, calling his brother a tyrant. The kingdom is secretly divided.",
      origin: "The Simhavikrama dynasty claims to have been anointed by the last wild Asiatic lion that roamed beyond the Gir Forest, four centuries ago."
    },
    colors: { primary: "#ff8c00", background: "#3a1a00", text: "#ffd580" }
  },
  {
    id: "goa",
    state: "Goa",
    region: "west",
    hero: {
      name: "Sagaradeva",
      gender: "male",
      title: "The Ocean's Chosen",
      epithet: "Admiral of the Arabian Tides",
      age: 33
    },
    animal: {
      name: "Gaur",
      scientificName: "Bos gaurus",
      symbolism: "Endurance, coastal strength, quiet power"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Survived a monsoon shipwreck at age 6 by clinging to driftwood for two days" },
        { level: 2, name: "Foreleg", milestone: "Mapped the treacherous underwater caves of the Goan coast" },
        { level: 3, name: "Half Body", milestone: "Defeated a fleet of sea raiders with three fishing boats and clever tactics" },
        { level: 4, name: "Full Body", milestone: "Established the Coastal Treaty that united Goa's warring seafaring clans" }
      ],
      currentLevel: 4
    },
    appearance: "Sun-darkened skin weathered by salt spray, with laugh lines deeper than his battle scars. Built like a gaur — stocky, immensely strong, with thick forearms from years of rowing and rigging. He wears loose sailor's garments over light armor and keeps his hair tied in a sailor's knot. A gold earring in his left ear marks him as a storm-survivor.",
    personality: "Easy-going on the surface, with a deep current of ruthless competence beneath. Sagaradeva is the hero everyone underestimates — until they see him in his element. He is fiercely protective of Goa's small but strategic kingdom. His flaw is a love of drink and revelry that occasionally compromises his judgment.",
    fightingStyle: "Naval combat specialist. On a ship's deck, he is unbeatable — using the vessel's motion, ropes, masts, and the sea itself as weapons. On land he fights like a gaur: head down, unstoppable momentum, trampling defenses through sheer mass.",
    weapon: "A naval cutlass called Samudra and a weighted chain called Lahara (The Wave)",
    backstory: {
      timespan: "150 years",
      summary: "Goa's warrior lineage is younger than most — it began when Portuguese colonizers were expelled by a coalition of local fishermen and forest tribes. Sagaradeva's family led that rebellion. He was born on a fishing boat during a storm and has never truly been comfortable on solid ground. The sea is his true home, and his gaur bond manifests not in forest strength but in the unstoppable power of ocean currents.",
      familyDrama: "His wife Mandovi was the daughter of a rival clan chief. Their marriage was meant to seal peace between the clans. It worked — until Mandovi discovered Sagaradeva had traded away her father's ancestral fishing rights in a political deal. She now captains her own fleet and refuses to sail in the same waters as her husband.",
      origin: "The Sagaradeva line are the Ocean-Born — those whose families have never lived more than a mile from the sea."
    },
    colors: { primary: "#ff8c00", background: "#3a1a00", text: "#ffd580" }
  },
  {
    id: "rajasthan",
    state: "Rajasthan",
    region: "west",
    hero: {
      name: "Mrigatrishnu",
      gender: "male",
      title: "The Desert Mirage",
      epithet: "He Who Cannot Be Caught",
      age: 26
    },
    animal: {
      name: "Chinkara",
      scientificName: "Gazella bennettii",
      symbolism: "Survival, illusion, desert wisdom"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Survived three days alone in the Thar Desert at age 8 after a sandstorm separated him from his caravan" },
        { level: 2, name: "Foreleg", milestone: "Tricked a warlord into surrendering by making him believe his own fortress was besieged" },
        { level: 3, name: "Half Body", milestone: "Won the Mirage Tournament without fighting a single opponent — all surrendered or disqualified themselves" },
        { level: 4, name: "Full Body", milestone: "Ended a water war between desert kingdoms through an elaborate deception that made both sides believe they had won" }
      ],
      currentLevel: 4
    },
    appearance: "Slender and elusive, with sand-colored skin that seems to shimmer in heat. His eyes are the amber-gold of desert dusk. He wears a flowing saffron angarkha that shifts color in different light — an ancestral fabric technique. His face is often hidden behind the tail of his vermillion safa, and even his allies are unsure what he truly looks like, as he employs body doubles.",
    personality: "Mrigatrishnu is a trickster-hero. He won every advancement not through strength but through intelligence, deception, and psychological warfare. He finds brute force distasteful and considers direct combat a failure of imagination. His flaw is a growing disconnection from reality — he has worn so many masks that he is losing track of who he truly is.",
    fightingStyle: "Deception-based combat. Smoke bombs, mirrors, decoys, misdirection. He fights like a mirage — you see him where he isn't, and by the time you realize, the knife is already at your throat. In the rare moments he fights directly, he uses the chinkara's explosive speed to strike and vanish.",
    weapon: "A mirrored dagger called Maru-Maya (Desert Illusion) and a pouch of alchemical smoke powders",
    backstory: {
      timespan: "700 years",
      summary: "The Mrigatrishnu line began with a spy, not a warrior. Seven centuries ago, a desert nomad woman infiltrated an invading army by disguising herself as a camp follower and fed intelligence to the Rajasthani defense. The family has served as the kingdom's intelligence arm ever since. The current Mrigatrishnu was identified as a prodigy of deception at age five, when he convinced his entire village that a sandstorm was coming — there was no storm, but the village's evacuation revealed a nest of scorpions that would have killed dozens.",
      familyDrama: "He was raised by his aunt after his parents were killed by a rival spy network. The aunt trained him mercilessly — but Mrigatrishnu recently discovered that his aunt orchestrated his parents' deaths to gain control of the family's spy network. He is now engaged in a shadow war with the woman who raised him.",
      origin: "The Desert Mirage clan are nomads who follow the chinkara herds across the Thar, living in the spaces between kingdoms where no one thinks to look."
    },
    colors: { primary: "#ff8c00", background: "#3a1a00", text: "#ffd580" }
  },

  // ============ EAST INDIA ============
  {
    id: "west-bengal",
    state: "West Bengal",
    region: "east",
    hero: {
      name: "Sundarvak",
      gender: "male",
      title: "The Sundarban's Voice",
      epithet: "Whisperer of Tides",
      age: 29
    },
    animal: {
      name: "Fishing Cat",
      scientificName: "Prionailurus viverrinus",
      symbolism: "Patience, adaptability, silent lethality"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Pawprint", milestone: "Navigated the Sundarban mangroves alone during a cyclone at age 10" },
        { level: 2, name: "Foreleg", milestone: "Tracked and captured a man-eating tiger that had terrorized the delta for a year" },
        { level: 3, name: "Half Body", milestone: "Negotiated a truce between the river pirates and the mangrove villages" },
        { level: 4, name: "Full Body", milestone: "Saved the entire Sundarban ecosystem from a planned industrial poisoning" }
      ],
      currentLevel: 4
    },
    appearance: "Wiry and compact with skin tanned to a warm brown by sun and salt water. His hair is cropped close and functional. His eyes are a startling green — a rare trait in his family line said to come from the fishing cat's bond. He wears practical clothing adapted for water and mud, with waterproof boots and a hooded mangrove-fiber cloak.",
    personality: "Quiet, observant, and extraordinarily patient. Sundarvak can sit motionless for hours waiting for the right moment — like the fishing cat watching the water's surface. He is the de facto diplomat of the eastern heroes because he listens more than he speaks. His flaw is emotional detachment; he sometimes treats people like chess pieces.",
    fightingStyle: "Ambush and water combat. He fights best in swamps, rivers, and coastal environments. Like the fishing cat, he can strike from water with explosive speed. He uses the tide and terrain to trap opponents and prefers ending fights before they begin through superior positioning.",
    weapon: "A retractable spear-net combination called Jal-Jaal (Water Web)",
    backstory: {
      timespan: "300 years",
      summary: "Born on a houseboat in the deepest part of the Sundarbans, where the mangrove roots are so thick that sunlight never reaches the water. His family are the traditional guardians of the mangrove ecosystem. He was the smallest child in his village but showed an uncanny ability to communicate with the mangrove wildlife from infancy.",
      familyDrama: "His mother chose the mangroves over her children, disappearing into the deepest swamps to commune with the fishing cats and never returning. Sundarvak was raised by his grandmother, who warned him that the bond with the animal could consume you if you let it. Sundarvak feels the pull of the wild growing stronger each year and fears he will follow his mother's path.",
      origin: "The Sundarvak clan are the Mangrove Keepers — amphibious people who live between land and water, belonging fully to neither."
    },
    colors: { primary: "#44aaff", background: "#001a3a", text: "#aaddff" }
  },
  {
    id: "odisha",
    state: "Odisha",
    region: "east",
    hero: {
      name: "Jagannatha",
      gender: "male",
      title: "The Wheel Keeper",
      epithet: "He Who Moves the Unmovable",
      age: 32
    },
    animal: {
      name: "Sambar Deer",
      scientificName: "Rusa unicolor",
      symbolism: "Endurance, vigilance, sacred grace"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Pulled the ceremonial chariot wheel free when it stuck during the great festival at age 12" },
        { level: 2, name: "Foreleg", milestone: "Defended the temple of Konark from grave robbers for a month without sleep" },
        { level: 3, name: "Half Body", milestone: "Won the Rath Yatra Trial — pulling a war chariot solo across the kingdom" },
        { level: 4, name: "Full Body", milestone: "United the Odia coastal and hill tribes by building a road connecting their territories" }
      ],
      currentLevel: 4
    },
    appearance: "Tall and powerfully built with the endurance of an ox. His skin is a deep brown, and he wears his hair oiled and tied in a topknot in the Odia style. He favors the traditional Sambalpuri ikat dhoti even in combat, its geometric patterns serving as a form of identity. His hands are rough from years of masonry and construction.",
    personality: "A builder, not a destroyer. Jagannatha believes true strength is measured by what you create, not what you tear down. He is deeply spiritual, drawing strength from Odisha's temple traditions. He is stubbornly non-violent by preference, but when pushed, his fury is legendary. His flaw is a tendency to take on too much — he cannot delegate because he believes no one else will do the work properly.",
    fightingStyle: "Uses his immense physical endurance to outlast opponents. He doesn't need to be the fastest or strongest — he simply never stops. Like the sambar deer, he can run for days without rest. In direct combat, he uses a spinning fighting style inspired by the turning of chariot wheels.",
    weapon: "A massive wheel-shaped chakram called Ratha — sharp enough to cut stone",
    backstory: {
      timespan: "500 years",
      summary: "Born into the family that maintains the great chariots of Puri. His ancestors built the Sun Temple at Konark. He was raised with stone dust in his lungs and a hammer in his hand. He sees the world as something to be built and improved, and his trials were all feats of construction and endurance rather than destruction.",
      familyDrama: "His twin daughters, born three years ago, both show signs of the tattoo — but neither is a sambar-bond. One shows elephant markers, the other a peacock. The elders say this means the kingdom is splitting. Jagannatha refuses to believe it but cannot explain the anomaly. It keeps him up at night.",
      origin: "The Jagannatha line are the Chariot Builders — they believe that the universe itself is a wheel, and their duty is to keep it turning."
    },
    colors: { primary: "#44aaff", background: "#001a3a", text: "#aaddff" }
  },
  {
    id: "bihar",
    state: "Bihar",
    region: "east",
    hero: {
      name: "Vajramukha",
      gender: "male",
      title: "The Diamond Fist",
      epithet: "The Thunderbolt of the Plains",
      age: 40
    },
    animal: {
      name: "Gaur",
      scientificName: "Bos gaurus",
      symbolism: "Raw power, stubbornness, unstoppable charge"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Knocked down a stone wall with his bare hands at age 13 during a rage" },
        { level: 2, name: "Foreleg", milestone: "Fought off twenty bandits in the Magadh plains alone" },
        { level: 3, name: "Half Body", milestone: "Won the Iron Tournament — 50 consecutive fights without rest" },
        { level: 4, name: "Full Body", milestone: "Crushed a would-be invasion by personally holding the Pataliputra Bridge for three days" }
      ],
      currentLevel: 4
    },
    appearance: "A mountain of muscle. Short, barely five foot seven, but built like a fortress. His neck is as wide as his head, and his arms could bend iron bars. His dark skin is covered in a latticework of scars from hundreds of fights. He shaves his head and keeps a thick, waxed mustache. His eyes are surprisingly gentle when he is not in combat.",
    personality: "A contradiction. In battle, Vajramukha is a berserker — a force of nature that cannot be reasoned with. Outside of battle, he is quiet, thoughtful, and deeply devoted to his family. He writes poetry in Magahi dialect and tends a garden. His flaw is an uncontrollable rage that his gaur bond amplifies — once triggered, he cannot distinguish friend from foe.",
    fightingStyle: "Pure physical dominance. No technique, no finesse — just overwhelming, gaur-like power. He charges headfirst into the thickest part of any battle and simply destroys everything in his path. His skin has thickened from his gaur bond to the point where blades struggle to cut him.",
    weapon: "Iron gauntlets called Vajra (Thunderbolt) that amplify the force of his punches",
    backstory: {
      timespan: "250 years",
      summary: "Born into a family of Magadh wrestlers who have competed in the ancient akhara tradition for generations. His father was champion before him, and his grandfather before that. But Vajramukha's power exceeded all of them — dangerously so. His first rage episode at age 13 destroyed half the family home. He has spent his life trying to control a force that seems determined to consume him.",
      familyDrama: "During a battle rage, Vajramukha accidentally injured his own wife, Prabhavati. She survived but lost the use of her left arm. She has forgiven him. He has not forgiven himself. He now wears iron bands on his wrists — not as weapons, but as reminders of the damage unchecked power can cause.",
      origin: "The Vajramukha bloodline traces back to the wrestlers of ancient Magadha, who trained in the same akhara where the Buddha once debated monks."
    },
    colors: { primary: "#44aaff", background: "#001a3a", text: "#aaddff" }
  },
  {
    id: "jharkhand",
    state: "Jharkhand",
    region: "east",
    hero: {
      name: "Vanajara",
      gender: "male",
      title: "The Jungle Strider",
      epithet: "Ghost of the Chotanagpur Plateau",
      age: 22
    },
    animal: {
      name: "Indian Elephant",
      scientificName: "Elephas maximus indicus",
      symbolism: "Memory, tribal wisdom, connection to earth"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Footpad", milestone: "Communed with a wild elephant herd at age 7 — they accepted him as one of their own" },
        { level: 2, name: "Foreleg", milestone: "Stopped illegal mining operations by leading elephant herds to blockade the mines" },
        { level: 3, name: "Half Body", milestone: "Won the Forest Trial — navigating the Dalma Wildlife Sanctuary blindfolded for a week" },
        { level: 4, name: "Full Body", milestone: "United the Santal, Munda, and Ho tribes under one forest covenant" }
      ],
      currentLevel: 4
    },
    appearance: "The youngest State Hero in all of Bharata. Lean and tall with the fluid grace of someone raised in the forest. His dark skin is painted with tribal markings in white clay. He wears minimal clothing — just a dhoti and tribal ornaments of silver and bone. His feet are permanently bare and calloused hard as leather.",
    personality: "Wild and intuitive. Vanajara thinks in the language of the forest — he reads wind, tracks, and animal behavior the way others read books. He is distrustful of cities and politics. Despite his youth, he carries an ancient wisdom inherited from tribal elders. His flaw is naivety about the political world beyond the forest.",
    fightingStyle: "Forest guerrilla warfare. He uses the jungle itself as a weapon — stampedes, swarms, pit traps, vine snares. In direct combat, he fights with the weight and patience of an elephant, waiting for the perfect moment to deliver a single devastating blow.",
    weapon: "A tribal bow called Vanavriksha (Forest Tree) — enormous, carved from a single piece of sal wood",
    backstory: {
      timespan: "100 years",
      summary: "Born into the Munda tribe during the Night of the Elephant Moon — when the full moon silhouettes wild elephants on the Dalma Hills. His tribe practices the oldest form of elephant-human bond in India, predating the formal Tattoo Covenant. He was raised more by elephants than humans, learning their migration routes, their mourning rituals, their complex family structures.",
      familyDrama: "His father was a tribal chief who was killed by poachers when Vanajara was five. The boy swore vengeance and spent years hunting the poaching networks that operate on the Jharkhand-Odisha border. He found and eliminated every member of the ring except the leader, who turned out to be his father's own brother — his uncle. The uncle is now in hiding.",
      origin: "The Munda people believe they were the first humans the elephants chose to bond with, long before the Tattoo Covenant formalized the connection."
    },
    colors: { primary: "#44aaff", background: "#001a3a", text: "#aaddff" }
  },

  // ============ NORTH INDIA ============
  {
    id: "uttar-pradesh",
    state: "Uttar Pradesh",
    region: "north",
    hero: {
      name: "Gangaputra",
      gender: "male",
      title: "The Ganga's Son",
      epithet: "Keeper of the Sacred Current",
      age: 36
    },
    animal: {
      name: "Barasingha",
      scientificName: "Rucervus duvaucelii",
      symbolism: "Nobility, regal bearing, twelve-pointed crown"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Survived the Ganga's Wrath — a ritual immersion during peak flood season at age 10" },
        { level: 2, name: "Foreleg", milestone: "Mediated the Great Farmer's Dispute that threatened civil war across the Gangetic plain" },
        { level: 3, name: "Half Body", milestone: "Won the Tournament of Twelve Crowns — defeating champions from all UP districts" },
        { level: 4, name: "Full Body", milestone: "Turned back an invasion from the north by rallying every village along the Ganga" }
      ],
      currentLevel: 4
    },
    appearance: "Regal and tall with an aristocratic bearing. His skin is the warm brown of river clay. He wears elaborate Lucknawi garments — embroidered kurtas and a turban adorned with twelve golden antler-points mirroring the barasingha's crown. His beard is meticulously groomed, and he carries himself with the awareness that millions are watching.",
    personality: "Political, calculating, and deeply aware of his responsibility. Gangaputra rules the most populous kingdom in Bharata and bears that weight visibly. He is a master diplomat who can smile at his enemies while planning their downfall. His flaw is a messiah complex — he believes only he can save his people, and this isolation is slowly breaking him.",
    fightingStyle: "Ceremonial combat master. His fighting is as much performance as violence — each move choreographed to inspire his watching armies. He wields his antlered spear in sweeping, crown-like arcs. Like the barasingha, he fights to display dominance rather than kill — but when cornered, the twelve points find their mark.",
    weapon: "A twelve-pointed spear called Dwadash-Mukut (Twelve Crowns)",
    backstory: {
      timespan: "800 years",
      summary: "The Gangaputra lineage is the oldest continuous champion dynasty in northern India. Born on the banks of the Ganga in Varanasi during a solar eclipse, the priests declared him either a savior or a destroyer — the prophecy was unclear. He was trained in every art — combat, statecraft, philosophy, music — to be the perfect ruler.",
      familyDrama: "His mother was a powerful politician who groomed him for leadership from infancy, denying him a childhood. His father was a simple priest who wanted his son to find inner peace. The parents' war over his soul continues — his mother pushes him toward the Hulmane-The-Saga throne, his father begs him to renounce power. He loves both and can satisfy neither.",
      origin: "The Gangaputra claim their ancestor was found floating in the Ganga as an infant, raised by the river itself — mirroring the Mahabharata's Bhishma."
    },
    colors: { primary: "#ff66cc", background: "#3a0030", text: "#ffccee" }
  },
  {
    id: "uttarakhand",
    state: "Uttarakhand",
    region: "north",
    hero: {
      name: "Kasturinatha",
      gender: "male",
      title: "The Musk Bearer",
      epithet: "Scent of the Himalayas",
      age: 23
    },
    animal: {
      name: "Alpine Musk Deer",
      scientificName: "Moschus chrysogaster",
      symbolism: "Elusive beauty, mountain mystery, hidden treasure"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Found a lost expedition in a blizzard by following musk deer trails at age 11" },
        { level: 2, name: "Foreleg", milestone: "Dismantled a poaching ring that was hunting musk deer to extinction" },
        { level: 3, name: "Half Body", milestone: "Crossed the Nanda Devi sanctuary solo during the dead of winter" },
        { level: 4, name: "Full Body", milestone: "Negotiated the Mountain Treaty between warring hill clans using a lost sacred text he discovered in an ice cave" }
      ],
      currentLevel: 4
    },
    appearance: "Small and lithe with the ethereal beauty of a snow-covered peak at dawn. His skin is pale olive, flushed pink from mountain winds. His eyes are dark and enormous in a fine-boned face. He wears layers of Garhwali wool in deep purples and whites, and always carries a small pouch of mountain herbs whose scent precedes him.",
    personality: "Mysterious and elusive. Kasturinatha appears and disappears like mist on the mountains. He speaks in riddles and parables drawn from mountain folklore. Despite his youth, he possesses wisdom that seems beyond his years — some say the musk deer bond gives him access to the mountain's ancient memory. His flaw is isolation — he finds human company exhausting and disappears for months at a time.",
    fightingStyle: "Evasion and environmental mastery. He never fights where he can be seen. In mountain terrain, he is practically invisible — using snow, fog, and altitude to exhaust and disorient opponents. His musk deer bond gives him supernatural agility on ice and rock.",
    weapon: "A thin, curved mountain knife called Kasturi-Khanjar and a blowpipe with tranquilizing darts",
    backstory: {
      timespan: "200 years",
      summary: "Born in a tiny village above the tree line, accessible only three months of the year. His people are the last true mountain hermits — they do not trade, do not fight, and do not descend unless the mountains demand it. Kasturinatha broke with tradition when he sensed (through his deer bond) that something terrible was approaching from beyond the sky.",
      familyDrama: "He is the last of his family line. His parents and siblings were killed in an avalanche when he was fourteen. He survived only because the musk deer herd led him to a cave moments before the snow wall hit. He carries survivor's guilt and a conviction that he was saved for a specific purpose he has not yet discovered.",
      origin: "His ancestors were the original Himalayan hermits who chose the mountains over civilization two centuries ago, believing that closeness to the peaks brought closeness to the gods."
    },
    colors: { primary: "#ff66cc", background: "#3a0030", text: "#ffccee" }
  },
  {
    id: "himachal-pradesh",
    state: "Himachal Pradesh",
    region: "north",
    hero: {
      name: "Himavan",
      gender: "male",
      title: "The Snow Ghost",
      epithet: "Hunter of the Upper Peaks",
      age: 30
    },
    animal: {
      name: "Snow Leopard",
      scientificName: "Panthera uncia",
      symbolism: "Stealth, independence, apex predation"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Pawprint", milestone: "Tracked a snow leopard for 30 days across the Spiti Valley at age 12" },
        { level: 2, name: "Foreleg", milestone: "Eliminated a rogue warrior who had been terrorizing mountain villages for a decade" },
        { level: 3, name: "Half Body", milestone: "Won the Ghost Hunt — the only person to ever 'catch' the reigning champion in a high-altitude pursuit game" },
        { level: 4, name: "Full Body", milestone: "Single-handedly held the Rohtang Pass against an army by using avalanches as weapons" }
      ],
      currentLevel: 4
    },
    appearance: "Athletic and lean with powerful legs built for mountain terrain. His skin is fair with a wind-burned rosiness. His grey-green eyes seem to reflect the snow. He wears a grey-white spotted cloak made from mountain goat wool that mirrors the snow leopard's coat, and moves with a predator's fluid silence.",
    personality: "Solitary, fierce, and completely self-reliant. Himavan needs no one and makes sure everyone knows it. He is the most dangerous single combatant among the northern heroes — surgical, silent, and lethal. His flaw is his inability to work with others; he sees collaboration as weakness.",
    fightingStyle: "The perfect assassin. He strikes from above, from shadow, from silence — and his targets rarely see him before the end. In mountain terrain, he is virtually undetectable. Like the snow leopard, he uses elevation, surprise, and a single devastating pounce.",
    weapon: "A pair of hooked climbing daggers called Himshool (Ice Thorns) that can cut through frozen rope and armor alike",
    backstory: {
      timespan: "500 years",
      summary: "Born during a blizzard in a cave high above Manali. His mother died in childbirth, and his father raised him alone in the wilderness, teaching him to survive where survival should be impossible. He made his first kill (a rabid wolf threatening their camp) at age seven. The snow leopard that bonded with him appeared the same night and has been his only constant companion since.",
      familyDrama: "His father, once the greatest mountaineer in Himachal Pradesh, suffered frostbite that cost him both feet. He now lives in a valley village and begs his son to descend from the peaks before the cold claims him too. Himavan visits him once a year, in spring, and they argue about the same thing every time.",
      origin: "The Himavan title is not inherited — it is earned by whoever can survive a full year alone above 15,000 feet. Only four people have done it in five centuries."
    },
    colors: { primary: "#ff66cc", background: "#3a0030", text: "#ffccee" }
  },
  {
    id: "punjab",
    state: "Punjab",
    region: "north",
    hero: {
      name: "Panchanada",
      gender: "male",
      title: "The Five Rivers' Son",
      epithet: "The Unbreakable",
      age: 34
    },
    animal: {
      name: "Blackbuck",
      scientificName: "Antilope cervicapra",
      symbolism: "Speed, honor, warrior pride"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Won the Junior Gatka tournament at age 9 against fighters twice his age" },
        { level: 2, name: "Foreleg", milestone: "Defended the Golden Fields from raiders during three consecutive harvest seasons" },
        { level: 3, name: "Half Body", milestone: "Won the Panj Darya Race — a 500-mile sprint along all five rivers of Punjab" },
        { level: 4, name: "Full Body", milestone: "Rallied the five river clans to repel a massive northern invasion" }
      ],
      currentLevel: 4
    },
    appearance: "Tall, powerfully built, with a magnificent turban and full beard. His skin is wheat-brown and his eyes burn with intensity. He wears traditional Punjabi warrior garments — a blue chola and a chakram-studded turban. His physical presence fills any room he enters.",
    personality: "Loud, brave, generous, and fiercely honorable. Panchanada embodies the warrior-poet tradition of Punjab. He fights with joy, sings before battle, and treats enemies with respect. He is incapable of deception — his honesty is both his greatest strength and his greatest vulnerability.",
    fightingStyle: "Gatka martial arts combined with the blackbuck's explosive sprinting. He charges with a war cry that echoes across the plains and fights with spinning, whirling techniques that make his weapons blur into a wall of steel.",
    weapon: "A traditional Sikh chakram called Panchnad and a curved sword called Kirpan-e-Bravery",
    backstory: {
      timespan: "300 years",
      summary: "Born to a family of farmers who doubled as warriors — the backbone of Punjabi culture. He grew up racing blackbucks across the golden wheat fields, developing the speed that would make him legendary. His family's motto is 'Feed a hundred, fight a thousand,' and he has lived by it since he could hold a sword.",
      familyDrama: "His youngest son was born without a tattoo mark — the first child in the Panchanada line in three centuries to be mark-less. The kingdom whispers that the family's bond is weakening. Panchanada refuses to address it publicly but privately is devastated, wondering if his unworthiness has cursed his child.",
      origin: "Named after the five rivers of Punjab, the Panchanada line claims to carry a drop of water from each river in their blood."
    },
    colors: { primary: "#ff66cc", background: "#3a0030", text: "#ffccee" }
  },
  {
    id: "haryana",
    state: "Haryana",
    region: "north",
    hero: {
      name: "Kurukshetrapala",
      gender: "male",
      title: "The Sacred Field Warrior",
      epithet: "Born Where Legends Fell",
      age: 25
    },
    animal: {
      name: "Blackbuck",
      scientificName: "Antilope cervicapra",
      symbolism: "Ancestral glory, sacred ground, rebirth"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Discovered an ancient battlefield relic at age 8 that pulsed with his tattoo" },
        { level: 2, name: "Foreleg", milestone: "Won the Kurukshetra Memorial Tournament — fighting on the actual ancient battlefield" },
        { level: 3, name: "Half Body", milestone: "Decoded ancestral warrior techniques from cave paintings in the Aravalli foothills" },
        { level: 4, name: "Full Body", milestone: "Defeated all five northern champions in a single night to claim the Field" }
      ],
      currentLevel: 4
    },
    appearance: "Athletic and muscular with the build of an Olympic wrestler. His dark skin glows with an inner fire. He crops his hair short and practical. He wears earth-toned armor that incorporates fragments of ancient metal found on the Kurukshetra battlefield — he believes they carry ancestral power.",
    personality: "Intense, focused, and haunted by history. Kurukshetrapala believes the spirits of the ancient Mahabharata warriors whisper to him from the battlefield. He is obsessed with being worthy of the ground he was born on. His flaw is an overwhelming sense of destiny that makes him take insane risks.",
    fightingStyle: "Ancient Bharata combat revival — he has reconstructed fighting techniques described in the Mahabharata and adapted them to real combat. He fights with the weight of history behind every blow. His blackbuck bond gives him preternatural dodging reflexes.",
    weapon: "An ancient iron mace called Bhumi-Garjana (Earth's Thunder) recovered from the Kurukshetra soil",
    backstory: {
      timespan: "1000 years",
      summary: "Born literally on the Kurukshetra battlefield during a thunderstorm. Lightning struck the field as he entered the world. The elders said the ancient warriors were saluting a new champion. He grew up digging in the soil, finding arrowheads and chariot fragments, and became convinced that the great war's energy still lived in the earth.",
      familyDrama: "His family is divided between those who revere the Mahabharata legacy and those who want to move beyond it. His father thinks he is dangerously obsessed with the past. His grandmother encourages him, believing that the past holds the key to surviving the coming cosmic threat.",
      origin: "Born on the actual Kurukshetra field, his family has maintained the battlefield as sacred ground for a millennium."
    },
    colors: { primary: "#ff66cc", background: "#3a0030", text: "#ffccee" }
  },

  // ============ NORTHEAST INDIA ============
  {
    id: "assam",
    state: "Assam",
    region: "northeast",
    hero: {
      name: "Kamalavarna",
      gender: "male",
      title: "The Lotus Shield",
      epithet: "Horn of the Brahmaputra",
      age: 34
    },
    animal: {
      name: "Indian One-horned Rhinoceros",
      scientificName: "Rhinoceros unicornis",
      symbolism: "Invincibility, ancient power, armored grace"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Footprint", milestone: "Stopped a rhinoceros charge by standing his ground at age 9 — the animal bowed" },
        { level: 2, name: "Foreleg", milestone: "Repelled a river invasion by armoring boats with rhinoceros-hide techniques" },
        { level: 3, name: "Half Body", milestone: "Won the Kaziranga Gauntlet — a brutal obstacle course through rhino territory" },
        { level: 4, name: "Full Body", milestone: "United the fractious Assamese hill and valley peoples under one shield" }
      ],
      currentLevel: 4
    },
    appearance: "Tall and solidly built with skin the color of lotus petals — a soft brown with pinkish undertones that gave his family name. His face is broad and kind, with the strength of the Brahmaputra Valley in his features. He wears layered armor inspired by rhino hide — overlapping plates that deflect blades. A single lotus is always tucked into the fold of his gold-bordered chador.",
    personality: "Immovable. Once Kamalavarna takes a position — physical or philosophical — nothing in the world can shift him. He is the northeastern heroes' anchor, the one they rally behind when everything else is falling apart. He is warm but rarely emotional. His flaw is a refusal to retreat, ever, even when retreat is the wisest option.",
    fightingStyle: "The ultimate defender. His fighting is entirely defensive, wearing opponents down until they exhaust themselves against his impenetrable guard. Like the rhinoceros, he can absorb incredible punishment and then deliver a single, devastating counterattack.",
    weapon: "A tower shield called Kavach (Armor) made of layered steel and leather, and a short rhino-horn shaped mace",
    backstory: {
      timespan: "400 years",
      summary: "Born in the marshlands of Kaziranga, where the one-horned rhinoceros outnumber humans. His family are the traditional rhinoceros guardians — not warriors but protectors. He became a warrior by necessity when poachers began slaughtering rhinos for their horns. His rage transformed him from a gentle guardian into an armored fury. But his true power came from the training — years spent alongside a rhinoceros he named Vajrakavacha (Diamond Armor). He learned to charge like the rhino, stop like the rhino, feel the earth's vibrations through his bare feet. He slept beside the animal in the grasslands, ate the same wild herbs, and by the fifth year, they moved as one being. When Vajrakavacha was wounded by poachers, Kamalavarna went berserk — his tattoo flared to half-body in a single night, and he destroyed the entire poaching camp alone.",
      familyDrama: "His eldest daughter Padmini has chosen to become a scholar rather than a warrior, enraging the traditional faction of their clan who expect continuity. Kamalavarna supports his daughter's choice but it has cost his political alliances. The clan elders threaten to name a different family as rhinoceros guardians. Meanwhile, a rival from China's border seeks to capture the last great rhinos for an underground fighting ring, forcing Kamalavarna into a shadow war that tests every skill he learned from Vajrakavacha.",
      origin: "The Kamalavarna clan takes its name from the lotus fields of Assam and has guarded the one-horned rhinoceros since the days of the Ahom kingdom."
    },
    extendedStory: {
      title: "The Rhino Knight of Kaziranga",
      chapters: [
        "Kamalavarna was three years old when he first touched a rhinoceros. His mother had carried him into the tall elephant grass of Kaziranga, and there, standing like a grey boulder in the golden sea, was a bull rhino named Vajrakavacha by the guardians. The child reached out his tiny hand and placed it on the animal's armored flank. The rhinoceros, who had gored three poachers and charged a jeep that same year, lowered his massive head and breathed warm air across the boy's face. The bond was instant.",
        "His training began at age six — not in a dojo or an arena, but in the wild grasslands. He ran barefoot alongside the rhino herd during their dawn migrations. He learned to read the earth through his feet — vibrations told him where every animal within a mile was standing. He practiced standing motionless for hours, like a rhino at rest, learning the patience that would become his greatest weapon.",
        "At twelve, he began the combat training. Not with weapons — with the rhino itself. He would charge at Vajrakavacha and try to redirect the bull's momentum. Fail, and two tons of muscle would send him flying. Over years of broken bones and bruised pride, he learned to turn unstoppable force into redirected energy. His shield technique was born not from a master's teaching but from a rhinoceros's charge.",
        "The twist came when he was twenty. A transnational poaching syndicate, armed with military weapons, descended on Kaziranga. They killed seven rhinos in a single night. Vajrakavacha took a bullet that lodged near his spine. As Kamalavarna cradled the bull's massive head, feeling its labored breathing, something broke inside him — and something else awakened. His tattoo, which had been at Stage Two, erupted. By dawn, it covered half his body.",
        "What followed was legendary. Kamalavarna, half-mad with grief and power, tracked the poachers across three states. He fought like no one had ever seen — he WAS the rhinoceros. He charged through walls. Bullets bounced off his shield like they bounced off rhino hide. He dismantled the entire syndicate in seven days, earning the name 'The Lotus Shield' — beautiful and armored.",
        "Vajrakavacha survived. He walks with a limp now, and silver scars line his flank. He and Kamalavarna still patrol Kaziranga together every dawn, a warrior and his bonded beast, their footsteps synchronized, their breathing matched, two beings who became one through years of sweat, blood, and a love deeper than human language can express."
      ]
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "arunachal-pradesh",
    state: "Arunachal Pradesh",
    region: "northeast",
    hero: {
      name: "Udayagiri",
      gender: "male",
      title: "The Dawn Walker",
      epithet: "First to See the Sun",
      age: 28
    },
    animal: {
      name: "Gayal",
      scientificName: "Bos frontalis",
      symbolism: "Dawn, domesticated strength, bridge between wild and civilized"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Climbed to the easternmost peak to greet the first sunrise at age 10" },
        { level: 2, name: "Foreleg", milestone: "Opened a mountain pass thought permanently sealed by landslides" },
        { level: 3, name: "Half Body", milestone: "Won the Dawn Race — running east to west across the state between sunrise and sunset" },
        { level: 4, name: "Full Body", milestone: "Negotiated peace between 26 tribal groups who had been feuding for centuries" }
      ],
      currentLevel: 4
    },
    appearance: "Lean and tall with distinctly East Asian features reflecting Arunachal's cultural heritage. His skin is a warm amber. He wears traditional tribal garb — a red and black woven cloak, bone ornaments, and a headdress adorned with hornbill feathers. His smile is said to be as warming as the dawn he is named for.",
    personality: "An eternal optimist in a world of cynics. Udayagiri genuinely believes in the goodness of people and the possibility of peace. This makes him either the wisest or the most foolish hero in Bharata, depending on whom you ask. His flaw is a naive faith that talking can solve anything — some threats only understand force.",
    fightingStyle: "Uses the gayal's combination of domestic strength and wild instinct. He is strongest in the early morning hours and weakest at night — his dawn bond is literal. He fights with flowing, circular movements that redirect opponents' energy rather than meeting force with force.",
    weapon: "A dawn-forged spear called Uday (Sunrise) — its metal glows faintly orange, said to carry trapped sunlight",
    backstory: {
      timespan: "300 years",
      summary: "Arunachal Pradesh is where the sun first touches India each morning. Udayagiri was born at the exact moment of dawn on the winter solstice. His tribe believes he carries the sun's first light in his blood. He was raised by the Nyishi tribe, learning to navigate the state's impossibly steep terrain and dense forests.",
      familyDrama: "His older sister was kidnapped by human traffickers when they were children. He spent five years searching and eventually found her — but she had built a new life in a distant land and did not want to return. The reunion was bittersweet, and Udayagiri learned that rescue doesn't always look the way you imagine.",
      origin: "The Udayagiri clan are the Dawn Watchers — they maintain the easternmost outposts of India and are traditionally the first to see any threat approaching from the east."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "manipur",
    state: "Manipur",
    region: "northeast",
    hero: {
      name: "Moirangthem",
      gender: "male",
      title: "The Dancing Warrior",
      epithet: "Grace of the Floating Meadow",
      age: 26
    },
    animal: {
      name: "Sangai",
      scientificName: "Rucervus eldii eldii",
      symbolism: "Elegance, endangered beauty, dancing on water"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Danced the full Raas Leela at age 8 — the youngest ever" },
        { level: 2, name: "Foreleg", milestone: "Saved a herd of Sangai from poachers using only Thang-Ta martial arts" },
        { level: 3, name: "Half Body", milestone: "Won the Lai Haraoba Festival combat-dance tournament" },
        { level: 4, name: "Full Body", milestone: "Walked across Loktak Lake on the floating phumdis — a feat thought impossible" }
      ],
      currentLevel: 4
    },
    appearance: "Slender and graceful with flowing movements even when standing still. His features are distinctly Meitei — high cheekbones, warm skin, expressive dark eyes. He wears white and gold dancer's garments adapted for combat, and his hair is kept long and tied with a golden cord.",
    personality: "Artistic, sensitive, and deceptively lethal. Moirangthem expresses everything through movement — he dances when happy, dances when furious, and fights with a grace that makes combat look like art. His flaw is vanity — he is deeply aware of his beauty and skill, and it makes him careless.",
    fightingStyle: "Thang-Ta, Manipur's traditional sword-and-spear martial art, combined with classical Manipuri dance. His combat is literally dance — pirouettes become strikes, leaps become aerial attacks. Fighting him is like trying to catch a performance. The Sangai's ability to walk on floating meadows gives him supernatural balance.",
    weapon: "A paired sword and lance in the Thang-Ta tradition, called Thang (Sword) and Ta (Spear)",
    backstory: {
      timespan: "150 years",
      summary: "Born into a family that practices both Thang-Ta martial arts and classical Manipuri dance — traditions that share common roots. In Manipur, the greatest warriors are also the greatest dancers. Moirangthem was a prodigy at both from childhood. His bond with the Sangai — the endangered dancing deer of Manipur — is the most visible of any hero-animal connection.",
      familyDrama: "His family faces a terrible choice: the Sangai deer is nearly extinct, with fewer than 200 remaining. If the species dies, the Manipur bond dies with it. Moirangthem's family has secretly been breeding Sangai in hidden meadows, but rival factions want to weaponize the remaining deer for military advantage.",
      origin: "The Moirangthem clan traces to the ancient Moirang principality, where the first Sangai bond was formed during a mythical dance between a prince and a deer-spirit."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "meghalaya",
    state: "Meghalaya",
    region: "northeast",
    hero: {
      name: "Meghanada",
      gender: "male",
      title: "Cloud Thunder",
      epithet: "Voice of the Living Root Bridges",
      age: 31
    },
    animal: {
      name: "Clouded Leopard",
      scientificName: "Neofelis nebulosa",
      symbolism: "Mystery, cloud-walking, ancient predation"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Pawprint", milestone: "Befriended a wild clouded leopard at age 6 — it still follows him" },
        { level: 2, name: "Foreleg", milestone: "Grew a living root bridge across a canyon in just three years (usually takes decades)" },
        { level: 3, name: "Half Body", milestone: "Survived the Cloud Walk — navigating the highest peaks of the Khasi Hills during monsoon with zero visibility" },
        { level: 4, name: "Full Body", milestone: "Defeated the Garo warlord who sought to unify Meghalaya through fear" }
      ],
      currentLevel: 4
    },
    appearance: "Powerful and compact, with features of the Khasi people — warm brown skin, round face, bright intelligent eyes. His body is covered in cloud-like patterns drawn in indigo dye. He wears a jymphong (the traditional Khasi sleeveless coat) modified with leopard-skin patches. Mist seems to cling to him even indoors.",
    personality: "Commanding in the old Khasi way. Meghalaya is one of the few matrilineal societies in India, and Meghanada embodies that tradition as his clan's maternal uncle (u kñi) — he speaks for a line he does not hold, with an uncle's authority that brooks no argument. He is wise, patient, but fierce when his people are threatened. His flaw is a territorial possessiveness — he struggles to see beyond his cloud-wrapped hills.",
    fightingStyle: "Cloud combat. He uses Meghalaya's perpetual mist and rain as weapons — striking from fog, disappearing into clouds, using the terrain's legendary wetness to keep opponents off-balance. Like the clouded leopard, he can climb anything and prefers attacking from above.",
    weapon: "A woven bamboo staff called Megha-Dand (Cloud Rod) — impossibly strong for its weight",
    backstory: {
      timespan: "600 years",
      summary: "Born in a village perched atop a living root bridge — one of Meghalaya's famous structures grown from the roots of rubber trees over centuries. He was raised by his grandmother (as per Khasi matrilineal tradition) and taught that the greatest strength is patience — like the roots that take decades to become bridges.",
      familyDrama: "Meghanada's sister's daughter is the designated successor in the matrilineal line he speaks for. But his niece has fallen in love with a warrior from Nagaland and wants to leave Meghalaya. In a matrilineal society, this is equivalent to the heir abandoning the throne. Meghanada must choose between his niece's happiness and his kingdom's succession.",
      origin: "The Meghanada line has tended the living root bridges for six centuries — they believe the bridges are the bones of the earth, and those who grow them share the earth's strength."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "mizoram",
    state: "Mizoram",
    region: "northeast",
    hero: {
      name: "Tlangvala",
      gender: "male",
      title: "Mountain Guardian",
      epithet: "The Bamboo Fortress",
      age: 37
    },
    animal: {
      name: "Serow",
      scientificName: "Capricornis sumatraensis",
      symbolism: "Mountain tenacity, sure-footedness, watchfulness"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Outclimbed a serow on the Blue Mountain at age 11" },
        { level: 2, name: "Foreleg", milestone: "Built an impregnable bamboo fortification that withstood a siege for six months" },
        { level: 3, name: "Half Body", milestone: "Won the Seven Hills Race — scaling Mizoram's seven highest peaks in seven days" },
        { level: 4, name: "Full Body", milestone: "Unified the Mizo clans through the Tlawmngaihna code of selfless service" }
      ],
      currentLevel: 4
    },
    appearance: "Stocky and immensely strong with the compact build of a mountain goat. His Mizo features are warm and weathered. He wears the traditional Mizo puanchei (cloth) with a warrior's modifications — reinforced with bamboo splints that serve as light armor. His calves are enormous from a lifetime of mountain climbing.",
    personality: "Embodies Tlawmngaihna — the Mizo code of selfless hospitality and service. He will give his last meal to a stranger and fight to the death for a neighbor. This selflessness makes him universally loved but also exploited by less scrupulous allies. His flaw is an inability to say no to anyone who asks for help.",
    fightingStyle: "Bamboo-based combat. He uses bamboo in every conceivable way — as weapons, shields, traps, bridges, fortifications. Like the serow, he is nearly impossible to dislodge from a defensive position on a mountain. His patience in defensive warfare is legendary.",
    weapon: "A bamboo staff-spear called Hnam-Tuk (Clan Thorn) and a bamboo shield",
    backstory: {
      timespan: "200 years",
      summary: "Born during Mautam — the bamboo famine that strikes Mizoram every 48 years when bamboo flowers synchronously, attracting rat swarms that destroy crops. He grew up hungry and learned that true strength is not in individual power but in community cooperation. He built the first inter-clan food distribution network and earned his name 'Mountain Guardian.'",
      familyDrama: "His wife died during the last Mautam famine, leaving him with three children. He has never remarried, channeling all his love into his children and his kingdom. His eldest son is rebellious and wants to leave Mizoram for the plains — something Tlangvala cannot understand.",
      origin: "The Tlangvala name means 'one who makes the mountain safe.' His family has served this role for two centuries."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "nagaland",
    state: "Nagaland",
    region: "northeast",
    hero: {
      name: "Dzulevira",
      gender: "male",
      title: "The Valley Spirit",
      epithet: "Keeper of the Dzukou Lily",
      age: 29
    },
    animal: {
      name: "Gayal",
      scientificName: "Bos frontalis",
      symbolism: "Sacred domestication, community wealth, spiritual bridge"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Led a gayal herd through a forest fire at age 9, losing none" },
        { level: 2, name: "Foreleg", milestone: "Ended a blood feud between Angami and Ao tribes that had lasted 80 years" },
        { level: 3, name: "Half Body", milestone: "Won the Hornbill Festival championship — a combination of combat, song, and dance" },
        { level: 4, name: "Full Body", milestone: "Protected the Dzukou Valley from mining corporations using a combination of legal knowledge and warrior intimidation" }
      ],
      currentLevel: 4
    },
    appearance: "Strong-featured with the distinctive look of the Naga people — warm brown skin, broad face, fierce dark eyes. His body bears traditional Naga tattoos (separate from the beast-mark) that tell his clan's story. He wears the warrior's shawl of his Angami tribe and carries hornbill feathers in his hair.",
    personality: "Fierce as fire and gentle as rain. Dzulevira shifts between terrifying warrior and nurturing leader with no transition — one moment he is roaring battle cries, the next he is tending wounded enemies. He is deeply spiritual, believing the land, animals, and ancestors are all one. His flaw is a fierce tribalism that sometimes blinds him to the bigger picture.",
    fightingStyle: "Traditional Naga warrior techniques combined with gayal-inspired stamina. He fights with controlled fury — each strike is deliberate and devastating. His most feared technique is the 'Gayal's Charge' — a seemingly slow advance that suddenly explodes into unstoppable momentum.",
    weapon: "A traditional Naga dao (machete-like blade) called Dzukou and a decorated shield",
    backstory: {
      timespan: "400 years",
      summary: "Nagaland's tribes have been warriors for four centuries, and the gayal (mithun) has been their measure of wealth and status. Dzulevira was born into the Angami tribe's warrior clan. He was expected to be a priest, but the beast-mark chose differently. He trained in secret until his skill could not be denied.",
      familyDrama: "His father wanted a warrior son as heir, got a dreamer instead, and never fully accepted Dzulevira as champion. When Dzulevira earned the full-body mark, his father publicly acknowledged him — but Dzulevira caught the old man weeping that night. They have never discussed it. Their relationship is one of proud silences and unspoken wounds.",
      origin: "The Dzulevira line guards the sacred Dzukou Valley, where a unique lily blooms that the Naga believe is the physical form of their ancestral spirits."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "sikkim",
    state: "Sikkim",
    region: "northeast",
    hero: {
      name: "Kanchenjunga",
      gender: "male",
      title: "The Five Treasures",
      epithet: "Guardian of the Third Peak",
      age: 41
    },
    animal: {
      name: "Red Panda",
      scientificName: "Ailurus fulgens",
      symbolism: "Gentleness, hidden strength, mountain wisdom"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Pawprint", milestone: "Rescued a red panda cub from a trap at age 7 — the cub became his lifelong companion" },
        { level: 2, name: "Foreleg", milestone: "Meditated for 49 days at 18,000 feet to unlock the mountain's wisdom" },
        { level: 3, name: "Half Body", milestone: "Defeated a squad of mercenaries using only defensive techniques — no opponent was killed" },
        { level: 4, name: "Full Body", milestone: "Achieved the Five Treasures Trial — mastering combat, healing, diplomacy, engineering, and spiritual arts" }
      ],
      currentLevel: 4
    },
    appearance: "Short and round-faced with a perpetual gentle smile. His Sikkimese features reflect Tibetan and Nepali heritage. He wears Buddhist monk robes modified with subtle armor plating. His hair is cropped short, and a red panda frequently sits on his shoulder. He looks more like a monastery abbot than a warrior.",
    personality: "The gentlest hero in all of Bharata, and therefore one of the most underestimated. Kanchenjunga believes in non-violence but has mastered violence so thoroughly that he can choose precisely how much force to use. He is philosophical, kind, and patient. His flaw is a deep sadness — he has seen too much and carries the weight of it.",
    fightingStyle: "Defensive martial arts rooted in Buddhist monastery traditions. He redirects attacks, uses opponents' momentum against them, and can neutralize threats without causing permanent harm. Like the red panda, he appears soft and harmless until the moment he strikes with precision and speed.",
    weapon: "A prayer wheel that doubles as a mace, called Chintamani (Wish-Fulfilling Jewel)",
    backstory: {
      timespan: "300 years",
      summary: "Born in a monastery in the shadow of Kanchenjunga, the world's third-highest peak. He was trained as both a monk and a warrior from age four. The red panda bond is considered the most spiritual of all animal bonds — it grants not physical power but wisdom and compassion. Kanchenjunga is the only hero who has achieved full-body mark without killing a single person.",
      familyDrama: "He renounced his family to join the monastery at age four, as tradition demands. His mother has spent 37 years waiting for him to return to lay life. He visits her secretly once a year, always at night, always briefly. He loves her but cannot abandon his duty. She is growing old.",
      origin: "Named after the sacred mountain, the Kanchenjunga title goes to whoever completes the Five Treasures Trial — one discipline for each of the mountain's five peaks."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "tripura",
    state: "Tripura",
    region: "northeast",
    hero: {
      name: "Tripurari",
      gender: "male",
      title: "The Three Cities' Conqueror",
      epithet: "Lord of the Triple Fortress",
      age: 35
    },
    animal: {
      name: "Phayre's Langur",
      scientificName: "Trachypithecus phayrei",
      symbolism: "Intelligence, social bonds, spectacled vision"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Handprint", milestone: "Solved a mathematical puzzle at age 6 that had stumped the kingdom's scholars for a decade" },
        { level: 2, name: "Forearm", milestone: "Built the Three Bridges — an engineering marvel connecting Tripura's isolated regions" },
        { level: 3, name: "Half Body", milestone: "Won the Architect's Duel — designing and building a fortress faster than any competitor" },
        { level: 4, name: "Full Body", milestone: "Created the Triple Alliance — a political structure uniting Tripura's royal, tribal, and merchant classes" }
      ],
      currentLevel: 4
    },
    appearance: "Wiry and bespectacled (one of the few heroes who needs glasses). His Tripuri features are soft and scholarly. He wears practical clothing covered in pockets filled with tools, scrolls, and mechanical devices. His langur bond manifests as dark circles around his eyes mirroring the spectacled langur's face.",
    personality: "An engineer-warrior. Tripurari fights with his mind first and his body second. He is obsessively analytical, treating every problem as a puzzle to be solved. He is kind and loyal to his friends but ruthlessly logical in decisions. His flaw is overthinking — sometimes the correct move is the obvious one, and he paralyzes himself searching for a cleverer solution.",
    fightingStyle: "Tactical and gadget-based. He uses engineered devices, traps, and mechanical contraptions in combat. His langur bond gives him exceptional hand-eye coordination and the ability to plan multiple steps ahead. He rarely fights alone — like langurs, he is strongest in a coordinated group.",
    weapon: "A mechanical crossbow called Triyantra (Triple Engine) that fires three types of projectiles",
    backstory: {
      timespan: "250 years",
      summary: "Tripura has always valued intellect over brute strength. Tripurari was born into a family of royal engineers who designed the kingdom's famous triple-walled fortresses. He showed mechanical genius from infancy, building his first working machine at age four. His rise to champion was unconventional — he won through innovation rather than combat.",
      familyDrama: "His father was disgraced when a bridge he designed collapsed, killing dozens. Tripurari has spent his career proving that the failure was due to sabotage, not design error. He recently found evidence pointing to a rival engineering clan, but exposing them would trigger a civil war in Tripura.",
      origin: "The Tripurari name echoes Shiva's title as destroyer of the three demon cities. The family builds cities rather than destroying them — but they can do both."
    },
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },

  // ============ CENTRAL INDIA ============
  {
    id: "madhya-pradesh",
    state: "Madhya Pradesh",
    region: "central",
    hero: {
      name: "Dvadashashringa",
      gender: "male",
      title: "The Twelve-Antlered",
      epithet: "Heart of India",
      age: 39
    },
    animal: {
      name: "Barasingha",
      scientificName: "Rucervus duvaucelii",
      symbolism: "Majesty, central authority, twelve-fold wisdom"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Found and protected a lost barasingha fawn in the Kanha forests at age 8" },
        { level: 2, name: "Foreleg", milestone: "Won the Central Provinces Tournament — defeating warriors from all surrounding states" },
        { level: 3, name: "Half Body", milestone: "Solved the ancient Twelve Riddles of Bhimbetka that had stumped scholars for centuries" },
        { level: 4, name: "Full Body", milestone: "Prevented a war between North and South India by hosting peace talks on neutral central ground" }
      ],
      currentLevel: 4
    },
    appearance: "Tall and regal with the quiet authority of India's geographical heart. His skin is rich brown, and he keeps a trimmed beard. His most distinctive feature is a crown-like headpiece with twelve points, mirroring the barasingha's famous antlers. He wears forest-green and gold, and carries himself with the gravitas of one who holds the center.",
    personality: "The mediator. Positioned geographically and politically at India's center, Dvadashashringa has become the de facto neutral party in all disputes. He is wise, measured, and frustratingly balanced — he sees all sides of every argument. His flaw is indecision born of seeing too many perspectives; sometimes he mediates when he should act.",
    fightingStyle: "Measured, tactical, and defensive. He fights like a chess player — every move calculated, every position considered. His twelve-antlered staff gives him extraordinary reach and coverage. Like the barasingha, he is most dangerous when cornered and fighting to protect.",
    weapon: "A twelve-pronged staff called Dwadash (The Twelve) — each prong can be detached as a throwing spike",
    backstory: {
      timespan: "600 years",
      summary: "Born in the heart of India — literally in the geographic center of the subcontinent. His family has served as neutral mediators for six centuries, maintaining Madhya Pradesh as a buffer zone between the warring regions. He was raised in the ancient caves of Bhimbetka among 30,000-year-old paintings, believing that understanding humanity's oldest art was the key to understanding humanity itself.",
      familyDrama: "His wife is from a northern kingdom, and their marriage was a political alliance. Over the years, genuine love grew — but now the northern kingdom demands his wife return and bring their children. He must choose between his duty as a neutral mediator and his love for his family, knowing that any choice destroys the other.",
      origin: "The Dvadashashringa line has held the center of India for six centuries, believing that the heart of the continent must remain neutral for the body to survive."
    },
    colors: { primary: "#ffaa00", background: "#2b1a00", text: "#ffe680" }
  },
  {
    id: "chhattisgarh",
    state: "Chhattisgarh",
    region: "central",
    hero: {
      name: "Dandakarna",
      gender: "male",
      title: "The Forest Fury",
      epithet: "King of the Dandaka Wilderness",
      age: 33
    },
    animal: {
      name: "Wild Buffalo",
      scientificName: "Bubalus arnee",
      symbolism: "Untamed power, forest sovereignty, primal rage"
    },
    tattoo: {
      stages: [
        { level: 1, name: "Hoofprint", milestone: "Led a stampede of wild buffalo to save his village from flooding at age 10" },
        { level: 2, name: "Foreleg", milestone: "Drove mining corporations out of the Dandaka forest through guerrilla warfare" },
        { level: 3, name: "Half Body", milestone: "Won the Forest Gauntlet — surviving 30 days in the deepest, most dangerous jungle" },
        { level: 4, name: "Full Body", milestone: "United all forest tribes into a single sovereign nation under the canopy" }
      ],
      currentLevel: 4
    },
    appearance: "Muscular and wild with matted hair adorned with forest flowers and thorns. His dark skin is streaked with war paint made from forest berries. He refuses to wear conventional armor, instead covering himself in buffalo-hide wraps and forest-woven cloth. His eyes burn with a barely contained wildness.",
    personality: "Unapologetically feral. Dandakarna has spent more of his life in the forest than among humans and it shows. He is blunt, aggressive, and has zero patience for political maneuvering. He trusts animals more than people and will fight any threat to his forests with immediate, overwhelming violence. His flaw is an inability to compromise — everything is all or nothing.",
    fightingStyle: "Berserker. He fights like a wild buffalo — head-down, full-speed, nothing but fury and forward momentum. He is among the most physically intimidating heroes in Bharata, and his wild buffalo bond gives him strength that rivals even Vajramukha's. He fights with the forest itself — swinging from trees, hurling rocks, using mud and thorns.",
    weapon: "A massive war hammer called Vana-Garjana (Forest Thunder) carved from a single piece of ironwood",
    backstory: {
      timespan: "100 years",
      summary: "Chhattisgarh's forests are among the densest and least explored in India. Dandakarna was born into a tribal community that has resisted outside contact for a century. He grew up running barefoot through the Dandaka forest, eating what the forest provided, sleeping in trees. When outsiders came to mine the forest's iron ore, he found his purpose.",
      familyDrama: "His brother defected to the mining corporations, believing modernization was inevitable and the tribes should profit rather than resist. He now leads the corporate security forces that protect the mines. The siblings have fought twice. Both times ended in a draw. A third fight seems inevitable.",
      origin: "The Dandakarna name recalls the great Dandaka forest from the Ramayana — the same wilderness where Rama wandered in exile. His people believe they are guardians of that ancient, sacred wildness."
    },
    colors: { primary: "#ffaa00", background: "#2b1a00", text: "#ffe680" }
  }
];

// ============ REGIONAL LEADERS ============
window.REGIONAL_LEADERS = [
  {
    id: "south",
    name: "Dakshinapatha",
    leader: {
      name: "Chakravyuha",
      gender: "male",
      title: "The Southern Shield",
      origin: "Rose from the Karnataka elephant clans by defeating all five southern champions in a tournament of endurance. He is a strategic genius who sees patterns within patterns, like the legendary formation he is named after."
    },
    states: ["andhra-pradesh", "telangana", "tamil-nadu", "kerala", "karnataka"],
    combinationTattoo: {
      animals: ["Blackbuck", "Spotted Deer", "Nilgiri Tahr", "Indian Elephant", "Indian Elephant"],
      description: "A spiraling mandala of hooves and trunks — spotted deer hide patterns merge with the Nilgiri Tahr's mountain-goat horns, blackbuck spirals frame elephant tusks, and at the center, an elephant's eye watches with ancient knowing."
    },
    motto: "The roots hold the mountain.",
    colors: { primary: "#44ff88", background: "#003a1a", text: "#aaffcc" }
  },
  {
    id: "west",
    name: "Paschimapatha",
    leader: {
      name: "Sindhuraja",
      gender: "male",
      title: "The Western Flame",
      origin: "A former merchant prince who won leadership through a combination of Gujarat's lion-strength and Rajasthan's desert cunning. He commands the wealthiest region and uses gold as deftly as a sword."
    },
    states: ["maharashtra", "gujarat", "goa", "rajasthan"],
    combinationTattoo: {
      animals: ["Indian Giant Squirrel", "Asiatic Lion", "Gaur", "Chinkara"],
      description: "A magnificent lion with the agility of a squirrel — its mane becomes a cascade of Malabar colors, its body has the mass of a gaur, and it runs with the gazelle's desert grace. Fire seems to dance within the lines."
    },
    motto: "Gold builds empires. Steel defends them.",
    colors: { primary: "#ff8c00", background: "#3a1a00", text: "#ffd580" }
  },
  {
    id: "east",
    name: "Purvapatha",
    leader: {
      name: "Gangasuta",
      gender: "female",
      title: "The Eastern Tide",
      origin: "A river-born warrior from the Bengal delta who united the eastern kingdoms through diplomacy first and force second. She commands the most diverse region — from mangroves to plateaus — and governs with water's flexibility."
    },
    states: ["west-bengal", "odisha", "bihar", "jharkhand"],
    combinationTattoo: {
      animals: ["Fishing Cat", "Sambar Deer", "Gaur", "Indian Elephant"],
      description: "A chimeric river beast — the fishing cat's stripes ripple across a body that carries the sambar's antlers, the gaur's massive shoulders, and the elephant's intelligent eyes. It seems to flow like water, shifting between its component forms."
    },
    motto: "The river reaches the sea. Always.",
    colors: { primary: "#44aaff", background: "#001a3a", text: "#aaddff" }
  },
  {
    id: "north",
    name: "Uttarapatha",
    leader: {
      name: "Himgarbha",
      gender: "female",
      title: "The Northern Crown",
      origin: "Once the Snow Ghost of Himachal Pradesh, she transcended her solitary nature to unite the five northern kingdoms. The mountains themselves seem to bend to her will. She is the most feared single combatant among all regional leaders."
    },
    states: ["uttar-pradesh", "uttarakhand", "himachal-pradesh", "punjab", "haryana"],
    combinationTattoo: {
      animals: ["Barasingha", "Alpine Musk Deer", "Snow Leopard", "Blackbuck", "Blackbuck"],
      description: "A snow leopard crowned with barasingha antlers — its spots shift into blackbuck spirals, musk deer fangs protrude from its jaw, and its coat shimmers between mountain grey and plains gold. It radiates cold fury."
    },
    motto: "The peak does not come to the climber. Climb.",
    colors: { primary: "#ff66cc", background: "#3a0030", text: "#ffccee" }
  },
  {
    id: "northeast",
    name: "Pragjyotisha",
    leader: {
      name: "Arunodaya",
      gender: "male",
      title: "The Dawn Commander",
      origin: "Unified the eight northeastern kingdoms through an unprecedented act: he walked to each kingdom barefoot, learned each tribe's language and customs, and challenged each champion to their own traditional trial. He won seven and honorably drew the eighth."
    },
    states: ["assam", "arunachal-pradesh", "manipur", "meghalaya", "mizoram", "nagaland", "sikkim", "tripura"],
    combinationTattoo: {
      animals: ["Indian One-horned Rhinoceros", "Gayal", "Sangai", "Clouded Leopard", "Serow", "Gayal", "Red Panda", "Phayre's Langur"],
      description: "The most complex combination tattoo in Bharata — eight beasts woven into a single impossible creature. Rhino armor plating covers a body with the clouded leopard's grace, red panda warmth glows from its chest, sangai antlers crown its head, and the langur's spectacled eyes see in all directions."
    },
    motto: "Eight voices, one thunder.",
    colors: { primary: "#aa66ff", background: "#2a1a3a", text: "#ddaaff" }
  },
  {
    id: "central",
    name: "Madhyadesa",
    leader: {
      name: "Vindhyaketu",
      gender: "male",
      title: "The Central Pillar",
      origin: "A philosopher-warrior who won leadership not through combat but by proving that central India's position — between all other regions — made it indispensable. He is the only regional leader whose rise involved no violence whatsoever."
    },
    states: ["madhya-pradesh", "chhattisgarh"],
    combinationTattoo: {
      animals: ["Barasingha", "Wild Buffalo"],
      description: "The simplest but perhaps most powerful combination — a crowned buffalo. The barasingha's twelve-point antlers rise from the wild buffalo's massive skull, creating a beast that embodies both wisdom and raw, untameable strength."
    },
    motto: "Hold the center, and the edges cannot fall.",
    colors: { primary: "#ffaa00", background: "#2b1a00", text: "#ffe680" }
  }
];

// ============ GRAND COUNCIL ============
window.COUNCIL = {
  india: ["south", "west", "east", "north", "northeast", "central"],

  continents: [
    {
      name: "Africa",
      kingdom: "The Sunfire Empire",
      representative: {
        name: "Ashokamara",
        gender: "male",
        title: "The Savanna King",
        animal: "African Elephant",
        description: "A towering warrior-king whose bond with the African elephant dwarfs even India's elephant champions in raw power. He speaks seven languages and has united 54 nations under one banner. His voice, like his elephant's trumpet, can be heard across the plains."
      }
    },
    {
      name: "Europe",
      kingdom: "The Iron Pact",
      representative: {
        name: "Fenrisulfr",
        gender: "male",
        title: "The Wolf of the North",
        animal: "Grey Wolf",
        description: "A berserker from the frozen fjords whose wolf-bond grants him supernatural endurance in cold. He leads the Iron Pact — a coalition of European warrior-houses. He is haunted by his ancestors' wars and seeks redemption through the Grand Council."
      }
    },
    {
      name: "East Asia",
      kingdom: "The Jade Accord",
      representative: {
        name: "Longwei",
        gender: "female",
        title: "The Dragon's Heir",
        animal: "Giant Panda",
        description: "Deceptively gentle in appearance, Longwei is a master strategist who commands the largest standing army in the world. Her panda bond grants her a rare ability — to appear harmless while being the most dangerous person in any room. She plays the long game, always."
      }
    },
    {
      name: "North America",
      kingdom: "The Thunder Nations",
      representative: {
        name: "Waya-Anida",
        gender: "female",
        title: "The Storm Caller",
        animal: "Bald Eagle",
        description: "An indigenous warrior-shaman whose eagle-bond lets her see events from vast distances. She leads the Thunder Nations — a confederation of indigenous and modern warriors. Her anger at what was done to her people fuels a fierce protectiveness of all who are threatened."
      }
    },
    {
      name: "South America",
      kingdom: "The Green Throne",
      representative: {
        name: "Tlaloc-Quetzal",
        gender: "male",
        title: "The Jaguar's Shadow",
        animal: "Jaguar",
        description: "A warrior who moves like rain through the jungle — he is everywhere and nowhere. His jaguar-bond makes him the deadliest ambush predator in the council. He speaks for the Amazon and its people, and his condition for joining was that the war effort must not touch the rainforest."
      }
    },
    {
      name: "Oceania",
      kingdom: "The Coral Dominion",
      representative: {
        name: "Tangaroa",
        gender: "male",
        title: "The Deep Current",
        animal: "Saltwater Crocodile",
        description: "An ancient-seeming warrior from the Pacific Islands whose crocodile-bond grants him amphibious combat ability. He is the oldest council member in human years and carries the wisdom of ocean navigators who crossed the Pacific by starlight. He rarely speaks, but when he does, everyone listens."
      }
    },
    {
      name: "Antarctica",
      kingdom: "The Frozen Watch",
      representative: {
        name: "Isavara",
        gender: "non-binary",
        title: "The Ice Sentinel",
        animal: "Emperor Penguin",
        description: "The most mysterious council member. Isavara emerged from Antarctica's interior — a place no human was thought to survive. Their penguin-bond grants them imperviousness to cold and a collective consciousness with their people. They speak of ancient structures buried beneath the ice and a civilization that predates human history."
      }
    }
  ],

  space: [
    {
      name: "The Void Walkers",
      origin: "Andromeda Fringe",
      representative: {
        name: "Xel'Vithara",
        gender: "non-binary",
        title: "The Starweaver",
        description: "Exists partially outside of time, perceiving past, present, and future simultaneously. Their form shifts between solid and translucent. They brought the first warning of the Void Maw and are the council's primary source of cosmic intelligence. Their motives, beyond survival, remain inscrutable."
      }
    },
    {
      name: "The Crystalline Hegemony",
      origin: "Kepler-442b",
      representative: {
        name: "Resonance-Prime",
        gender: "non-binary",
        title: "The Living Harmonic",
        description: "A being of living mineral that communicates through harmonic vibrations felt in the bones rather than heard. The Crystalline Hegemony has observed the Void Maw consume three galaxies and brings invaluable tactical data. Their crystalline form is nearly indestructible but they are vulnerable to specific sound frequencies."
      }
    },
    {
      name: "The Primal Swarm",
      origin: "Proxima Centauri b",
      representative: {
        name: "The Voice of Ten Billion",
        gender: "non-binary",
        title: "The Collective",
        description: "Not a single being but a coordinated swarm of billions of insectoid organisms that speak with one voice. They are the most alien presence in the council — their concept of individuality is simply absent. They offer overwhelming numerical force and a hive-mind tactical coordination that no individual strategist can match."
      }
    },
    {
      name: "The Solar Architects",
      origin: "Trappist-1 System",
      representative: {
        name: "Surya-Nirmata",
        gender: "female",
        title: "The Star Builder",
        description: "Her civilization builds structures around stars to harvest their energy. She offers technology beyond human comprehension — including potential weapons against the Void Maw. Her price: humanity must agree to share Earth's biological diversity data, which she considers the galaxy's greatest treasure."
      }
    },
    {
      name: "The Temporal Monks",
      origin: "Unknown — they refuse to disclose",
      representative: {
        name: "Was-Is-Will",
        gender: "non-binary",
        title: "The Moment Between",
        description: "Claims to have already witnessed the outcome of the Void Maw conflict — in all its possible versions. They serve as advisors but refuse to reveal the future directly, saying that knowledge of destiny destroys the will to fight. Their physical form flickers between young and old, as if aging and de-aging simultaneously."
      }
    }
  ],

  hybrid: [
    {
      name: "Naga-Manava",
      type: "Serpent-Human",
      territory: "The Subterranean Rivers",
      representative: {
        name: "Vasukindra",
        gender: "male",
        title: "The Serpent Prince",
        description: "Half-human, half-cobra, with iridescent scales covering his lower body and a hood that flares when angry. The Naga-Manava have lived beneath India's rivers since before human civilization. They are ancient, proud, and deeply suspicious of surface-dwellers — but the Void Maw threatens their underground realm too."
      }
    },
    {
      name: "Garuda-Kin",
      type: "Eagle-Human",
      territory: "The Upper Atmosphere",
      representative: {
        name: "Vayuvega",
        gender: "female",
        title: "The Sky Empress",
        description: "Winged and fierce, with feathers growing from her arms and eyes that see in spectrums humans cannot perceive. The Garuda-Kin live in floating citadels above the clouds. They have watched humanity from above for millennia and consider themselves humanity's secret guardians. She was the first to physically see the Void Maw's approach."
      }
    },
    {
      name: "Vyaghra-Nara",
      type: "Tiger-Human",
      territory: "The Deep Jungles of Central Asia",
      representative: {
        name: "Raktadanta",
        gender: "male",
        title: "The Red Fang",
        description: "Massive and terrifying, with tiger stripes across his skin and retractable claws. The Vyaghra-Nara are the warriors of the hybrid kingdoms — bred for combat across millennia. Raktadanta's loyalty is to strength alone. He respects only those who can face him without fear, and so far, only three council members have managed it."
      }
    },
    {
      name: "Matsya-Jana",
      type: "Shark-Human",
      territory: "The Abyssal Trenches",
      representative: {
        name: "Jalachandra",
        gender: "female",
        title: "The Abyss Queen",
        description: "Grey-skinned with gill slits along her neck and rows of serrated teeth behind deceptively human lips. The Matsya-Jana control the ocean depths — territories that cover more of Earth than all land combined. She negotiates from a position of quiet power, knowing that if Earth's surface falls, her people can simply retreat deeper."
      }
    },
    {
      name: "Kita-Manava",
      type: "Insect-Human",
      territory: "The Hollow Mountains",
      representative: {
        name: "Chitinvara",
        gender: "male",
        title: "The Hive King",
        description: "His exoskeleton gleams like polished armor, and compound eyes give him 360-degree vision. The Kita-Manava evolved from ancient insect-human symbiosis deep within mountain caves. They number in the millions and offer the largest ground army of any single faction. Their hive-mind makes them eerily coordinated in battle."
      }
    }
  ],

  threat: {
    name: "The Void Maw",
    description: "An ancient cosmic entity that predates most stars. Not a creature in any biological sense — more like a wound in spacetime that hungers. It moves through the cosmos consuming everything: matter, energy, light itself. In its wake, nothing remains — not darkness, not void, simply an absence of existence. It has consumed twelve galaxies and now approaches the Milky Way. No civilization has ever survived a direct encounter. The Grand Council exists because this time, there is nowhere left to run.",
    timeline: "Expected to reach Earth's solar system within 12 years. Outer warning signs already visible — star blackouts in the Sagittarius arm, gravitational anomalies near Jupiter.",
    signs: [
      "Stars disappearing in the constellation of Sagittarius — consumed, not dimmed",
      "Gravitational anomalies detected near Jupiter's orbit",
      "Sacred animals across all kingdoms growing restless, roaring at the night sky",
      "Ancient prophecy stones in twelve civilizations simultaneously activating",
      "The Void Walkers arriving with warnings after fleeing their own galaxy"
    ]
  }
};

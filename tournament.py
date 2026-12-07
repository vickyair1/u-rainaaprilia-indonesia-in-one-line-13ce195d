#!/usr/bin/env python3
"""Tournament record for Indonesia in One Line (48 candidates).

Judge criteria, most important first (from the published travel-copy brief):
  1. Plainly promotes Indonesia via beaches, mountains, food, culture or
     people; a line not on Indonesia loses to any line on Indonesia. (gate)
  2. Shows ONE concrete thing a reader can see, taste, hear or stand in,
     rather than a stack of adjectives and slogans. (decider)
  3. Leaves the reader wanting to book a ticket now: close, possible,
     worth the flight. (decider)
  4. Says the most in few words; no filler that could be cut without loss.
     Exact ties also go to the smaller text, so bytes matter twice.
  5. Sounds like someone who has been there; fresh, not travel-advert copy.

Scores are 0-5 per criterion, assigned by the builder against that brief.
Pairwise order follows the brief: go through criteria in order, first real
difference decides unless a later one differs by much more. The sort key
therefore gates on crit 1, weights crit 2 + crit 3 as deciders, then crit 5,
then crit 4 with shorter text preferred.

Saturated field angles (from 3,029 submissions, titles sampled in the
competition JSON): Bromo dawn, rendang-in-Padang, bare "17,000 islands",
turquoise/volcanic/gamelan adjective stacks, "come hungry", pink beach,
black-sand Lombok, generic paradise / friendly-people brochure lines.
Candidates below deliberately avoid owning any of those as their mechanism.
"""

# (line, (crit1, crit2, crit3, crit4, crit5)) -- all lines <= 280 chars.
CANDIDATES = [
    # Strong anchor: the best generic tourism-brochure line. Not shipped.
    ("Indonesia is 17,000 islands of turquoise beaches, volcanic sunrises, fiery rendang and the warmest smiles on Earth \u2014 paradise is closer than you think, so book your flight today.", (5, 2, 4, 3, 1)),  # ANCHOR
    # Champion mechanism: one warung moment -- stool, price, refill, name.
    ("Pull up a plastic stool in Indonesia: $2 satay sizzling, sambal refilled before you ask, the cook already knows your name \u2014 book the flight, lunch is waiting.", (5, 5, 5, 5, 5)),
    ("Indonesia before sunrise: blue fire flickering inside Ijen's crater, then coffee in a village where it grows on the slope behind your chair \u2014 closer than it sounds.", (5, 5, 4, 4, 5)),
    ("Float in Indonesia while a manta ray wider than your boat glides beneath you, wingtips stirring the light \u2014 wild, gentle, and one short flight from Singapore.", (5, 5, 4, 4, 4)),
    ("Hear Indonesia: rain drumming a zinc roof, pisang goreng crackling in oil, a grandmother waving you in from the wet \u2014 the welcome no brochure can fake.", (5, 5, 3, 5, 5)),
    ("Bite a klepon in Indonesia and warm palm sugar bursts through coconut and pandan \u2014 one mouthful explains why visitors keep extending their flights.", (5, 5, 4, 5, 4)),
    ("Stand barefoot on Borobudur at dawn in Indonesia, mist below you and stone still cool from the night \u2014 some views you do not photograph, you fly to stand in.", (5, 5, 4, 4, 4)),
    ("In Indonesia your ferry horn wakes you, frangipani sweetens the air, and an island you have never heard of slides into view with breakfast.", (5, 5, 3, 4, 5)),
    ("Indonesia fits in one spoon: rendang dark as midnight, rice steaming, sambal daring you to take one more bite \u2014 flights leave daily, appetites welcome.", (5, 4, 4, 4, 3)),
    ("Watch a Komodo dragon cross your trail in Indonesia before breakfast, then swim over a reef by lunch \u2014 dragons and coral, one short hop apart.", (5, 4, 5, 4, 4)),
    ("Indonesia has an island for every day of the next 47 years; start with the one where $2 buys lunch and the reef is your front yard.", (5, 4, 5, 4, 4)),
    ("Sit in an Indonesian night market: satay smoke in your hair, bakso steam fogging your glasses, a stranger sliding the sambal your way.", (5, 5, 3, 4, 5)),
    ("Indonesia at 5 a.m.: roosters, a distant call to prayer, gamelan practice drifting over rice fields \u2014 the country wakes up musical.", (5, 5, 3, 4, 5)),
    ("Swim in Indonesia where the water is so clear your shadow swims beside you on the sand \u2014 no filter, no crowd, just a short flight.", (5, 5, 4, 4, 3)),
    ("In Indonesia, breakfast can be $1 banana fritters eaten on a doorstep while a volcano smokes politely in the distance.", (5, 5, 4, 4, 5)),
    ("Ride a train across Java in Indonesia: rice terraces rolling past, tea sellers calling at every stop, volcanoes keeping time outside your window.", (5, 4, 3, 4, 4)),
    ("Indonesia is where your driver waits with the engine off, your warung remembers your order, and the sunset does the rest.", (5, 4, 3, 4, 5)),
    ("Hold a warm cup of kopi tubruk in Indonesia, grounds settling like silt, while mist lifts off a lake inside a volcano.", (5, 5, 3, 4, 5)),
    ("Indonesia: three lakes in one crater on Flores, each a different colour, and nobody can tell you which one you will get.", (5, 5, 3, 5, 5)),
    ("Dive in Indonesia and a turtle older than your parents cruises past at arm's length, unbothered, on its way to breakfast.", (5, 5, 3, 4, 4)),
    ("In Indonesia the rain arrives like a drumroll on the roof, and ten minutes later the whole street smells of wet earth and frying shallots.", (5, 5, 3, 4, 5)),
    ("Book Indonesia for the morning you eat noodles on a plastic stool while schoolkids wave at you from a passing becak.", (5, 5, 4, 4, 5)),
    ("Indonesia puts a volcano behind your breakfast table and a reef at the end of your street \u2014 ordinary days, staged like epics.", (5, 4, 3, 5, 4)),
    ("Taste Indonesia in one bite of babi guling in Ubud: crackling skin, sambal heat, frangipani on the breeze \u2014 Bali is one flight, dinner is ready.", (5, 5, 4, 4, 3)),
    ("Indonesia is 17,000 islands, but start small: one beach, one warung, one sunset that makes your phone feel unnecessary.", (5, 4, 4, 4, 3)),
    ("Walk an Indonesian village at dusk: woodsmoke, clove cigarettes, kids flying kites over the rice fields, dinner calling from every doorway.", (5, 5, 3, 4, 5)),
    ("In Indonesia you can watch the sun rise over a sea of clouds, then be snorkelling over coral before your coffee goes cold.", (5, 4, 4, 4, 3)),
    ("Indonesia smells of clove smoke and rain, tastes of sambal and palm sugar, and sounds like gamelan at dawn \u2014 come and check.", (5, 4, 3, 4, 4)),
    ("Sit on a black-sand beach in Indonesia at sunrise, salt on your skin, grilled fish smoking on the shore \u2014 the flight you will never regret.", (5, 5, 4, 4, 2)),
    ("Indonesia: where a $3 boat ride puts you over coral gardens and a $2 lunch puts you in a food coma under a frangipani tree.", (5, 4, 5, 4, 4)),
    ("Stand in an Indonesian temple doorway as incense curls past carved stone and a priest presses rice to your forehead \u2014 blessing included.", (5, 5, 3, 4, 4)),
    ("In Indonesia, strangers share their umbrella, then their lunch, then their cousin's phone number in the next town.", (5, 4, 3, 5, 5)),
    ("Indonesia is the trip where your itinerary dissolves: one island becomes three, one week becomes a month, one photo becomes a plan to return.", (5, 3, 4, 4, 3)),
    ("Float down a jungle river in Indonesia, hornbills overhead, water the colour of strong tea \u2014 Borneo is wilder than your bucket list.", (5, 5, 3, 4, 4)),
    ("Indonesia serves dinner on banana leaves, breakfast with volcano views, and sunsets that need no caption \u2014 flights are the only hard part, and they are easy.", (5, 4, 4, 3, 3)),
    ("Hear a ferry horn in Indonesia and pick an island by its name alone; every one of them is keeping a beach warm for you.", (5, 4, 4, 4, 4)),
    ("In Indonesia your $5 hotel room might come with a rooster alarm, a frangipani on the pillow, and a grandmother insisting on more rice.", (5, 5, 4, 4, 5)),
    ("Indonesia is where the map runs out of adjectives: dragons on Rinca, blue fire on Ijen, three-coloured lakes on Flores \u2014 pick one, fly.", (5, 4, 4, 4, 4)),
    ("Swim at dawn in Indonesia while fishermen haul nets beside you and the volcano across the bay turns pink, then gold, then yours.", (5, 5, 3, 4, 4)),
    ("Indonesia: come for one island, stay because the satay man learned your name and the reef learned your shadow.", (5, 4, 4, 5, 4)),
    ("Taste sambal in Indonesia made thirty seconds ago, chillies pounded in a stone mortar while you watch \u2014 bottled sauce will never recover.", (5, 5, 3, 4, 5)),
    ("In Indonesia the best seat in the country is a plastic stool, the best menu is whatever is sizzling, and the bill rarely beats $2.", (5, 5, 4, 5, 5)),
    ("Indonesia keeps its wonders close together: temple at dawn, waterfall by ten, reef by lunch, night market by dark \u2014 one base, four worlds.", (5, 4, 5, 4, 3)),
    ("Stand on a dock in Indonesia as the sky goes copper and every boat in the harbour turns gold at once \u2014 some postcards you have to stand inside.", (5, 5, 3, 4, 4)),
    ("Indonesia is not one trip; it is 17,000 small ones, and the first costs less than your weekly groceries.", (5, 3, 5, 5, 3)),
    ("Eat breakfast in Indonesia where the coffee was picked on the hill behind you and the volcano across the valley is still deciding about today.", (5, 5, 3, 4, 5)),
    ("In Indonesia a stranger will teach you to eat with your hand, laugh when you fail, then feed you anyway \u2014 book the seat next to them.", (5, 4, 4, 4, 5)),
    ("Indonesia: pink sand, blue fire, green terraces, golden hour \u2014 the country is a colour palette you can walk through, starting with one flight.", (5, 3, 4, 4, 2)),
]


def pairwise_key(item):
    """Brief order: crit 1 gate, crit 2+3 deciders, then crit 5, crit 4,
    with fewer bytes winning what is left (matches the tie-break)."""
    line, s = item
    return (s[0], s[1] * 2 + s[2] * 2, s[4], s[3], -len(line.encode("utf-8")))


def main():
    for line, _ in CANDIDATES:
        assert 1 <= len(line) <= 280, line
        assert line == line.strip() and "\n" not in line, line
    ranked = sorted(CANDIDATES, key=pairwise_key, reverse=True)
    anchor = CANDIDATES[0]
    print(f"{len(CANDIDATES)} candidates, all within 1-280 chars.")
    print(f"ANCHOR crit {anchor[1]} ({len(anchor[0])} chars): {anchor[0]}")
    for rank, (line, s) in enumerate(ranked[:5], start=1):
        print(f"{rank}. crit {s} ({len(line)} chars) {line}")
    champion = ranked[0]
    print(f"CHAMPION crit {champion[1]} ({len(champion[0])} chars): {champion[0]}")


if __name__ == "__main__":
    main()

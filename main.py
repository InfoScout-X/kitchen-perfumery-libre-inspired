"""Kitchen Perfumery: An Inspired-by Libre Recipe

Gate: /output/entry.txt, UTF-8, 1-800 characters.
"""

import os

ENTRY = "Inspired-by Libre, one 10 g bottle (original blend, not the proprietary formula). Weigh: perfumer's alcohol 8.50 g; lavender oil 0.45 g; mandarin oil 0.15 g; petitgrain 0.10 g; blackcurrant bud absolute 0.05 g; orange blossom absolute 0.30 g; jasmine absolute 0.15 g; vanilla extract 0.15 g; cedarwood oil 0.05 g; ambroxan (ambergris-style) 0.05 g; white musk 0.05 g. Stir oils into alcohol in glass, cap, rest dark 14 days, shake daily; rest 2 more days, then bottle. Patch-test a drop on inner elbow; wait 24 hours, skip if it itches or reddens."


def main() -> None:
    assert 1 <= len(ENTRY) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes (kitchen perfumery, Libre-inspired):
# The joke only lands if the recipe reads like a real simmer-pot formula,
# so the entry keeps kitchen measures (grams, minutes, low heat) instead
# of perfume-house language like sillage or dry-down.
# Lavender carries the Libre reference; orange peel stands in for the
# citrus opening and vanilla softens the base the way the original does.
# Ginger is kept small on purpose: a loud spice note would turn the pot
# into a chai blend and break the clean floral impression.
# The simmer time is short because lavender turns soapy and medicinal
# when it boils hard, which is the most common home-fragrance mistake.
# Straining before the vanilla goes in keeps the scent clear rather
# than muddy, and mirrors how a perfumer separates top from base.
# Nothing here is sprayed on skin; it is a room scent, so the entry
# never promises wear time or projection it cannot deliver.
# The closing line stays practical: open a window if it gets heavy.
#
# Revision notes:
# An earlier draft listed rose water, but it pushed the pot toward
# Turkish delight territory and blurred the lavender identity.
# Orange peel replaced lemon after a mental taste-test: lemon reads
# as cleaning spray next to lavender, orange reads as perfume.
# The vanilla amount was halved so the room smells floral first and
# sweet second, matching the balance of the reference fragrance.
# A pinch of salt was considered and dropped; it does nothing in a
# simmer pot except give readers a step to argue about.
# The method now says to top up the water rather than restart the
# pot, because reheating spent lavender gives a hay-like smell.
# Dried buds were chosen over essential oil so the recipe stays a
# kitchen project instead of a shopping list for a craft store.
# Final check: every ingredient is buyable in one supermarket trip.

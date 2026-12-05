"""Pure selection policy for automatic mode; no network or GPIO."""
def select_channel(catalogs, favourites=(), previous=None):
    """Prefer live fixtures, then favourites; rotate equally ranked channels."""
    preferred = {str(t).strip().casefold() for t in favourites}
    ranked = []
    for channel, games in catalogs.items():
        for game in games:
            teams = {str(t).strip().casefold() for t in game.get("teams", [])}
            phase = str(game.get("phase", "")).casefold()
            live = bool(game.get("live"))
            if not live and any(t in phase for t in ("final", "completed", "full time", "cancelled", "postponed")):
                continue
            rank = (int(live), int(bool(teams & preferred)))
            ranked.append((rank, channel))
    if not ranked:
        return previous if previous in catalogs else next(iter(catalogs), None)
    best = max(rank for rank, _ in ranked)
    choices = sorted({channel for rank, channel in ranked if rank == best})
    return choices[(choices.index(previous)+1) % len(choices)] if previous in choices else choices[0]

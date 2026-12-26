"""Free AI Bridge Toolkit — inti kecil tanpa dependensi eksternal.

Fungsi:
- expected_value(): estimasi EV bounty dari hadiah, peluang, dan fee.
- is_verified_free(): cek kolom cost pada respons API model.
- pick_role(): routing peran ke model dari konfigurasi.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass


@dataclass(frozen=True)
class Bounty:
    title: str
    prize_usd: float
    paid_places: int
    entries: int
    entry_fee_usd: float = 0.0

    def top_share(self) -> float:
        """Peluang kasar masuk zona dibayar bila semua peserta setara."""
        if self.entries <= 0:
            return 0.0
        return min(1.0, self.paid_places / self.entries)


def expected_value(bounty: Bounty, skill_multiplier: float = 1.0) -> float:
    """EV kasar = peluang masuk zona dibayar x hadiah rata-rata - fee.

    skill_multiplier > 1 bila peserta merasa lebih kuat dari rata-rata field.
    Ini alat saring awal, bukan janji menang.
    """
    if bounty.paid_places <= 0:
        return -bounty.entry_fee_usd
    avg_prize = bounty.prize_usd / bounty.paid_places
    chance = min(1.0, bounty.top_share() * skill_multiplier)
    return chance * avg_prize - bounty.entry_fee_usd


def is_verified_free(response: dict) -> bool:
    """True hanya bila respons API membuktikan cost 0.

    Tanpa kolom cost, gratisnya belum terbukti -> False.
    """
    usage = response.get("usage") or {}
    cost = usage.get("cost", response.get("cost"))
    if cost is None:
        return False
    try:
        return float(cost) == 0.0
    except (TypeError, ValueError):
        return False


def pick_role(config: dict, role: str) -> str | None:
    """Ambil model utama untuk peran; None bila belum dikonfigurasi."""
    models = (config.get("roles") or {}).get(role) or []
    return models[0] if models else None


def _demo() -> None:
    contoh = [
        Bounty("Open world game", 175, 50, 11915),
        Bounty("Sharpe climb", 250, 50, 5892),
        Bounty("One-line contest", 2, 5, 168),
        Bounty("Solver berbayar", 10, 3, 500, entry_fee_usd=1.75),
    ]
    for b in contoh:
        print(f"{b.title:20s} EV kasar ${expected_value(b):.4f} "
              f"(fee ${b.entry_fee_usd:.2f})")
    print("cost 0 terverifikasi:", is_verified_free({"usage": {"cost": 0}}))
    print("tanpa kolom cost     :", is_verified_free({"usage": {}}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="jalankan contoh")
    args = parser.parse_args()
    if args.demo:
        _demo()
    else:
        parser.print_help()

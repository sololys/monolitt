#!/usr/bin/env python3
"""
MONOLITT // Zero-Knowledge & Cryptographic Seal Verifier (0xABCDEF00)
=====================================================================
Deterministic verification suite for the 16 Sovereign Monoliths.

Boundary Contract:
  - Evidence Tier: L1 (Locally demonstrated deterministic software only).
  - Epistemic Boundary: INSPIRED_BY != IMPLEMENTS != PROVES.
  - License Boundary: `monolitt` itself is ALL RIGHTS RESERVED (zero MIT grant
    in LICENSE or NOTICE); individual indexed monoliths carry explicit, honest
    `vault_state` descriptors distinguishing private Ring II vaults from public
    GitHub repositories.
"""

from __future__ import annotations

import hashlib
import pathlib
import sys
import unittest
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class MonolithSeal:
    monolith_id: str
    codename: str
    domain_class: str
    epistemic_law: str
    gate_signature: str
    witness_head: str
    evidence_tier: str = "L1_DETERMINISTIC_SOFTWARE"
    vault_state: str = "PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)"

    def canonical_payload(self) -> str:
        return (
            f"0xABCDEF00|{self.monolith_id}|{self.codename}|"
            f"{self.domain_class}|{self.epistemic_law}|"
            f"{self.gate_signature}|{self.witness_head}|"
            f"{self.evidence_tier}|{self.vault_state}"
        )

    def sha256_seal(self) -> str:
        return hashlib.sha256(self.canonical_payload().encode("utf-8")).hexdigest()


RING_II_MONOLITHS: Tuple[MonolithSeal, ...] = (
    MonolithSeal(
        monolith_id="MONOLITH I",
        codename="GEMINI-CORE",
        domain_class="Locus Zero Monorepo & Consequence-Gated Research Kernel",
        epistemic_law="Phi(State) -> Pi_K(Admissibility) -> Omega(Consequence)",
        gate_signature="StateVector[N] x WitnessID -> {OPEN, HOLD, KILL}",
        witness_head="8371e82",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH II",
        codename="BRAHMAN.1",
        domain_class="GF(2^8) Algebraic Syndrome & Hardware Consequence Core",
        epistemic_law="S(r) = H * r^T in GF(2^8) [p(x) = 0x11D]; S != 0 => HOLD",
        gate_signature="Frame[208B] x CRC32 -> {OPEN (24V), HOLD (0V), KILL (0V)}",
        witness_head="b54285e",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH III",
        codename="KREATIVSYSTEMS.1",
        domain_class="Industrial Orchestration & Deterministic Release Synthesis",
        epistemic_law="Idempotent Build Graph: H(Source_Tree) == H(Manifest_Target)",
        gate_signature="BuildDAG x SHA256_Manifest -> {OPEN, HOLD, KILL}",
        witness_head="1d38cfc",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH IV",
        codename="RTDRA",
        domain_class="Real-Time Deterministic Routing & Cyber-Physical Fleet Authority",
        epistemic_law="Lyapunov Barrier V_dot <= -alpha*V & Latency <= tau_crit",
        gate_signature="TelemetryFrame x SafetyEnvelope -> {OPEN, HOLD, KILL}",
        witness_head="487d307",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH V",
        codename="AIC-COACHING-SOVEREIGN-ENGINE",
        domain_class="Sovereign Decision-Support & Epistemic Drift Auditing",
        epistemic_law="Claim_Tier(C) <= Evidence_Tier(E); Unverified => HOLD",
        gate_signature="AssertionGraph x EvidenceChain -> {OPEN, HOLD, KILL}",
        witness_head="8e9263c",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH VI",
        codename="TONDERSHEELD",
        domain_class="Perimeter Isolation & Fail-Closed Defensive Boundary",
        epistemic_law="Zero-Trust Ingress: P(Admit | Invalid_Signature) == 0",
        gate_signature="IngressPacket x AuthSeal -> {OPEN, HOLD, KILL}",
        witness_head="823b3f3",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH VII",
        codename="FASE_SPEIL_v0_1",
        domain_class="Phase-Coherent State Reflection & Bidirectional Telemetry",
        epistemic_law="Phase Residual |Delta_phi| <= epsilon_lock; Drift => HOLD",
        gate_signature="ReferenceWave x ReflectedState -> {OPEN, HOLD, KILL}",
        witness_head="89a6570",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH VIII",
        codename="INFRANETT",
        domain_class="Air-Gapped Mesh Transport & Append-Only Hash-Chain Storage",
        epistemic_law="Hash Chain H_k = SHA256(H_{k-1} || Frame_k); Gap => HOLD",
        gate_signature="MeshCapsule x PrevHash -> {OPEN, HOLD, KILL}",
        witness_head="8e71f73",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH IX",
        codename="ORGELKRAFT",
        domain_class="Harmonic-Acoustic & Electro-Mechanical Actuation Synthesis",
        epistemic_law="Energy Boundedness: E_acoustic + E_dissipated <= E_supply",
        gate_signature="HarmonicRegister x PressureState -> {OPEN, HOLD, KILL}",
        witness_head="21e4fbb",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH X",
        codename="GSCX-BATTERY-ENERGY-NETWORK",
        domain_class="Grid-Scale Electrochemical Storage & Thermal Envelope Gate",
        epistemic_law="SOC in [SOC_min, SOC_max] & dT/dt <= T_dot_max",
        gate_signature="CellMatrixState x ThermalLimit -> {OPEN, HOLD, KILL}",
        witness_head="51859ea",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH XI",
        codename="FEMOS-BIOMIMETIC-NITROGENASE",
        domain_class="Biomimetic FeMo-Cofactor Catalytic Simulation & Reaction Gate",
        epistemic_law="Stoichiometric Mass/Charge Balance: sum(Delta_q) == 0",
        gate_signature="RedoxState x BarrierPotential -> {OPEN, HOLD, KILL}",
        witness_head="34f364e",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH XII",
        codename="ROSETTA-OMNI-CODEX",
        domain_class="OMNI v0.1 Formal Realization Grammar & 3-Way Silicon Sluice",
        epistemic_law="Subsumption Order: KILL (0x00) > TRAP (0x5A) > HOLD (0x3C) > OPEN (0xA5)",
        gate_signature="GlyphTerm x WitnessBudget -> {OPEN, HOLD, TRAP, KILL}",
        witness_head="44a8cab",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH XIII",
        codename="CARBON-BENCH",
        domain_class="48-Cell Multi-Substrate Fixed-Point Fracture & Silicon STA Suite",
        epistemic_law="Cross-Substrate Parity: C11 ^ Rust ^ RTL == 0 (0 Float)",
        gate_signature="FractureVector[48] x GateNetlist -> {OPEN, HOLD, TRAP, KILL}",
        witness_head="3db4dd5",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH XIV",
        codename="OMEGA-GATE-QNX",
        domain_class="QNX Neutrino 8.0 Fixed-Priority Consequence Resource Managers",
        epistemic_law="Monotonic Deadline tau <= tau_max & Trip-Free L01 Reset",
        gate_signature="Capsule205B x MonotonicNs -> {OPEN, HOLD, TRAP, KILL}",
        witness_head="27b2489",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH XV",
        codename="KOSMOS",
        domain_class="Symplectic 3D (q, p) Surface-Plate Interlock & KTRN WAL Kernel",
        epistemic_law="Durable-First fsync(WAL) < Latch & 1024-Channel Shear-Pin TRAP",
        gate_signature="PhasePoint3D(q, p) x WalAnchor -> {OPEN, HOLD, TRAP, KILL}",
        witness_head="50784a9",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
    MonolithSeal(
        monolith_id="MONOLITH XVI",
        codename="REALISERINGSGRAMMATIKK-ARTIFACT-FAMILY",
        domain_class="Multi-Door Realization Grammar Corpus & Admissibility Vault",
        epistemic_law="One-Way Realization: u != 0 => (x in K & W_ext != empty)",
        gate_signature="PassageManifest x OrganContract -> {OPEN, HOLD, TRAP, KILL}",
        witness_head="46808ea",
        vault_state="PRIVATE_RING_II // 0.00 V DC (ALL RIGHTS RESERVED)",
    ),
)


def compute_monolith_merkle_root() -> str:
    acc = hashlib.sha256(b"RELIKVIEHALLEN_0xABCDEF00_GENESIS").digest()
    for m in RING_II_MONOLITHS:
        leaf = bytes.fromhex(m.sha256_seal())
        acc = hashlib.sha256(acc + leaf).digest()
    return acc.hex()


class TestMonolithIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.repo_root = pathlib.Path(__file__).resolve().parent
        cls.readme_path = cls.repo_root / "README.md"
        cls.license_path = cls.repo_root / "LICENSE"
        cls.notice_path = cls.repo_root / "NOTICE"
        cls.cff_path = cls.repo_root / "CITATION.cff"
        cls.zenodo_path = cls.repo_root / ".zenodo.json"
        cls.readme_text = cls.readme_path.read_text(encoding="utf-8")
        cls.license_text = cls.license_path.read_text(encoding="utf-8")
        cls.notice_text = cls.notice_path.read_text(encoding="utf-8")
        cls.cff_text = cls.cff_path.read_text(encoding="utf-8")
        cls.zenodo_text = cls.zenodo_path.read_text(encoding="utf-8")

    def test_00_zero_ip_leakage_and_merkle_root(self) -> None:
        self.assertEqual(len(RING_II_MONOLITHS), 16)
        merkle = compute_monolith_merkle_root()
        self.assertEqual(len(merkle), 64)
        root_prefix = "* **Monolith Master Merkle Root (`SHA-256`):** `"
        root_lines = [line for line in self.readme_text.splitlines() if line.startswith(root_prefix)]
        self.assertEqual(root_lines, [f"{root_prefix}{merkle}`"], "README master Merkle root mismatch")
        self.assertIn("ALL RIGHTS RESERVED", self.readme_text)
        self.assertIn("ALL RIGHTS RESERVED", self.license_text)
        self.assertIn("All Rights Reserved", self.notice_text)
        self.assertIn("LicenseRef-AllRightsReserved", self.cff_text)
        self.assertIn("ALL RIGHTS RESERVED", self.zenodo_text)
        self.assertIn('"access_right": "closed"', self.zenodo_text)
        self.assertNotIn("MIT License", self.license_text)
        self.assertNotIn("MIT License", self.notice_text)
        for open_lic in ('"MIT"', "'MIT'", "license: MIT", "Apache", "GPL", "CC-BY"):
            self.assertNotIn(open_lic, self.cff_text)
            self.assertNotIn(open_lic, self.zenodo_text)
        self.assertIn("INSPIRED_BY != IMPLEMENTS != PROVES", self.readme_text)
        forbidden_tokens = (
            "Permission is hereby granted, free of charge",
            "Apache License, Version 2.0",
            "GNU GENERAL PUBLIC LICENSE",
            "/home/" + "sololyset",
        )
        for token in forbidden_tokens:
            self.assertNotIn(token, self.readme_text)
            self.assertNotIn(token, self.license_text)
            self.assertNotIn(token, self.notice_text)
            self.assertNotIn(token, self.cff_text)
            self.assertNotIn(token, self.zenodo_text)

    def _verify_monolith_card(self, index: int) -> None:
        m = RING_II_MONOLITHS[index]
        seal_prefix = m.sha256_seal()[:16]
        self.assertEqual(len(m.witness_head), 7)
        self.assertIn(m.monolith_id, self.readme_text)
        self.assertIn(m.codename, self.readme_text)
        self.assertIn(m.witness_head, self.readme_text)
        self.assertIn(seal_prefix, self.readme_text)
        self.assertIn(m.vault_state, self.readme_text)

    def test_01_monolith_i_gemini_core(self) -> None:
        self._verify_monolith_card(0)

    def test_02_monolith_ii_brahman(self) -> None:
        self._verify_monolith_card(1)

    def test_03_monolith_iii_kreativsystems(self) -> None:
        self._verify_monolith_card(2)

    def test_04_monolith_iv_rtdra(self) -> None:
        self._verify_monolith_card(3)

    def test_05_monolith_v_aic_coaching(self) -> None:
        self._verify_monolith_card(4)

    def test_06_monolith_vi_tondersheeld(self) -> None:
        self._verify_monolith_card(5)

    def test_07_monolith_vii_fase_speil(self) -> None:
        self._verify_monolith_card(6)

    def test_08_monolith_viii_infranett(self) -> None:
        self._verify_monolith_card(7)

    def test_09_monolith_ix_orgelkraft(self) -> None:
        self._verify_monolith_card(8)

    def test_10_monolith_x_gscx_battery(self) -> None:
        self._verify_monolith_card(9)

    def test_11_monolith_xi_femos_nitrogenase(self) -> None:
        self._verify_monolith_card(10)

    def test_12_monolith_xii_rosetta_omni_codex(self) -> None:
        self._verify_monolith_card(11)

    def test_13_monolith_xiii_carbon_bench(self) -> None:
        self._verify_monolith_card(12)

    def test_14_monolith_xiv_omega_gate_qnx(self) -> None:
        self._verify_monolith_card(13)

    def test_15_monolith_xv_kosmos(self) -> None:
        self._verify_monolith_card(14)

    def test_16_monolith_xvi_realiseringsgrammatikk(self) -> None:
        self._verify_monolith_card(15)


if __name__ == "__main__":
    if sys.argv[1:] == ["--print-seals"]:
        print(
            f"[MONOLITT // 0xABCDEF00] Displaying 16 Sovereign Monolith Seals "
            f"(Merkle: {compute_monolith_merkle_root()[:16]}...)"
        )
        for m in RING_II_MONOLITHS:
            print(
                f"  {m.monolith_id:<13} | {m.codename:<30} | "
                f"{m.witness_head} | {m.sha256_seal()[:16]} | {m.vault_state}"
            )
        print(f"  MERKLE_ROOT   | {compute_monolith_merkle_root()}")
        sys.exit(0)
    test_args = sys.argv[:1] + sys.argv[2:] if sys.argv[1:2] == ["--verify"] else sys.argv
    unittest.main(argv=test_args, verbosity=2)

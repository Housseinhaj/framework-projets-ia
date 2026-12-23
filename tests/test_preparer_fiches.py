"""Deux projets fictifs : chacun ses fiches, rien d'écrasé, rien dans le framework."""

from pathlib import Path
import hashlib
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/preparer_fiches.py"


def empreinte(dossier: Path) -> dict[str, str]:
    return {
        str(f.relative_to(dossier)): hashlib.sha256(f.read_bytes()).hexdigest()
        for f in sorted(dossier.rglob("*"))
        if f.is_file() and ".git" not in f.parts and "__pycache__" not in f.parts
    }


class PreparerFichesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="framework-fiches-test-")
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.reserve = base / "reserve-fictive"
        self.ecole = base / "ecole-fictive"
        self.reserve.mkdir()
        self.ecole.mkdir()
        self.avant = empreinte(ROOT)

    def tearDown(self) -> None:
        self.assertEqual(self.avant, empreinte(ROOT), "Le framework a été modifié")

    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args], capture_output=True, check=False
        )

    def test_deux_projets_ne_se_melangent_pas(self) -> None:
        self.assertEqual(self.run_script(str(self.reserve)).returncode, 0)
        statut = self.reserve / "projet/STATUT.md"
        statut.write_bytes(b"reserve fictive\n")
        avant = empreinte(self.reserve)
        self.assertEqual(self.run_script(str(self.ecole)).returncode, 0)
        self.assertEqual(avant, empreinte(self.reserve))
        self.assertTrue((self.ecole / "projet/STATUT.md").is_file())
        self.assertNotEqual((self.ecole / "projet/STATUT.md").read_bytes(), statut.read_bytes())

    def test_une_fiche_remplie_n_est_jamais_ecrasee(self) -> None:
        (self.reserve / "projet").mkdir()
        fiche = self.reserve / "projet/PROFIL.md"
        fiche.write_bytes(b"deja rempli\n")
        for _ in range(2):
            self.assertEqual(self.run_script(str(self.reserve)).returncode, 0)
        self.assertEqual(fiche.read_bytes(), b"deja rempli\n")

    def test_refuse_le_framework(self) -> None:
        for cible in (ROOT, ROOT / "exemples"):
            self.assertNotEqual(self.run_script(str(cible)).returncode, 0)

    def test_refuse_un_dossier_absent(self) -> None:
        absent = Path(self.temp.name) / "absent"
        self.assertNotEqual(self.run_script(str(absent)).returncode, 0)
        self.assertFalse(absent.exists())

    def test_dry_run_ne_cree_rien(self) -> None:
        self.assertEqual(self.run_script("--dry-run", str(self.reserve)).returncode, 0)
        self.assertFalse((self.reserve / "projet").exists())

    def test_refuse_un_lien_vers_un_autre_projet(self) -> None:
        self.assertEqual(self.run_script(str(self.reserve)).returncode, 0)
        try:
            (self.ecole / "projet").symlink_to(self.reserve / "projet", target_is_directory=True)
        except OSError:
            self.skipTest("Liens symboliques indisponibles sur ce système")
        self.assertNotEqual(self.run_script(str(self.ecole)).returncode, 0)


if __name__ == "__main__":
    unittest.main()

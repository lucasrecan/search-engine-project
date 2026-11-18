
import unittest
from lib_embedding import similarite_cosinus


class TestSimilariteCosinus(unittest.TestCase):

    def test_vecteurs_identiques(self):
        resultat = similarite_cosinus([1, 0], [1, 0])
        self.assertAlmostEqual(resultat, 1.0)

    def test_vecteurs_perpendiculaires(self):
        resultat = similarite_cosinus([1, 0], [0, 1])
        self.assertAlmostEqual(resultat, 0.0)

    def test_produit_scalaire_nul(self):
        resultat = similarite_cosinus([1, 1], [1, -1])
        self.assertAlmostEqual(resultat, 0.0)

    def test_calcul_non_trivial(self):
        resultat = similarite_cosinus([3, 4], [4, 3])
        self.assertAlmostEqual(resultat, 0.96)

    def test_vecteur_nul(self):
        resultat = similarite_cosinus([0, 0], [1, 0])
        self.assertEqual(resultat, 0.0)


if __name__ == "__main__":
    unittest.main()

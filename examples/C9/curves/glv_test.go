package curves

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestWNAF(t *testing.T) {
	for _, w := range []uint{2, 4, 5} {
		for k := int64(1); k < 5000; k++ {
			ds := WNAF(k, w)
			var s int64
			for i := len(ds) - 1; i >= 0; i-- {
				s = 2*s + ds[i]
			}
			if s != k {
				t.Fatalf("w=%d k=%d: digits give %d", w, k, s)
			}
			for i, d := range ds {
				if d == 0 {
					continue
				}
				if d%2 == 0 || d >= 1<<(w-1) || d <= -(1<<(w-1)) {
					t.Fatalf("w=%d k=%d: bad digit %d", w, k, d)
				}
				for j := i + 1; j < i+int(w) && j < len(ds); j++ {
					if ds[j] != 0 {
						t.Fatalf("w=%d k=%d: digits %d and %d too close", w, k, i, j)
					}
				}
			}
		}
	}
	// 1000 = 2^10 - 2^5 + 2^3 in the non-adjacent form (w = 2).
	ds := WNAF(1000, 2)
	want := map[int]int64{3: 1, 5: -1, 10: 1}
	for i, d := range ds {
		if d != want[i] {
			t.Fatalf("NAF of 1000: digit %d is %d", i, d)
		}
	}
}

func TestGLVToy(t *testing.T) {
	// y^2 = x^3 + 10 over F_1033 has 1039 points; beta = 195, lambda = 140.
	E := Curve{0, 10, 1033}
	G := Point{X: 2, Y: 179}
	if !E.On(G) || E.Order(G) != 1039 {
		t.Fatal("toy curve")
	}
	phiG := Point{X: 195 * 2 % 1033, Y: 179}
	if l, _ := E.Mul(140, G); l != phiG {
		t.Fatalf("140 G = %v, phi(G) = %v", l, phiG)
	}
	// The basis (22, -15), (15, 37) and 1000 G = -2 G + 22 phi(G).
	if Mod(22-15*140, 1039) != 0 || Mod(15+37*140, 1039) != 0 || 22*37+15*15 != 1039 {
		t.Fatal("toy basis")
	}
	a, _ := E.Mul(2, G)
	b, _ := E.Mul(22, phiG)
	s, _ := E.Add(E.Neg(a), b)
	if k, _ := E.Mul(1000, G); s != k {
		t.Fatalf("-2G + 22 phi(G) = %v, 1000 G = %v", s, k)
	}
}

func TestGLVSecp256k1(t *testing.T) {
	E, G := Secp256k1, Secp256k1G
	one, three := big.NewInt(1), big.NewInt(3)
	if !E.On(G) {
		t.Fatal("G is not on the curve")
	}
	if new(big.Int).Exp(E.Beta, three, E.P).Cmp(one) != 0 || E.Beta.Cmp(one) == 0 {
		t.Fatal("beta is not a cube root of 1")
	}
	if new(big.Int).Exp(E.Lambda, three, E.N).Cmp(one) != 0 || E.Lambda.Cmp(one) == 0 {
		t.Fatal("lambda is not a cube root of 1")
	}
	if !E.Mul(E.N, G).Inf {
		t.Fatal("nG != O")
	}
	if l := E.Mul(E.Lambda, G); l.X.Cmp(E.Phi(G).X) != 0 || l.Y.Cmp(G.Y) != 0 {
		t.Fatal("lambda G != phi(G)")
	}
	for _, v := range [][2]*big.Int{E.V1, E.V2} {
		z := new(big.Int).Mul(v[1], E.Lambda)
		if z.Add(z, v[0]).Mod(z, E.N).Sign() != 0 {
			t.Fatal("basis vector not in the lattice")
		}
	}
	det := new(big.Int).Mul(E.V1[0], E.V2[1])
	if det.Sub(det, new(big.Int).Mul(E.V1[1], E.V2[0])).Cmp(E.N) != 0 {
		t.Fatal("det != n")
	}
	rng := rand.New(rand.NewSource(1))
	maxBits := 0
	for i := 0; i < 1000; i++ {
		k := new(big.Int).Rand(rng, E.N)
		k1, k2 := E.Decompose(k)
		z := new(big.Int).Mul(k2, E.Lambda)
		if z.Add(z, k1).Sub(z, k).Mod(z, E.N).Sign() != 0 {
			t.Fatal("k1 + k2 lambda != k")
		}
		for _, h := range []*big.Int{k1, k2} {
			if b := new(big.Int).Abs(h).BitLen(); b > maxBits {
				maxBits = b
			}
		}
		if i < 5 {
			R := E.Add(E.Mul(k1, G), E.Mul(k2, E.Phi(G)))
			S := E.Mul(k, G)
			if R.X.Cmp(S.X) != 0 || R.Y.Cmp(S.Y) != 0 {
				t.Fatal("k1 G + k2 phi(G) != kG")
			}
		}
	}
	if maxBits > 129 {
		t.Fatalf("halves of %d bits", maxBits)
	}
	t.Logf("largest half: %d bits", maxBits)
}

// The embedding degree of secp256k1 is larger than 2^10.
func TestSecp256k1Degree(t *testing.T) {
	one := big.NewInt(1)
	x := big.NewInt(1)
	for j := 1; j <= 1<<10; j++ {
		x.Mul(x, Secp256k1.P).Mod(x, Secp256k1.N)
		if x.Cmp(one) == 0 {
			t.Fatalf("embedding degree %d", j)
		}
	}
}

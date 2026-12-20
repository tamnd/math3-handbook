package ecc

import (
	"math/big"
	"math/rand/v2"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

func bi(n int64) *big.Int { return big.NewInt(n) }

// The toy exchange of the chapter on y^2 = x^3 + x + 1 over F_101.
func TestExchangeF101(t *testing.T) {
	E := ellcurve.NewFp(101, 0, 0, 0, 1, 1)
	G := E.PointInt(8, 4)
	if k, _ := E.Order(G, 200); k != 105 {
		t.Fatalf("order of G = %d, want 105", k)
	}
	want := map[int64][2]int64{2: {91, 1}, 6: {11, 38}, 11: {93, 84}, 47: {64, 66}, 52: {6, 83}, 66: {32, 28}}
	for n, xy := range want {
		R, _, _, _ := DoubleAdd(E, bi(n), G)
		if !E.Equal(R, E.PointInt(xy[0], xy[1])) {
			t.Errorf("%dG = %s, want (%d, %d)", n, E.FormatPoint(R), xy[0], xy[1])
		}
	}
	A, _, _, _ := DoubleAdd(E, bi(6), G)
	B, _, _, _ := DoubleAdd(E, bi(11), G)
	KA, _, _, _ := DoubleAdd(E, bi(6), B)
	KB, _, _, _ := DoubleAdd(E, bi(11), A)
	if !E.Equal(KA, KB) || !E.Equal(KA, E.PointInt(32, 28)) {
		t.Errorf("shared keys %s and %s, want (32, 28)", E.FormatPoint(KA), E.FormatPoint(KB))
	}
}

// Double-and-add makes L - 1 doublings and s - 1 additions.
func TestDoubleAddCost(t *testing.T) {
	E := ellcurve.NewFp(101, 0, 0, 0, 1, 1)
	G := E.PointInt(8, 4)
	for _, c := range []struct{ n, dbl, add int64 }{{100, 6, 2}, {89, 6, 3}, {66, 6, 1}, {1, 0, 0}} {
		_, d, a, _ := DoubleAdd(E, bi(c.n), G)
		if int64(d) != c.dbl || int64(a) != c.add {
			t.Errorf("n = %d: %d doublings and %d additions, want %d and %d", c.n, d, a, c.dbl, c.add)
		}
	}
}

// The ladder, double-and-add and ellcurve.MulBig agree on 10^4 random n.
func TestLadderAgrees(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 2026))
	E, G := Toy.E, Toy.G
	for i := range 10000 {
		// 10^4 random n of 16 bits, and every 100th of 64 bits
		n := new(big.Int).SetUint64(r.Uint64() >> 48)
		if i%100 == 0 {
			n.SetUint64(r.Uint64())
		}
		A, _, _, err1 := DoubleAdd(E, n, G)
		B, err2 := Ladder(E, n, G)
		if err1 != nil || err2 != nil {
			t.Fatalf("n = %v: errors %v %v", n, err1, err2)
		}
		if !E.Equal(A, B) {
			t.Fatalf("n = %v: double-and-add %s, ladder %s", n, E.FormatPoint(A), E.FormatPoint(B))
		}
		if i%100 == 0 {
			if C, err := E.MulBig(n, G); err != nil || !E.Equal(A, C) {
				t.Fatalf("n = %v: double-and-add %s, MulBig %s", n, E.FormatPoint(A), E.FormatPoint(C))
			}
		}
	}
}

// 455839 = 599 * 761 splits on y^2 = x^3 + 5x - 5 with P = (1, 1) during
// the computation of 8!P, and not before.
func TestECM455839(t *testing.T) {
	n := bi(455839)
	if f, _ := ECMCurve(n, 5, 1, 1, 7); f != nil {
		t.Fatalf("found %v with bound 7", f)
	}
	f, k := ECMCurve(n, 5, 1, 1, 100)
	if f == nil || f.Int64() != 599 || k != 8 {
		t.Fatalf("got %v at k = %d, want 599 at k = 8", f, k)
	}
	if q := new(big.Int).Quo(n, f); q.Int64() != 761 {
		t.Fatalf("cofactor %v, want 761", q)
	}
}

// The exercise: 1715 = 5 * 7^3 on y^2 = x^3 + 4x + 1 with P = (0, 1).
func TestECM1715(t *testing.T) {
	f, k := ECMCurve(bi(1715), 4, 0, 1, 20)
	if f == nil || f.Int64() != 5 || k != 4 {
		t.Fatalf("got %v at k = %d, want 5 at k = 4", f, k)
	}
}

// The computing exercise: two primes of 12 digits, bound 10^4. Curve
// a = 17 finds p at k = 6329. With ECC_LONG set, the test also checks that
// the curves a = 1, ..., 16 fail.
func TestECMTwelveDigits(t *testing.T) {
	p, q := bi(100000000003), bi(999999999989)
	for _, x := range []*big.Int{p, q} {
		if !x.ProbablyPrime(20) {
			t.Fatalf("%v is not prime", x)
		}
	}
	n := new(big.Int).Mul(p, q)
	if os.Getenv("ECC_LONG") != "" {
		// the full search over the curves a = 1, ..., 17 takes minutes
		f, a, k := ECM(n, 10000, 50)
		if f == nil || f.Cmp(p) != 0 || a != 17 || k != 6329 {
			t.Fatalf("got %v on curve a = %d at k = %d, want %v on a = 17 at k = 6329", f, a, k, p)
		}
		return
	}
	f, k := ECMCurve(n, 17, 0, 1, 10000)
	if f == nil || f.Cmp(p) != 0 || k != 6329 {
		t.Fatalf("got %v at k = %d on curve a = 17, want %v at k = 6329", f, k, p)
	}
}

// The toy group has prime order N.
func TestToyGroup(t *testing.T) {
	for _, g := range []Group{Toy, Small} {
		if !g.N.ProbablyPrime(20) || !g.E.OnCurve(g.G) {
			t.Fatalf("bad group %v", g.E)
		}
		if R, _, _, _ := DoubleAdd(g.E, g.N, g.G); !R.Inf {
			t.Fatalf("NG = %s, want O", g.E.FormatPoint(R))
		}
	}
}

func TestToyECDH(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for range 20 {
		a := new(big.Int).SetUint64(r.Uint64())
		b := new(big.Int).SetUint64(r.Uint64())
		if Toy.Shared(a, Toy.Public(b)).Cmp(Toy.Shared(b, Toy.Public(a))) != 0 {
			t.Fatal("the two shared keys differ")
		}
	}
}

// The signature by hand of the chapter, and the repeated nonce.
func TestSmallECDSA(t *testing.T) {
	d, k := bi(13), bi(20)
	Q := Small.Public(d)
	if !Small.E.Equal(Q, Small.E.PointInt(41, 75)) {
		t.Fatalf("Q = %s, want (41, 75)", Small.E.FormatPoint(Q))
	}
	s1, _ := Small.Sign(d, bi(50), k)
	s2, _ := Small.Sign(d, bi(31), k)
	if s1.R.Int64() != 61 || s1.S.Int64() != 11 || s2.S.Int64() != 59 {
		t.Fatalf("signatures %v and %v, want (61, 11) and (61, 59)", s1, s2)
	}
	if !Small.Verify(Q, bi(50), s1) || !Small.Verify(Q, bi(31), s2) || Small.Verify(Q, bi(51), s1) {
		t.Fatal("verification fails")
	}
	kk, dd, err := Small.RecoverKey(bi(50), bi(31), s1, s2)
	if err != nil || kk.Int64() != 20 || dd.Int64() != 13 {
		t.Fatalf("recovered k = %v, d = %v (%v), want 20 and 13", kk, dd, err)
	}
}

func TestToyECDSA(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	d := new(big.Int).SetUint64(r.Uint64() >> 4)
	Q := Toy.Public(d)
	h1, h2 := Toy.Hash([]byte("first message")), Toy.Hash([]byte("second message"))
	k := new(big.Int).SetUint64(r.Uint64() >> 4)
	s1, err1 := Toy.Sign(d, h1, k)
	s2, err2 := Toy.Sign(d, h2, k)
	if err1 != nil || err2 != nil {
		t.Fatal(err1, err2)
	}
	if !Toy.Verify(Q, h1, s1) || !Toy.Verify(Q, h2, s2) || Toy.Verify(Q, h2, s1) {
		t.Fatal("verification fails")
	}
	_, dd, err := Toy.RecoverKey(h1, h2, s1, s2)
	if err != nil || dd.Cmp(new(big.Int).Mod(d, Toy.N)) != 0 {
		t.Fatalf("recovered %v, want %v", dd, d)
	}
}

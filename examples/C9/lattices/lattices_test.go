package lattices

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

var (
	good  = [][]int64{{1, 3}, {3, -2}}
	bad   = [][]int64{{23, 14}, {37, 23}}
	three = [][]int64{{1, 1, 1}, {-1, 0, 2}, {3, 5, 6}}
)

func norm2(v []int64) int64 {
	var s int64
	for _, x := range v {
		s += x * x
	}
	return s
}

// det2 returns the squared determinant of a basis, the product of the
// squared lengths of its Gram-Schmidt vectors.
func det2(b [][]int64) *big.Rat {
	_, _, bb := GramSchmidt(b)
	p := big.NewRat(1, 1)
	for _, x := range bb {
		p.Mul(p, x)
	}
	return p
}

func TestRunningLattice(t *testing.T) {
	red, swaps := LLL(bad, big.NewRat(3, 4))
	same(t, "first squared length", norm2(red[0]), int64(10))
	same(t, "second squared length", norm2(red[1]), int64(13))
	same(t, "swaps", swaps, 3)
	same(t, "squared determinant", det2(red).RatString(), "121")
	same(t, "squared determinant of the bad basis", det2(bad).RatString(), "121")
}

func TestRankThree(t *testing.T) {
	red, swaps := LLL(three, big.NewRat(3, 4))
	same(t, "swaps", swaps, 2)
	want := [][]int64{{0, 1, 0}, {1, 0, 1}, {-1, 0, 2}}
	for i := range want {
		for j := range want[i] {
			same(t, "entry", red[i][j], want[i][j])
		}
	}
	_, _, bb := GramSchmidt(red)
	same(t, "bb", bb[0].RatString()+" "+bb[1].RatString()+" "+bb[2].RatString(), "1 2 9/2")
}

// TestRandomBases checks the two conditions of an LLL-reduced basis, the
// determinant and the bound |b_1| <= 2^((n-1)/4) det^(1/n) on random bases
// of rank 10.
func TestRandomBases(t *testing.T) {
	rng := rand.New(rand.NewPCG(10, 10))
	delta := big.NewRat(3, 4)
	half := big.NewRat(1, 2)
	const n = 10
	for trial := 0; trial < 20; trial++ {
		b := make([][]int64, n)
		for i := range b {
			b[i] = make([]int64, n)
			for j := range b[i] {
				b[i][j] = rng.Int64N(201) - 100
			}
		}
		d := det2(b)
		if d.Sign() == 0 {
			continue
		}
		red, _ := LLL(b, delta)
		same(t, "squared determinant", det2(red).Cmp(d), 0)
		_, mu, bb := GramSchmidt(red)
		for k := 1; k < n; k++ {
			for j := 0; j < k; j++ {
				if new(big.Rat).Abs(mu[k][j]).Cmp(half) > 0 {
					t.Errorf("trial %d: |mu[%d][%d]| > 1/2", trial, k, j)
				}
			}
			bound := new(big.Rat).Mul(mu[k][k-1], mu[k][k-1])
			bound.Sub(delta, bound)
			bound.Mul(bound, bb[k-1])
			if bb[k].Cmp(bound) < 0 {
				t.Errorf("trial %d: the Lovasz condition fails at %d", trial, k)
			}
		}
		df, _ := d.Float64()
		lhs := float64(norm2(red[0]))
		rhs := math.Pow(2, float64(n-1)/2) * math.Pow(df, 1.0/n)
		if lhs > rhs {
			t.Errorf("trial %d: |b_1|^2 = %g > %g", trial, lhs, rhs)
		}
	}
}

func TestBabai(t *testing.T) {
	target := []*big.Rat{big.NewRat(6, 1), big.NewRat(4, 1)}
	c, w := NearestPlane(good, target)
	same(t, "good coefficients", [2]int64{c[0], c[1]}, [2]int64{2, 1})
	same(t, "good point", w[0].RatString()+" "+w[1].RatString(), "5 4")
	c, w = NearestPlane(bad, target)
	same(t, "bad coefficients", [2]int64{c[0], c[1]}, [2]int64{-1, 1})
	same(t, "bad point", w[0].RatString()+" "+w[1].RatString(), "14 9")
}

func TestRegev(t *testing.T) {
	const n, m, q = 4, 80, 521
	rng := rand.New(rand.NewPCG(4, 521))
	wrong, largest := 0, int64(0)
	for run := 0; run < 10000; run++ {
		pk, s := RegevGen(rng, n, m, q)
		mu := rng.Int64N(2)
		u, v := RegevEnc(rng, pk, mu)
		if RegevDec(s, q, u, v) != mu {
			wrong++
		}
		e := RegevValue(s, q, u, v)
		if mu == 1 {
			e = RegevValue(s, q, u, v-(q-1)/2)
		}
		largest = max(largest, e, -e)
	}
	same(t, "wrong decryptions", wrong, 0)
	if 4*largest+2 >= q {
		t.Errorf("largest error sum %d is not below q/4 - 1/2", largest)
	}
	t.Logf("largest error sum in 10000 runs: %d", largest)
	near(t, "leftover bound", LeftoverBound(n, m, q), 2.8175e-6, 1e-9)
	if LeftoverBound(4, 20, 97) < 1 {
		t.Errorf("the leftover bound for q = 97, m = 20 should exceed 1")
	}
}

func TestGauss(t *testing.T) {
	near(t, "s = 1", GaussTail(1), 0.0864348, 1e-7)
	near(t, "s = 1.5", GaussTail(1.5), 0.00170288, 1e-8)
	near(t, "s = 2", GaussTail(2), 6.97468e-6, 1e-11)
}

func TestToyCurve(t *testing.T) {
	c := Toy
	same(t, "G on the curve", mod(c.G.Y*c.G.Y-(c.G.X*c.G.X*c.G.X+c.A*c.G.X+c.B), c.P), int64(0))
	same(t, "N G", c.Mul(c.N, c.G), Point{Inf: true})
	count := int64(1) // the point at infinity
	for x := int64(0); x < c.P; x++ {
		for y := int64(0); y < c.P; y++ {
			if mod(y*y-(x*x*x+c.A*x+c.B), c.P) == 0 {
				count++
			}
		}
	}
	same(t, "number of points", count, c.N)
}

// TestNonceAttack checks the count of signatures that the text prints:
// with 10 signatures whose nonces are below 256, the attack finds the key
// in every one of 100 runs.
func TestNonceAttack(t *testing.T) {
	wins := Toy.NonceRate(1021, 10, 100, 256)
	same(t, "wins with 10 signatures", wins, 100)
}

// TestNonceTable prints the table of the text. It takes about 20 minutes:
// LATW_TABLE=1 go test -run Table -v -timeout 1h.
func TestNonceTable(t *testing.T) {
	if os.Getenv("LATW_TABLE") == "" {
		t.Skip("set LATW_TABLE=1 to print the table")
	}
	for m := 4; m <= 10; m++ {
		t.Logf("m = %2d: %4d of 1000", m, Toy.NonceRate(1021, m, 1000, 256))
	}
}

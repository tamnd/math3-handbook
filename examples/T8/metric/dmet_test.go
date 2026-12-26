package metric

import (
	"fmt"
	"math"
	"math/big"
	"slices"
	"testing"
)

// trunc writes x with d decimals, cut toward 0, as the text does for "...".
func trunc(x float64, d int) string {
	p := math.Pow(10, float64(d))
	return fmt.Sprintf("%.*f", d, math.Trunc(x*p)/p)
}

func same(t *testing.T, name, got, want string) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %s, want %s", name, got, want)
	}
}

func rat(t *testing.T, name string, got *big.Rat, a, b int64) {
	t.Helper()
	if got.Cmp(big.NewRat(a, b)) != 0 {
		t.Errorf("%s = %s, want %d/%d", name, got, a, b)
	}
}

func psi1(q int) float64 { return 1 / (float64(q) * math.Log(float64(q))) }
func psi2(q int) float64 { return psi1(q) / math.Log(float64(q)) }

// The table of Section 11.1.
func TestTable(t *testing.T) {
	if psi1(2) < 0.5 || psi1(3) > 0.5 || psi2(2) < 1 || psi2(3) > 0.5 {
		t.Error("sizes of psi")
	}
	want := []struct {
		q              int
		s1, u1, s2, u2 string
	}{
		{10, "0.0347", "0.0347", "0.0150", "0.0150"},
		{30, "0.4989", "0.4864", "0.1808", "0.1808"},
		{100, "0.8649", "0.7254", "0.2735", "0.2711"},
		{300, "1.1250", "0.8260", "0.3244", "0.3150"},
		{1000, "1.3578", "0.8833", "0.3615", "0.3442"},
	}
	for _, w := range want {
		for _, f := range []struct {
			psi  func(int) float64
			s, u string
		}{{psi1, w.s1, w.u1}, {psi2, w.s2, w.u2}} {
			same(t, "sum", trunc(MeasureSum(10, w.q, f.psi), 4), f.s)
			lo, hi := UnionBounds(10, w.q, f.psi)
			same(t, "lower bound", trunc(lo, 4), f.u)
			same(t, "upper bound", trunc(hi, 4), f.u)
			if lo > hi || hi-lo > 1e-6 {
				t.Errorf("bounds %v %v", lo, hi)
			}
		}
	}
}

// The overlaps of Section 11.3 and of the exercises.
func TestOverlap(t *testing.T) {
	d := Differences(12, 18)
	for _, k := range []int{1, 5, 7, 11, 13, 17} {
		if d[6*k] != 4 {
			t.Errorf("distance %d/36: %d pairs", k, d[6*k])
		}
	}
	if len(d) != 6 || Phi(12) != 4 || Phi(18) != 6 {
		t.Error("fractions for 12 and 18")
	}
	half, quarter, eighth := big.NewRat(1, 2), big.NewRat(1, 4), big.NewRat(1, 8)
	rat(t, "1/2", Overlap(12, 18, half, half), 1, 6)
	rat(t, "1/4", Overlap(12, 18, quarter, quarter), 1, 36)
	rat(t, "1/8", Overlap(12, 18, eighth, eighth), 0, 1)
	rat(t, "4, 5", Overlap(4, 5, half, half), 1, 2)
	for q := 2; q <= 30; q++ {
		for r := 2; r <= 30; r++ {
			for _, s := range []*big.Rat{half, quarter, eighth, big.NewRat(2, 7)} {
				x, y := Overlap(q, r, s, quarter), IntervalOverlap(q, r, s, quarter)
				if x.Cmp(y) != 0 {
					t.Fatalf("%d %d: %s and %s", q, r, x, y)
				}
				if q != r && x.Cmp(mul(big.NewRat(8, 1), mul(s, quarter))) > 0 {
					t.Fatalf("%d %d: the bound of the lemma fails", q, r)
				}
			}
		}
	}
}

// The graph of Section 11.4: psi = 1/8 and at least twice the product.
func TestGraph(t *testing.T) {
	s, edges := big.NewRat(1, 8), 0
	for q := 2; q <= 60; q++ {
		for r := q + 1; r <= 60; r++ {
			prod := big.NewRat(int64(2*Phi(q)*Phi(r)), int64(16*q*r))
			if Overlap(q, r, s, s).Cmp(prod) >= 0 {
				edges++
			}
		}
	}
	if edges != 34 {
		t.Errorf("%d edges", edges)
	}
}

// One block of the counterexample in Section 11.3, and the one of the exercise.
func TestBlock(t *testing.T) {
	block := func(n int, eps float64) (sum, reduced float64) {
		for q := 2; q <= n; q++ {
			if n%q == 0 {
				s := eps * float64(q) / float64(n)
				sum += s
				reduced += s * float64(Phi(q)) / float64(q)
			}
		}
		return sum, reduced
	}
	s, r := block(30030, 0.25)
	same(t, "sum", trunc(s, 4), "0.8055")
	same(t, "reduced", trunc(r, 4), "0.2499")
	s, r = block(30, 0.1)
	if math.Abs(s-71.0/300) > 1e-12 || math.Abs(r-29.0/300) > 1e-12 {
		t.Error("block for 30")
	}
}

// The covers of Section 11.5 for tau = 4.
func TestCover(t *testing.T) {
	cover := func(from, to int, s float64) (sum float64) {
		for q := from; q <= to; q++ {
			sum += float64(Phi(q)) * math.Pow(2/math.Pow(float64(q), 4), s)
		}
		return sum
	}
	same(t, "s = 0.5", trunc(cover(10, 100, 0.5), 2), "2.01")
	same(t, "s = 0.5, next", trunc(cover(100, 1000, 0.5), 2), "1.98")
	same(t, "s = 0.6", trunc(cover(10, 100, 0.6), 2), "0.56")
	same(t, "s = 0.6, next", trunc(cover(100, 1000, 0.6), 2), "0.22")
}

// The game of Section 11.6: Bob plays for the simplest fraction, for the
// golden ratio and for 3/5.
func TestGame(t *testing.T) {
	theta := new(big.Rat).SetFrac64(4181, 6765)
	first := Ball{theta, big.NewRat(1, 64)}
	b := first
	for q := int64(1); q < 1000; q *= 4 {
		if len(Danger(b, q, 4*q, big.NewRat(1, 512))) > 0 {
			t.Error("a dangerous fraction in a ball around the golden ratio")
		}
		b.R = mul(b.R, big.NewRat(1, 16))
	}
	starts := []*big.Rat{theta, big.NewRat(3, 5), big.NewRat(1, 2), big.NewRat(0, 1), big.NewRat(355, 1130)}
	bobs := []func(Ball) Ball{Toward(big.NewRat(3, 5)), Toward(theta), func(a Ball) Ball { return Toward(Simplest(a))(a) }}
	for _, z := range starts {
		for _, bob := range bobs {
			last, _ := Play(Ball{z, big.NewRat(1, 64)}, 5, bob)
			for q := int64(1); q < 1024; q++ {
				p := new(big.Rat).SetFrac(nearest(mul(last.C, big.NewRat(q, 1))), big.NewInt(q))
				d := sub(last.C, p)
				if sub(d.Abs(d), last.R).Cmp(big.NewRat(1, 512*q*q)) < 0 {
					t.Fatalf("q = %d: too near", q)
				}
			}
			if a := CommonQuotients(last); slices.Max(a[1:]) > 512 {
				t.Errorf("partial quotients %v", a)
			}
		}
	}
	half := big.NewRat(1, 2)
	last, n := Play(Ball{half, big.NewRat(1, 64)}, 5, Toward(half))
	t.Log(n, last.C.FloatString(12), CommonQuotients(last))
	if a := CommonQuotients(last); slices.Max(a[1:]) != 47 {
		t.Errorf("game for 1/2: partial quotients %v", a)
	}
}

// The strips of Section 11.7 and the sum for psi(r) = 1/r^2.
func TestStrips(t *testing.T) {
	for _, w := range []struct {
		q    int
		want string
	}{{10, "12.89"}, {100, "23.97"}, {1000, "35.17"}} {
		s := 4.0
		for r := 2; r <= w.q; r++ {
			s += 8 * float64(Phi(r)) / float64(r*r)
		}
		same(t, "sum", trunc(s, 2), w.want)
	}
	for r := 1; r <= 40; r++ {
		n := 0
		for x := -r; x <= r; x++ {
			for y := -r; y <= r; y++ {
				if max(x, -x, y, -y) == r && gcd(max(x, -x), max(y, -y)) == 1 {
					n++
				}
			}
		}
		if n != 8*Phi(r) {
			t.Errorf("%d primitive vectors of norm %d", n, r)
		}
	}
	// On the grid of the points (i/n, j/n) + (1/2n, 1/2n) the two strips
	// |x + 2y| < 1/8 and |2x - y| < 1/8 modulo 1 share 1/16 of the points.
	const n = 400
	both, one := 0, 0
	near := func(k int) bool { k = ((k % (2 * n)) + 2*n) % (2 * n); return 8*min(k, 2*n-k) < 2*n }
	for i := range n {
		for j := range n {
			x, y := 2*i+1, 2*j+1
			if near(x + 2*y) {
				one++
				if near(2*x - y) {
					both++
				}
			}
		}
	}
	if one*4 != n*n || both*16 != n*n {
		t.Errorf("shares %d and %d", one, both)
	}
}

// The products of Section 11.8 for the square roots of 2 and 3.
func TestLittlewood(t *testing.T) {
	e := new(big.Int).Exp(big.NewInt(10), big.NewInt(30), nil)
	root := func(k int64) *big.Int {
		x := new(big.Int).Mul(e, e)
		return x.Sqrt(x.Mul(x, big.NewInt(k)))
	}
	r2, r3 := root(2), root(3)
	dist := func(q int64, r *big.Int) float64 {
		x := new(big.Int).Mul(big.NewInt(q), r)
		x.Mod(x, e)
		if y := new(big.Int).Sub(e, x); y.Cmp(x) < 0 {
			x = y
		}
		f, _ := new(big.Rat).SetFrac(x, e).Float64()
		return f
	}
	best, where := 1.0, []int64{}
	for q := int64(1); q <= 200000; q++ {
		if v := float64(q) * dist(q, r2) * dist(q, r3); v < best {
			best, where = v, append(where, q)
		}
	}
	if !slices.Equal(where, []int64{1, 4, 7, 12, 15, 41, 10864}) {
		t.Errorf("records at %v", where)
	}
	same(t, "41", trunc(41*dist(41, r2)*dist(41, r3), 5), "0.00995")
	same(t, "10864", trunc(best, 5), "0.00465")
}

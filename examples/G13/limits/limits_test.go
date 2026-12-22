package limits

import (
	"fmt"
	"math/big"
	"math/rand"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func add(f, g Laurent) Laurent {
	h := Laurent{}
	for _, s := range []Laurent{f, g} {
		for e, c := range s {
			if h[e] == nil {
				h[e] = new(big.Rat)
			}
			h[e].Add(h[e], c)
		}
	}
	return h
}

func mul(f, g Laurent) Laurent {
	h := Laurent{}
	for e, c := range f {
		for d, b := range g {
			h = add(h, Laurent{e + d: new(big.Rat).Mul(c, b)})
		}
	}
	return h
}

// sameQ compares two points of projective space over Q.
func sameQ(a, b []*big.Rat) bool {
	zero := true
	for i := range a {
		zero = zero && a[i].Sign() == 0
		for j := range a {
			if new(big.Rat).Mul(a[i], b[j]).Cmp(new(big.Rat).Mul(a[j], b[i])) != 0 {
				return false
			}
		}
	}
	return !zero
}

// sameP compares two points of projective space over F_p.
func sameP(a, b []*big.Int, p *big.Int) bool {
	zeroA, zeroB := true, true
	for i := range a {
		zeroA = zeroA && new(big.Int).Mod(a[i], p).Sign() == 0
		zeroB = zeroB && new(big.Int).Mod(b[i], p).Sign() == 0
		for j := range a {
			d := new(big.Int).Mul(a[i], b[j])
			if d.Sub(d, new(big.Int).Mul(a[j], b[i])).Mod(d, p).Sign() != 0 {
				return false
			}
		}
	}
	return !zeroA && !zeroB
}

func TestLimitText(t *testing.T) {
	one := rat(1, 1)
	for _, c := range []struct {
		f    []Laurent
		want string
	}{
		{[]Laurent{{1: one}, {2: one}, {3: one}}, "[1/1 0/1 0/1]"},
		{[]Laurent{{2: one}, {1: one}, {0: one}}, "[0/1 0/1 1/1]"},
		{[]Laurent{{-1: one}, {-2: one}, {0: one}}, "[0/1 1/1 0/1]"},
		{[]Laurent{{1: one, 2: rat(5, 1)}, {1: rat(-3, 1)}, {}}, "[1/1 -3/1 0/1]"},
	} {
		if got := fmt.Sprint(Limit(c.f)); got != c.want {
			t.Errorf("%v: got %s, want %s", c.f, got, c.want)
		}
	}
}

// A change of coordinates M(t) that is invertible at t = 0 changes the limit by M(0), and a common factor changes
// nothing.
func TestLimitCoordinates(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	poly := func(low, high int) Laurent {
		f := Laurent{}
		for e := low; e <= high; e++ {
			f[e] = rat(int64(r.Intn(7)-3), int64(1+r.Intn(3)))
		}
		return f
	}
	for range 100 {
		const n = 3
		var f [n]Laurent
		for i := range f {
			f[i] = poly(-2+r.Intn(3), 2)
		}
		f[r.Intn(n)][1] = rat(1, 1) // f is not 0
		g, p := f, Limit(f[:])
		// Elementary steps: add a polynomial multiple of one entry to another.
		for range 6 {
			i, j := r.Intn(n), r.Intn(n)
			if i == j {
				continue
			}
			c := poly(0, 2)
			g[i] = add(g[i], mul(c, g[j]))
			p[i] = new(big.Rat).Add(p[i], new(big.Rat).Mul(c[0], p[j]))
		}
		s := poly(-1, 1)
		s[-1] = rat(2, 3)
		for i := range g {
			g[i] = mul(s, g[i])
		}
		if q := Limit(g[:]); !sameQ(p, q) {
			t.Fatalf("limit %v, expected %v", q, p)
		}
	}
}

// The point (2/3 : 4/5) = (5 : 6) of the text and of the figure of the reductions. The coordinate is u = b/a.
func TestReduceText(t *testing.T) {
	for p, want := range map[int64][2]int64{2: {1, 0}, 3: {1, 0}, 5: {0, 1}, 7: {1, 4}, 11: {1, 10}, 13: {1, 9}} {
		q := big.NewInt(p)
		w := []*big.Int{big.NewInt(want[0]), big.NewInt(want[1])}
		if r := Reduce([]*big.Rat{rat(2, 3), rat(4, 5)}, q); !sameP(r, w, q) {
			t.Errorf("p = %d: got %v, want %v", p, r, want)
		}
	}
}

// The exercise: 100 random points of P^3 over Q and the primes below 30, by two methods.
func TestReduceCommonDenominator(t *testing.T) {
	r := rand.New(rand.NewSource(30))
	changed := 0
	for range 100 {
		a := make([]*big.Rat, 4)
		for i := range a {
			a[i] = rat(int64(r.Intn(201)-100), int64(1+r.Intn(100)))
		}
		a[r.Intn(4)] = rat(1, 30)
		z := Primitive(a)
		for _, p := range []int64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29} {
			q := big.NewInt(p)
			x := Reduce(a, q)
			if !sameP(x, z, q) {
				t.Fatalf("%v modulo %d: %v and %v", a, p, x, z)
			}
			zeros := 0
			for i := range x {
				if x[i].Sign() == 0 && a[i].Sign() != 0 {
					zeros++
				}
			}
			if zeros > 0 {
				changed++
			}
		}
	}
	t.Logf("in %d of 1000 cases a nonzero coordinate reduces to 0", changed)
}

package smooth

import (
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G13/spec"
)

func TestDual(t *testing.T) {
	if got := Taylor([]int{1, 2, 0, 1}, 2, 5); got != (Dual{3, 4}) {
		t.Errorf("x^3 + 2x + 1 at 2 over F_5: %v", got)
	}
	if got := Taylor([]int{0, 1, 0, 0, 1}, 1, 6); got != (Dual{2, 5}) {
		t.Errorf("x^4 + x at 1 over Z/6: %v", got)
	}
	for a := range 7 { // x^7 over F_7 has the values of x and the derivative 0
		if got := Taylor([]int{0, 0, 0, 0, 0, 0, 0, 1}, a, 7); got != (Dual{a, 0}) {
			t.Errorf("x^7 at %d: %v", a, got)
		}
	}
	for range 200 { // compare with the rule m x^(m-1)
		m := 2 + rand.IntN(50)
		c := make([]int, 1+rand.IntN(8))
		for i := range c {
			c[i] = rand.IntN(m)
		}
		a, want, power := rand.IntN(m), 0, 1
		for i := 1; i < len(c); i++ {
			want = (want + i*c[i]*power) % m
			power = power * a % m
		}
		if got := Taylor(c, a, m); got.B != want%m {
			t.Errorf("%v at %d modulo %d: %v, want %d", c, a, m, got, want)
		}
	}
}

func size(g Curve) *big.Int {
	N := resultant(det(g.matrix(g.dy())), det(g.matrix(g.dx())))
	return N.Abs(N)
}

func TestTwoCubics(t *testing.T) {
	first := Curve{New(0, 1, 0, -1), nil, New(1)}
	second := Curve{New(0, 1, 0, -1), New(1), New(1)}
	if N := size(first); N.Int64() != 4096 {
		t.Errorf("first curve: N = %v", N)
	}
	if N := size(second); N.Int64() != 37*37 {
		t.Errorf("second curve: N = %v", N)
	}
	bad, ok := Bad(first)
	if !ok || len(bad) != 1 || !slices.Equal(bad[2], []int{1, 0, 0, 0, 1}) { // (x + 1)^4
		t.Errorf("first curve: %v %v", bad, ok)
	}
	bad, ok = Bad(second)
	if !ok || len(bad) != 1 || !slices.Equal(bad[37], []int{32, 1}) { // x - 5
		t.Errorf("second curve: %v %v", bad, ok)
	}
}

func TestExercises(t *testing.T) {
	keys := func(g Curve) []int {
		bad, ok := Bad(g)
		if !ok {
			t.Errorf("no answer for %v", g)
		}
		var ps []int
		for p := range bad {
			ps = append(ps, p)
		}
		slices.Sort(ps)
		return ps
	}
	for _, c := range []struct {
		name string
		g    Curve
		want []int
	}{
		{"y^2 = x^3 + 1", Curve{New(-1, 0, 0, -1), nil, New(1)}, []int{2, 3}},
		{"y = x^5", Curve{New(0, 0, 0, 0, 0, -1), New(1)}, nil},
		{"x^2 + y^2 = 1", Curve{New(-1, 0, 1), nil, New(1)}, []int{2}},
		{"x^2 + y^2 = 3", Curve{New(-3, 0, 1), nil, New(1)}, []int{2, 3}},
		{"y^2 = 2x", Curve{New(0, -2), nil, New(1)}, []int{2}},
		{"y^2 = x^3 - 25x", Curve{New(0, 25, 0, -1), nil, New(1)}, []int{2, 5}},
	} {
		if got := keys(c.g); !slices.Equal(got, c.want) {
			t.Errorf("%s: %v, want %v", c.name, got, c.want)
		}
	}
	if _, ok := Bad(Curve{New(0, 0, -1), nil, New(1)}); ok { // y^2 = x^2 is singular over Q
		t.Errorf("y^2 = x^2 has an answer")
	}
	// The 50 curves y^2 + y = x^3 + ax + b: the bad primes are those of 64a^3 + 27(4b + 1)^2.
	count, best := map[int]int{}, 0
	for a := int64(-2); a <= 2; a++ {
		for b := int64(0); b <= 9; b++ {
			got := keys(Curve{New(-b, -a, 0, -1), New(1), New(1)})
			d := 64*a*a*a + 27*(4*b+1)*(4*b+1)
			if want := primes(big.NewInt(d)); !slices.Equal(got, want) {
				t.Errorf("a = %d, b = %d: %v, want %v", a, b, got, want)
			}
			for _, p := range got {
				count[p]++
				best = max(best, p)
			}
			if len(got) == 1 {
				count[0]++
			}
		}
	}
	t.Logf("50 curves: 3 is bad for %d, 5 for %d, 7 for %d, 11 for %d, 13 for %d; one bad prime: %d; largest %d", count[3], count[5],
		count[7], count[11], count[13], count[0], best)
}

// special reports whether the curve has a singular point over the closure of F_p with the given x in F_p.
func special(g Curve, x, p int) bool {
	R := spec.Poly{P: p}
	at := func(h Curve) []int {
		c := make([]int, len(h))
		for j, f := range h {
			for i := len(f) - 1; i >= 0; i-- {
				c[j] = (c[j]*x + int(new(big.Int).Mod(f[i], big.NewInt(int64(p))).Int64())) % p
			}
		}
		return R.Reduce(c)
	}
	d, _, _ := spec.Gcd(R, at(g), at(g.dx()))
	d, _, _ = spec.Gcd(R, d, at(g.dy()))
	return len(d) != 1
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(10, 13))
	answers := 0
	for range 150 {
		g := make(Curve, 2+rng.IntN(3))
		for j := range g {
			c := make([]int64, 1+rng.IntN(4))
			for i := range c {
				c[i] = int64(rng.IntN(7) - 3)
			}
			g[j] = New(c...)
		}
		g[len(g)-1] = New(1)
		var bad map[int][]int
		ok := false
		if N := size(g); N.Sign() != 0 && N.BitLen() < 40 { // small enough for the trial division
			bad, ok = Bad(g)
			answers++
		}
		for _, p := range []int{2, 3, 5, 7, 11} {
			D := Singular(g, p)
			for x := range p {
				value := 0
				for i := len(D) - 1; i >= 0; i-- {
					value = (value*x + D[i]) % p
				}
				if (value == 0) != special(g, x, p) {
					t.Fatalf("%v at x = %d modulo %d: D = %v", g, x, p, D)
				}
			}
			if _, found := bad[p]; ok && found != (len(D) != 1) {
				t.Fatalf("%v: p = %d", g, p)
			}
		}
	}
	if answers < 50 {
		t.Errorf("only %d answers", answers)
	}
}

func TestNode(t *testing.T) { // y^2 = x^3 + x^2 over F_5 has the only singular point (0, 0)
	if D := Singular(Curve{New(0, 0, -1, -1), nil, New(1)}, 5); !slices.Equal(D, []int{0, 1}) {
		t.Errorf("D_5 = %v", D)
	}
}

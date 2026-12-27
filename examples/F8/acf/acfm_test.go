package acf

import (
	"math/big"
	"math/rand"
	"slices"
	"testing"
)

// The tests compare Exists with a second decision. For b in F_p^m, some x in
// the algebraic closure of F_p solves the system if and only if the gcd g of
// the specialized equations has a root that is not a root of q. The test
// finds this with gcds in F_p[x], not with a search over the field.

func mod(a, p int64) int64 { return ((a % p) + p) % p }

// spec puts b for y in u and reduces the coefficients modulo p.
func spec(u UPoly, b []int64, p int64) []int64 {
	bs := make([]*big.Int, len(b))
	for i, v := range b {
		bs[i] = big.NewInt(v)
	}
	r := make([]int64, len(u))
	m := big.NewInt(p)
	for k := range u {
		r[k] = new(big.Int).Mod(u[k].Eval(bs), m).Int64()
	}
	return trimP(r)
}

func trimP(a []int64) []int64 {
	n := len(a)
	for n > 0 && a[n-1] == 0 {
		n--
	}
	return a[:n]
}

func inv(a, p int64) int64 {
	return new(big.Int).ModInverse(big.NewInt(a), big.NewInt(p)).Int64()
}

// divmod divides a by b != 0 in F_p[x].
func divmod(a, b []int64, p int64) (q, r []int64) {
	r = append([]int64(nil), a...)
	if len(r) < len(b) {
		return nil, trimP(r)
	}
	q = make([]int64, len(r)-len(b)+1)
	li := inv(b[len(b)-1], p)
	for len(r) >= len(b) {
		s := len(r) - len(b)
		t := mod(r[len(r)-1]*li, p)
		q[s] = t
		for k := range b {
			r[s+k] = mod(r[s+k]-t*b[k], p)
		}
		r = trimP(r)
	}
	return trimP(q), r
}

// gcd returns the monic gcd in F_p[x]; the gcd of 0 and 0 is 0.
func gcd(a, b []int64, p int64) []int64 {
	for len(b) > 0 {
		_, r := divmod(a, b, p)
		a, b = b, r
	}
	if len(a) == 0 {
		return a
	}
	li := inv(a[len(a)-1], p)
	out := make([]int64, len(a))
	for k := range a {
		out[k] = mod(a[k]*li, p)
	}
	return out
}

// decide is the second decision for P and q at b in characteristic p.
func decide(P []UPoly, q UPoly, b []int64, p int64) bool {
	var g []int64
	for _, u := range P {
		g = gcd(g, spec(u, b, p), p)
	}
	qb := spec(q, b, p)
	if len(g) == 0 {
		return len(qb) > 0
	}
	for {
		t := gcd(g, qb, p)
		if len(t) <= 1 {
			break
		}
		g, _ = divmod(g, t, p)
	}
	return len(g) > 1
}

// points lists F_p^m.
func points(m int, p int64) [][]int64 {
	out := [][]int64{{}}
	for range m {
		var next [][]int64
		for _, b := range out {
			for v := range p {
				next = append(next, append(slices.Clone(b), v))
			}
		}
		out = next
	}
	return out
}

func randPoly(r *rand.Rand, m int) Poly {
	s := Int(int64(r.Intn(5) - 2))
	for i := range m {
		s = s.Add(Y(i).Mul(Int(int64(r.Intn(5) - 2))))
	}
	return s
}

func randU(r *rand.Rand, m, deg int) UPoly {
	a := make([]Poly, deg+1)
	for k := range a {
		a[k] = randPoly(r, m)
	}
	return NewUPoly(a...)
}

func TestResultant(t *testing.T) {
	n := big.NewInt
	if v := Resultant(n(-3), n(2), n(-1), n(-2)); v.Sign() != 0 {
		t.Errorf("R(-3, 2, -1, -2) = %v, want 0", v)
	}
	for k := int64(-5); k <= 5; k++ {
		if v := Resultant(n(0), n(-1), n(k), n(1)); v.Int64() != 4-k*k {
			t.Errorf("t = %d: R = %v, want %d", k, v, 4-k*k)
		}
	}
	// In characteristic p, R = 0 if and only if gcd(f, g) is not constant.
	for _, p := range []int64{2, 3, 5} {
		for _, b := range points(4, p) {
			f := []int64{b[1], b[0], 1}
			g := []int64{b[3], b[2], 1}
			r := Resultant(n(b[0]), n(b[1]), n(b[2]), n(b[3]))
			zero := new(big.Int).Mod(r, n(p)).Sign() == 0
			if zero != (len(gcd(f, g, p)) > 1) {
				t.Errorf("p = %d, %v: R = %v and gcd disagree", p, b, r)
			}
		}
	}
}

func TestPrem(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	const p = 101
	for range 200 {
		g := randU(r, 1, r.Intn(5))
		u := randU(r, 1, r.Intn(3))
		if u.IsZero() {
			continue
		}
		d, e := u.Deg(), g.Deg()
		rem := Prem(g, u)
		if rem.Deg() >= d {
			t.Fatalf("deg prem(%v, %v) = %d >= %d", g, u, rem.Deg(), d)
		}
		k := max(e-d+1, 0)
		// c^k g - r is a multiple of u: check it at points with c(b) != 0.
		diff := g.Scale(C(u.Lead()).Pow(k)[0]).Sub(rem)
		for b := range int64(p) {
			ub := spec(u, []int64{b}, p)
			if len(ub) != d+1 {
				continue
			}
			if _, rr := divmod(spec(diff, []int64{b}, p), ub, p); len(rr) != 0 {
				t.Fatalf("c^k g - prem(g, p) is not a multiple of p at y = %d", b)
			}
		}
	}
	if !Prem(C(Int(1)), C(Int(7))).IsZero() {
		t.Error("prem(1, 7) is not 0")
	}
}

func TestRuns(t *testing.T) {
	y := Y(0)
	one := C(Int(1))
	// Exists x (y x - 1 = 0) is y != 0.
	e1 := Exists([]UPoly{NewUPoly(Int(-1), y)}, one)
	// Exists x (x^2 - y = 0 and x != 0) is y != 0.
	e2 := Exists([]UPoly{NewUPoly(y.Neg(), Int(0), Int(1))}, X())
	for _, m := range []int64{0, 2, 3, 7} {
		for b := int64(-3); b <= 3; b++ {
			want := b != 0
			if m > 1 {
				want = mod(b, m) != 0
			}
			if e1.Holds([]int64{b}, m) != want || e2.Holds([]int64{b}, m) != want {
				t.Errorf("m = %d, y = %d: got %v, %v; want %v", m, b, e1.Holds([]int64{b}, m), e2.Holds([]int64{b}, m), want)
			}
		}
	}
	// Exists x (a x^2 + b x + c = 0) is a != 0 or b != 0 or c = 0.
	e3 := Exists([]UPoly{NewUPoly(Y(2), Y(1), Y(0))}, one)
	for _, p := range []int64{2, 5} {
		for _, b := range points(3, p) {
			want := b[0] != 0 || b[1] != 0 || b[2] == 0
			if e3.Holds(b, p) != want {
				t.Errorf("p = %d, (a, b, c) = %v: got %v", p, b, !want)
			}
		}
	}
	t.Logf("Exists x (y x - 1 = 0): %v", e1)
}

func TestTwoQuadratics(t *testing.T) {
	f := NewUPoly(Y(1), Y(0), Int(1))
	g := NewUPoly(Y(3), Y(2), Int(1))
	e := Exists([]UPoly{f, g}, C(Int(1)))
	for _, p := range []int64{2, 3, 5} {
		for _, b := range points(4, p) {
			n := func(i int) *big.Int { return big.NewInt(b[i]) }
			r := Resultant(n(0), n(1), n(2), n(3))
			want := new(big.Int).Mod(r, big.NewInt(p)).Sign() == 0
			if e.Holds(b, p) != want {
				t.Errorf("p = %d, %v: Exists and R = 0 disagree", p, b)
			}
		}
	}
}

func TestExistsAgainstGcd(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := range 300 {
		m := 1 + trial%2
		P := make([]UPoly, 1+r.Intn(3))
		for i := range P {
			P[i] = randU(r, m, 1+r.Intn(2))
		}
		q := randU(r, m, r.Intn(3))
		e := Exists(P, q)
		for _, p := range []int64{3, 5} {
			for _, b := range points(m, p) {
				if got, want := e.Holds(b, p), decide(P, q, b, p); got != want {
					t.Fatalf("P = %v, q = %v, p = %d, b = %v: got %v, want %v", P, q, p, b, got, want)
				}
			}
		}
	}
}

func TestCubes(t *testing.T) {
	cube := []int64{0, 0, 0, 1}
	if v := Values(cube, 5); !slices.Equal(v, []int64{0, 1, 3, 2, 4}) {
		t.Errorf("cubes in F_5: %v", v)
	}
	if v := Values(cube, 7); !slices.Equal(v, []int64{0, 1, 1, 6, 1, 6, 6}) {
		t.Errorf("cubes in F_7: %v", v)
	}
	if !IsBijection(cube, 11) || IsBijection(cube, 7) || !IsBijection(cube, 5) {
		t.Error("cube map: wrong bijection test")
	}
}

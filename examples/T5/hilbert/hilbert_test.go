package hilbert

import (
	"math/big"
	"math/rand"
	"reflect"
	"slices"
	"testing"
)

var primes = []int64{2, 3, 5, 7}

func nonzero(r *rand.Rand, n int64) int64 {
	for {
		if a := r.Int63n(2*n+1) - n; a != 0 {
			return a
		}
	}
}

func pow(p int64, n int) int64 {
	m := int64(1)
	for ; n > 0; n-- {
		m *= p
	}
	return m
}

// hasZero searches for a zero modulo p^n with a coordinate that is a unit. The
// table set[2s+u] says if s is a value of the first coordinates, where u = 1
// means that one of them is a unit.
func hasZero(a []int64, p int64, n int) bool {
	m := pow(p, n)
	var sq []int64 // the squares modulo m, in the same form 2s+u
	seen := make([]bool, 2*m)
	for x := int64(0); x < m; x++ {
		k := 2 * (x * x % m)
		if x%p != 0 {
			k++
		}
		if !seen[k] {
			seen[k] = true
			sq = append(sq, k)
		}
	}
	set := []int64{0}
	for _, c := range a {
		c = (c%m + m) % m
		next := make([]bool, 2*m)
		for _, z := range sq {
			for _, y := range set {
				next[2*((y/2+c*(z/2))%m)+(y|z)&1] = true
			}
		}
		set = set[:0]
		for k, ok := range next {
			if ok {
				set = append(set, int64(k))
			}
		}
	}
	return slices.Contains(set, 1)
}

// reduced removes squares of p from an entry.
func reduced(a, p int64) int64 {
	for a%(p*p) == 0 {
		a /= p * p
	}
	return a
}

// The formulas against a search for solutions modulo p^5.
func TestSymbolSearch(t *testing.T) {
	for _, p := range []int64{2, 3, 5} {
		top := int64(13)
		if p == 5 { // the search is slow
			top = 5
		}
		for a := -top; a <= top; a++ {
			for b := a; b <= top; b++ {
				if a == 0 || b == 0 {
					continue
				}
				want := -1
				if hasZero([]int64{reduced(a, p), reduced(b, p), -1}, p, 5) {
					want = 1
				}
				if s := Symbol(a, b, p); s != want {
					t.Errorf("(%d, %d)_%d = %d, want %d", a, b, p, s, want)
				}
			}
		}
	}
}

func TestSymbolRules(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 20000; i++ {
		a, b, c := nonzero(r, 1000), nonzero(r, 1000), nonzero(r, 1000)
		for _, p := range []int64{Inf, 2, 3, 5, 7, 11, 13, 997} {
			if Symbol(a, b*c, p) != Symbol(a, b, p)*Symbol(a, c, p) || Symbol(a, b, p) != Symbol(b, a, p) {
				t.Fatalf("not bimultiplicative: %d %d %d at %d", a, b, c, p)
			}
			if Symbol(a, -a, p) != 1 || Symbol(a, b, p) != Symbol(Class(a, p), Class(b, p), p) {
				t.Fatalf("rules fail: %d %d at %d", a, b, p)
			}
			if a+b != 0 && Symbol(a, b, p) != Symbol(a+b, -a*b, p) {
				t.Fatalf("(a, b) = (a + b, -ab) fails: %d %d at %d", a, b, p)
			}
		}
	}
}

// change replaces two entries by the entries of an equivalent binary form.
func change(r *rand.Rand, a []int64, p int64) []int64 {
	b := append([]int64(nil), a...)
	i := r.Intn(len(b))
	j := (i + 1 + r.Intn(len(b)-1)) % len(b)
	x, y := r.Int63n(9), r.Int63n(9)
	if s := b[i]*x*x + b[j]*y*y; s != 0 {
		b[i], b[j] = Class(s, p), Class(Class(s, p)*Class(b[i], p)*Class(b[j], p), p)
	}
	return b
}

func TestInvariants(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for i := 0; i < 5000; i++ {
		p := primes[r.Intn(4)]
		a := make([]int64, 2+r.Intn(4))
		for j := range a {
			a[j] = nonzero(r, 100)
		}
		b := a
		for j := 0; j < 6; j++ {
			b = change(r, b, p)
		}
		if !Equivalent(a, b, p) {
			t.Fatalf("%v and %v are equivalent over Q_%d", a, b, p)
		}
	}
}

func forms(c []int64, n int) [][]int64 {
	if n == 0 {
		return [][]int64{nil}
	}
	var out [][]int64
	for _, f := range forms(c, n-1) {
		for _, e := range c {
			if n == 1 || f[len(f)-1] <= e {
				out = append(out, append(append([]int64(nil), f...), e))
			}
		}
	}
	return out
}

func classes(p int64) []int64 {
	var c []int64
	seen := map[int64]bool{}
	for a := int64(1); a < 8*p*p; a++ {
		if e := Class(a, p); !seen[e] {
			seen[e] = true
			c = append(c, e)
		}
	}
	return c
}

// All forms of rank 1 to 5 with entries from the classes: the decision against a
// search modulo 32 or p^3, and the numbers of classes and of anisotropic classes.
func TestAllForms(t *testing.T) {
	for _, c := range []struct {
		p           int64
		n           int
		count, none []int
	}{
		{2, 5, []int{8, 15, 16, 16, 16}, []int{8, 14, 8, 1, 0}},
		{3, 3, []int{4, 7, 8, 8, 8}, []int{4, 6, 4, 1, 0}},
		{5, 3, []int{4, 7, 8, 8, 8}, []int{4, 6, 4, 1, 0}},
	} {
		cl := classes(c.p)
		for n := 1; n <= 5; n++ {
			type inv struct {
				d   int64
				eps int
			}
			all, none := map[inv]bool{}, map[inv]bool{}
			for _, f := range forms(cl, n) {
				d, eps := Invariants(f, c.p)
				iso := Isotropic(f, c.p)
				all[inv{d, eps}] = true
				if !iso {
					none[inv{d, eps}] = true
				}
				if n <= 4 && iso != hasZero(f, c.p, c.n) {
					t.Fatalf("%v over Q_%d: Isotropic = %v", f, c.p, iso)
				}
			}
			if len(all) != c.count[n-1] || len(none) != c.none[n-1] {
				t.Errorf("Q_%d, rank %d: %d classes, %d anisotropic", c.p, n, len(all), len(none))
			}
		}
	}
}

func TestZero(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	const n = 40
	for i := 0; i < 4000; i++ {
		p := []int64{2, 3, 5, 7, 11, 101}[r.Intn(6)]
		a := make([]int64, 1+r.Intn(6))
		for j := range a {
			a[j] = nonzero(r, 500)
		}
		x := Zero(a, p, n)
		if (x != nil) != Isotropic(a, p) {
			t.Fatalf("%v over Q_%d: Zero = %v", a, p, x)
		}
		if x == nil {
			continue
		}
		s, unit := new(big.Int), false
		for j, c := range a {
			y := new(big.Int).Mul(x[j], x[j])
			s.Add(s, y.Mul(y, big.NewInt(c)))
			unit = unit || new(big.Int).Mod(x[j], big.NewInt(p)).Sign() != 0
		}
		if m := big.NewInt(p); !unit || s.Mod(s, m.Exp(m, big.NewInt(n), nil)).Sign() != 0 {
			t.Fatalf("%v over Q_%d: wrong zero %v", a, p, x)
		}
	}
}

// The numbers of the text.
func TestExamples(t *testing.T) {
	places := []int64{Inf, 2, 3, 5, 7, 11, 13, 17}
	bad := func(a, b, c int64) []int64 {
		out := []int64{}
		for _, p := range places {
			if Symbol(-a*c, -b*c, p) == -1 {
				out = append(out, p)
			}
		}
		return out
	}
	for _, c := range []struct {
		a, b, c int64
		want    []int64
	}{
		{1, 1, -5, []int64{}}, {1, 1, -3, []int64{2, 3}}, {1, 1, 1, []int64{Inf, 2}}, {1, 1, 3, []int64{Inf, 3}},
		{1, 1, -15, []int64{2, 3}}, {3, 5, -7, []int64{3, 7}}, {1, 1, -21, []int64{3, 7}},
	} {
		if got := bad(c.a, c.b, c.c); !reflect.DeepEqual(got, c.want) {
			t.Errorf("%v: bad places %v", c, got)
		}
	}
	for _, c := range []struct {
		a    []int64
		p    int64
		d    int64
		eps  int
		zero bool
	}{
		{[]int64{1, 1, 1, 1}, 2, 1, 1, false},
		{[]int64{1, 1, 1, 1}, 3, 1, 1, true},
		{[]int64{1, 3, 5}, 2, 7, 1, true},
		{[]int64{1, 2, 3}, 3, 6, -1, true},
		{[]int64{1, 1, 3, 3}, 3, 1, -1, false},
		{[]int64{1, -5, -2, 10}, 2, 1, 1, false},
	} {
		d, eps := Invariants(c.a, c.p)
		if z := Isotropic(c.a, c.p); d != c.d || eps != c.eps || z != c.zero {
			t.Errorf("%v over Q_%d: d = %d, eps = %d, zero %v", c.a, c.p, d, eps, z)
		}
	}
}

// The exercise with 1000 random forms of rank 3 over Q_2.
func TestRandomForms(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	count, zeros := map[[2]int64]int{}, 0
	for i := 0; i < 1000; i++ {
		a := []int64{nonzero(r, 1000), nonzero(r, 1000), nonzero(r, 1000)}
		d, eps := Invariants(a, 2)
		count[[2]int64{d, int64(eps)}]++
		if Isotropic(a, 2) {
			zeros++
		}
	}
	t.Logf("isotropic: %d, classes: %v", zeros, count)
	if len(count) != 16 || zeros != 583 {
		t.Errorf("%d classes, %d isotropic forms", len(count), zeros)
	}
}

package completion

import (
	"math/rand/v2"
	"slices"
	"testing"
)

var rings = []Ring{{2, true}, {2, false}, {3, true}, {3, false}, {5, true}, {5, false}, {7, true}, {7, false}}

func random(rng *rand.Rand, r Ring, n int) Elem {
	x := make(Elem, n)
	for i := range x {
		x[i] = rng.IntN(r.P)
	}
	return x
}

func TestRingLaws(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for _, r := range rings {
		for range 25 {
			x, y, z := random(rng, r, 30), random(rng, r, 30), random(rng, r, 30)
			if !slices.Equal(r.Mul(x, r.Mul(y, z)), r.Mul(r.Mul(x, y), z)) {
				t.Fatalf("%v: the product is not associative", r)
			}
			if !slices.Equal(r.Add(x, r.Add(y, z)), r.Add(r.Add(x, y), z)) {
				t.Fatalf("%v: the sum is not associative", r)
			}
			if !slices.Equal(r.Mul(x, y), r.Mul(y, x)) || !slices.Equal(r.Add(x, y), r.Add(y, x)) {
				t.Fatalf("%v: not commutative", r)
			}
			if !slices.Equal(r.Mul(x, r.Add(y, z)), r.Add(r.Mul(x, y), r.Mul(x, z))) {
				t.Fatalf("%v: not distributive", r)
			}
			if !slices.Equal(r.Add(x, r.Neg(x)), r.Int(0, 30)) || !slices.Equal(r.Mul(x, r.Int(1, 30)), x) {
				t.Fatalf("%v: wrong 0 or 1", r)
			}
		}
	}
}

func TestInverse(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for _, r := range rings {
		for n := 1; n <= 70; n++ {
			u := random(rng, r, n)
			u[0] = 1 + rng.IntN(r.P-1)
			w, err := r.Inverse(u)
			if err != nil || !slices.Equal(r.Mul(u, w), r.Int(1, n)) {
				t.Fatalf("%v, %d digits: the inverse is wrong", r, n)
			}
		}
		if _, err := r.Inverse(Elem{0, 1}); err == nil {
			t.Fatal("an element of the maximal ideal has no inverse in the ring")
		}
	}
}

// The coefficients of a random rational function over F_p are periodic from some place on.
func TestPeriodicDigits(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 6))
	for i := range 100 {
		r := Ring{[]int{2, 3}[i%2], false}
		const n = 400
		g, h := make(Elem, n), make(Elem, n)
		copy(g, random(rng, r, 5))
		copy(h, random(rng, r, 4))
		h[0] = 1
		w, err := r.Inverse(h)
		if err != nil {
			t.Fatal(err)
		}
		m, start := Period(r.Mul(g, w))
		// the state is a list of 3 coefficients, and the recursion holds from the coefficient 5 on
		if m == 0 || m > 27 || start > 5+27 {
			t.Fatalf("g = %v, h = %v: period %d from %d", g[:5], h[:4], m, start)
		}
	}
}

func root(t *testing.T, r Ring, x Elem, s int) Elem {
	t.Helper()
	y, err := r.SquareRoot(x, s)
	if err != nil {
		t.Fatal(err)
	}
	if !slices.Equal(r.Mul(y, y), x) {
		t.Fatalf("%v is not a root of %v", y, x)
	}
	return y
}

func inverse(t *testing.T, r Ring, x Elem) Elem {
	t.Helper()
	w, err := r.Inverse(x)
	if err != nil {
		t.Fatal(err)
	}
	return w
}

func series(n int, c ...int) Elem {
	x := make(Elem, n)
	copy(x, c)
	return x
}

func want(t *testing.T, got Elem, digits ...int) {
	t.Helper()
	if !slices.Equal(got, Elem(digits)) {
		t.Errorf("got %v, want %v", got, digits)
	}
}

// The numbers of the text.
func TestText(t *testing.T) {
	q7, f7 := Ring{7, true}, Ring{7, false}
	want(t, root(t, q7, q7.Int(2, 8), 3), 3, 1, 2, 6, 1, 2, 1, 2)
	want(t, root(t, q7, q7.Int(8, 4), 1), 1, 4, 2, 1)
	want(t, root(t, f7, series(8, 1, 1), 1), 1, 4, 6, 4, 1, 0, 0, 3)
	q5, f2, f3 := Ring{5, true}, Ring{2, false}, Ring{3, false}
	want(t, inverse(t, q5, q5.Int(3, 6)), 2, 3, 1, 3, 1, 3)
	want(t, inverse(t, q5, q5.Int(7, 7)), 3, 3, 0, 2, 1, 4, 2)
	want(t, inverse(t, f2, series(8, 1, 1, 0, 1)), 1, 1, 1, 0, 1, 0, 0, 1)
	want(t, inverse(t, f2, series(8, 1, 1, 1)), 1, 1, 0, 1, 1, 0, 1, 1)
	want(t, root(t, f3, series(4, 1, 2), 1), 1, 1, 1, 2)
	for _, c := range []struct{ p, period int }{{2, 3}, {3, 8}, {5, 20}} {
		r := Ring{c.p, false}
		if m, start := Period(inverse(t, r, series(200, 1, c.p-1, c.p-1))); m != c.period || start != 0 {
			t.Errorf("p = %d: period %d from %d", c.p, m, start)
		}
	}
}

// The exercise: x has the digit 1 at the places 0, 1, 4, 9, 16, ... and 0 elsewhere.
func TestThousandDigits(t *testing.T) {
	x := make(Elem, 1000)
	for i := 0; i*i < 1000; i++ {
		x[i*i] = 1
	}
	for _, c := range []struct {
		r           Ring
		first, last Elem
		zeros       int
	}{
		{Ring{7, true}, Elem{1, 6, 0, 6, 6, 0, 5, 2, 4, 0}, Elem{6, 5, 6, 5, 5}, 135},
		{Ring{7, false}, Elem{1, 6, 1, 6, 0, 1, 5, 3, 4, 1}, Elem{0, 3, 4, 0, 4}, 142},
	} {
		w := inverse(t, c.r, x)
		if !slices.Equal(c.r.Mul(x, w), c.r.Int(1, 1000)) {
			t.Errorf("%v: the product is not 1", c.r)
		}
		zeros := 0
		for _, s := range w {
			if s == 0 {
				zeros++
			}
		}
		if !slices.Equal(w[:10], c.first) || !slices.Equal(w[995:], c.last) || zeros != c.zeros {
			t.Errorf("%v: got %v, %v and %d zeros", c.r, w[:10], w[995:], zeros)
		}
	}
}

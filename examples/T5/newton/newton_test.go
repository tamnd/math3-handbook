package newton

import (
	"fmt"
	"math/big"
	"math/rand"
	"reflect"
	"sort"
	"testing"
)

func poly(a ...int64) []*big.Int {
	g := make([]*big.Int, len(a))
	for i, c := range a {
		g[i] = big.NewInt(c)
	}
	return g
}

func mul(f, g []*big.Int) []*big.Int {
	h := make([]*big.Int, len(f)+len(g)-1)
	for i := range h {
		h[i] = new(big.Int)
	}
	for i, a := range f {
		for j, b := range g {
			h[i+j].Add(h[i+j], new(big.Int).Mul(a, b))
		}
	}
	return h
}

func show(t []Place) string {
	sort.Slice(t, func(i, j int) bool { return t[i].E*100+t[i].F < t[j].E*100+t[j].F })
	return fmt.Sprint(t)
}

// The polygons of the text.
func TestPolygonText(t *testing.T) {
	for _, c := range []struct {
		g    []*big.Int
		p    int64
		want string
	}{
		{poly(8, 2, 2, 1), 2, "[{0 3 1 2 1} {1 1 2 1 2}]"},
		{poly(16, 2, 0, 1, 1, 1), 2, "[{0 4 1 3 1} {1 1 2 1 2} {3 0 2 0 1}]"},
		{poly(27, 0, 3, 0, 1), 3, "[{0 3 2 1 1} {2 1 2 1 2}]"},
		{poly(25, 0, 10, 0, 0, 1), 5, "[{0 2 2 1 2} {2 1 3 1 3}]"},
		{poly(720, 720, 360, 120, 30, 6, 1), 2, "[{0 4 4 3 4} {4 1 2 1 2}]"},
	} {
		if got := fmt.Sprint(Polygon(c.g, c.p)); got != c.want {
			t.Errorf("p = %d: got %s, want %s", c.p, got, c.want)
		}
	}
}

// Products of linear factors with roots of known valuations.
func TestSlopes(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for _, p := range []int64{2, 3, 5, 7} {
		for n := 0; n < 100; n++ {
			g, want := poly(1), map[int]int{}
			for i := 0; i < 6; i++ {
				v := rng.Intn(4)
				u := 1 + rng.Int63n(200)
				for u%p == 0 {
					u++
				}
				for j := 0; j < v; j++ {
					u *= p
				}
				g = mul(g, poly(-u, 1))
				want[v]++
			}
			for _, s := range Polygon(g, p) {
				if s.E != 1 || want[s.H] != s.L {
					t.Fatalf("p = %d: side %v, want %v", p, s, want)
				}
				delete(want, s.H)
			}
			if len(want) != 0 {
				t.Fatal("a slope is missing", want)
			}
		}
	}
}

// The places of the text, and the sum of the local degrees.
func TestPlacesText(t *testing.T) {
	for _, c := range []struct {
		g    []*big.Int
		p    int64
		want string
	}{
		{poly(-10, 0, 0, 1), 2, "[{3 1}]"},
		{poly(-10, 0, 0, 1), 3, "[{1 1} {2 1}]"},
		{poly(-10, 0, 0, 1), 5, "[{3 1}]"},
		{poly(-10, 0, 0, 1), 7, "[{1 3}]"},
		{poly(-10, 0, 0, 1), 11, "[{1 1} {1 2}]"},
		{poly(-10, 0, 0, 1), 37, "[{1 1} {1 1} {1 1}]"},
		{poly(-2, 0, 0, 0, 1), 2, "[{4 1}]"},
		{poly(-2, 0, 0, 0, 1), 7, "[{1 1} {1 1} {1 2}]"},
		{poly(-8, -2, -1, 1), 2, "[{1 1} {1 1} {1 1}]"},
		{poly(16, 2, 0, 1, 1, 1), 2, "[{1 1} {1 2} {2 1}]"},
		{poly(1, 0, 1), 5, "[{1 1} {1 1}]"},
	} {
		got, ok := Places(c.g, c.p)
		if !ok || show(got) != c.want {
			t.Errorf("p = %d: got %s, want %s", c.p, show(got), c.want)
		}
	}
}

// The family of the exercise: x^4 + ax + b with 1 <= a, b <= 10, p = 2 and 3.
func TestFamily(t *testing.T) {
	want := map[int64]map[string]int{
		2: {"[{1 1} {1 1} {1 2}]": 25, "[{1 1} {1 1} {2 1}]": 1, "[{1 1} {3 1}]": 16,
			"[{1 4}]": 25, "[{2 2}]": 2, "[{4 1}]": 28},
		3: {"[{1 1} {1 1} {1 2}]": 9, "[{1 1} {1 1} {2 1}]": 5, "[{1 1} {1 3}]": 28,
			"[{1 1} {3 1}]": 17, "[{1 2} {1 2}]": 12, "[{1 4}]": 21, "[{2 2}]": 1, "[{4 1}]": 6},
	}
	wantOpen := map[int64]int{2: 2, 3: 0}
	for _, p := range []int64{2, 3} {
		types, open := map[string]int{}, 0
		for a := int64(1); a <= 10; a++ {
			for b := int64(1); b <= 10; b++ {
				if 27*a*a*a*a == 256*b*b*b { // a double root
					continue
				}
				got, ok := Places(poly(b, a, 0, 0, 1), p)
				if !ok {
					open++
					t.Logf("p = %d: not decided for a = %d, b = %d", p, a, b)
					continue
				}
				n := 0
				for _, w := range got {
					n += w.E * w.F
				}
				if n != 4 {
					t.Errorf("p = %d, a = %d, b = %d: sum %d", p, a, b, n)
				}
				types[show(got)]++
			}
		}
		if !reflect.DeepEqual(types, want[p]) || open != wantOpen[p] {
			t.Errorf("p = %d: %v, open %d", p, types, open)
		}
	}
}

// Krasner: over Q_2 a change of x^3 - 2 by multiples of 4 keeps the field, so it
// keeps e = 3. Random cubics near a random irreducible cubic have its places.
func TestKrasner(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for n := 0; n < 200; n++ {
		g := poly(-2+4*rng.Int63n(50), 4*rng.Int63n(50), 4*rng.Int63n(50), 1)
		if got, ok := Places(g, 2); !ok || show(got) != "[{3 1}]" {
			t.Fatal(g, got)
		}
	}
	for n := 0; n < 300; n++ {
		p := []int64{2, 3, 5}[n%3]
		a, b, c := rng.Int63n(50), rng.Int63n(50), rng.Int63n(50)
		disc := a*a*b*b - 4*b*b*b - 4*a*a*a*c - 27*c*c + 18*a*b*c
		if disc == 0 {
			continue
		}
		v := Valuation(big.NewInt(disc), p)
		q := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(3*v+1)), nil)
		g, h := poly(c, b, a, 1), poly(c, b, a, 1)
		for i := 0; i < 3; i++ {
			h[i].Add(h[i], new(big.Int).Mul(q, big.NewInt(rng.Int63n(50))))
		}
		s, ok1 := Places(g, p)
		u, ok2 := Places(h, p)
		if ok1 != ok2 || ok1 && show(s) != show(u) {
			t.Fatal(p, g, h, s, u)
		}
	}
}

package morse

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestCosines(t *testing.T) {
	list, err := TrigPoly{{1, 0, 1, 0}, {0, 1, 1, 0}}.CriticalPoints(20)
	if err != nil || Count(list) != [3]int{1, 2, 1} {
		t.Fatal(Count(list), err)
	}
	for _, p := range list {
		if want := []float64{-2, 0, 2}[p.Index]; math.Abs(p.Value-want) > 1e-12 {
			t.Error(p)
		}
	}
}

// The height of the tilted ring with R = 1 and r = 0.4: the two saddles have
// the values R sin a - r and -R sin a + r.
func TestRing(t *testing.T) {
	const r = 0.4
	for _, s := range []float64{0.15, 0.7, 1} {
		c := math.Sqrt(1 - s*s)
		f := TrigPoly{{0, 1, s, 0}, {1, 1, r * s / 2, 0}, {1, -1, r * s / 2, 0}, {1, 0, r * c, -math.Pi / 2}}
		list, err := f.CriticalPoints(24)
		if err != nil || Count(list) != [3]int{1, 2, 1} {
			t.Fatal(s, Count(list), err)
		}
		for _, p := range list {
			ok := false
			for _, w := range [][]float64{{-s - r}, {s - r, r - s}, {s + r}}[p.Index] {
				ok = ok || math.Abs(p.Value-w) < 1e-12
			}
			if !ok {
				t.Error(s, p)
			}
		}
	}
}

func TestLyingRing(t *testing.T) {
	if _, err := (TrigPoly{{1, 0, 1, 0}}).CriticalPoints(8); err != ErrDegenerate {
		t.Fatal(err)
	}
}

// RandomPoly has all frequencies j, k with |j|, |k| <= d up to sign, with
// normal amplitudes and uniform phases.
func randomPoly(rng *rand.Rand, d int) (f TrigPoly) {
	for j := 0; j <= d; j++ {
		for k := -d; k <= d; k++ {
			if j > 0 || k > 0 {
				f = append(f, Term{j, k, rng.NormFloat64(), 2 * math.Pi * rng.Float64()})
			}
		}
	}
	return
}

// The computer exercise: 200 random polynomials of degree 2.
func TestRandomPolynomials(t *testing.T) {
	rng := rand.New(rand.NewPCG(6, 2026))
	hist := map[int]int{}
	var sum [3]int
	for range 200 {
		list, err := randomPoly(rng, 2).CriticalPoints(30)
		if err != nil {
			t.Fatal(err)
		}
		c := Count(list)
		if c[0] < 1 || c[1]-c[0] < 1 || c[0]-c[1]+c[2] != 0 {
			t.Error(c)
		}
		hist[len(list)]++
		for i := range c {
			sum[i] += c[i]
		}
	}
	t.Log(hist, sum)
}

func randomHeight(rng *rand.Rand, n int) []float64 {
	h := make([]float64, n)
	for i := range h {
		h[i] = rng.Float64()
	}
	return h
}

func check(t *testing.T, k *Complex, h []float64, chi int, two, three [3]int) [3]int {
	t.Helper()
	pair := k.Gradient(h)
	if !k.Acyclic(pair) {
		t.Fatal("closed path")
	}
	c := k.Critical(pair)
	n := [3]int{len(c[0]), len(c[1]), len(c[2])}
	if n[0]-n[1]+n[2] != chi {
		t.Error("Euler characteristic", n)
	}
	if b := k.Betti(pair, 2); b != two {
		t.Error("mod 2", b)
	}
	if b := k.Betti(pair, 3); b != three {
		t.Error("mod 3", b)
	}
	return n
}

func TestDiscrete(t *testing.T) {
	rng := rand.New(rand.NewPCG(6, 2026))
	torus, sphere := [3]int{1, 2, 1}, [3]int{1, 0, 1}
	for range 20 {
		t.Log(check(t, Torus(20, 20, false), randomHeight(rng, 400), 0, torus, torus))
		check(t, Torus(12, 9, true), randomHeight(rng, 108), 0, torus, [3]int{1, 1, 0})
		k, p := Box([3]int{5, 4, 6})
		check(t, k, randomHeight(rng, len(p)), 2, sphere, sphere)
	}
}

// Heights without noise: the grid finds the critical points of the function.
func TestSmoothHeights(t *testing.T) {
	const n = 40
	h := make([]float64, n*n)
	f := TrigPoly{{1, 0, 1, 0.1}, {0, 1, 1.1, 0.2}}
	for i := range h {
		h[i] = f.Value(2*math.Pi*float64(i/n)/n, 2*math.Pi*float64(i%n)/n)
	}
	if c := check(t, Torus(n, n, false), h, 0, [3]int{1, 2, 1}, [3]int{1, 2, 1}); c != [3]int{1, 2, 1} {
		t.Error(c)
	}
	k, p := Box([3]int{6, 6, 6})
	h = h[:0]
	for _, q := range p {
		h = append(h, float64(q[2])+0.01*float64(q[1])+0.0001*float64(q[0]))
	}
	if c := check(t, k, h, 2, [3]int{1, 0, 1}, [3]int{1, 0, 1}); c != [3]int{1, 0, 1} {
		t.Error(c)
	}
}

// A closed path is found: a circle of squares paired all in one direction.
func TestClosedPath(t *testing.T) {
	k := Torus(3, 3, false)
	pair := make([]int, len(k.Dim))
	for i := range pair {
		pair[i] = -1
	}
	// Pair the vertices 0, 1, 2 of a row with the edges to the next vertex.
	for v := range 3 {
		for e, d := range k.Dim {
			if d != 1 {
				continue
			}
			a, b := k.Bd[e][1].Cell, k.Bd[e][0].Cell
			if w := (v + 1) % 3; a == min(v, w) && b == max(v, w) {
				pair[v], pair[e] = e, v
			}
		}
	}
	if k.Acyclic(pair) {
		t.Fatal("closed path not found")
	}
}

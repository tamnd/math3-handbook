package multipliers

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func random(n int, seed int64) []complex128 {
	r := rand.New(rand.NewSource(seed))
	x := make([]complex128, n)
	for i := range x {
		x[i] = complex(r.NormFloat64(), r.NormFloat64())
	}
	return x
}

// In L^2 the norm is the largest absolute value of the symbol.
func TestLowerInL2(t *testing.T) {
	g := Grid{32, 2}
	m := g.Table(func(k []int) complex128 {
		if k[0] == 3 && k[1] == -5 {
			return 2i
		}
		return cmplx.Rect(1/(1+0.1*float64(k[0]*k[0])), float64(k[1]))
	})
	v, _ := g.Lower(m, random(g.Points(), 1), 2, 40)
	near(t, "L2", v, 2, 1e-10)
}

// A translation keeps all norms.
func TestTranslation(t *testing.T) {
	g := Grid{64, 1}
	m := g.Table(func(k []int) complex128 { return cmplx.Rect(1, 2*math.Pi*float64(k[0])*5/64) })
	for _, p := range []float64{1.2, 2, 3, 4, 10} {
		v, _ := g.Lower(m, random(g.Points(), 2), p, 5)
		near(t, "translation", v, 1, 1e-10)
	}
}

// The values of the power method never fall.
func TestNeverFalls(t *testing.T) {
	g := Grid{32, 2}
	m := g.Table(Disc(3))
	x, last := g.Start(3), 0.0
	for s := 0; s < 12; s++ {
		var v float64
		v, x = g.Lower(m, x, 3, 1)
		if v < last-1e-12 {
			t.Errorf("step %d: %v after %v", s, v, last)
		}
		last = v
	}
}

// The multiplier e^{i xi^2} on a period of length 16 and a Gaussian.
func TestChirp(t *testing.T) {
	const length = 16.0
	g := Grid{512, 1}
	m := g.Table(func(k []int) complex128 {
		xi := float64(k[0]) / length
		return cmplx.Rect(1, xi*xi)
	})
	for _, c := range []float64{1, 3, 10} {
		a := math.Pi * c
		x := make([]complex128, g.Size)
		for i := range x {
			s := float64(g.Freq(i)[0]) * length / float64(g.Size)
			x[i] = complex(math.Exp(-math.Pi*a*s*s), 0)
		}
		for _, p := range []float64{4.0 / 3, 2, 4} {
			got := Norm(g.Apply(m, x), p) / Norm(x, p)
			near(t, "chirp", got, Chirp(a, p), 1e-6)
			t.Logf("c=%v p=%.3f ratio %.4f", c, p, got)
		}
	}
}

func TestCounts(t *testing.T) {
	g := Grid{64, 2}
	if n := Count(g.Table(Square(8))); n != 289 {
		t.Errorf("square: %d", n)
	}
	if n := Count(g.Table(Disc(8))); n != 197 {
		t.Errorf("disc: %d", n)
	}
}

// The values of the text: the lower bounds for the square and the disc.
func TestSquareAndDisc(t *testing.T) {
	for _, c := range []struct {
		n, p, steps  int
		square, disc float64
	}{
		{2, 4, 20, 1.2009, 1.1971}, {4, 4, 20, 1.3062, 1.3336}, {8, 4, 20, 1.3889, 1.4790},
		{2, 6, 20, 1.3795, 1.3745}, {4, 6, 20, 1.5374, 1.6396}, {8, 6, 20, 1.7306, 1.9568},
		{2, 8, 20, 1.4714, 1.5111}, {4, 8, 20, 1.8317, 1.9092}, {8, 8, 20, 2.1060, 2.4091},
	} {
		size, band := Room(c.n, c.p)
		g, p := Grid{size, 2}, float64(c.p)
		for i, m := range [][]complex128{g.Table(Square(float64(c.n))), g.Table(Disc(float64(c.n)))} {
			v, x := g.Lower(m, g.Start(p), p, c.steps)
			w := g.Torus(m, x, p, band)
			t.Logf("N=%d p=%d M=%d D=%d shape %d: grid %.4f, torus %.4f", c.n, c.p, size, band, i, v, w)
			if w > v+1e-9 {
				t.Errorf("torus above grid")
			}
			near(t, "torus", w, []float64{c.square, c.disc}[i], 1e-4)
		}
	}
}

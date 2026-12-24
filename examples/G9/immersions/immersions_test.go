package immersions

import (
	"flag"
	"math"
	"math/cmplx"
	"testing"
)

// With -full the crease test covers the whole time intervals, and the triple
// points are counted in 100 frames. This took less than two hours on a busy server.
var full = flag.Bool("full", false, "run the long tests in full")

// The corrugated circle has the length 6 pi up to an error of order 1/N.
func TestLength(t *testing.T) {
	const l = 6 * math.Pi
	gamma := LongLoops(l)
	t.Logf("alpha = %.6f", Swing(1./3))
	for _, N := range []int{10, 30, 100} {
		c := Corrugate(Circle, gamma, N)
		m := 400 * N
		length, far := 0.0, 0.0
		for i := range m {
			x := float64(i) / float64(m)
			p, q := c(x), c(x+1/float64(m))
			length += cmplx.Abs(q - p)
			far = max(far, cmplx.Abs(p-Circle(x)))
		}
		t.Logf("N = %d: length %.4f, distance %.4f", N, length, far)
		if math.Abs(length-l) > l/float64(N) || far > 4/float64(N) {
			t.Error("the error is not of order 1/N")
		}
	}
}

// The turning number stays 2 during a homotopy of 100 steps.
func TestTurning(t *testing.T) {
	const n = 4000
	double := func(x float64) complex128 { return Circle(2 * x) }
	limacon := func(x float64) complex128 { return Circle(x) + 2*Circle(2*x) }
	u, v := Angles(double, n), Angles(limacon, n)
	low := math.Inf(1)
	for i := range 101 {
		turns, least := Turning(Between(u, v, float64(i)/100))
		low = min(low, least)
		if math.Abs(turns-2) > 1e-9 {
			t.Errorf("step %d: turning number %v", i, turns)
		}
	}
	t.Logf("least speed %.4f", low)
}

// No map of the three parts of the eversion has a crease. Without -full only the
// first fiftieth of each time interval is tested.
func TestEversionParts(t *testing.T) {
	for _, c := range []struct {
		name   string
		f      Family
		t0, t1 float64
	}{
		{"unwind", func(a, b, s, t Jet) [3]Jet { return Unwind(a, b, s, t) }, 0, 1},
		{"loosen", func(a, b, s, t Jet) [3]Jet { return Bend(a, b, s, Num(1.5), t) }, 0, 1},
		{"pass", func(a, b, s, t Jet) [3]Jet { return Bend(a, b, s, t, Num(1)) }, 0, 1.5},
	} {
		t.Run(c.name, func(t *testing.T) {
			n := 4
			if !*full {
				c.t1, n = c.t0+(c.t1-c.t0)/50, 2
			}
			r := CreaseTest(c.f, c.t0, c.t1, n, 30, true)
			t.Logf("times %v to %v: %d clear, %d open", c.t0, c.t1, r.Clear, len(r.Open))
			if len(r.Open) > 0 {
				t.Errorf("open box %v", r.Open[0])
			}
		})
	}
}

// The family that pushes the halves of the sphere through each other has a
// crease on the equator at the time 1/2, and the test does not call it clear.
func TestCrease(t *testing.T) {
	flat := func(a, b, s, t Jet) [3]Jet {
		return [3]Jet{a, b, s.Mul(Num(1).Sub(t.Scale(2)))}
	}
	r := CreaseTest(flat, 0, 1, 4, 24, false)
	if len(r.Open) == 0 {
		t.Fatal("the crease was not found")
	}
	far := 0.0
	for _, b := range r.Open {
		far = max(far, math.Abs(b.Mid[2]-0.5)+b.Rad[2])
	}
	t.Logf("%d clear, %d open, |t - 1/2| at most %.4f", r.Clear, len(r.Open), far)
	if far > 0.01 {
		t.Error("an open box is far from the time of the crease")
	}
}

// The triple points of the middle part, in 100 frames, or in 10 without -full.
func TestTriplePoints(t *testing.T) {
	const last = 0.56 // found by this program: the four points are gone after this time
	step := 10
	if *full {
		step = 1
	}
	for i := step; i <= 100; i += step {
		time := 1.5 * float64(i) / 100
		n, want := len(TriplePoints(time)), 0
		if time < last {
			want = 4
		}
		if n != want {
			t.Errorf("t = %.3f: %d triple points, not %d", time, n, want)
		}
	}
	if n := len(TriplePoints(0)); n != 1 {
		t.Errorf("t = 0: %d points, not 1", n)
	}
}

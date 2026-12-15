package buffon

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestCrosses(t *testing.T) {
	// A needle of length 1 at right angles to the lines (s = 1) crosses when its
	// centre is at most 1/2 from a line; a needle along the lines (s = 0) crosses
	// only when its centre is on a line.
	cases := []struct {
		x, s, l float64
		want    bool
	}{
		{0.5, 1, 1, true},
		{0.51, 1, 1, false},
		{0, 0, 1, true},
		{0.1, 0, 1, false},
		{0.25, 0.5, 1, true},
		{0.26, 0.5, 1, false},
	}
	for _, c := range cases {
		if got := Crosses(c.x, c.s, c.l); got != c.want {
			t.Errorf("Crosses(%v, %v, %v) = %v, want %v", c.x, c.s, c.l, got, c.want)
		}
	}
}

func TestDirection(t *testing.T) {
	// The angle is uniform in [0, pi/2], so the mean of its sine is 2/pi.
	rng := rand.New(rand.NewPCG(1, 2))
	const n = 200000
	sum := 0.0
	for i := 0; i < n; i++ {
		s := Direction(rng)
		if s < 0 || s > 1 {
			t.Fatalf("sine %v outside [0, 1]", s)
		}
		sum += s
	}
	if mean := sum / n; math.Abs(mean-2/math.Pi) > 0.005 {
		t.Errorf("mean sine %v, want about %v", mean, 2/math.Pi)
	}
}

func TestEstimatePi(t *testing.T) {
	rng := rand.New(rand.NewPCG(1777, 1))
	const n = 1000000
	hits := Drop(rng, n, 1, 2)
	// With l = 1 and d = 2 the probability of a crossing is 1/pi, about 0.3183.
	if p := float64(hits) / n; math.Abs(p-1/math.Pi) > 0.002 {
		t.Errorf("fraction of crossings %v, want about %v", p, 1/math.Pi)
	}
	if est := EstimatePi(hits, n, 1, 2); math.Abs(est-math.Pi) > 0.02 {
		t.Errorf("estimate %v, want about pi", est)
	}
	if !math.IsInf(EstimatePi(0, 10, 1, 2), 1) {
		t.Errorf("EstimatePi with no hits should be +Inf")
	}
}

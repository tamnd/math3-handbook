package branching

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The law of the chapter: no son, one son or two sons.
var family = Law{0.25, 0.25, 0.5}

func TestG(t *testing.T) {
	if got := family.G(1); math.Abs(got-1) > 1e-15 {
		t.Errorf("G(1) = %g, want 1", got)
	}
	if got := family.G(0.5); math.Abs(got-0.5) > 1e-15 {
		t.Errorf("G(1/2) = %g, want 1/2", got)
	}
	if got := family.Mean(); math.Abs(got-1.25) > 1e-15 {
		t.Errorf("mean = %g, want 1.25", got)
	}
}

func TestExtinction(t *testing.T) {
	q, _ := family.Extinction(1e-12, 10000)
	if math.Abs(q-0.5) > 1e-9 {
		t.Errorf("q = %g, want 1/2", q)
	}
	// Bin(2, 3/4) children: the fixed points of G are 1/9 and 1.
	q, _ = Law{1.0 / 16, 6.0 / 16, 9.0 / 16}.Extinction(1e-14, 10000)
	if math.Abs(q-1.0/9) > 1e-9 {
		t.Errorf("q = %g, want 1/9", q)
	}
	// A subcritical law dies out.
	q, _ = Law{0.5, 0.3, 0.2}.Extinction(1e-14, 100000)
	if math.Abs(q-1) > 1e-9 {
		t.Errorf("q = %g, want 1", q)
	}
}

func TestFrequency(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 9))
	f := family.Frequency(rng, 100, 1000, 10000)
	t.Logf("extinct fraction %.4f, q = 0.5", f)
	// The standard deviation of the fraction is about 0.005.
	if math.Abs(f-0.5) > 0.02 {
		t.Errorf("fraction %g is far from 1/2", f)
	}
}

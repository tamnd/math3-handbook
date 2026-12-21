package lpdual

import (
	"math"
	"testing"
)

func TestNormingPairing(t *testing.T) {
	p := 3.0
	q := p / (p - 1)
	m := 1000
	f := make([]float64, m)
	for i := range f {
		f[i] = 1 - 2*(float64(i)+0.5)/float64(m)
	}
	g, pair := Norming(p, f)
	n := 0.0
	gq := 0.0
	for i := range f {
		n += math.Pow(math.Abs(f[i]), p) / float64(m)
		gq += math.Pow(math.Abs(g[i]), q) / float64(m)
	}
	n = math.Pow(n, 1/p)
	if math.Abs(pair-n) > 1e-12 {
		t.Errorf("pairing %v, want the norm %v", pair, n)
	}
	if math.Abs(gq-1) > 1e-12 {
		t.Errorf("||g||_q^q = %v, want 1", gq)
	}
	if math.Abs(n-0.62996) > 5e-6 {
		t.Errorf("N = %v, want 0.62996", n)
	}
}

func TestModulusHilbert(t *testing.T) {
	for _, eps := range []float64{0.5, 1, 1.5} {
		want := 1 - math.Sqrt(1-eps*eps/4)
		if got := Modulus(2, eps, 720); math.Abs(got-want) > 1e-9 {
			t.Errorf("Modulus(2, %v) = %v, want %v", eps, got, want)
		}
	}
	if got := Modulus(2, 1, 720); math.Abs(got-0.13397) > 5e-6 {
		t.Errorf("Modulus(2, 1) = %v, want 0.13397", got)
	}
}

func TestModulusClarkson(t *testing.T) {
	// for p >= 2 Clarkson's bound is the modulus of the plane
	for _, p := range []float64{3, 4} {
		for _, eps := range []float64{0.5, 1, 1.5} {
			want := 1 - math.Pow(1-math.Pow(eps/2, p), 1/p)
			if got := Modulus(p, eps, 720); math.Abs(got-want) > 1e-5 {
				t.Errorf("Modulus(%v, %v) = %v, want %v", p, eps, got, want)
			}
		}
	}
}

func TestAttainGap(t *testing.T) {
	cuts := []float64{0, 0.5, 1}
	vals := []float64{1, -1}
	for _, n := range []int{1, 2, 4, 8} {
		norm, value := Attain(cuts, vals, n, 1600)
		if math.Abs(norm-1) > 1e-12 {
			t.Errorf("norm %v, want 1", norm)
		}
		if gap := norm - value; math.Abs(gap-1/(2*float64(n))) > 1e-12 {
			t.Errorf("n = %d: gap %v, want %v", n, gap, 1/(2*float64(n)))
		}
	}
}

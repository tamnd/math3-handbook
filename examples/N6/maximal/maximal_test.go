package maximal

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestSmall(t *testing.T) {
	// The check of the section: Ma = (1, 3, 1) for a = (0, 3, 0).
	got := Maximal([]float64{0, 3, 0})
	want := []float64{1, 3, 1}
	for i := range want {
		if math.Abs(got[i]-want[i]) > 1e-12 {
			t.Fatalf("got %v, want %v", got, want)
		}
	}
}

func TestAgainstDirect(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 10))
	for trial := 0; trial < 100; trial++ {
		n := 1 + r.IntN(40)
		a := make([]float64, n)
		for i := range a {
			a[i] = 2*r.Float64() - 1
		}
		m, d := Maximal(a), Direct(a)
		for i := range m {
			if math.Abs(m[i]-d[i]) > 1e-9 {
				t.Fatalf("%v: at %d prefix sums give %v, direct %v", a, i, m[i], d[i])
			}
		}
	}
}

func TestWeakType(t *testing.T) {
	// #{Ma > alpha} <= 3/alpha sum |a_j|, the discrete maximal inequality.
	r := rand.New(rand.NewPCG(2, 11))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.IntN(200)
		a := make([]float64, n)
		total := 0.0
		for i := range a {
			if r.Float64() < 0.1 {
				a[i] = r.Float64()
				total += a[i]
			}
		}
		m := Maximal(a)
		for _, alpha := range []float64{0.01, 0.05, 0.1, 0.3} {
			if c := Above(m, alpha); float64(c) > 3*total/alpha {
				t.Fatalf("alpha %v: %d points, bound %v", alpha, c, 3*total/alpha)
			}
		}
	}
}

func TestVitali(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 12))
	for trial := 0; trial < 200; trial++ {
		k := 1 + r.IntN(30)
		balls := make([]Ball, k)
		for i := range balls {
			balls[i] = Ball{C: []float64{4 * r.Float64(), 4 * r.Float64()}, R: 0.1 + r.Float64()}
		}
		chosen := Vitali(balls)
		for p, i := range chosen {
			for _, j := range chosen[p+1:] {
				if balls[i].Meets(balls[j]) {
					t.Fatalf("chosen balls %d and %d meet", i, j)
				}
			}
		}
		for i, b := range balls {
			in := false
			for _, j := range chosen {
				if (Ball{C: balls[j].C, R: 3 * balls[j].R}).Contains(b) {
					in = true
				}
			}
			if !in {
				t.Fatalf("ball %d is in no tripled chosen ball", i)
			}
		}
	}
	// The check of the section: (0, 2), (1, 4), (3.5, 4.5) keep only (1, 4).
	iv := []Ball{{[]float64{1}, 1}, {[]float64{2.5}, 1.5}, {[]float64{4}, 0.5}}
	if c := Vitali(iv); len(c) != 1 || c[0] != 1 {
		t.Errorf("intervals: chose %v", c)
	}
}

func TestPrint(t *testing.T) {
	a := Sparse(1000, 0.01, 1)
	total := 0.0
	for _, x := range a {
		total += x
	}
	m := Maximal(a)
	t.Logf("N=1000 sum=%v", total)
	for _, alpha := range []float64{0.05, 0.1, 0.25, 0.5} {
		t.Logf("alpha=%.2f  #{Ma>alpha}=%d  bound 3 sum/alpha=%.0f", alpha, Above(m, alpha), 3*total/alpha)
	}
}

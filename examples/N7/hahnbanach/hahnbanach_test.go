package hahnbanach

import (
	"math"
	"testing"
)

func TestGaugeSquare(t *testing.T) {
	square := []Vec{{-1, -1}, {1, -1}, {1, 1}, {-1, 1}}
	for _, x := range []Vec{{0.3, -0.7}, {2, 1}, {-3, 2.5}, {0, 0}, {1, 1}} {
		want := math.Max(math.Abs(x[0]), math.Abs(x[1]))
		if got := Gauge(square, x); math.Abs(got-want) > 1e-15 {
			t.Errorf("Gauge(square, %v) = %v, want %v", x, got, want)
		}
	}
}

func TestGaugeTriangle(t *testing.T) {
	tri := []Vec{{-1, -1}, {2, -1}, {-1, 2}}
	for _, x := range []Vec{{1, 0.5}, {1, 1}, {-1, -1}, {0.25, -2}} {
		want := math.Max(math.Max(-x[0], -x[1]), x[0]+x[1])
		if got := Gauge(tri, x); math.Abs(got-want) > 1e-15 {
			t.Errorf("Gauge(tri, %v) = %v, want %v", x, got, want)
		}
	}
}

func TestOneStep(t *testing.T) {
	ell1 := [][]float64{{1, 1}, {1, -1}, {-1, 1}, {-1, -1}}
	ellInf := [][]float64{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
	m, x0 := []float64{1, 0}, []float64{0, 1}
	if lo, hi := OneStep(ell1, m, x0, 1); lo != -1 || hi != 1 {
		t.Errorf("l1: [%v, %v], want [-1, 1]", lo, hi)
	}
	if lo, hi := OneStep(ellInf, m, x0, 1); lo != 0 || hi != 0 {
		t.Errorf("l-infinity: [%v, %v], want [0, 0]", lo, hi)
	}
	// in R^3 with the norm of l1, f(t, t, 0) = t and x0 = e_3: the interval [-1/2, 1/2]
	var ell1R3 [][]float64
	for _, s1 := range []float64{1, -1} {
		for _, s2 := range []float64{1, -1} {
			for _, s3 := range []float64{1, -1} {
				ell1R3 = append(ell1R3, []float64{s1 / 2, s2 / 2, s3 / 2})
			}
		}
	}
	if lo, hi := OneStep(ell1R3, []float64{1, 1, 0}, []float64{0, 0, 1}, 1); lo != -0.5 || hi != 0.5 {
		t.Errorf("l1 on R^3: [%v, %v], want [-1/2, 1/2]", lo, hi)
	}
}

func TestSeparate(t *testing.T) {
	p := []Vec{{0, 0}, {1, 0}}
	q := []Vec{{0, 2}, {1, 2}}
	z, c, ok := Separate(p, q)
	if !ok || z != (Vec{0, -2}) || c != -2 {
		t.Fatalf("Separate = %v, %v, %v, want (0, -2), -2, true", z, c, ok)
	}
	// the line <z, x> = c is y = 1
	if _, _, ok := Separate([]Vec{{0, 0}, {2, 2}}, []Vec{{0, 2}, {2, 0}}); ok {
		t.Error("crossing segments were separated")
	}
	if _, _, ok := Separate([]Vec{{-1, -1}, {3, -1}, {-1, 3}}, []Vec{{0.2, 0.3}}); ok {
		t.Error("a point inside a triangle was separated")
	}
}

func TestSeparateExercise(t *testing.T) {
	p := []Vec{{0, 0}, {3, 0}, {0, 3}, {2, 2}}
	q := []Vec{{4, 3}, {5, 1}, {6, 4}, {3, 5}}
	z, c, ok := Separate(p, q)
	if !ok {
		t.Fatal("not separated")
	}
	for _, pi := range p {
		if dot(z, pi) <= c {
			t.Errorf("%v is on the wrong side", pi)
		}
	}
	for _, qj := range q {
		if dot(z, qj) >= c {
			t.Errorf("%v is on the wrong side", qj)
		}
	}
	t.Logf("z = %v, c = %v, gap = %v", z, c, math.Sqrt(dot(z, z)))
}

package eigen

import (
	"math"
	"testing"
)

func TestZeros(t *testing.T) {
	want := map[int][]float64{
		0: {2.404825557695773, 5.520078110286311, 8.653727912911013},
		1: {3.8317059702075125, 7.015586669815619, 10.173468135062722},
		2: {5.135622301840683, 8.417244140399864, 11.619841172149059},
	}
	for m, zeros := range want {
		got := Zeros(m, 12)
		if len(got) < 3 {
			t.Fatalf("m = %d: %v", m, got)
		}
		for k, z := range zeros {
			if math.Abs(got[k]-z) > 1e-10 {
				t.Errorf("zero %d of J_%d: %.12f, want %.12f", k+1, m, got[k], z)
			}
		}
	}
	if n := len(Zeros(0, 100)); n != 32 {
		t.Errorf("J_0 has %d zeros up to 100", n)
	}
}

func TestCounts(t *testing.T) {
	for lambda, want := range map[int]int{100: 69, 1000: 756, 10000: 7754} {
		if got := CountSquare(lambda); got != want {
			t.Errorf("square, %d: %d, want %d", lambda, got, want)
		}
	}
	for lambda, want := range map[float64]int{100: 21, 1000: 232, 10000: 2456} {
		if got := CountDisc(lambda); got != want {
			t.Errorf("disc, %v: %d, want %d", lambda, got, want)
		}
	}
}

// The five-point matrix of the square has the exact eigenvalue
// (8/h^2) sin^2(pi h/2).
func TestSquare(t *testing.T) {
	for _, n := range []int{10, 20, 40} {
		h := 1 / float64(n)
		s := math.Sin(math.Pi * h / 2)
		got, _ := Square(n).First(12)
		if want := 8 * s * s / (h * h); math.Abs(got-want) > 1e-7 {
			t.Errorf("n = %d: %v, want %v", n, got, want)
		}
	}
}

// The values fall to 9.6397 as the step goes to 0, and the error is divided by
// more than 1.7 when the step is halved.
func TestLShape(t *testing.T) {
	last := math.Inf(1)
	for _, n := range []int{10, 20, 40, 80} {
		got, u := LShape(n).First(14)
		t.Logf("L-shape, h = 1/%d: %.5f", n, got)
		for _, v := range u {
			if v <= 0 {
				t.Fatalf("n = %d: the eigenvector has the value %v", n, v)
			}
		}
		e := got - 9.63972
		if e <= 0 || e > last/1.7 {
			t.Errorf("n = %d: error %v after %v", n, e, last)
		}
		last = e
	}
}

func TestDisc(t *testing.T) {
	want := 2.404825557695773 * 2.404825557695773
	for _, n := range []int{10, 20, 40, 80} {
		got, _ := Disc(n).First(8)
		t.Logf("disc, h = 1/%d: %.5f", n, got)
		if n == 80 && math.Abs(got-want) > 0.02*want {
			t.Errorf("disc: %v, want %v", got, want)
		}
	}
}

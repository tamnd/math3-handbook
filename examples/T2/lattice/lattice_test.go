package lattice

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T2/ideals"
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps {
		t.Errorf("%s = %.6f, want %v", name, got, want)
	}
}

// The values of M_K that the text prints, with the last digit rounded.
func TestBound(t *testing.T) {
	for _, c := range []struct {
		n, r2 int
		d     int64
		want  float64
	}{
		{2, 1, -20, 2.847}, {2, 1, -23, 3.053}, {2, 0, 40, 3.162}, {3, 1, -108, 2.940},
		{2, 1, -163, 8.128}, {2, 1, -4, 1.273}, {2, 0, 8, 1.414}, {3, 0, 49, 1.556}, {3, 1, -23, 1.357},
		{4, 2, 125, 1.699},
	} {
		near(t, "Bound", Bound(c.n, c.r2, c.d), c.want, 0.0005)
	}
}

// The lower bounds of the table of small discriminants, and the smallest
// absolute values of discriminants, which are never below them.
func TestMinDisc(t *testing.T) {
	for _, c := range []struct {
		n, r2 int
		want  float64
		least float64
	}{
		{2, 0, 4, 5}, {2, 1, 2.47, 3}, {3, 0, 20.25, 49}, {3, 1, 12.49, 23},
		{4, 0, 113.78, 725}, {4, 1, 70.18, 275}, {4, 2, 43.29, 117},
	} {
		near(t, "MinDisc", MinDisc(c.n, c.r2), c.want, 0.005)
		if MinDisc(c.n, c.r2) > c.least {
			t.Errorf("n = %d, r2 = %d: bound above %v", c.n, c.r2, c.least)
		}
	}
	for n := 1; n <= 30; n++ { // |d_K| >= pi^n/4
		if MinDisc(n, n/2) < math.Pow(math.Pi, float64(n))/4-1e-9 {
			t.Errorf("n = %d: bound below pi^n/4", n)
		}
	}
}

// smallest returns the least norm of a nonzero element of a by trying all
// elements x + yw with |y| and |x| below a bound that is large enough.
func smallest(r ideals.Ring, a ideals.Ideal) int64 {
	m, t := r.F[0], -r.F[1]
	best := a.Norm() * a.Norm() // the norm of the element N(a)
	for y := int64(0); (4*m-t*t)*y*y <= 4*best; y++ {
		c := int64(math.Sqrt(float64(best))) + y + 1
		for x := -c; x <= c; x++ {
			if n := x*x + t*x*y + m*y*y; n > 0 && n < best && a.Has(ideals.Elem{x, y}) {
				best = n
			}
		}
	}
	return best
}

// Every ideal of norm at most 200 in five fields has an element whose norm is
// at most M_K times the norm of the ideal, and Short finds the smallest one.
func TestShort(t *testing.T) {
	for _, d := range []int64{-1, -5, -23, -26, -163} {
		r := ideals.Quadratic(d)
		disc := r.F[1]*r.F[1] - 4*r.F[0]
		mk, total := Bound(2, 1, disc), 0
		for m := int64(1); m <= 200; m++ {
			for _, a := range r.OfNorm(m) {
				total++
				v, w := Short(r, a)
				n := Pairing(r, v, v) / 2
				if !a.Has(v) || !a.Has(w) || r.New(v, w).Norm() != m {
					t.Fatalf("d = %d: %v, %v is not a basis of %v", d, v, w, a)
				}
				if det := v[0]*w[1] - v[1]*w[0]; det != m && det != -m {
					t.Fatalf("d = %d: determinant %d for norm %d", d, det, m)
				}
				if n != smallest(r, a) {
					t.Errorf("d = %d: Short gives %d, not the smallest norm, in %v", d, n, a)
				}
				if float64(n) > mk*float64(m) {
					t.Errorf("d = %d: norm %d above the bound for %v", d, n, a)
				}
			}
		}
		t.Logf("d = %d: %d ideals", d, total)
	}
}

// The ideal (7, 3 + sqrt(-5)) and the ideal (1009, w - 257) of the text.
func TestExamples(t *testing.T) {
	r := ideals.Quadratic(-5)
	v, _ := Short(r, r.New(ideals.Elem{7, 0}, ideals.Elem{3, 1}))
	if Pairing(r, v, v) != 28 {
		t.Errorf("short element %v", v)
	}
	b := r.New(ideals.Elem{103, 0}, ideals.Elem{43, 1})
	v, w := Short(r, b)
	if Pairing(r, v, v) != 2*206 || Pairing(r, w, w) != 2*309 {
		t.Errorf("%v: reduced basis %v, %v", b, v, w)
	}
}

// The first 1000 ideals of Z[sqrt(-5)] in the order of the norms.
func TestThousand(t *testing.T) {
	r := ideals.Quadratic(-5)
	count, seen, last := map[int64]int{}, 0, int64(0)
	for m := int64(1); seen < 1000; m++ {
		for _, a := range r.OfNorm(m) {
			if seen == 1000 {
				break
			}
			seen, last = seen+1, m
			v, _ := Short(r, a)
			n := Pairing(r, v, v) / 2
			if n%m != 0 {
				t.Fatalf("norm %d in an ideal of norm %d", n, m)
			}
			count[n/m]++
		}
	}
	t.Logf("quotients %v, last norm %d", count, last)
}

package lanczos

import (
	"math"
	"testing"
)

// diag returns the diagonal matrix with the entries d.
func diag(d []float64) [][]float64 {
	a := make([][]float64, len(d))
	for i := range a {
		a[i] = make([]float64, len(d))
		a[i][i] = d[i]
	}
	return a
}

func TestRitzSmall(t *testing.T) {
	// T = [[2, 1], [1, 2]] has the eigenvalues 1 and 3
	got := Ritz([]float64{2, 2}, []float64{1})
	if math.Abs(got[0]-1) > 1e-13 || math.Abs(got[1]-3) > 1e-13 {
		t.Fatal(got)
	}
}

func TestExactInNSteps(t *testing.T) {
	d := []float64{1, 2, 3, 4, 5, 6, 7, 8}
	v := []float64{1, 1, 1, 1, 1, 1, 1, 1}
	al, be, err := Lanczos(diag(d), v, 8, true)
	if err != nil {
		t.Fatal(err)
	}
	got := Ritz(al, be)
	for i := range d {
		if math.Abs(got[i]-d[i]) > 1e-10 {
			t.Fatalf("got %v", got)
		}
	}
}

func TestExtremeFirst(t *testing.T) {
	// 200 eigenvalues spread in [0, 1] and an outlier at 2: after 20 steps
	// the largest Ritz value is 2 to many digits, the inner ones are not.
	n := 201
	d := make([]float64, n)
	v := make([]float64, n)
	for i := 0; i < n-1; i++ {
		d[i] = float64(i) / float64(n-2)
		v[i] = 1
	}
	d[n-1], v[n-1] = 2, 1
	al, be, _ := Lanczos(diag(d), v, 20, true)
	r := Ritz(al, be)
	if math.Abs(r[len(r)-1]-2) > 1e-12 {
		t.Fatalf("largest Ritz value %g", r[len(r)-1])
	}
	if math.Abs(r[len(r)-2]-1) > 1e-2 {
		t.Fatalf("second Ritz value %g", r[len(r)-2])
	}
}

func TestInvariantStop(t *testing.T) {
	// a start vector in a 2-dimensional invariant subspace stops after 2 steps
	al, _, _ := Lanczos(diag([]float64{1, 2, 3}), []float64{1, 1, 0}, 3, false)
	if len(al) != 2 {
		t.Fatalf("%d steps", len(al))
	}
}

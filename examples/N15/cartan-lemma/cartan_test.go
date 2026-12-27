package cartan

import (
	"math"
	"math/cmplx"
	"testing"
)

func check(t *testing.T, name string, got, want []float64) {
	t.Helper()
	for k := range want {
		if math.Abs(got[k]-want[k]) > 0.005*want[k] {
			t.Errorf("%s, step %d: got %.4g, want %.4g", name, k, got[k], want[k])
		}
	}
}

// The errors of the example and of the figure.
func TestCircle(t *testing.T) {
	want := []float64{0.4, 0.0557, 0.000438, 2.86e-8}
	for _, n := range []int{64, 128} {
		check(t, "circle", Errors(Sample(Example(0.2), n), 3), want)
	}
	if e := Errors(Sample(Example(0.2), 64), 1)[1]; e > 0.0625 {
		t.Errorf("error %g is above the bound by hand", e)
	}
}

// The second matrix of the figure.
func TestBoxes(t *testing.T) {
	want := []float64{0.634, 0.0242, 6.40e-5, 2.76e-10}
	check(t, "boxes", BoxErrors(Entire(0.2), 3, 64), want)
}

// Exercise is the matrix of the computing exercise.
func Exercise(z complex128) Matrix {
	return Matrix{{1, z / 4}, {z / 4, 1 + 1/(4*z)}}
}

func TestExercise(t *testing.T) {
	e := Errors(Sample(Exercise, 64), 3)
	check(t, "exercise", e, []float64{0.405, 0.0916, 9.51e-5, 1.98e-10})
	if math.Abs(e[0]-(1+math.Sqrt(5))/8) > 1e-12 || e[1] > 1.0/9 {
		t.Errorf("the errors %v do not fit the values by hand", e[:2])
	}
}

// A matrix that is a product of three factors after one step.
func TestOneStep(t *testing.T) {
	const eps = 0.3
	M := Sample(func(z complex128) Matrix {
		return Matrix{{1, eps * z}, {eps / z, 1}}
	}, 32)
	for _, A := range Step(M) {
		if A.Plus(-1, Matrix{{1 - eps*eps, 0}, {0, 1}}).Norm() > 1e-14 {
			t.Fatalf("got %v", A)
		}
	}
}

func TestNorm(t *testing.T) {
	A := Matrix{{3, 0}, {4, 0}}
	if math.Abs(A.Norm()-5) > 1e-14 {
		t.Errorf("norm %g", A.Norm())
	}
	B := Matrix{{1, 2i}, {cmplx.Exp(1i), 3}}
	if B.Times(B.Inverse()).Plus(-1, I).Norm() > 1e-14 {
		t.Error("inverse")
	}
}

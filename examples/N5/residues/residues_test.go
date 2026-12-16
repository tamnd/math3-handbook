package residues

import (
	"math"
	"math/cmplx"
	"testing"
)

// The residue of 1/(1 + z^4) at e^{i pi/4} is -e^{i pi/4}/4. The other poles
// are at the distance sqrt 2 or 2, so a radius of 1/2 is safe.
func TestResidueQuartic(t *testing.T) {
	f := func(z complex128) complex128 { return 1 / (1 + z*z*z*z) }
	a := cmplx.Exp(complex(0, math.Pi/4))
	got := Residue(f, a, 0.5, 32)
	want := -a / 4
	if cmplx.Abs(got-want) > 1e-9 {
		t.Errorf("got %v, want %v", got, want)
	}
}

// The error of the rule falls geometrically with the number of points.
func TestResidueGeometric(t *testing.T) {
	f := func(z complex128) complex128 { return 1 / (1 + z*z*z*z) }
	a := cmplx.Exp(complex(0, math.Pi/4))
	prev := math.Inf(1)
	for _, n := range []int{4, 8, 16} {
		e := cmplx.Abs(Residue(f, a, 0.5, n) + a/4)
		if e >= prev {
			t.Errorf("n = %d: the error %g did not fall below %g", n, e, prev)
		}
		prev = e
	}
	if prev > 1e-5 {
		t.Errorf("the error with 16 points is %g", prev)
	}
}

// pi cot(pi z) has the residue 1 at each integer; pi cot(pi z)/z^2 has the
// residue -pi^2/3 at 0, a pole of order 3.
func TestCotResidues(t *testing.T) {
	cot := func(z complex128) complex128 { return math.Pi * cmplx.Cot(math.Pi*z) }
	for _, n := range []float64{-2, 0, 3} {
		if got := Residue(cot, complex(n, 0), 0.4, 64); cmplx.Abs(got-1) > 1e-10 {
			t.Errorf("n = %g: got %v", n, got)
		}
	}
	g := func(z complex128) complex128 { return cot(z) / (z * z) }
	if got := Residue(g, 0, 0.4, 64); cmplx.Abs(got+math.Pi*math.Pi/3) > 1e-10 {
		t.Errorf("got %v, want %g", got, -math.Pi*math.Pi/3)
	}
}

// The integral of 1/(1 + x^4) over the line is pi/sqrt 2 by residues; Simpson
// on [-L, L] misses the two tails, about 2/(3 L^3).
func TestQuarticLine(t *testing.T) {
	f := func(z complex128) complex128 { return 1 / (1 + z*z*z*z) }
	poles := UpperHalf(RootsOfMinusOne(4))
	if len(poles) != 2 {
		t.Fatalf("%d poles in the upper half plane", len(poles))
	}
	got := LineByResidues(f, poles, 0.5, 32)
	want := math.Pi / math.Sqrt2
	if math.Abs(real(got)-want) > 1e-9 || math.Abs(imag(got)) > 1e-9 {
		t.Errorf("by residues: got %v, want %g", got, want)
	}
	g := func(x float64) float64 { return 1 / (1 + x*x*x*x) }
	L := 100.0
	q := Simpson(g, -L, L, 200000)
	tail := 2 / (3 * L * L * L)
	if math.Abs(q+tail-want) > 1e-8 {
		t.Errorf("by quadrature: %g + tail %g, want %g", q, tail, want)
	}
}

// The integral of cos x/(1 + x^2) over the line is pi/e: the residue of
// e^{iz}/(1 + z^2) at i is e^{-1}/(2i).
func TestCosine(t *testing.T) {
	f := func(z complex128) complex128 { return cmplx.Exp(complex(0, 1)*z) / (1 + z*z) }
	got := LineByResidues(f, []complex128{complex(0, 1)}, 0.5, 32)
	want := math.Pi / math.E
	if cmplx.Abs(got-complex(want, 0)) > 1e-9 {
		t.Errorf("by residues: got %v, want %g", got, want)
	}
	g := func(x float64) float64 { return math.Cos(x) / (1 + x*x) }
	L := 1000.0
	q := Simpson(g, -L, L, 400000)
	if math.Abs(q-want) > 2/(L*L) {
		t.Errorf("by quadrature: %g, want %g within %g", q, want, 2/(L*L))
	}
}

// The integral of 1/(1 + x^6) over the line is 2 pi/3.
func TestSextic(t *testing.T) {
	f := func(z complex128) complex128 {
		z3 := z * z * z
		return 1 / (1 + z3*z3)
	}
	got := LineByResidues(f, UpperHalf(RootsOfMinusOne(6)), 0.3, 64)
	if want := 2 * math.Pi / 3; cmplx.Abs(got-complex(want, 0)) > 1e-9 {
		t.Errorf("got %v, want %g", got, want)
	}
}

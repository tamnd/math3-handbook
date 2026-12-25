package periodmatrix

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(t *testing.T, what string, got, want complex128, eps float64) {
	t.Helper()
	if cmplx.Abs(got-want) > eps || cmplx.IsNaN(got) {
		t.Errorf("%s = %v, want %v", what, got, want)
	}
}

func fifth() []complex128 {
	e := make([]complex128, 5)
	for k := range e {
		e[k] = cmplx.Rect(1, 2*math.Pi*float64(k)/5)
	}
	return e
}

// y^2 = x^3 - x: the periods are w and i w up to a common sign, and Z = i.
func TestGenusOne(t *testing.T) {
	A, B, Z, err := Matrices([]complex128{-1, 0, 1}, 200)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "|A|", complex(cmplx.Abs(A[0][0]), 0), 5.244115108584, 1e-11)
	near(t, "|B|", complex(cmplx.Abs(B[0][0]), 0), 5.244115108584, 1e-11)
	near(t, "Z", Z[0][0], 1i, 1e-12)
}

// y^2 = x^5 - 1: the exact matrix of the text.
func TestFifth(t *testing.T) {
	A, B, Z, err := Matrices(fifth(), 200)
	if err != nil {
		t.Fatal(err)
	}
	zeta := cmplx.Rect(1, 2*math.Pi/5)
	off := 1 / (zeta + zeta*zeta)
	want := [2][2]complex128{
		{complex(0, 2*math.Sin(math.Pi/5)), off},
		{off, -cmplx.Conj(zeta)},
	}
	for i := range want {
		for j := range want {
			near(t, "Z", Z[i][j], want[i][j], 1e-12)
		}
	}
	near(t, "Z11", Z[0][0], 1.17557i, 5e-6)
	near(t, "Z12", Z[0][1], -0.19098-0.58779i, 8e-6)
	near(t, "Z22", Z[1][1], -0.30902+0.95106i, 8e-6)
	tr := imag(Z[0][0]) + imag(Z[1][1])
	det := imag(Z[0][0])*imag(Z[1][1]) - imag(Z[0][1])*imag(Z[1][0])
	if math.Abs(tr-2.12663) > 5e-6 || math.Abs(det-0.77254) > 5e-6 {
		t.Errorf("trace %v, determinant %v of Im Z", tr, det)
	}
	near(t, "|P1|", complex(cmplx.Abs(A[0][0]), 0), 2.9476974865, 1e-9)
	near(t, "|P2|", complex(cmplx.Abs(A[0][1]), 0), 2.7992210, 1e-6)
	near(t, "B11/A11", B[0][0]/A[0][0], zeta, 1e-12)
	near(t, "B12/A12", B[0][1]/A[0][1], zeta*zeta, 1e-12)
}

// With c3 in place of c1 + c3 the matrix is not symmetric.
func TestWrongBasis(t *testing.T) {
	c := Circles(fifth(), 200)
	Z, err := RightDivide([][]complex128{c[1], c[3]}, [][]complex128{c[0], c[2]})
	if err != nil {
		t.Fatal(err)
	}
	if cmplx.Abs(Z[0][1]-Z[1][0]) < 0.1 {
		t.Errorf("the matrix %v is symmetric", Z)
	}
}

// Symmetry and positivity for other surfaces, with 2g+1 and 2g+2 roots.
func TestSymmetricPositive(t *testing.T) {
	for _, e := range [][]complex128{
		{-2, -1, 0, 1, 2},
		{-1 + 3i, 0, 1, 2 + 1i, 5},
		{-3, -2, 0, 1, 2, 4},
		{-3, -2, -1, 0, 1, 2, 3},
	} {
		_, _, Z, err := Matrices(e, 400)
		if err != nil {
			t.Fatal(err)
		}
		g := len(Z)
		m := make([][]float64, g)
		for i := range m {
			m[i] = make([]float64, g)
			for j := range m {
				near(t, "Z - Z^T", Z[i][j]-Z[j][i], 0, 1e-10)
				m[i][j] = imag(Z[i][j])
			}
		}
		// The pivots of a positive definite matrix are positive.
		for k := 0; k < g; k++ {
			if m[k][k] <= 0 {
				t.Errorf("roots %v: pivot %v", e, m[k][k])
			}
			for i := k + 1; i < g; i++ {
				f := m[i][k] / m[k][k]
				for j := k; j < g; j++ {
					m[i][j] -= f * m[k][j]
				}
			}
		}
	}
}

func TestThetaValue(t *testing.T) {
	v, bound := Theta([]complex128{0}, [][]complex128{{1i}}, 1, 3)
	near(t, "theta(0, i)", v, complex(math.Pow(math.Pi, 0.25)/math.Gamma(0.75), 0), 1e-15)
	near(t, "theta(0, i)", v, 1.0864348112, 1e-10)
	if !(bound > 0 && bound < 1e-21) {
		t.Errorf("bound %v", bound)
	}
	v, _ = Theta([]complex128{0.5 + 0.5i}, [][]complex128{{1i}}, 1, 8)
	near(t, "theta at the zero", v, 0, 1e-14)
	if _, b := Theta([]complex128{9i}, [][]complex128{{1i}}, 1, 3); !math.IsInf(b, 1) {
		t.Errorf("bound %v, want +Inf", b)
	}
}

// Periods and quasi-periods in genus 2, for the matrix of y^2 = x^5 - 1. The
// smallest eigenvalue of Im Z is larger than 0.46.
func TestThetaLattice(t *testing.T) {
	_, _, Z, err := Matrices(fifth(), 200)
	if err != nil {
		t.Fatal(err)
	}
	z := []complex128{0.13 + 0.21i, -0.37 + 0.08i}
	m := []complex128{1, -1}
	w := make([]complex128, 2)
	var q complex128
	for i := range w {
		w[i] = z[i]
		q -= 2 * m[i] * z[i]
		for j := range m {
			w[i] += Z[i][j] * m[j]
			q -= m[i] * Z[i][j] * m[j]
		}
	}
	v, b := Theta(z, Z, 0.46, 12)
	vm, _ := Theta([]complex128{z[0] + 1, z[1] - 2}, Z, 0.46, 12)
	vz, bz := Theta(w, Z, 0.46, 12)
	if b > 1e-15 || bz > 1e-15 {
		t.Errorf("bounds %v, %v", b, bz)
	}
	near(t, "theta(z + m)", vm, v, 1e-12)
	near(t, "theta(z + Zm)", vz/cmplx.Exp(1i*math.Pi*q), v, 1e-12)
	// The bound of a short sum holds.
	s, short := Theta(z, Z, 0.46, 2)
	if cmplx.Abs(s-v) > short {
		t.Errorf("error %v, bound %v", cmplx.Abs(s-v), short)
	}
}

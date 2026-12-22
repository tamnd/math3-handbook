package unbounded

import (
	"math"
	"math/cmplx"
	"testing"
)

// The matrix D_0 has the single eigenvalue N, exactly: D_0 - N is -N times the
// shift, so N steps of it send every vector to 0, and N-1 steps do not send
// the first unit vector to 0. So D_0 is one Jordan block.
func TestDirichletSingleEigenvalue(t *testing.T) {
	for _, n := range []int{8, 16, 32} {
		for _, l := range Spectrum(n, 0) {
			if l != complex(float64(n), 0) {
				t.Fatalf("N = %d: eigenvalue %v, want %d", n, l, n)
			}
		}
		u := make([]complex128, n)
		u[0] = 1
		for step := 1; step <= n; step++ {
			du := Apply(0, u)
			for j := range u {
				u[j] = du[j] - complex(float64(n), 0)*u[j]
			}
			if step == n-1 && norm(u) == 0 {
				t.Fatalf("N = %d: (D - N)^(N-1) e_1 = 0", n)
			}
		}
		if norm(u) != 0 {
			t.Fatalf("N = %d: (D - N)^N e_1 = %v, want 0", n, u)
		}
	}
}

// The eigenpairs of Spectrum and Eigenvector satisfy D v = lambda v.
func TestEigenvectorResidual(t *testing.T) {
	for _, alpha := range []complex128{0, 1, 2, 0.5, complex(0, 3)} {
		n := 16
		eig := Spectrum(n, alpha)
		for k := 0; k < n; k++ {
			v := Eigenvector(n, alpha, k)
			dv := Apply(alpha, v)
			for j := range v {
				dv[j] -= eig[k] * v[j]
			}
			if r := norm(dv) / norm(v); r > 1e-9 {
				t.Errorf("alpha = %v, k = %d: residual %g", alpha, k, r)
			}
		}
	}
}

// The periodic eigenvalues N(1 - e^{2 pi i k/N}) approach -2 pi i k, with an
// error close to 2 pi^2 k^2/N.
func TestPeriodicEigenvalues(t *testing.T) {
	for _, n := range []int{64, 512} {
		eig := Spectrum(n, 1)
		for k := 1; k <= 3; k++ {
			want := complex(0, -2*math.Pi*float64(k))
			err := cmplx.Abs(eig[k] - want)
			bound := 2 * math.Pi * math.Pi * float64(k*k) / float64(n)
			if err > 1.01*bound || err < 0.99*bound {
				t.Errorf("N = %d, k = %d: error %g, want about %g", n, k, err, bound)
			}
		}
	}
}

// A change of 1e-16 in the corner of D_0 moves its eigenvalue N by
// N 10^{-16/N}, which is about 10.1 for N = 32.
func TestSensitivity(t *testing.T) {
	n := 32
	for _, l := range Spectrum(n, 1e-16) {
		d := cmplx.Abs(l - complex(float64(n), 0))
		if math.Abs(d-32*math.Pow(10, -0.5)) > 1e-9 {
			t.Fatalf("distance %g from N", d)
		}
	}
}

// The power method gives the exact norm of the discrete R(0), and this
// differs from 2/pi, the norm of the Volterra operator, by about 1/(N pi).
func TestResolventNorm(t *testing.T) {
	n := 1024
	got := ResolventNorm(n, 0, 60)
	if math.Abs(got-ExactNorm(n)) > 1e-9 {
		t.Errorf("power method %.12f, exact %.12f", got, ExactNorm(n))
	}
	gap := got - 2/math.Pi
	if gap < 2e-4 || gap > 4e-4 {
		t.Errorf("norm - 2/pi = %g, want about 1/(N pi) = %g", gap, 1/(float64(n)*math.Pi))
	}
}

// The discrete norms at z = a for a = -1, 0, 0.5, 1, 2, 3 approach the norms of the operator.
func TestResolventNormLimit(t *testing.T) {
	for _, a := range []float64{-1, 0, 0.5, 1, 2, 3} {
		cont := ContinuousNorm(a)
		got := ResolventNorm(4096, complex(a, 0), 400)
		if math.Abs(got-cont) > 5e-3*cont {
			t.Errorf("a = %g: discrete %.6f, operator %.6f", a, got, cont)
		}
	}
	if math.Abs(ContinuousNorm(0)-2/math.Pi) > 1e-12 {
		t.Errorf("ContinuousNorm(0) = %g", ContinuousNorm(0))
	}
}

// The norm of R(z) depends only on the real part of z, for the operator; the
// discrete norm at 2 + 5i is close to the norm of the operator at 2.
func TestResolventNormVertical(t *testing.T) {
	got := ResolventNorm(4096, complex(2, 5), 400)
	if cont := ContinuousNorm(2); math.Abs(got-cont) > 5e-3*cont {
		t.Errorf("discrete |R(2 + 5i)| = %.6f, operator |R(2)| = %.6f", got, cont)
	}
}

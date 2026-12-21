package compactspec

import (
	"math"
	"testing"
)

func stringKernel(x, y float64) float64 { return math.Min(x, y) - x*y }

func TestJacobiTwoByTwo(t *testing.T) {
	vals, vecs := Jacobi([][]float64{{1, 2}, {2, 1}})
	if math.Abs(vals[0]-3) > 1e-14 || math.Abs(vals[1]+1) > 1e-14 {
		t.Errorf("eigenvalues %v, want 3 and -1", vals)
	}
	r := 1 / math.Sqrt2
	if math.Abs(math.Abs(vecs[0][0])-r) > 1e-14 || math.Abs(vecs[0][0]-vecs[0][1]) > 1e-14 {
		t.Errorf("first eigenvector %v, want (1, 1)/sqrt 2", vecs[0])
	}
	if math.Abs(vecs[1][0]+vecs[1][1]) > 1e-14 {
		t.Errorf("second eigenvector %v, want (1, -1)/sqrt 2", vecs[1])
	}
}

func TestJacobiEigenvectors(t *testing.T) {
	a := [][]float64{{4, 1, -2, 2}, {1, 2, 0, 1}, {-2, 0, 3, -2}, {2, 1, -2, -1}}
	vals, vecs := Jacobi(a)
	for k := range vals {
		for i := range a {
			s := 0.0
			for j := range a {
				s += a[i][j] * vecs[k][j]
			}
			if math.Abs(s-vals[k]*vecs[k][i]) > 1e-12 {
				t.Errorf("A v != lambda v for eigenvalue %d", k)
			}
		}
		for l := range vals {
			s := 0.0
			for i := range a {
				s += vecs[k][i] * vecs[l][i]
			}
			want := 0.0
			if k == l {
				want = 1
			}
			if math.Abs(s-want) > 1e-12 {
				t.Errorf("<v_%d, v_%d> = %v", k, l, s)
			}
		}
	}
}

// The trapezoid matrix of K on n intervals is h times the kernel at the n - 1 inner nodes, the
// inverse of the second difference matrix. Its eigenvalues are 1/(4 n^2 sin^2(k pi/(2n))), and
// its trace is 1/6 - 1/(6 n^2).
func TestKernelString(t *testing.T) {
	for _, n := range []int{10, 40, 100} {
		vals, x, f := Kernel(stringKernel, n)
		tr := 0.0
		for _, v := range vals {
			tr += v
		}
		if math.Abs(tr-(1.0/6-1/(6*float64(n*n)))) > 1e-13 {
			t.Errorf("n = %d: trace %v", n, tr)
		}
		for k := 1; k < n; k++ {
			s := math.Sin(float64(k) * math.Pi / float64(2*n))
			want := 1 / (4 * float64(n*n) * s * s)
			if math.Abs(vals[k-1]-want) > 1e-13 {
				t.Errorf("n = %d, k = %d: %v, want %v", n, k, vals[k-1], want)
			}
		}
		// The sampled first eigenfunction is sqrt 2 sin(pi x).
		for i := range x {
			if math.Abs(f[0][i]-math.Sqrt2*math.Sin(math.Pi*x[i])) > 1e-12 {
				t.Errorf("n = %d: eigenfunction at %v is %v", n, x[i], f[0][i])
			}
		}
		t.Logf("n = %d: top %.8f %.8f %.8f, error times n^2 %.5f, trace %.8f", n, vals[0], vals[1], vals[2],
			(1/(math.Pi*math.Pi)-vals[0])*float64(n*n), tr)
	}
	vals, _, _ := Kernel(stringKernel, 100)
	if math.Abs(vals[0]-1/(math.Pi*math.Pi)) > 1e-5 {
		t.Errorf("top eigenvalue %v, want about 1/pi^2", vals[0])
	}
}

func TestRayleighRitz(t *testing.T) {
	r1 := RayleighRitz(1)
	if math.Abs(r1[0]-17.0/168) > 1e-15 {
		t.Errorf("R(x(1 - x)) = %v, want 17/168", r1[0])
	}
	exact := []float64{1, 4, 9, 16}
	for m := 1; m <= 4; m++ {
		r := RayleighRitz(m)
		for j, v := range r {
			e := 1 / (exact[j] * math.Pi * math.Pi)
			if v > e+1e-13 {
				t.Errorf("m = %d: Ritz value %d is %v, above %v", m, j+1, v, e)
			}
		}
		t.Logf("m = %d: %.9f", m, r)
	}
	r3 := RayleighRitz(3)
	if math.Abs(r3[0]-1/(math.Pi*math.Pi)) > 1e-7 {
		t.Errorf("m = 3: %v, want 1/pi^2 to 1e-7", r3[0])
	}
	t.Logf("17/168 = %.9f, 1/pi^2 = %.9f", 17.0/168, 1/(math.Pi*math.Pi))
}

// V*V has the kernel 1 - max(x, y), with the eigenvalues 1/((n - 1/2)^2 pi^2) and the
// eigenfunctions sqrt 2 cos((n - 1/2) pi x).
func TestVolterraSquare(t *testing.T) {
	vals, x, f := Kernel(func(x, y float64) float64 { return 1 - math.Max(x, y) }, 200)
	for k := 1; k <= 3; k++ {
		e := 1 / ((float64(k) - 0.5) * (float64(k) - 0.5) * math.Pi * math.Pi)
		if math.Abs(vals[k-1]-e) > 1e-4 {
			t.Errorf("eigenvalue %d: %v, want %v", k, vals[k-1], e)
		}
	}
	worst := 0.0
	for i := range x {
		worst = math.Max(worst, math.Abs(f[0][i]-math.Sqrt2*math.Cos(math.Pi*x[i]/2)))
	}
	if worst > 1e-3 {
		t.Errorf("first eigenfunction is off by %v", worst)
	}
	t.Logf("1 - max, n = 200: top %.6f %.6f, 4/pi^2 = %.6f, sqrt of top %.6f, 2/pi = %.6f",
		vals[0], vals[1], 4/(math.Pi*math.Pi), math.Sqrt(vals[0]), 2/math.Pi)
}

// The kernel min(x, y) has the same eigenvalues as 1 - max(x, y), and the trace 1/2.
func TestMinKernel(t *testing.T) {
	vals, _, _ := Kernel(math.Min, 200)
	tr := 0.0
	for _, v := range vals {
		tr += v
	}
	// The trapezoid rule integrates x exactly, so the trace is 1/2.
	if math.Abs(tr-0.5) > 1e-12 {
		t.Errorf("trace %v, want 1/2", tr)
	}
	if math.Abs(vals[0]-4/(math.Pi*math.Pi)) > 1e-4 {
		t.Errorf("top eigenvalue %v, want about 4/pi^2", vals[0])
	}
	t.Logf("min, n = 200: top %.6f %.6f %.6f, trace %.6f", vals[0], vals[1], vals[2], tr)
}

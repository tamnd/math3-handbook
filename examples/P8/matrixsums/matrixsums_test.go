package matrixsums

import (
	"math"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 7)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", name, got, want)
	}
}

// symmetric returns a symmetric matrix with N(0, 1) entries on and above the
// diagonal.
func symmetric(rng *rand.Rand, n int) Matrix {
	a := Zero(n)
	for i := range a {
		for j := i; j < n; j++ {
			a[i][j] = rng.NormFloat64()
			a[j][i] = a[i][j]
		}
	}
	return a
}

// positive returns I/10 + BB for a random symmetric matrix B.
func positive(rng *rand.Rand, n int) Matrix {
	b := symmetric(rng, n)
	return Combine(0.1, Identity(n), 1, Mul(b, b))
}

func TestExpLog(t *testing.T) {
	rng := seeded(1)
	for _, n := range []int{1, 2, 5, 10} {
		for range 20 {
			a := positive(rng, n)
			b := Function(Function(a, math.Log), math.Exp)
			if d := frobenius(Combine(1, a, -1, b)) / frobenius(a); d > 1e-12 {
				t.Errorf("n = %d: the relative error of exp(log A) is %.2g", n, d)
			}
		}
	}
}

func TestTwoTraces(t *testing.T) {
	a, b := Diag(1, -1), Matrix{{0, 1}, {1, 0}}
	sum := Trace(Function(Combine(1, a, 1, b), math.Exp))
	product := Trace(Mul(Function(a, math.Exp), Function(b, math.Exp)))
	near(t, "tr exp(A+B)", sum, 2*math.Cosh(math.Sqrt2), 1e-12)
	near(t, "tr exp(A)exp(B)", product, 2*math.Cosh(1)*math.Cosh(1), 1e-12)
	near(t, "tr exp(A+B)", sum, 4.356, 5e-4)
	near(t, "tr exp(A)exp(B)", product, 4.762, 5e-4)
}

func TestSquare(t *testing.T) {
	p, q := Matrix{{1, 1}, {1, 1}}, Matrix{{2, 1}, {1, 1}}
	d, _, _ := Jacobi(Combine(1, Mul(q, q), -1, Mul(p, p)), 1e-14)
	near(t, "least eigenvalue", min(d[0], d[1]), (3-math.Sqrt(13))/2, 1e-12)
	near(t, "least eigenvalue", min(d[0], d[1]), -0.303, 5e-4)
}

func TestThreeMatrices(t *testing.T) {
	s := math.Asinh(math.Sqrt2)
	near(t, "s", s, 1.146, 5e-4)
	h := s * math.Sqrt(3) / 2
	a, b, c := Diag(s, -s), Matrix{{-s / 2, h}, {h, s / 2}}, Matrix{{-s / 2, -h}, {-h, s / 2}}
	e := Mul(Mul(Function(a, math.Exp), Function(b, math.Exp)), Function(c, math.Exp))
	near(t, "trace of the product", Trace(e), 0, 1e-12)
}

func TestGoldenThompson(t *testing.T) {
	rng := seeded(2)
	for range 200 {
		a, b := symmetric(rng, 5), symmetric(rng, 5)
		l := Trace(Function(Combine(1, a, 1, b), math.Exp))
		r := Trace(Mul(Function(a, math.Exp), Function(b, math.Exp)))
		if l > r*(1+1e-12) {
			t.Errorf("tr exp(A+B) = %g is larger than %g", l, r)
		}
	}
}

func TestLieb(t *testing.T) {
	rng := seeded(3)
	for range 200 {
		h, a, b := symmetric(rng, 5), positive(rng, 5), positive(rng, 5)
		f := func(a Matrix) float64 {
			return Trace(Function(Combine(1, h, 1, Function(a, math.Log)), math.Exp))
		}
		if m, c := f(Combine(0.5, a, 0.5, b)), (f(a)+f(b))/2; m < c*(1-1e-12) {
			t.Errorf("f at the midpoint is %g, below the mean %g", m, c)
		}
	}
}

func TestRotations(t *testing.T) {
	rng := seeded(4)
	total := 0
	for range 1000 {
		a := symmetric(rng, 5)
		_, _, k := Jacobi(a, 1e-14*frobenius(a))
		total += k
		if k > 612 {
			t.Errorf("%d rotations", k)
		}
	}
	mean := float64(total) / 1000
	t.Logf("rotations for n = 5: %.2f", mean)
	near(t, "bound", math.Ceil(28*math.Ln10/-math.Log(0.9)), 612, 0)
	near(t, "mean number of rotations", mean, 32.77, 0.5)
}

func TestEdgeSums(t *testing.T) {
	rng := seeded(5)
	for _, c := range []struct {
		n, draws    int
		mean, bound float64
	}{{5, 1000, 9.58, 14.3}, {10, 1000, 11.03, 16.5}, {20, 200, 11.73, 18.4}, {40, 100, 12.22, 20.2}} {
		sum := 0.0
		for range c.draws {
			sum += Norm(EdgeSum(rng, c.n, 20*c.n))
		}
		b := Expectation(math.Sqrt(40), 1, c.n)
		t.Logf("n = %d: mean %.3f, bound %.3f", c.n, sum/float64(c.draws), b)
		near(t, "mean norm", sum/float64(c.draws), c.mean, 0.051)
		near(t, "bound", b, c.bound, 0.051)
	}
}

func TestExpectation(t *testing.T) {
	near(t, "bound for n = 100", Expectation(1, 1, 100), 5.021, 5e-4)
	near(t, "bound for n = 10^6", Expectation(1, 1, 1e6), 10.223, 5e-4)
}

func TestFamilies(t *testing.T) {
	rng := seeded(6)
	for _, c := range []struct {
		n              int
		toeplitz, full float64
	}{{8, 1.555, 1.634}, {16, 1.671, 1.775}, {32, 1.798, 1.855}} {
		d, z, g := DiagonalFamily(c.n), ToeplitzFamily(c.n), FullFamily(c.n)
		near(t, "sigma, diagonal", d.Sigma(), 1, 1e-9)
		near(t, "sigma, full", g.Sigma(), math.Sqrt(float64(c.n)), 1e-9)
		near(t, "diagonal", d.Mean(rng, 5), 1, 1e-9)
		mz, mg := z.Mean(rng, 100)/z.Sigma(), g.Mean(rng, 100)/g.Sigma()
		t.Logf("n = %d: sigma %.4f, Toeplitz %.3f, full %.3f, bound %.3f", c.n, z.Sigma(), mz, mg,
			math.Sqrt(2*math.Log(2*float64(c.n))))
		near(t, "Toeplitz", mz, c.toeplitz, 0.03)
		near(t, "full", mg, c.full, 0.03)
	}
}

package hardy

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

// exact is the closed form 4 F(x_2) of the text.
func exact(n float64) float64 {
	return 4 * Blocks(n).Primitive((n+1+math.Sqrt(n*n+1))/2)
}

func TestNorms(t *testing.T) {
	want := map[float64]float64{10: 5.0886, 100: 8.0193, 1000: 10.9510, 1e4: 13.8828, 1e5: 16.8145, 1e6: 19.7462}
	for n, w := range want {
		f := Blocks(n)
		got := f.HilbertL1(64)
		near(t, "norm", got, w, 5e-5)
		near(t, "norm", got, exact(n), 1e-8)
		if n >= 100 {
			near(t, "main term", got, 4/math.Pi*(math.Log(n)+1+math.Log(2)), 1e-4)
		}
		if len(f.Zeros(64)) != 2 {
			t.Errorf("N = %v: %d zeros", n, len(f.Zeros(64)))
		}
	}
	near(t, "N = 1", Blocks(1).HilbertL1(64), 2.2444, 5e-5)
	near(t, "N = 1", Blocks(1).HilbertL1(64), 8/math.Pi*math.Log(1+math.Sqrt2), 1e-10)
}

// The tails |x| > 2N have the limit log(3)/pi.
func TestTails(t *testing.T) {
	for _, n := range []float64{1, 10, 100, 1e3, 1e4, 1e5, 1e6} {
		t.Logf("N = %v: norm %.4f, tails %.4f", n, Blocks(n).HilbertL1(64), Tails(n))
		if n >= 1e3 {
			near(t, "tails", Tails(n), math.Log(3)/math.Pi, 1e-3)
		}
	}
	near(t, "tails, N = 1", Tails(1), 0.5494, 5e-5)
	near(t, "tails, N = 10", Tails(10), 0.3555, 5e-5)
	near(t, "tails, N = 100", Tails(100), 0.3502, 5e-5)
	near(t, "limit", math.Log(3)/math.Pi, 0.3497, 5e-5)
}

// The exact tails agree with a sum over a fine grid.
func TestAgainstSum(t *testing.T) {
	f := Step{X: []float64{0, 1, 2, 3, 4}, V: []float64{3, -2, 1, -2}}
	sum := 0.0
	const h = 1e-3
	for x := -200 + h/2; x < 200; x += h {
		sum += math.Abs(f.Hilbert(x)) * h
	}
	// f has the first moment -6, so |Hf(x)| is about 6/(pi x^2) for large |x|.
	near(t, "norm", f.HilbertL1(200), sum+2*6/(math.Pi*200), 5e-3)
	near(t, "zeros", float64(len(f.Zeros(50))), float64(len(f.Zeros(5000))), 0)
}

func checkPieces(t *testing.T, f []float64) []Piece {
	t.Helper()
	pieces := Atoms(f)
	size := 0.0
	for _, v := range f {
		size = math.Max(size, math.Abs(v))
	}
	sum := make([]float64, len(f))
	for _, p := range pieces {
		cells := len(p.Values)
		if p.Lo%cells != 0 {
			t.Fatal("interval not dyadic")
		}
		total := 0.0
		for c, v := range p.Values {
			sum[p.Lo+c] += v
			total += v
			if math.Abs(v)*float64(cells)/float64(len(f)) > p.Coef*(1+1e-12) {
				t.Fatal("atom too large")
			}
		}
		near(t, "mean", total/float64(cells), 0, 1e-12*size)
	}
	for c := range f {
		near(t, "sum of the atoms", sum[c], f[c], 1e-11*size)
	}
	return pieces
}

// By hand: the table 3, -1, -1, -1 of the question in Section 8.9.
func TestByHand(t *testing.T) {
	p := checkPieces(t, []float64{3, -1, -1, -1})
	if len(p) != 2 || p[0].Values[0] != 2 || p[1].Values[0] != 1 || Total(p) != 2 {
		t.Errorf("pieces %v", p)
	}
}

// block is 2^m - 1 on the first cell and -1 on the others.
func block(m int) []float64 {
	n := 1 << m
	f := make([]float64, n)
	f[0] = float64(n)
	for i := range f {
		f[i]--
	}
	return f
}

func TestAtoms(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	worstM, worstS := 0.0, 0.0
	for trial := 0; trial < 300; trial++ {
		n := 1 << (1 + r.Intn(10))
		f := make([]float64, n)
		mean := 0.0
		for i := range f {
			f[i] = r.NormFloat64()
			if trial%3 == 1 {
				f[i] = math.Tan(1.5 * (2*r.Float64() - 1))
			}
			if trial%3 == 2 {
				f[i] = math.Pow(float64(i+1), -0.9) * float64(r.Intn(3)-1)
			}
			mean += f[i] / float64(n)
		}
		for i := range f {
			f[i] -= mean
		}
		if Maximal(f) == 0 {
			continue
		}
		total := Total(checkPieces(t, f))
		worstM = math.Max(worstM, total/Maximal(f))
		worstS = math.Max(worstS, total/Square(f))
	}
	t.Logf("largest quotients: %.3f (maximal), %.3f (square)", worstM, worstS)
	if worstM > 3.2 || worstS > 2.9 {
		t.Error("the sum of the coefficients is too large")
	}
	for m := 1; m <= 14; m++ {
		f := block(m)
		p := checkPieces(t, f)
		if len(p) != m {
			t.Errorf("m = %d: %d atoms", m, len(p))
		}
		for _, q := range p {
			near(t, "coefficient", q.Coef, 1, 1e-12)
			if q.Lo != 0 {
				t.Error("interval does not begin at 0")
			}
		}
		t.Logf("m = %d: %d atoms, sum %.6f, L1 %.4f, maximal %.4f", m, len(p), Total(p), 2-math.Exp2(float64(1-m)), Maximal(f))
	}
}

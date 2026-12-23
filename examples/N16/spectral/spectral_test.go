package spectral

import (
	"math"
	"math/big"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// Section 7.1 (table of the opening) and Section 7.9.
func TestCorrelations(t *testing.T) {
	want := [][2]int64{{1, 1}, {-1, 3}, {-1, 3}, {1, 3}, {-1, 3}, {0, 1}, {1, 3}, {0, 1}, {-1, 3},
		{1, 6}, {0, 1}, {-1, 6}, {1, 3}, {-1, 6}, {0, 1}, {1, 6}, {-1, 3}, {1, 12}}
	g := Correlations(len(want) - 1)
	s := ThueMorse(1 << 20)
	for n, w := range want {
		q := big.NewRat(w[0], w[1])
		if g[n].Cmp(q) != 0 {
			t.Errorf("gamma(%d): got %v, want %v", n, g[n], q)
		}
		v, _ := q.Float64()
		near(t, "mean along the sequence", Correlation(s, n), v, 1e-4)
	}
}

// Section 7.9, table of the means, and the inequality of thm:kpm-morse.
func TestMeanSquares(t *testing.T) {
	for n, w := range map[int]float64{16: 0.11806, 64: 0.04384, 256: 0.01685, 1024: 0.00663, 4096: 0.00265} {
		near(t, "mean of the squares", MeanSquares(n), w, 1e-5)
	}
	near(t, "start", MeanSquares(2), 5.0/9, 1e-12)
	for n := 2; n <= 2048; n *= 2 {
		if MeanSquares(2*n) > 0.75*MeanSquares(n)+1e-15 {
			t.Errorf("mean at %d is too large", 2*n)
		}
	}
}

// Section 7.1: gamma(n) = 1 - 4 delta against the sequence, and the masses.
func TestOpening(t *testing.T) {
	s := Rotation(Golden, 1<<20)
	want := []float64{1, -0.5279, 0.0557, 0.4164, -0.8885, 0.6393, -0.1672, -0.3050, 0.7771}
	for n, w := range want {
		x := float64(n) * Golden
		g := 1 - 4*math.Abs(x-math.Round(x))
		near(t, "rotation", g, w, 5e-5)
		near(t, "rotation along the sequence", Correlation(s, n), g, 1e-4)
		sum := 0.0
		for j := 1; j < 200000; j += 2 {
			sum += 8 / (math.Pi * math.Pi * float64(j*j)) * math.Cos(2*math.Pi*x*float64(j))
		}
		near(t, "sum over the point masses", sum, g, 1e-5)
	}
	near(t, "heaviest mass", 4/(math.Pi*math.Pi), 0.4053, 5e-5)
	near(t, "eight steps", 8*Golden, 4.944, 5e-4)
}

// Section 7.3, ex:kpm-markov.
func TestMarkov(t *testing.T) {
	const m = 4096
	for n := range 9 {
		sum := 0.0
		for j := range m {
			x := float64(j) / m
			sum += MarkovDensity(x) * math.Cos(2*math.Pi*float64(n)*x)
		}
		near(t, "coefficient", sum/m, 5.0/36*math.Pow(0.4, float64(n)), 1e-12)
	}
	near(t, "least value", MarkovDensity(0.5), 0.0595, 5e-5)
	near(t, "largest value", MarkovDensity(0), 0.3241, 5e-5)
}

// Section 7.9, table of the periodograms, and exr:kpm-rudin-shapiro.
func TestPeriodograms(t *testing.T) {
	type row struct{ top, share float64 }
	want := map[string][]row{
		"rotation": {{25.94, 0.203}, {391.1, 0.860}, {6272.8, 0.980}},
		"coin":     {{4.77, 0.037}, {5.78, 0.052}, {9.91, 0.056}},
		"parity":   {{10.81, 0.084}, {55.02, 0.255}, {278.6, 0.451}},
		"rudin":    {{1.89, 0.015}, {2.00, 0.019}, {2.00, 0.020}},
	}
	for i, n := range []int{1 << 6, 1 << 10, 1 << 14} {
		for name, s := range map[string][]float64{
			"rotation": Rotation(Golden, n),
			"coin":     Coin(7, n),
			"parity":   ThueMorse(n),
			"rudin":    RudinShapiro(n),
		} {
			p := Periodogram(s, 2*n)
			near(t, name+" mean", Mean(p), 1, 1e-9)
			top, at := Max(p)
			share := TopShare(p)
			w := want[name][i]
			t.Logf("%s N=%d top=%.3f at %.4f share=%.4f", name, n, top, float64(at)/float64(2*n), share)
			if math.Abs(top-w.top) > 6e-4*w.top+0.005 || math.Abs(share-w.share) > 5.1e-4 {
				t.Errorf("%s N=%d: got %.3f %.4f, want %v", name, n, top, share, w)
			}
			if name == "rudin" && top > 2+1e-9 {
				t.Errorf("Rudin-Shapiro: %v is above 2", top)
			}
		}
	}
}

// Section 7.9: the product formula of the Thue-Morse periodogram.
func TestProduct(t *testing.T) {
	for _, n := range []int{3, 6, 9} {
		p := Periodogram(ThueMorse(1<<n), 1<<(n+2))
		for j, v := range p {
			x, w := float64(j)/float64(len(p)), 1.0
			for i := range n {
				s := math.Sin(math.Pi * x * float64(int(1)<<i))
				w *= 2 * s * s
			}
			near(t, "product", v, w, 1e-9)
		}
	}
	for n, w := range map[int]float64{6: 11.39, 10: 57.67, 14: 291.93} {
		near(t, "value at 1/3", math.Pow(1.5, float64(n)), w, 0.005)
	}
}

package pca

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/svd"
)

const data = "../data"

func TestIrisEigenvalues(t *testing.T) {
	X, _, err := Iris(data)
	if err != nil {
		t.Fatal(err)
	}
	c, err := PCA(X)
	if err != nil {
		t.Fatal(err)
	}
	want := []float64{4.2282, 0.2427, 0.0782, 0.0238}
	for j, w := range want {
		if math.Abs(c.Var[j]-w) > 5e-5 {
			t.Errorf("lambda_%d = %.6f, want %.4f", j+1, c.Var[j], w)
		}
	}
	if got := 100 * c.Var[0] / (c.Var[0] + c.Var[1] + c.Var[2] + c.Var[3]); math.Abs(got-92.46) > 0.005 {
		t.Errorf("share of the first component %.3f, want 92.46", got)
	}
	// exr:eym-ky-fan-small: the errors of rank 1 of the centred iris data.
	two, fro, nuc := Tails(c.Sigma, 1)
	got := []float64{c.Sigma[0], two, fro, nuc, c.Sigma[1] + c.Sigma[2]}
	for j, w := range []float64{25.10, 6.01, 7.17, 11.31, 9.43} {
		if math.Abs(got[j]-w) > 0.005 {
			t.Errorf("iris value %d is %.4f, want %.2f", j, got[j], w)
		}
	}
}

// TestPenguinUnits checks exr:eym-standardize: Kaiser's rule on the covariance of the raw penguins, with the body
// mass in g and in kg. Both keep one component, but it is the mass in g and mostly the flipper length in kg.
func TestPenguinUnits(t *testing.T) {
	X, _, err := Penguins(data)
	if err != nil {
		t.Fatal(err)
	}
	for _, tc := range []struct {
		scale, share, mean float64
		big                int
	}{{1, 99.99, 160840.63, 3}, {1e-3, 91.97, 58.02, 2}} {
		Y := mat.New(X.Rows, X.Cols)
		for i := 0; i < X.Rows; i++ {
			for j := 0; j < X.Cols; j++ {
				Y.Set(i, j, X.At(i, j))
			}
			Y.Set(i, 3, tc.scale*X.At(i, 3))
		}
		c, err := PCA(Y)
		if err != nil {
			t.Fatal(err)
		}
		sum := 0.0
		for _, l := range c.Var {
			sum += l
		}
		mean := sum / float64(len(c.Var))
		keep := 0
		for _, l := range c.Var {
			if l > mean {
				keep++
			}
		}
		big := 0
		for i := 1; i < 4; i++ {
			if math.Abs(c.V.At(i, 0)) > math.Abs(c.V.At(big, 0)) {
				big = i
			}
		}
		share := 100 * c.Var[0] / sum
		if keep != 1 || big != tc.big || math.Abs(share-tc.share) > 0.005 || math.Abs(mean-tc.mean) > 0.005 {
			t.Errorf("scale %g: keeps %d, largest loading %d, share %.3f, mean %.3f", tc.scale, keep, big, share, mean)
		}
	}
}

func TestPenguinShares(t *testing.T) {
	X, sp, err := Penguins(data)
	if err != nil {
		t.Fatal(err)
	}
	if X.Rows != 342 || len(sp) != 342 {
		t.Fatalf("%d penguins, want 342", X.Rows)
	}
	c, err := PCA(Standardize(X))
	if err != nil {
		t.Fatal(err)
	}
	cum := 0.0
	for j, w := range []float64{68.84, 88.16, 97.29} {
		cum += 100 * c.Var[j] / 4
		if math.Abs(cum-w) > 0.005 {
			t.Errorf("first %d components hold %.3f percent, want %.2f", j+1, cum, w)
		}
	}
	null, err := Parallel(Standardize(X), 50, 3)
	if err != nil {
		t.Fatal(err)
	}
	if k := Retained(c.Var, null); k != 1 {
		t.Errorf("parallel analysis keeps %d penguin components, want 1", k)
	}
}

func digits(t *testing.T) *Components {
	t.Helper()
	X, lab, err := Digits(data)
	if err != nil {
		t.Fatal(err)
	}
	if X.Rows != 1797 || X.Cols != 64 || len(lab) != 1797 {
		t.Fatalf("digits are %d by %d", X.Rows, X.Cols)
	}
	c, err := PCA(X)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func TestDigitCounts(t *testing.T) {
	c := digits(t)
	for _, tc := range []struct {
		share float64
		k     int
	}{{0.80, 13}, {0.90, 21}, {0.95, 29}} {
		if k := CountFor(c.Var, tc.share); k != tc.k {
			t.Errorf("%.0f percent needs %d components, want %d", 100*tc.share, k, tc.k)
		}
	}
	if math.Abs(c.Var[0]-179.007) > 5e-4 || math.Abs(c.Sigma[0]-567.007) > 5e-4 {
		t.Errorf("lambda_1 = %.4f, sigma_1 = %.4f", c.Var[0], c.Sigma[0])
	}
}

// TestEckartYoungTails checks @thm:eym-mirsky-approximation on the digits: the error of the truncated SVD A_k has
// the tail singular values, so its 2-norm, Frobenius norm and nuclear norm are those of the tail.
func TestEckartYoungTails(t *testing.T) {
	c := digits(t)
	X, _, _ := Digits(data)
	Xc, _ := Centre(X)
	for _, k := range []int{1, 2, 5, 10, 13, 20, 29} {
		E := mat.Sub(Xc, c.Truncated(k))
		s, err := svd.Values(E)
		if err != nil {
			t.Fatal(err)
		}
		two, fro, nuc := Tails(s, 0)
		wtwo, wfro, wnuc := Tails(c.Sigma, k)
		for _, p := range [][3]float64{{two, wtwo, 2}, {fro, wfro, 0}, {nuc, wnuc, 1}} {
			if math.Abs(p[0]-p[1]) > 1e-10*p[1] {
				t.Errorf("k = %d, norm %v: error %.12g, tail %.12g", k, p[2], p[0], p[1])
			}
		}
		if math.Abs(fro-E.NormFro()) > 1e-10*fro {
			t.Errorf("k = %d: Frobenius norm %.12g from the entries, %.12g from the values", k, E.NormFro(), fro)
		}
	}
}

func TestParallelDigits(t *testing.T) {
	c := digits(t)
	X, _, _ := Digits(data)
	null, err := Parallel(X, 50, 1)
	if err != nil {
		t.Fatal(err)
	}
	if k := Retained(c.Var, null); k != 9 {
		t.Errorf("parallel analysis keeps %d digit components, want 9", k)
	}
	mean := 0.0
	for _, l := range c.Var {
		mean += l / float64(len(c.Var))
	}
	if k := Retained(c.Var, []float64{mean, mean, mean, mean, mean, mean, mean, mean, mean, mean, mean, mean,
		mean, mean, mean, mean, mean, mean, mean, mean}); k != 14 {
		t.Errorf("Kaiser's rule keeps %d digit components, want 14", k)
	}
}

// TestMDSRecovers checks @thm:eym-torgerson: classical scaling of the squared distances of 12 points of R^3 gives
// back a configuration with the same distances.
func TestMDSRecovers(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 11))
	n := 12
	P := make([][3]float64, n)
	for i := range P {
		for j := 0; j < 3; j++ {
			P[i][j] = 10 * rng.NormFloat64()
		}
	}
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		for j := range D[i] {
			for l := 0; l < 3; l++ {
				D[i][j] += (P[i][l] - P[j][l]) * (P[i][l] - P[j][l])
			}
		}
	}
	lam, Y, err := MDS(D, 3)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(lam[3]) > 1e-10*lam[0] {
		t.Errorf("lambda_4 = %g, want 0", lam[3])
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			d := 0.0
			for l := 0; l < 3; l++ {
				d += (Y[i][l] - Y[j][l]) * (Y[i][l] - Y[j][l])
			}
			if math.Abs(math.Sqrt(d)-math.Sqrt(D[i][j])) > 1e-10 {
				t.Errorf("distance %d, %d: %.14g, want %.14g", i, j, math.Sqrt(d), math.Sqrt(D[i][j]))
			}
		}
	}
}

func TestCities(t *testing.T) {
	names, ll, err := Cities(data)
	if err != nil {
		t.Fatal(err)
	}
	if len(names) != 20 {
		t.Fatalf("%d cities", len(names))
	}
	G := GreatCircle(ll)
	D := make([][]float64, len(G))
	for i := range G {
		D[i] = make([]float64, len(G))
		for j := range G {
			D[i][j] = G[i][j] * G[i][j]
		}
	}
	lam, _, err := MDS(D, 2)
	if err != nil {
		t.Fatal(err)
	}
	neg, pos, sum := 0, 0, 0.0
	for _, l := range lam {
		switch {
		case l > 1e-9*lam[0]:
			pos++
			sum += l
		case l < -1e-9*lam[0]:
			neg++
		}
	}
	if pos != 10 || neg != 9 {
		t.Errorf("%d positive and %d negative eigenvalues, want 10 and 9", pos, neg)
	}
	if share := (lam[0] + lam[1]) / sum; math.Abs(share-0.7507) > 5e-5 {
		t.Errorf("the top two eigenvalues hold %.5f of the positive ones, want 0.7507", share)
	}
}

package describe

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

const dir = "../data"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", name, got, want)
	}
}

func penguins(t *testing.T) [][]float64 {
	ps, err := dataset.Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	return dataset.PenguinMatrix(ps).X
}

// The shares of variance of the 342 penguins: body mass in grams holds almost all of the raw variance, and the
// standardized shares are 68.84, 19.31, 9.13 and 2.71 percent.
func TestPenguinShares(t *testing.T) {
	X := penguins(t)
	raw := Shares(Covariance(X))
	near(t, "raw share 1", raw[0], 99.99, 0.005)
	Z, m, s, err := Standardize(X)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "mean mass", m[3], 4201.75, 0.005)
	near(t, "sd mass", s[3], 801.95, 0.005)
	want := []float64{68.84, 19.31, 9.13, 2.71}
	std := Shares(Covariance(Z))
	for k, w := range want {
		near(t, "standardized share", std[k], w, 0.005)
	}
	R, err := Correlation(X)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "r(flipper, mass)", R[2][3], 0.8712, 0.00005)
	near(t, "r(bill, depth)", R[0][1], -0.2351, 0.00005)
}

// The first principal directions of exr:dmx-compute-shares: the mass axis for the raw data, mostly the flipper with
// the mass in kilograms, and a mix of all four after standardization. Each check A v = lambda v holds to 1e-9.
func TestFirstDirections(t *testing.T) {
	X := penguins(t)
	kg := make([][]float64, len(X))
	for i, x := range X {
		kg[i] = append([]float64(nil), x...)
		kg[i][3] /= 1000
	}
	Z, _, _, err := Standardize(X)
	if err != nil {
		t.Fatal(err)
	}
	cases := []struct {
		name   string
		X      [][]float64
		shares []float64
		dir    []float64
	}{
		{"raw", X, []float64{99.989, 0.008, 0.0025, 0.0004}, []float64{0.004, -0.001, 0.015, 1.000}},
		{"mass in kg", kg, []float64{91.97, 6.94, 1.02, 0.07}, []float64{0.265, -0.078, 0.960, 0.048}},
		{"standardized", Z, []float64{68.84, 19.31, 9.13, 2.71}, []float64{0.455, -0.400, 0.576, 0.548}},
	}
	for _, c := range cases {
		S := Covariance(c.X)
		sh := Shares(S)
		for k, w := range c.shares {
			near(t, c.name+" share", sh[k], w, 0.005)
		}
		d := FirstDirection(S)
		for k, w := range c.dir {
			near(t, c.name+" direction", d[k], w, 0.0006)
		}
		ev, V := Eigen(S)
		for k := range ev {
			for i := range S {
				av := 0.0
				for j := range S {
					av += S[i][j] * V[j][k]
				}
				near(t, c.name+" A v = lambda v", av, ev[k]*V[i][k], 1e-9*ev[0])
			}
		}
	}
}

// The iris covariance has the eigenvalues 4.2282, 0.2427, 0.0782 and 0.0238, and the first share is 92.46 percent.
func TestIris(t *testing.T) {
	iris, err := dataset.Iris(dir)
	if err != nil {
		t.Fatal(err)
	}
	ev := Eigenvalues(Covariance(iris.X))
	for k, w := range []float64{4.2282, 0.2427, 0.0782, 0.0238} {
		near(t, "iris eigenvalue", ev[k], w, 0.00005)
	}
	near(t, "iris share", Shares(Covariance(iris.X))[0], 92.46, 0.005)
}

// D = g 1^T + 1 g^T - 2 G agrees with the squared distances to 1e-12 on the iris data.
func TestGramDistance(t *testing.T) {
	iris, err := dataset.Iris(dir)
	if err != nil {
		t.Fatal(err)
	}
	D := SquaredDistances(iris.X)
	worst := 0.0
	for i, x := range iris.X {
		for j, y := range iris.X {
			s := 0.0
			for k := range x {
				s += (x[k] - y[k]) * (x[k] - y[k])
			}
			worst = math.Max(worst, math.Abs(D[i][j]-s))
		}
	}
	if worst > 1e-12 {
		t.Errorf("largest error %.3g, want at most 1e-12", worst)
	}
}

// The Mahalanobis distance on Old Faithful does not change under an invertible affine map of the data, and the
// whitened data have the identity as sample covariance.
func TestMahalanobis(t *testing.T) {
	g, err := dataset.LoadGeyser(dir)
	if err != nil {
		t.Fatal(err)
	}
	X := g.Measured()
	S := Covariance(X)
	near(t, "s11", S[0][0], 211.5066, 0.00005)
	near(t, "s12", S[0][1], -12.1896, 0.00005)
	near(t, "s22", S[1][1], 1.4891, 0.00005)
	L, err := Cholesky(S)
	if err != nil {
		t.Fatal(err)
	}
	m := Mean(X)
	A := [2][2]float64{{1.0 / 60, 0}, {0.5, 60}} // minutes to hours, and a mix
	Y := make([][]float64, len(X))
	for i, x := range X {
		Y[i] = []float64{A[0][0]*x[0] + A[0][1]*x[1] + 3, A[1][0]*x[0] + A[1][1]*x[1] - 7}
	}
	LY, err := Cholesky(Covariance(Y))
	if err != nil {
		t.Fatal(err)
	}
	mY := Mean(Y)
	for _, i := range []int{0, 50, 100, 220} {
		near(t, "invariance", Mahalanobis(LY, Y[i], mY), Mahalanobis(L, X[i], m), 1e-10)
	}
	W, err := Whiten(X)
	if err != nil {
		t.Fatal(err)
	}
	SW := Covariance(W)
	for j := range SW {
		for k := range SW {
			want := 0.0
			if j == k {
				want = 1
			}
			near(t, "whitened covariance", SW[j][k], want, 1e-12)
		}
	}
	// The whitened distance is the Mahalanobis distance.
	d := math.Hypot(W[3][0]-W[7][0], W[3][1]-W[7][1])
	near(t, "whitened distance", d, Mahalanobis(L, X[3], X[7]), 1e-12)
}

// Filling the 6 missing horsepowers of Auto MPG by the mean shrinks the sample variance by (m - 1)/(n - 1).
func TestMeanImpute(t *testing.T) {
	cars, err := dataset.Auto(dir)
	if err != nil {
		t.Fatal(err)
	}
	hp := make([]float64, len(cars))
	var obs []float64
	for i, c := range cars {
		hp[i] = c.Horsepower
		if !math.IsNaN(c.Horsepower) {
			obs = append(obs, c.Horsepower)
		}
	}
	filled, m := MeanImpute(hp)
	if m != 392 {
		t.Fatalf("m = %d, want 392", m)
	}
	near(t, "observed variance", Variance(obs), 1481.569, 0.0005)
	near(t, "imputed variance", Variance(filled), 1459.178, 0.0005)
	near(t, "factor", Variance(filled)/Variance(obs), 391.0/397.0, 1e-12)
}

// For uniform points the ratio of the largest to the smallest distance falls toward 1 as the dimension grows.
func TestConcentration(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	prev := math.Inf(1)
	for _, d := range []int{2, 20, 200, 2000} {
		X := make([][]float64, 100)
		for i := range X {
			X[i] = make([]float64, d)
			for j := range X[i] {
				X[i][j] = r.Float64()
			}
		}
		q := make([]float64, d)
		for j := range q {
			q[j] = r.Float64()
		}
		ratio := DistanceRatio(X, q)
		if ratio >= prev {
			t.Errorf("d = %d: ratio %.4g, not below %.4g", d, ratio, prev)
		}
		prev = ratio
	}
	if prev > 1.2 {
		t.Errorf("d = 2000: ratio %.4g, want below 1.2", prev)
	}
}

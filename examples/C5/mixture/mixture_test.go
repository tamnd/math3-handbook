package mixture

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

const (
	dir   = "../data"
	floor = 1e-6  // the floor on the eigenvalues of each covariance
	tol   = 1e-10 // EM stops when a step gains less than this
	iters = 1000
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", what, got, want)
	}
}

// waits returns the 299 waits of Old Faithful as a 299 by 1 matrix.
func waits(t *testing.T) [][]float64 {
	g, err := dataset.LoadGeyser(dir)
	if err != nil {
		t.Fatal(err)
	}
	var W [][]float64
	for _, w := range g.Waiting {
		W = append(W, []float64{w})
	}
	return W
}

// geyser returns the 221 eruptions with a measured duration: the wait and the duration.
func geyser(t *testing.T) [][]float64 {
	g, err := dataset.LoadGeyser(dir)
	if err != nil {
		t.Fatal(err)
	}
	return g.Measured()
}

// penguins returns the 342 standardized birds, their species as 0, 1, 2, and the raw matrix.
func penguins(t *testing.T) ([][]float64, []int, [][]float64) {
	ps, err := dataset.Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	tab := dataset.PenguinMatrix(ps)
	Z, _, _, err := describe.Standardize(tab.X)
	if err != nil {
		t.Fatal(err)
	}
	y := make([]int, len(tab.Label))
	for i, s := range tab.Label {
		y[i] = map[string]int{"Adelie": 0, "Chinstrap": 1, "Gentoo": 2}[s]
	}
	return Z, y, tab.X
}

// cars returns the weight and the horsepower (NaN when missing) of the 398 cars.
func cars(t *testing.T) ([]float64, []float64) {
	cs, err := dataset.Auto(dir)
	if err != nil {
		t.Fatal(err)
	}
	var x, y []float64
	for _, c := range cs {
		x = append(x, c.Weight)
		y = append(y, c.Horsepower)
	}
	return x, y
}

// sim1 returns n simulated points from N(0, 1) followed by n from N(gap, 1).
func sim1(seed uint64, gap float64, n int) [][]float64 {
	r := cluster.NewRng(seed)
	var X [][]float64
	for i := 0; i < 2*n; i++ {
		c := 0.0
		if i >= n {
			c = gap
		}
		X = append(X, []float64{c + r.Normal()})
	}
	return X
}

// start1 returns the start of the runs of @fig:gmm-convergence: equal weights, the means xbar - s and xbar + s and
// the variances s^2, with s the sample standard deviation.
func start1(X [][]float64) Model {
	var x []float64
	for _, r := range X {
		x = append(x, r[0])
	}
	m, s := describe.Mean(X)[0], math.Sqrt(describe.Variance(x))
	v := [][]float64{{s * s}}
	return Model{W: []float64{0.5, 0.5}, Mu: [][]float64{{m - s}, {m + s}}, Sigma: [][][]float64{v, v}}
}

func uncertain(gamma [][]float64) int {
	u := 0
	for _, g := range gamma {
		top := 0.0
		for _, v := range g {
			top = math.Max(top, v)
		}
		if top < 0.9 {
			u++
		}
	}
	return u
}

func TestNeverDecreases(t *testing.T) {
	Z, _, _ := penguins(t)
	X := geyser(t)
	B, _ := cluster.Blobs(cluster.NewRng(7), [][2]float64{{0, 0}, {2, 0}, {0, 2}}, []int{40, 40, 40}, 1)
	cases := []struct {
		X [][]float64
		k int
	}{{X, 2}, {X, 4}, {Z, 3}, {Z, 5}, {B, 3}}
	r := cluster.NewRng(3)
	for c, cs := range cases {
		for range 3 {
			_, trace, _ := EM(cs.X, Start(r, cs.X, cs.k), 500, floor, math.Inf(-1))
			if len(trace) != 501 {
				t.Fatalf("case %d: %d values", c, len(trace))
			}
			for s := 1; s < len(trace); s++ {
				if trace[s] < trace[s-1]-1e-9*math.Abs(trace[s-1]) {
					t.Errorf("case %d: step %d lowers the log-likelihood from %.10g to %.10g", c, s, trace[s-1], trace[s])
				}
			}
		}
	}
}

func TestMStepComplete(t *testing.T) {
	Z, y, _ := penguins(t)
	gamma := make([][]float64, len(Z))
	for i := range Z {
		gamma[i] = make([]float64, 3)
		gamma[i][y[i]] = 1
	}
	m := MStep(Z, gamma, 0)
	for j := 0; j < 3; j++ {
		var G [][]float64
		for i := range Z {
			if y[i] == j {
				G = append(G, Z[i])
			}
		}
		near(t, "weight", m.W[j], float64(len(G))/float64(len(Z)), 1e-15)
		mu, S := describe.Mean(G), MLCovariance(G)
		for a := range mu {
			near(t, "mean", m.Mu[j][a], mu[a], 1e-12)
			for b := range mu {
				near(t, "covariance", m.Sigma[j][a][b], S[a][b], 1e-12)
			}
		}
	}
}

func TestHardLimit(t *testing.T) {
	for seed := uint64(1); seed <= 10; seed++ {
		r := cluster.NewRng(seed)
		X, _ := cluster.Blobs(r, [][2]float64{{0, 0}, {3, 0}, {1.5, 2.5}}, []int{50, 50, 50}, 1)
		M0 := cluster.SeedRandom(r, X, 3)
		lab, M, _, _ := cluster.Lloyd(X, M0, 1000)
		g, Ms, _ := Spherical(X, M0, 0.01, 1000)
		got := Labels(g)
		for i := range lab {
			if got[i] != lab[i] {
				t.Fatalf("seed %d: point %d has the label %d, Lloyd gives %d", seed, i, got[i], lab[i])
			}
		}
		for j := range M {
			for a := range M[j] {
				near(t, "mean", Ms[j][a], M[j][a], 1e-9)
			}
		}
	}
}

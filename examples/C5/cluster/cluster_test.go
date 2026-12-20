package cluster

import (
	"math"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/dataset"
	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

const dir = "../data"

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", what, got, want)
	}
}

func sizes(lab []int) []int {
	out := make([]int, count(lab))
	for _, l := range lab {
		out[l]++
	}
	return out
}

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

func mean(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s / float64(len(x))
}

// classes turns the names of a Table into labels 0, 1, 2 in the given order.
func classes(names []string, order ...string) []int {
	out := make([]int, len(names))
	for i, s := range names {
		for j, o := range order {
			if s == o {
				out[i] = j
			}
		}
	}
	return out
}

// penguins returns the 342 standardized birds and their species.
func penguins(t *testing.T) ([][]float64, []int) {
	ps, err := dataset.Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	tab := dataset.PenguinMatrix(ps)
	Z, _, _, err := describe.Standardize(tab.X)
	if err != nil {
		t.Fatal(err)
	}
	return Z, classes(tab.Label, "Adelie", "Chinstrap", "Gentoo")
}

// crossTable counts the points of each cluster by class. Its rows are the clusters, sorted by the key of each
// cluster, and its columns are the classes.
func crossTable(lab, y []int, classes int, key []float64) [][]int {
	rows := make([][]int, count(lab))
	for i := range rows {
		rows[i] = make([]int, classes)
	}
	for i, l := range lab {
		rows[l][y[i]]++
	}
	order := make([]int, len(rows))
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool { return key[order[a]] < key[order[b]] })
	out := make([][]int, len(rows))
	for i, j := range order {
		out[i] = rows[j]
	}
	return out
}

func sameTable(t *testing.T, what string, got, want [][]int) {
	t.Helper()
	ok := len(got) == len(want)
	for i := 0; ok && i < len(got); i++ {
		ok = equal(got[i], want[i])
	}
	if !ok {
		t.Errorf("%s: table %v, want %v", what, got, want)
	}
}

// clusterMeans returns the mean of column c over the points of each cluster.
func clusterMeans(X [][]float64, lab []int, c int) []float64 {
	k := count(lab)
	s, m := make([]float64, k), make([]float64, k)
	for i, l := range lab {
		s[l] += X[i][c]
		m[l]++
	}
	for j := range s {
		s[j] /= m[j]
	}
	return s
}

func iris(t *testing.T) ([][]float64, []int) {
	tab, err := dataset.Iris(dir)
	if err != nil {
		t.Fatal(err)
	}
	return tab.X, classes(tab.Label, "setosa", "versicolor", "virginica")
}

func TestRng(t *testing.T) {
	r := NewRng(1)
	if a, b := r.Next(), r.Next(); a != 10451216379200822465 || b != 13757245211066428519 {
		t.Errorf("SplitMix64 from seed 1 gives %d, %d", a, b)
	}
}

// The objective never increases under Lloyd's algorithm (Section 7.3), here from 50 random starts on the penguins
// and on simulated blobs.
func TestLloydNeverIncreases(t *testing.T) {
	Z, _ := penguins(t)
	B, _ := Blobs(NewRng(11), [][2]float64{{0, 0}, {3, 0}, {0, 3}, {3, 3}}, []int{40, 40, 40, 40}, 1)
	r := NewRng(12)
	for _, X := range [][][]float64{Z, B} {
		for k := 2; k <= 6; k++ {
			for range 10 {
				_, _, trace, _ := Lloyd(X, SeedRandom(r, X, k), 1000)
				for i := 1; i < len(trace); i++ {
					if trace[i] > trace[i-1]*(1+1e-12) {
						t.Fatalf("k = %d: the objective rose from %v to %v", k, trace[i-1], trace[i])
					}
				}
			}
		}
	}
}

// Single linkage cut at k clusters is the minimum spanning tree with its k-1 longest edges removed (Section 7.5).
func TestSingleIsMSTCut(t *testing.T) {
	for seed := uint64(1); seed <= 5; seed++ {
		X, _ := Blobs(NewRng(seed), [][2]float64{{0, 0}, {4, 1}, {1, 4}}, []int{20, 25, 15}, 1.2)
		merges := Agglomerative(X, Single)
		for k := 1; k <= 10; k++ {
			if !equal(Cut(merges, len(X), k), MSTCut(X, k)) {
				t.Errorf("seed %d, k = %d: single linkage differs from the cut tree", seed, k)
			}
		}
		// The merge heights are the lengths of the tree edges.
		var h, e []float64
		for _, m := range merges {
			h = append(h, m.Height)
		}
		for _, ed := range MST(X) {
			e = append(e, ed.Len)
		}
		sort.Float64s(h)
		sort.Float64s(e)
		for i := range h {
			near(t, "height", h[i], e[i], 1e-12)
		}
	}
}

func TestARISelf(t *testing.T) {
	r := NewRng(3)
	for k := 2; k <= 6; k++ {
		u := make([]int, 100)
		for i := range u {
			u[i] = r.Intn(k)
		}
		near(t, "ARI(u, u)", ARI(u, u), 1, 1e-12)
		v := make([]int, 100) // the same partition with other names
		for i := range v {
			v[i] = (u[i] + 1) % k
		}
		near(t, "ARI(u, v)", ARI(u, v), 1, 1e-12)
	}
}

// Ward heights sum to the total sum of squares, since each height is an increase of the within-cluster sum.
func TestWardHeights(t *testing.T) {
	X, _ := iris(t)
	m := describe.Mean(X)
	total := 0.0
	for _, x := range X {
		total += SqDist(x, m)
	}
	sum := 0.0
	for _, mg := range Agglomerative(X, Ward) {
		sum += mg.Height
	}
	near(t, "sum of the Ward heights", sum, total, 1e-9)
	near(t, "total sum of squares", total, 681.3706, 5e-5)
}

// The numbers of Sections 7.1 and 7.6 on the penguins.
func TestPenguins(t *testing.T) {
	Z, y := penguins(t)
	if len(Z) != 342 {
		t.Fatalf("%d birds, want 342", len(Z))
	}
	lab, _, W := KMeans(NewRng(1), Z, 3, 20, true)
	near(t, "W(3)", W, 378.2832, 5e-5)
	if got := Misplaced(lab, y); got != 29 {
		t.Errorf("%d birds misplaced, want 29", got)
	}
	near(t, "ARI", ARI(lab, y), 0.7928, 5e-5)
	wantW := []float64{1364, 564.0535, 378.2832, 299.5212, 231.9248, 203.7950, 186.4896, 170.9831}
	// The silhouettes come from other runs than the table of W_k. Their W_k differ for k >= 6, with W_6 = 203.96.
	sil := []float64{0.5315, 0.4472, 0.3996, 0.3789, 0.3693, 0.3309, 0.2855}
	for k := 2; k <= 8; k++ {
		lab, _, W := KMeans(NewRng(1), Z, k, 20, true)
		if k >= 6 {
			near(t, "W of the silhouette runs", W, []float64{203.96, 186.48, 171.00}[k-6], 5e-3)
		} else {
			near(t, "W of the silhouette runs", W, wantW[k-1], 5e-3)
		}
		s := Silhouette(Z, lab)
		near(t, "mean silhouette", mean(s), sil[k-2], 5e-5)
		if k == 3 {
			neg := 0
			for _, v := range s {
				if v < 0 {
					neg++
				}
			}
			if neg != 5 {
				t.Errorf("k = 3: %d birds with a negative silhouette, want 5", neg)
			}
		}
	}
	logw, gap, se := Gap(NewRng(20261220), Z, 8, 20, 20)
	wantG := []float64{0.5191, 1.1268, 1.3552, 1.4405, 1.5750, 1.5931, 1.5807, 1.5761}
	for k := range 8 {
		near(t, "W", math.Exp(logw[k]), wantW[k], 5e-4)
		near(t, "Gap", gap[k], wantG[k], 5e-5)
	}
	if k := ChooseGap(gap, se); k != 5 {
		t.Errorf("the gap statistic chooses %d, want 5", k)
	}
	_, gap, se = Gap(NewRng(20261220), Z, 8, 20, 10)
	if k := ChooseGap(gap, se); k != 6 {
		t.Errorf("with 10 runs for each fit the gap statistic chooses %d, want 6", k)
	}
}

// The numbers of the computing exercises on the penguins: k = 2 on the standardized data, and k = 3 on the raw data.
func TestPenguinExercises(t *testing.T) {
	Z, y := penguins(t)
	lab, _, W := KMeans(NewRng(1), Z, 2, 20, true)
	near(t, "W(2)", W, 564.0535, 5e-5)
	if got := Misplaced(lab, y); got != 68 {
		t.Errorf("k = 2: %d birds misplaced, want 68", got)
	}
	near(t, "ARI with k = 2", ARI(lab, y), 0.6551, 5e-5)
	ps, err := dataset.Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	X := dataset.PenguinMatrix(ps).X
	// The variances of the raw columns: 6.43e5 for the body mass, 198 or less for the others.
	v := make([]float64, 4)
	for c := range 4 {
		col := make([]float64, len(X))
		for i := range X {
			col[i] = X[i][c]
		}
		m := mean(col)
		for _, x := range col {
			v[c] += (x - m) * (x - m)
		}
		v[c] /= float64(len(X) - 1)
	}
	near(t, "variance of the body mass", v[3], 6.43e5, 5e2)
	near(t, "largest other variance", max(v[0], v[1], v[2]), 198, 0.5)
	lab, _, W = KMeans(NewRng(1), X, 3, 20, true)
	mass := clusterMeans(X, lab, 3)
	sameTable(t, "raw data", crossTable(lab, y, 3, mass), [][]int{{112, 52, 1}, {39, 16, 52}, {0, 0, 70}})
	sort.Float64s(mass)
	for j, want := range []float64{3518, 4449, 5435} {
		near(t, "mean body mass", mass[j], want, 0.5)
	}
	near(t, "raw W(3)", W, 29178323.56, 5e-3)
	if got := Misplaced(lab, y); got != 144 {
		t.Errorf("raw data: %d birds misplaced, want 144", got)
	}
	near(t, "raw ARI", ARI(lab, y), 0.3191, 5e-5)
}

// The numbers of Section 7.5 on the iris data in cm.
func TestIris(t *testing.T) {
	X, y := iris(t)
	n := len(X)
	ward := Agglomerative(X, Ward)
	for i, h := range []float64{7.327, 11.750, 20.476, 75.650, 526.424} {
		near(t, "Ward height", ward[n-6+i].Height, h, 5e-4)
	}
	cases := []struct {
		link      Linkage
		sizes     []int
		misplaced int
		ari       float64
	}{
		{Single, []int{50, 98, 2}, 48, 0.5638},
		{Complete, []int{50, 72, 28}, 24, 0.6423},
		{Average, []int{50, 64, 36}, 14, 0.7592},
		{Ward, []int{50, 64, 36}, 16, 0.7312},
	}
	for _, c := range cases {
		lab := Cut(Agglomerative(X, c.link), n, 3)
		if got := Misplaced(lab, y); got != c.misplaced {
			t.Errorf("linkage %d: %d misplaced, want %d (sizes %v)", c.link, got, c.misplaced, sizes(lab))
		}
		near(t, "ARI", ARI(lab, y), c.ari, 5e-5)
	}
	lab, _, W := KMeans(NewRng(3), X, 3, 20, true)
	near(t, "k-means W", W, 78.851, 5e-4)
	sameTable(t, "iris k-means", crossTable(lab, y, 3, clusterMeans(X, lab, 2)), [][]int{{50, 0, 0}, {0, 48, 14}, {0, 2, 36}})
	if got := Misplaced(lab, y); got != 16 {
		t.Errorf("k-means: %d misplaced, want 16", got)
	}
	near(t, "k-means ARI", ARI(lab, y), 0.7302, 5e-5)
}

// knownOptimum returns the 270 simulated points of Section 7.4: nine discs of radius 1 at (20i, 20j), with 10, 15,
// ..., 50 points.
func knownOptimum() ([][]float64, []int) {
	var c [][2]float64
	for j := range 3 {
		for i := range 3 {
			c = append(c, [2]float64{float64(20 * i), float64(20 * j)})
		}
	}
	return DiscGroups(NewRng(20261221), c, []int{10, 15, 20, 25, 30, 35, 40, 45, 50}, 1)
}

func TestKnownOptimum(t *testing.T) {
	X, g := knownOptimum()
	Wstar := WCSS(X, g, Means(X, g, make([][]float64, 9)))
	near(t, "W*", Wstar, 130.3606, 5e-5)
	delta := math.Inf(1) // the least distance Delta between points of different groups
	for i := range X {
		for j := range X {
			if g[i] != g[j] {
				delta = math.Min(delta, math.Sqrt(SqDist(X[i], X[j])))
			}
		}
	}
	near(t, "Delta", delta, 18.1334, 5e-5)
	if delta*delta <= 2*Wstar {
		t.Fatal("the groups are not far enough apart for the proof of optimality")
	}
	r := NewRng(5)
	for _, c := range []struct {
		pp        bool
		mean, max float64
		hits      int
	}{{false, 63.56, 176.34, 4}, {true, 2.160, 22.57, 94}} {
		var ratio []float64
		hits := 0
		for range 100 {
			var M0 [][]float64
			if c.pp {
				M0 = SeedPlusPlus(r, X, 9)
			} else {
				M0 = SeedRandom(r, X, 9)
			}
			_, _, trace, _ := Lloyd(X, M0, 1000)
			q := trace[len(trace)-1] / Wstar
			ratio = append(ratio, q)
			if q < 1+1e-9 {
				hits++
			}
		}
		sort.Float64s(ratio)
		near(t, "mean ratio", mean(ratio), c.mean, 5e-3)
		near(t, "worst ratio", ratio[99], c.max, 5e-3)
		if hits != c.hits {
			t.Errorf("k-means++ %v: %d runs at the optimum, want %d", c.pp, hits, c.hits)
		}
	}
}

// The runs of Figures 7.3 and 7.4.
func TestLloydRuns(t *testing.T) {
	X, g := Blobs(NewRng(20261224), [][2]float64{{0, 0}, {4, 0}, {2, 3.4}}, []int{30, 30, 30}, 0.6)
	lab, _, trace, steps := Lloyd(X, [][]float64{{-1, -1}, {-1, 0}, {-1, 1}}, 1000)
	for i, w := range []float64{294.04, 89.22, 65.93, 64.14} {
		near(t, "objective", trace[i], w, 5e-3)
	}
	if steps != 4 || ARI(lab, g) != 1 {
		t.Errorf("Lloyd stops after %d steps with ARI %v", steps, ARI(lab, g))
	}

	X4, g4 := Blobs(NewRng(20261225), [][2]float64{{0, 0}, {6, 0}, {0, 5}, {6, 5}}, []int{25, 25, 25, 25}, 0.6)
	near(t, "global W", WCSS(X4, g4, Means(X4, g4, make([][]float64, 4))), 76.6746, 5e-5)
	_, _, trace, steps = Lloyd(X4, [][]float64{{0, -0.5}, {0, 0.5}, {0, 5}, {6, 2.5}}, 1000)
	near(t, "bad local minimum", trace[len(trace)-1], 377.35, 5e-3)
	if steps != 1 {
		t.Errorf("the bad start moves for %d steps, want 1", steps)
	}
	r, hits := NewRng(9), 0
	for range 200 {
		_, _, trace, _ := Lloyd(X4, SeedRandom(r, X4, 4), 1000)
		if trace[len(trace)-1] < 76.68 {
			hits++
		}
	}
	if hits != 133 {
		t.Errorf("%d of 200 random starts reach the global minimum, want 133", hits)
	}
}

// strips returns the simulated points of Figure 7.6: two long strips and a round blob.
func strips() ([][]float64, []int) {
	r := NewRng(20261232)
	var X [][]float64
	var g []int
	for j, y := range []float64{0, 1.5} {
		for range 50 {
			a := 8 * r.Float()
			b := y + 0.15*r.Normal()
			X = append(X, []float64{a, b})
			g = append(g, j)
		}
	}
	for range 25 {
		a := 10.5 + 0.4*r.Normal()
		b := 0.75 + 0.4*r.Normal()
		X = append(X, []float64{a, b})
		g = append(g, 2)
	}
	return X, g
}

func TestLinkages(t *testing.T) {
	X, g := strips()
	for _, c := range []struct {
		link Linkage
		ari  float64
	}{{Single, 1}, {Complete, 0.206}, {Average, 0.322}, {Ward, 0.298}} {
		near(t, "ARI", ARI(Cut(Agglomerative(X, c.link), len(X), 3), g), c.ari, 5e-4)
	}
}

func TestRings(t *testing.T) {
	X, g := Rings(NewRng(20261223), 150, []float64{1, 3}, 0.1)
	lab, _, W := KMeans(NewRng(2), X, 2, 20, true)
	near(t, "k-means ARI", ARI(lab, g), -0.0012, 5e-5)
	near(t, "k-means W", W, 1005.77, 5e-3)
	near(t, "single linkage ARI", ARI(Cut(Agglomerative(X, Single), len(X), 2), g), 1, 1e-12)
	e := MST(X)
	sort.Slice(e, func(a, b int) bool { return e[a].Len > e[b].Len })
	near(t, "longest edge", e[0].Len, 1.4506, 5e-5)
	near(t, "next edge", e[1].Len, 0.5145, 5e-5)
}

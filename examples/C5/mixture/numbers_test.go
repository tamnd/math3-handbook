package mixture

import (
	"math"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

// order returns the indices of the components sorted by the coordinate a of their means.
func order(m Model, a int) []int {
	idx := make([]int, m.K())
	for j := range idx {
		idx[j] = j
	}
	sort.Slice(idx, func(u, v int) bool { return m.Mu[idx[u]][a] < m.Mu[idx[v]][a] })
	return idx
}

func sd(m Model, j, a int) float64 { return math.Sqrt(m.Sigma[j][a][a]) }

// runs returns the final log-likelihoods of runs runs of EM from Start with the generator r, as Fit does.
func runs(r *cluster.Rng, X [][]float64, k, n int) []float64 {
	var out []float64
	for range n {
		_, trace, _ := EM(X, Start(r, X, k), iters, floor, tol)
		out = append(out, trace[len(trace)-1])
	}
	return out
}

func count(ls []float64, want float64) int {
	c := 0
	for _, l := range ls {
		if math.Abs(l-want) < 0.005 {
			c++
		}
	}
	return c
}

// heldRuns returns the final models and log-likelihoods of the runs of Fit that Held discards.
func heldRuns(r *cluster.Rng, X [][]float64, k, n int) ([]Model, []float64) {
	var ms []Model
	var ls []float64
	for range n {
		m, trace, _ := EM(X, Start(r, X, k), iters, floor, tol)
		if Held(m, len(X), floor) {
			ms, ls = append(ms, m), append(ls, trace[len(trace)-1])
		}
	}
	return ms, ls
}

// bicModels repeats ChooseBIC and also returns the best model for each k, the runs that Fit discards for each k, and
// the k with the least BIC.
func bicModels(X [][]float64, kmax int) ([]Model, []float64, []float64, [][]Model, [][]float64, int) {
	r := cluster.NewRng(1)
	var ms []Model
	var ll, bic []float64
	var hm [][]Model
	var hl [][]float64
	best := 0
	for k := 1; k <= kmax; k++ {
		c := *r // the same starts as Fit
		h, l0 := heldRuns(&c, X, k, 20)
		hm, hl = append(hm, h), append(hl, l0)
		m, l := Fit(r, X, k, 20, iters, floor, tol)
		ms = append(ms, m)
		ll = append(ll, l)
		bic = append(bic, BIC(l, Params(k, len(X[0])), len(X)))
		if bic[k-1] < bic[best] {
			best = k - 1
		}
	}
	return ms, ll, bic, hm, hl, best + 1
}

func TestWaits(t *testing.T) {
	W := waits(t)
	n := float64(len(W))
	mean := describe.Mean(W)[0]
	v := MLCovariance(W)[0][0]
	near(t, "mean wait", mean, 72.3144, 5e-5)
	near(t, "sd", math.Sqrt(v), 13.8671, 5e-5)
	one := Model{W: []float64{1}, Mu: [][]float64{{mean}}, Sigma: [][][]float64{{{v}}}}
	near(t, "l, one normal", LogLik(W, one), -1210.4883, 5e-5)

	m, l := Fit(cluster.NewRng(1), W, 2, 20, iters, floor, tol)
	near(t, "l, k = 2", l, -1157.5420, 5e-5)
	o := order(m, 0)
	s, g := o[0], o[1]
	near(t, "weight short", m.W[s], 0.3076, 5e-5)
	near(t, "weight long", m.W[g], 0.6924, 5e-5)
	near(t, "mean short", m.Mu[s][0], 54.2027, 5e-5)
	near(t, "mean long", m.Mu[g][0], 80.3603, 5e-5)
	near(t, "sd short", sd(m, s, 0), 4.9520, 5e-5)
	near(t, "sd long", sd(m, g, 0), 7.5076, 5e-5)
	near(t, "gain", l-LogLik(W, one), 52.95, 0.005)
	gamma, _ := EStep([][]float64{{65}}, m)
	near(t, "responsibility of 65", gamma[0][s], 0.336, 0.0005)
	gamma, _ = EStep([][]float64{{54}}, m)
	near(t, "responsibility of 54", gamma[0][s], 0.997, 0.0005)
	gamma, _ = EStep(W, m)
	if u := uncertain(gamma); u != 19 {
		t.Errorf("%d uncertain waits, want 19", u)
	}
	if c := count(runs(cluster.NewRng(1), W, 2, 20), l); c != 20 {
		t.Errorf("%d of 20 runs reach the best, want 20", c)
	}
	// the average of the fit and its swap, @exr:gmm-label-switching
	near(t, "average mean", (m.Mu[0][0]+m.Mu[1][0])/2, 67.28, 0.005)
	near(t, "average variance", (m.Sigma[0][0][0]+m.Sigma[1][0][0])/2, 40.44, 0.005)

	// the start of @fig:gmm-elbo and one step
	m0 := Start(cluster.NewRng(1), W, 2)
	near(t, "start mean 1", m0.Mu[0][0], 84, 0)
	near(t, "start mean 2", m0.Mu[1][0], 50, 0)
	near(t, "start variance", m0.Sigma[0][0][0], 192.30, 0.005)
	g0, l0 := EStep(W, m0)
	near(t, "l0", l0, -1268.0754, 5e-5)
	num, den := 0.0, 0.0
	for i, w := range W {
		num += g0[i][1] * w[0]
		den += g0[i][1]
	}
	part := Model{W: m0.W, Mu: [][]float64{m0.Mu[0], {num / den}}, Sigma: m0.Sigma}
	near(t, "partial mean", num/den, 58.8063, 5e-5)
	near(t, "partial l", LogLik(W, part), -1232.4546, 5e-5)
	near(t, "full step l", LogLik(W, MStep(W, g0, floor)), -1184.2478, 5e-5)
	// the ELBO along the line lies below l and touches it at 50
	for mu := 30.0; mu <= 90; mu += 0.5 {
		th := Model{W: m0.W, Mu: [][]float64{m0.Mu[0], {mu}}, Sigma: m0.Sigma}
		F := 0.0
		for i, x := range W {
			for j := range 2 {
				F += g0[i][j] * (math.Log(th.W[j]) + LogNormal(x, th.Mu[j], [][]float64{{math.Sqrt(th.Sigma[j][0][0])}}) - math.Log(g0[i][j]))
			}
		}
		lt := LogLik(W, th)
		if F > lt+1e-9 {
			t.Errorf("ELBO %.6g above l %.6g at %g", F, lt, mu)
		}
		if mu == 50 {
			near(t, "ELBO at the start", F, lt, 1e-8)
		}
	}
	_ = n
}

// unbounded returns l of the mixture of @fig:gmm-unbounded for the waits.
func unbounded(W [][]float64, s float64) float64 {
	mean, v := describe.Mean(W)[0], MLCovariance(W)[0][0]
	m := Model{W: []float64{0.5, 0.5}, Mu: [][]float64{{mean}, {80}}, Sigma: [][][]float64{{{v}}, {{s * s}}}}
	return LogLik(W, m)
}

func TestUnbounded(t *testing.T) {
	W := waits(t)
	near(t, "first wait", W[0][0], 80, 0)
	c := 0
	for _, w := range W {
		if w[0] == 80 {
			c++
		}
	}
	if c != 13 {
		t.Errorf("%d waits of 80, want 13", c)
	}
	near(t, "l at s = 10", unbounded(W, 10), -1218.2914, 5e-5)
	near(t, "slope per decade", unbounded(W, 1e-8)-unbounded(W, 1e-7), 13*math.Log(10), 1e-6)
	near(t, "13 log 10", 13*math.Log(10), 29.93, 0.005)
	lo, ls := math.Inf(1), 0.0
	for e := -3.0; e <= 1.5; e += 1e-4 {
		if l := unbounded(W, math.Pow(10, e)); l < lo {
			lo, ls = l, math.Pow(10, e)
		}
	}
	near(t, "least l", lo, -1362.98, 0.005)
	near(t, "s at the least l", ls, 0.26, 0.005)
	a, b := -9.0, -7.0 // bisection in log10 s for l = -1157.54 of the fit
	for range 60 {
		c := (a + b) / 2
		if unbounded(W, math.Pow(10, c)) > -1157.5420 {
			a = c
		} else {
			b = c
		}
	}
	near(t, "crossing", math.Pow(10, a)*1e8, 3.3, 0.05)
	near(t, "least l over the plotted range", unbounded(W, 1e-9), -1112.16, 1)
}

func TestWaitsBIC(t *testing.T) {
	W := waits(t)
	_, ll, bic, hm, hl, best := bicModels(W, 4)
	wl := []float64{-1210.4883, -1157.5420, -1156.2817, -1150.3440}
	wb := []float64{2432.3776, 2343.5862, 2358.1669, 2363.3928}
	for k := range ll {
		near(t, "waits l", ll[k], wl[k], 5e-5)
		near(t, "waits BIC", bic[k], wb[k], 5e-5)
	}
	if best != 2 {
		t.Errorf("BIC picks k = %d for the waits, want 2", best)
	}
	for k := 0; k < 3; k++ {
		if len(hm[k]) != 0 {
			t.Errorf("k = %d: %d runs held, want 0", k+1, len(hm[k]))
		}
	}
	// k = 4: 3 of the 20 runs end at the spike on the longest wait, and Fit discards them
	if len(hm[3]) != 3 {
		t.Fatalf("k = 4: %d runs held, want 3", len(hm[3]))
	}
	for _, l := range hl[3] {
		near(t, "held l", l, -1141.5062, 5e-5)
		near(t, "held BIC", BIC(l, Params(4, 1), len(W)), 2345.7173, 5e-5)
	}
	m := hm[3][0]
	// with the floor 1e-7 the same fit gains log(10)/2, and its BIC falls below that of k = 2
	_, tr, _ := EM(W, m, iters, 1e-7, tol)
	l7 := tr[len(tr)-1]
	near(t, "gain with floor 1e-7", l7-hl[3][0], math.Log(10)/2, 1e-3)
	if b := BIC(l7, Params(4, 1), len(W)); b >= wb[1] {
		t.Errorf("BIC of the spike with floor 1e-7 is %g, want below %g", b, wb[1])
	} else {
		near(t, "BIC of the spike with floor 1e-7", b, 2343.4147, 5e-3)
	}
	want := [][3]float64{{0.0636, 49.52, 1.04}, {0.2594, 55.96, 27.27}, {0.6736, 80.59, 48.06}, {0.0033, 108, 1e-6}}
	for c, j := range order(m, 0) {
		near(t, "weight", m.W[j], want[c][0], 5e-5)
		near(t, "mean", m.Mu[j][0], want[c][1], 0.005)
		near(t, "variance", m.Sigma[j][0][0], want[c][2], 0.005)
		if m.Sigma[j][0][0] < 2e-6 {
			near(t, "weight of the spike", m.W[j], 1/299.0, 1e-4)
			near(t, "mean of the spike", m.Mu[j][0], 108, 1e-9)
			for _, w := range W {
				if w[0] > 108 {
					t.Errorf("a wait %g above 108", w[0])
				}
			}
		}
	}
}

func TestFaithful(t *testing.T) {
	X := geyser(t)
	mu := describe.Mean(X)
	near(t, "mean wait", mu[0], 72.16, 0.005)
	near(t, "mean duration", mu[1], 3.49, 0.005)
	m, l := Fit(cluster.NewRng(1), X, 2, 20, iters, floor, tol)
	near(t, "l", l, -1046.3897, 5e-5)
	o := order(m, 1)
	s, g := o[0], o[1]
	near(t, "weight short", m.W[s], 0.3706, 5e-5)
	near(t, "weight long", m.W[g], 0.6294, 5e-5)
	near(t, "mean short wait", m.Mu[s][0], 83.98, 0.005)
	near(t, "mean short duration", m.Mu[s][1], 1.97, 0.005)
	near(t, "mean long wait", m.Mu[g][0], 65.20, 0.005)
	near(t, "mean long duration", m.Mu[g][1], 4.38, 0.005)
	near(t, "sd", sd(m, s, 0), 6.79, 0.005)
	near(t, "sd", sd(m, s, 1), 0.31, 0.005)
	near(t, "sd", sd(m, g, 0), 13.29, 0.005)
	near(t, "sd", sd(m, g, 1), 0.39, 0.005)
	near(t, "correlation", m.Sigma[g][0][1]/(sd(m, g, 0)*sd(m, g, 1)), -0.46, 0.005)
	gamma, _ := EStep(X, m)
	if u := uncertain(gamma); u != 0 {
		t.Errorf("%d uncertain, want 0", u)
	}
	c := 0
	for _, lab := range Labels(gamma) {
		if lab == s {
			c++
		}
	}
	if c != 82 {
		t.Errorf("%d short eruptions, want 82", c)
	}
	ls := runs(cluster.NewRng(1), X, 2, 20)
	if a, b := count(ls, -1046.3897), count(ls, -1094.62); a != 13 || b != 7 {
		t.Errorf("%d and %d runs at the two maxima, want 13 and 7", a, b)
	}
	// the local maximum: the run with the lower value
	r := cluster.NewRng(1)
	for range 20 {
		lm, trace, _ := EM(X, Start(r, X, 2), iters, floor, tol)
		if math.Abs(trace[len(trace)-1]+1094.62) > 0.005 {
			continue
		}
		o := order(lm, 0)
		a, b := o[0], o[1]
		near(t, "local weight", lm.W[b], 0.63, 0.005)
		near(t, "local mean", lm.Mu[b][0], 82.01, 0.005)
		near(t, "local mean", lm.Mu[b][1], 2.85, 0.005)
		near(t, "local mean", lm.Mu[a][0], 55.63, 0.005)
		near(t, "local mean", lm.Mu[a][1], 4.55, 0.005)
		near(t, "local sd", sd(lm, b, 1), 1.11, 0.005)
		g, _ := EStep(X, lm)
		t.Logf("local maximum: %d uncertain", uncertain(g))
		break
	}
}

func TestSteps(t *testing.T) {
	X := geyser(t)
	m0 := Start(cluster.NewRng(10), X, 2)
	near(t, "start", m0.Mu[0][0], 50, 0)
	near(t, "start", m0.Mu[0][1], 5.45, 1e-12)
	near(t, "start", m0.Mu[1][0], 70, 0)
	near(t, "start", m0.Mu[1][1], 3.70, 1e-12)
	m, trace, steps := EM(X, m0, iters, floor, tol)
	if steps != 21 {
		t.Errorf("%d steps, want 21", steps)
	}
	want := map[int]float64{0: -1262.39, 3: -1108.49, 10: -1054.88, 21: -1046.39}
	for s, w := range want {
		near(t, "l", trace[s], w, 0.005)
	}
	m3, _, _ := EM(X, m0, 3, floor, math.Inf(-1))
	near(t, "mean after 3", m3.Mu[0][0], 59.79, 0.005)
	near(t, "mean after 3", m3.Mu[0][1], 4.49, 0.005)
	near(t, "mean after 3", m3.Mu[1][0], 80.16, 0.005)
	near(t, "mean after 3", m3.Mu[1][1], 2.84, 0.005)
	_ = m
}

func TestHardFigure(t *testing.T) {
	X, _ := cluster.Blobs(cluster.NewRng(20261222), [][2]float64{{0, 0}, {3, 0}}, []int{60, 60}, 1)
	M0 := [][]float64{X[0], X[1]}
	lab, M, _, steps := cluster.Lloyd(X, M0, 1000)
	if steps != 6 {
		t.Errorf("Lloyd: %d steps, want 6", steps)
	}
	want := map[float64]int{2: 120, 0.5: 7, 0.1: 0}
	for _, s := range []float64{2, 0.5, 0.1} {
		g, Ms, st := Spherical(X, M0, s, 1000)
		if u := uncertain(g); u != want[s] {
			t.Errorf("sigma %g: %d uncertain, want %d", s, u, want[s])
		}
		diff := 0
		for i, l := range Labels(g) {
			if l != lab[i] {
				diff++
			}
		}
		t.Logf("sigma %g: %d steps, means %.4f %.4f, %d labels differ from Lloyd", s, st, Ms[0], Ms[1], diff)
		if s == 2 {
			near(t, "wide mean", Ms[0][0], 1.60, 0.005)
			near(t, "wide mean", Ms[0][1], 0.22, 0.005)
			near(t, "wide mean", Ms[1][0], 1.03, 0.005)
			near(t, "wide mean", Ms[1][1], 0.18, 0.005)
		}
		if s == 0.1 && diff != 0 {
			t.Errorf("sigma 0.1: %d labels differ", diff)
		}
	}
	for a, w := range []float64{2.87, 0.30, -0.35, 0.09} {
		near(t, "Lloyd mean", M[a/2][a%2], w, 0.005)
	}
}

func TestPenguins(t *testing.T) {
	Z, y, _ := penguins(t)
	m, l := Fit(cluster.NewRng(1), Z, 3, 20, iters, floor, tol)
	near(t, "l", l, -1146.4345, 5e-5)
	gamma, _ := EStep(Z, m)
	lab := Labels(gamma)
	tab := make([][3]int, 3)
	for i := range lab {
		tab[lab[i]][y[i]]++
	}
	// the rows of the text: the cluster of most Adelie, of most Chinstrap, of most Gentoo
	rows := map[[3]int]float64{{149, 3, 0}: 0.4457, {2, 65, 0}: 0.1946, {0, 0, 123}: 0.3596}
	for j, row := range tab {
		w, ok := rows[row]
		if !ok {
			t.Errorf("row %v not in the table", row)
			continue
		}
		near(t, "weight", m.W[j], w, 5e-5)
	}
	if c := cluster.Misplaced(lab, y); c != 5 {
		t.Errorf("%d misplaced, want 5", c)
	}
	near(t, "ARI", cluster.ARI(lab, y), 0.960, 0.0005)
	klab, _, _ := cluster.KMeans(cluster.NewRng(1), Z, 3, 20, true)
	if c := cluster.Misplaced(klab, y); c != 29 {
		t.Errorf("k-means: %d misplaced, want 29", c)
	}
	near(t, "k-means ARI", cluster.ARI(klab, y), 0.793, 0.0005)
	near(t, "ARI of the two", cluster.ARI(lab, klab), 0.8242, 5e-5)
	if u := uncertain(gamma); u != 8 {
		t.Errorf("%d uncertain birds, want 8", u)
	}
	// the uncertain birds: index, species, largest responsibility; none has a responsibility for the Gentoo cluster
	doubt := map[int][2]float64{72: {0, 0.711}, 130: {0, 0.797}, 277: {1, 0.881}, 282: {1, 0.662}, 304: {1, 0.832}, 306: {1, 0.553}, 328: {1, 0.621}, 338: {1, 0.898}}
	gentoo := 0
	for j := range 3 {
		if tab[j][2] > 0 {
			gentoo = j
		}
	}
	for i, g := range gamma {
		top := math.Max(g[0], math.Max(g[1], g[2]))
		if top >= 0.9 {
			continue
		}
		d, ok := doubt[i]
		if !ok {
			t.Errorf("bird %d is uncertain", i)
			continue
		}
		near(t, "species", float64(y[i]), d[0], 0)
		near(t, "largest responsibility", top, d[1], 0.0005)
		near(t, "Gentoo responsibility", g[gentoo], 0, 0.0005)
	}
	if c := count(runs(cluster.NewRng(1), Z, 3, 20), l); c != 13 {
		t.Errorf("%d of 20 runs reach the best, want 13", c)
	}
}

func TestBICTables(t *testing.T) {
	X := geyser(t)
	ms, ll, bic, hm, _, best := bicModels(X, 5)
	if best != 4 {
		t.Errorf("BIC picks k = %d for Old Faithful, want 4", best)
	}
	for k := range hm {
		if len(hm[k]) != 0 {
			t.Errorf("Old Faithful k = %d: %d runs held, want 0", k+1, len(hm[k]))
		}
	}
	gl := []float64{-1191.2843, -1046.3897, -1015.6777, -993.7610, -984.4468}
	gb := []float64{2409.5595, 2152.1591, 2123.1242, 2111.6798, 2125.4402}
	for k := range ll {
		near(t, "faithful l", ll[k], gl[k], 5e-5)
		near(t, "faithful BIC", bic[k], gb[k], 5e-5)
	}
	// the components for k = 3 and 4 by the mean wait: weight, wait, duration
	comps := map[int][][3]float64{
		3: {{0.362, 55.18, 4.56}, {0.324, 79.19, 3.84}, {0.314, 84.49, 1.89}},
		4: {{0.240, 52.10, 4.52}, {0.327, 72.48, 4.40}, {0.133, 79.50, 2.98}, {0.300, 84.63, 1.89}},
	}
	for k, want := range comps {
		m := ms[k-1]
		for c, j := range order(m, 0) {
			near(t, "weight", m.W[j], want[c][0], 0.0005)
			near(t, "wait", m.Mu[j][0], want[c][1], 0.005)
			near(t, "duration", m.Mu[j][1], want[c][2], 0.005)
		}
	}
	Z, _, _ := penguins(t)
	ms, ll, bic, hm, hl, best := bicModels(Z, 5)
	pl := []float64{-1516.1493, -1206.7917, -1146.4345, -1121.6256, -1102.3684}
	pb := []float64{3113.9860, 2582.7929, 2549.6006, 2587.5049, 2636.5128}
	for k := range ll {
		near(t, "penguins l", ll[k], pl[k], 5e-5)
		near(t, "penguins BIC", bic[k], pb[k], 5e-5)
	}
	if best != 3 {
		t.Errorf("BIC picks k = %d for the penguins, want 3", best)
	}
	// k = 5: 4 of the 20 runs end at a spike, all with a larger l than the kept best, the largest -1081.30
	held := []int{0, 0, 0, 0, 4}
	for k := range hm {
		if len(hm[k]) != held[k] {
			t.Errorf("penguins k = %d: %d runs held, want %d", k+1, len(hm[k]), held[k])
		}
	}
	top := math.Inf(-1)
	for i, m := range hm[4] {
		if hl[4][i] <= ll[4] {
			t.Errorf("held run %d has l = %g, not above the kept fit", i, hl[4][i])
		}
		top = math.Max(top, hl[4][i])
		if !Held(m, len(Z), floor) {
			t.Errorf("run %d is not held", i)
		}
	}
	near(t, "largest held l", top, -1081.3023, 5e-5)
	// with the floor 1e-7 a held run gains (N_j/2) log 10 for each eigenvalue of Sigma_j at the floor; the largest
	// rests on 2 birds with 3 eigenvalues at the floor, and gains 3 log 10
	for i, m := range hm[4] {
		gain := 0.0
		for j, S := range m.Sigma {
			ev, _ := describe.Eigen(S)
			for _, e := range ev {
				if e < floor*(1+1e-9) {
					gain += m.W[j] * float64(len(Z)) / 2 * math.Log(10)
				}
			}
		}
		_, tr, _ := EM(Z, m, iters, 1e-7, tol)
		near(t, "gain with floor 1e-7", tr[len(tr)-1]-hl[4][i], gain, 0.05*math.Log(10))
		if hl[4][i] == top {
			near(t, "gain of the largest held run", tr[len(tr)-1]-top, 3*math.Log(10), 1e-3)
		}
	}
	for _, m := range ms {
		if Held(m, len(Z), floor) {
			t.Errorf("a kept fit is held")
		}
	}
}

func TestConvergence(t *testing.T) {
	cases := []struct {
		gap         float64
		under, last int
		rate        float64
		w, mu       [2]float64
	}{
		{4, 26, 50, 0.55, [2]float64{0.485, 0.515}, [2]float64{0.05, 4.07}},
		{1.5, 2288, 3382, 0.9986, [2]float64{0.769, 0.231}, [2]float64{0.45, 2.28}},
	}
	for _, c := range cases {
		X := sim1(20261221, c.gap, 200)
		m, trace, steps := EM(X, start1(X), 10000, floor, 1e-13)
		if steps != c.last {
			t.Errorf("gap %g: %d steps, want %d", c.gap, steps, c.last)
		}
		best := trace[len(trace)-1]
		under := -1
		for s, l := range trace {
			if best-l < 1e-6 {
				under = s
				break
			}
		}
		if under != c.under {
			t.Errorf("gap %g: below 1e-6 at step %d, want %d", c.gap, under, c.under)
		}
		a, b := 10, 20
		if c.gap < 2 {
			a, b = 100, 200
		}
		rate := math.Pow((best-trace[b])/(best-trace[a]), 1/float64(b-a))
		near(t, "rate", rate, c.rate, 0.005)
		o := order(m, 0)
		for j := range 2 {
			near(t, "weight", m.W[o[j]], c.w[j], 0.0005)
			near(t, "mean", m.Mu[o[j]][0], c.mu[j], 0.005)
		}
	}
}

func TestAuto(t *testing.T) {
	x, y := cars(t)
	d0 := StartMissing(x, y)
	near(t, "start mean", d0.My, 104.4694, 5e-5)
	near(t, "start l", LogLikMissing(x, y, d0), -4964.4461, 5e-5)
	near(t, "mean-imputed variance", d0.Syy*398/397, 1459.18, 0.005)
	near(t, "mean-imputed correlation", d0.Sxy/math.Sqrt(d0.Sxx*d0.Syy), 0.8606, 5e-5)
	d, fill, trace, steps := EMMissing(x, y, d0, 100, 1e-12)
	if steps != 5 {
		t.Errorf("%d steps, want 5", steps)
	}
	near(t, "l", trace[len(trace)-1], -4964.3451, 5e-5)
	a, b, rss, mo := CompleteCase(x, y)
	if mo != 392 {
		t.Fatalf("%d complete cars", mo)
	}
	near(t, "a", a, -12.18, 0.005)
	near(t, "b", b, 0.03918, 5e-6)
	near(t, "beta", d.Beta(), b, 1e-9)
	near(t, "beta", d.Beta(), 0.039177, 5e-7)
	near(t, "tau2", d.Tau2(), rss/392, 1e-6)
	near(t, "tau2", d.Tau2(), 373.25, 0.005)
	near(t, "tau", math.Sqrt(d.Tau2()), 19.32, 0.005)
	near(t, "mean", d.My, 104.19, 0.005)
	near(t, "variance", d.Syy*398/397, 1474.89, 0.005)
	near(t, "correlation", d.Sxy/math.Sqrt(d.Sxx*d.Syy), 0.8639, 5e-5)
	want := []float64{67.97, 100.45, 59.71, 101.63, 78.71, 106.72}
	k := 0
	for i := range y {
		if math.IsNaN(y[i]) {
			near(t, "fill", fill[i], want[k], 0.005)
			near(t, "fill is the line", fill[i], a+b*x[i], 1e-6)
			k++
		}
	}
	// the observed variance and correlation of @sec:dmx-missing
	var ox, oy [][]float64
	for i := range y {
		if !math.IsNaN(y[i]) {
			ox = append(ox, []float64{x[i], y[i]})
		}
	}
	S := describe.Covariance(ox)
	near(t, "observed mean", describe.Mean(ox)[1], 104.47, 0.005)
	near(t, "observed variance", S[1][1], 1481.57, 0.005)
	near(t, "observed correlation", S[0][1]/math.Sqrt(S[0][0]*S[1][1]), 0.8645, 5e-5)
	_ = oy

	// J = A^{-1} C of @thm:gmm-missing-normal
	n := float64(len(x))
	xbar := 0.0
	for _, v := range x {
		xbar += v / n
	}
	D := 0.0
	var C [2][2]float64
	for i := range x {
		di := x[i] - xbar
		D += di * di
		if math.IsNaN(y[i]) {
			C[0][0]++
			C[0][1] += di
			C[1][1] += di * di
		}
	}
	J := [2][2]float64{{C[0][0] / n, C[0][1] / n}, {C[0][1] / D, C[1][1] / D}}
	near(t, "J00 = m/n", J[0][0], 6/n, 1e-15)
	near(t, "m/n", 6/n, 0.0151, 5e-5)
	tr, det := J[0][0]+J[1][1], J[0][0]*J[1][1]-J[0][1]*J[1][0]
	e1 := tr/2 + math.Sqrt(tr*tr/4-det)
	e2 := tr/2 - math.Sqrt(tr*tr/4-det)
	near(t, "largest eigenvalue", e1, 0.0209, 5e-5)
	t.Logf("J %.6g, eigenvalues %.6g %.6g", J, e1, e2)
	// the errors of beta after each step
	dd := d0
	errs := []float64{d0.Beta() - b}
	for range 5 {
		dd, _ = StepMissing(x, y, dd)
		errs = append(errs, dd.Beta()-b)
	}
	near(t, "error 0", errs[0]/1e-4, -3.6, 0.05)
	near(t, "error 1", errs[1]/1e-6, -6.0, 0.05)
	near(t, "error 2", errs[2]/1e-7, -1.2, 0.05)
	near(t, "error 3", errs[3]/1e-9, -2.5, 0.05)
	near(t, "ratio", errs[5]/errs[4], e1, 5e-4)
	t.Logf("beta errors %.4g", errs)
}

func TestHandNumbers(t *testing.T) {
	g, _ := EStep([][]float64{{1.5}}, Model{W: []float64{0.5, 0.5}, Mu: [][]float64{{0}, {2}}, Sigma: [][][]float64{{{1}}, {{1}}}})
	near(t, "responsibility", g[0][0], 1/(1+math.E), 1e-12)
	near(t, "responsibility", g[0][0], 0.2689, 5e-5)
	m := Model{W: []float64{0.3, 0.7}, Mu: [][]float64{{0}, {3}}, Sigma: [][][]float64{{{1}}, {{4}}}}
	near(t, "density", math.Exp(LogLik([][]float64{{1}}, m)), 0.1573, 5e-5)
	g, _ = EStep([][]float64{{1}}, m)
	near(t, "responsibility", g[0][1], 0.538, 5e-4)
	for _, c := range [][3]int{{3, 4, 44}, {2, 2, 11}, {3, 2, 17}} {
		if d := Params(c[0], c[1]); d != c[2] {
			t.Errorf("Params(%d, %d) = %d, want %d", c[0], c[1], d, c[2])
		}
	}
}

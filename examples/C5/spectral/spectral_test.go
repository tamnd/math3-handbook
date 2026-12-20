package spectral

import (
	"fmt"
	"math"
	"sort"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

// check fails unless got, rounded to the number of decimals of want, prints as want.
func check(t *testing.T, name string, got float64, want string) {
	t.Helper()
	dec := 0
	if i := strings.IndexByte(want, '.'); i >= 0 {
		dec = len(want) - i - 1
	}
	if s := fmt.Sprintf("%.*f", dec, got); s != want {
		t.Errorf("%s = %s (%v), want %s", name, s, got, want)
	}
}

func checkInt(t *testing.T, name string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", name, got, want)
	}
}

func column(U [][]float64, j int) []float64 {
	f := make([]float64, len(U))
	for i := range U {
		f[i] = U[i][j]
	}
	return f
}

func maxOf(x []float64) float64 {
	m := x[0]
	for _, v := range x {
		m = max(m, v)
	}
	return m
}

func karate(t *testing.T) (*Graph, []bool) {
	t.Helper()
	k, err := dataset.LoadKarate("../data")
	if err != nil {
		t.Fatal(err)
	}
	g := FromEdges(34, k.Edges, 1)
	hi := make([]bool, 34)
	for i := range hi {
		hi[i] = k.Club[i] == "Mr. Hi"
	}
	return g, hi
}

// cutExample is the graph of fig:spc-cuts: two complete graphs on 0..4 and 5..9, the edges 2-7 and 3-8, and the
// leaf 10 on vertex 0.
func cutExample() *Graph {
	var e [][2]int
	for a := 0; a < 5; a++ {
		for b := a + 1; b < 5; b++ {
			e = append(e, [2]int{a, b}, [2]int{a + 5, b + 5})
		}
	}
	e = append(e, [2]int{2, 7}, [2]int{3, 8}, [2]int{0, 10})
	return FromEdges(11, e, 0)
}

func TestKarate(t *testing.T) {
	g, hi := karate(t)
	checkInt(t, "vertices", g.N, 34)
	checkInt(t, "edges", g.Edges(), 78)
	checkInt(t, "components", g.Components(), 1)
	d := g.Degrees()
	check(t, "degree of member 1", d[0], "16")
	check(t, "degree of member 34", d[33], "17")
	check(t, "sum of degrees", g.Volume(make([]bool, 34))+g.Volume(allTrue(34)), "156")
	checkInt(t, "instructor's club", size(hi), 17)
	check(t, "d_max", maxOf(d), "17")
	check(t, "d_min", -maxOf(neg(d)), "1")

	ev, U := Smallest(Laplacian(g))
	check(t, "lambda_2(L)", ev[1], "0.4685")
	check(t, "lambda_3(L)", ev[2], "0.9092")
	check(t, "lambda_34(L)", ev[33], "18.1367")
	f := column(U, 1)
	if f[0] > 0 {
		for i := range f {
			f[i] = -f[i]
		}
	}
	pos := make([]bool, 34)
	table := [2][2]int{}
	for i := range f {
		pos[i] = f[i] > 0
		a, b := 0, 0
		if pos[i] {
			a = 1
		}
		if !hi[i] {
			b = 1
		}
		table[a][b]++
		if pos[i] == !hi[i] {
			continue
		}
		if i != 2 && i != 8 {
			t.Errorf("member %d misplaced by the sign", i+1)
		}
	}
	if table != [2][2]int{{15, 0}, {2, 17}} {
		t.Errorf("sign table %v", table)
	}
	checkInt(t, "members on the side that they joined", table[0][0]+table[1][1], 32)
	check(t, "f_3", f[2], "0.0232")
	check(t, "f_9", f[8], "0.0516")
	low := 0
	for i := range f {
		if f[i] < f[low] {
			low = i
		}
	}
	checkInt(t, "member of the least entry", low+1, 17)
	check(t, "least entry", f[low], "-0.4228")

	// The ties of members 3 and 9 to the two clubs.
	for _, c := range []struct{ m, hi, off int }{{3, 6, 4}, {9, 2, 3}} {
		h, o := 0, 0
		for _, j := range g.Nbr[c.m-1] {
			if hi[j] {
				h++
			} else {
				o++
			}
		}
		if h != c.hi || o != c.off {
			t.Errorf("member %d: %d and %d ties", c.m, h, o)
		}
	}
	if !contains(g.Nbr[2], 8) {
		t.Error("members 3 and 9 are not joined")
	}

	// The three splits of the table in Section 9.4, with the side of member 1 first.
	es, Us := Smallest(SymLaplacian(g))
	check(t, "lambda_2(L_sym)", es[1], "0.1323")
	check(t, "lambda_3(L_sym)", es[2], "0.2870")
	check(t, "lambda_34(L_sym)", es[33], "1.7146")
	check(t, "lambda_2/2", es[1]/2, "0.0661")
	check(t, "sqrt(2 lambda_2)", math.Sqrt(2*es[1]), "0.5143")
	distinct, ones := 1, 0
	for i := 1; i < 34; i++ {
		if es[i]-es[i-1] > 1e-8 {
			distinct++
		}
		if math.Abs(es[i]-1) < 1e-9 {
			ones++
		}
	}
	checkInt(t, "distinct eigenvalues of L_sym", distinct, 25)
	checkInt(t, "multiplicity of 1", ones, 10)
	fs := column(Us, 1)
	ys := make([]bool, 34)
	for i := range fs {
		ys[i] = (fs[i] > 0) == (fs[0] > 0)
	}
	order, phi, best := g.Sweep(fs)
	sw := make([]bool, 34)
	for _, v := range order[:best+1] {
		sw[v] = true
	}
	if sw[0] {
		sw = complement(sw)
	}
	for i := range sw {
		if sw[i] != (!hi[i] || i == 8) {
			t.Errorf("sweep set: member %d", i+1)
		}
	}
	check(t, "best sweep conductance", phi[best], "0.1316")
	mine := complement(pos)
	for i := range ys {
		if ys[i] != mine[i] {
			t.Error("the sign splits of L and L_sym differ")
		}
	}
	rows := []struct {
		name              string
		S                 []bool
		cut, a, b, va, vb int
		phi, ratio, ncut  string
	}{
		{"sign", mine, 10, 15, 19, 66, 90, "0.1515", "1.1930", "0.2626"},
		{"sweep", complement(sw), 10, 16, 18, 76, 80, "0.1316", "1.1806", "0.2566"},
		{"clubs", hi, 11, 17, 17, 81, 75, "0.1467", "1.2941", "0.2825"},
	}
	for _, r := range rows {
		check(t, r.name+" cut", g.Cut(r.S), fmt.Sprint(r.cut))
		checkInt(t, r.name+" size", size(r.S), r.a)
		checkInt(t, r.name+" other size", 34-size(r.S), r.b)
		check(t, r.name+" volume", g.Volume(r.S), fmt.Sprint(r.va))
		check(t, r.name+" other volume", g.Volume(complement(r.S)), fmt.Sprint(r.vb))
		check(t, r.name+" phi", g.Conductance(r.S), r.phi)
		check(t, r.name+" RatioCut", g.RatioCut(r.S), r.ratio)
		check(t, r.name+" Ncut", g.NCut(r.S), r.ncut)
		if g.RatioCut(r.S) < ev[1] || g.NCut(r.S) < es[1] {
			t.Errorf("%s: a relaxation bound fails", r.name)
		}
	}
	if ev[33] > 2*maxOf(d) {
		t.Error("lambda_max(L) > 2 d_max")
	}
}

func allTrue(n int) []bool {
	S := make([]bool, n)
	for i := range S {
		S[i] = true
	}
	return S
}

func complement(S []bool) []bool {
	C := make([]bool, len(S))
	for i := range S {
		C[i] = !S[i]
	}
	return C
}

func neg(x []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = -x[i]
	}
	return y
}

func TestLanczosKarate(t *testing.T) {
	g, _ := karate(t)
	es, Us := Smallest(SymLaplacian(g))
	err := func(m int) float64 {
		ev, _, _ := SmallestSym(g, 2, m, 1)
		return math.Abs(ev[1] - es[1])
	}
	check(t, "error after 15 steps (1e-8)", err(15)*1e8, "1.1")
	check(t, "error after 16 steps (1e-10)", err(16)*1e10, "5.3")
	check(t, "error after 17 steps (1e-11)", err(17)*1e11, "3.0")
	check(t, "error after 18 steps (1e-12)", err(18)*1e12, "1.8")
	// The Fiedler vector converges more slowly than lambda_2.
	_, Y, _ := SmallestSym(g, 2, 16, 1)
	u, y := column(Us, 1), column(Y, 1)
	sg, d := math.Copysign(1, dot(u, y)), 0.0
	for i := range u {
		d = math.Max(d, math.Abs(u[i]-sg*y[i]))
	}
	check(t, "largest entry error of the vector after 16 steps (1e-5)", d*1e5, "1.0")
	theta, _, _ := Lanczos(g.N, 34, func(x, y []float64) { g.MulSym(g.InvSqrtDegrees(), x, y) }, unitStart(34))
	checkInt(t, "Lanczos steps before the Krylov space is invariant", len(theta), 25)
}

func unitStart(n int) []float64 {
	r := cluster.NewRng(1)
	q := make([]float64, n)
	for i := range q {
		q[i] = r.Normal()
	}
	return q
}

// randomGraph draws a connected graph on n vertices: each pair is an edge with probability p, of weight uniform
// on [0.1, 1].
func randomGraph(r *cluster.Rng, n int, p float64) *Graph {
	for {
		W := make([][]float64, n)
		for i := range W {
			W[i] = make([]float64, n)
		}
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				if r.Float() < p {
					w := 0.1 + 0.9*r.Float()
					W[i][j], W[j][i] = w, w
				}
			}
		}
		if g := FromWeights(W); g.Components() == 1 {
			return g
		}
	}
}

func TestSpectrumRange(t *testing.T) {
	r := cluster.NewRng(20261909)
	gs := []*Graph{cutExample()}
	kg, _ := karate(t)
	gs = append(gs, kg)
	for range 100 {
		gs = append(gs, randomGraph(r, 10, 0.4))
	}
	for _, g := range gs {
		ev, _ := Smallest(SymLaplacian(g))
		if ev[0] < -1e-12 || ev[g.N-1] > 2+1e-12 {
			t.Errorf("L_sym eigenvalues %v outside [0, 2]", ev)
		}
		el, _ := Smallest(Laplacian(g))
		if el[0] < -1e-12 || el[g.N-1] > 2*maxOf(g.Degrees())+1e-12 {
			t.Errorf("L eigenvalues outside [0, 2 d_max]")
		}
	}
}

func TestCheegerRandom(t *testing.T) {
	r := cluster.NewRng(20261909)
	found, worst, lowest := 0, 0.0, math.Inf(1)
	for range 100 {
		g := randomGraph(r, 10, 0.4)
		ev, U := Smallest(SymLaplacian(g))
		phiG, _ := g.MinConductance()
		_, phi, best := g.Sweep(column(U, 1))
		l2 := ev[1]
		if !(l2/2 <= phiG+1e-12 && phiG <= phi[best]+1e-12 && phi[best] <= math.Sqrt(2*l2)+1e-12) {
			t.Errorf("Cheeger fails: %v %v %v", l2, phiG, phi[best])
		}
		if phi[best] <= phiG+1e-12 {
			found++
		}
		worst = max(worst, phi[best]/phiG)
		lowest = min(lowest, phiG/(l2/2))
	}
	checkInt(t, "graphs where the sweep finds phi(G)", found, 62)
	check(t, "largest sweep phi over phi(G)", worst, "1.5055")
	check(t, "least phi(G) over lambda_2/2", lowest, "1.1385")
}

func TestCutExample(t *testing.T) {
	g := cutExample()
	checkInt(t, "vertices", g.N, 11)
	leaf := make([]bool, 11)
	leaf[10] = true
	right := make([]bool, 11)
	for i := 5; i < 10; i++ {
		right[i] = true
	}
	check(t, "leaf cut", g.Cut(leaf), "1")
	check(t, "leaf RatioCut", g.RatioCut(leaf), "1.1")
	check(t, "leaf Ncut", g.NCut(leaf), "1.0222")
	check(t, "leaf Ncut*45", g.NCut(leaf)*45, "46")
	check(t, "leaf phi", g.Conductance(leaf), "1")
	check(t, "groups cut", g.Cut(right), "2")
	check(t, "groups RatioCut", g.RatioCut(right), "0.7333")
	check(t, "groups RatioCut*15", g.RatioCut(right)*15, "11")
	check(t, "groups Ncut", g.NCut(right), "0.1742")
	check(t, "groups Ncut*132", g.NCut(right)*132, "23")
	check(t, "volume of the right group", g.Volume(right), "22")
	check(t, "volume of the rest", g.Volume(complement(right)), "24")
	// Brute force over all splits: the least cut is the leaf, the least ratio and normalized cuts are the groups.
	best := map[string]float64{"cut": math.Inf(1), "ratio": math.Inf(1), "ncut": math.Inf(1)}
	arg := map[string]int{}
	for mask := 1; mask < 1<<(g.N-1); mask++ {
		S := make([]bool, g.N)
		for i := range S {
			S[i] = mask>>i&1 == 1
		}
		for name, v := range map[string]float64{"cut": g.Cut(S), "ratio": g.RatioCut(S), "ncut": g.NCut(S)} {
			if v < best[name]-1e-12 {
				best[name], arg[name] = v, mask
			}
		}
	}
	if arg["cut"] != 1<<10-1 || arg["ratio"] != 31<<5 || arg["ncut"] != 31<<5 {
		t.Errorf("least splits %v %v", best, arg)
	}
	phiG, _ := g.MinConductance()
	check(t, "phi(G)*11", phiG*11, "1")
	ev, U := Smallest(SymLaplacian(g))
	check(t, "lambda_2(L_sym)", ev[1], "0.1390")
	_, phi, b := g.Sweep(column(U, 1))
	check(t, "sweep phi * 11", phi[b]*11, "1")
	el, _ := Smallest(Laplacian(g))
	check(t, "lambda_2(L)", el[1], "0.5030")
	check(t, "lambda_2/2", ev[1]/2, "0.0695")
	check(t, "sqrt(2 lambda_2)", math.Sqrt(2*ev[1]), "0.5273")
}

func TestSmallGraphs(t *testing.T) {
	// The hypercube Q_3: lambda_2(L_sym) = 2/3 and phi = 1/3, so the lower Cheeger bound is attained.
	var q [][2]int
	for v := 0; v < 8; v++ {
		for b := 0; b < 3; b++ {
			if u := v ^ 1<<b; u > v {
				q = append(q, [2]int{v, u})
			}
		}
	}
	cube := FromEdges(8, q, 0)
	ev, _ := Smallest(SymLaplacian(cube))
	phi, _ := cube.MinConductance()
	check(t, "Q3 lambda_2", ev[1], "0.666667")
	check(t, "Q3 phi", phi, "0.333333")
	// The cycle C_8: lambda_2 = 1 - cos(2 pi / 8) and phi = 2/8.
	var c [][2]int
	for v := 0; v < 8; v++ {
		c = append(c, [2]int{v, (v + 1) % 8})
	}
	cyc := FromEdges(8, c, 0)
	ev, _ = Smallest(SymLaplacian(cyc))
	phi, _ = cyc.MinConductance()
	check(t, "C8 lambda_2", ev[1], fmt.Sprintf("%.6f", 1-math.Cos(2*math.Pi/8)))
	check(t, "C8 phi", phi, "0.250000")
	// The path P_4: 0, 1/2, 3/2, 2.
	path := FromEdges(4, [][2]int{{0, 1}, {1, 2}, {2, 3}}, 0)
	ev, _ = Smallest(SymLaplacian(path))
	for i, w := range []string{"0.000000", "0.500000", "1.500000", "2.000000"} {
		check(t, "P4 eigenvalue", ev[i], w)
	}
	// The star with 5 leaves: 0, 1 four times, 2.
	star := FromEdges(6, [][2]int{{0, 1}, {0, 2}, {0, 3}, {0, 4}, {0, 5}}, 0)
	ev, _ = Smallest(SymLaplacian(star))
	for i, w := range []string{"0.000000", "1.000000", "1.000000", "1.000000", "1.000000", "2.000000"} {
		check(t, "star eigenvalue", ev[i], w)
	}
}

func TestGraphsFigure(t *testing.T) {
	X, G := Moons(cluster.NewRng(20261901), 30, 0.08)
	isolated := func(g *Graph) int {
		n := 0
		for i := range g.Nbr {
			if len(g.Nbr[i]) == 0 {
				n++
			}
		}
		return n
	}
	for _, c := range []struct {
		eps         float64
		edges, comp int
		iso         int
	}{{0.2, 81, 16, 6}, {0.3, 134, 4, -1}, {0.4, 180, 3, -1}} {
		g := Epsilon(X, c.eps)
		checkInt(t, "eps edges", g.Edges(), c.edges)
		checkInt(t, "eps components", g.Components(), c.comp)
		if c.iso >= 0 {
			checkInt(t, "isolated", isolated(g), c.iso)
		}
	}
	for _, c := range []struct {
		k           int
		mutual      bool
		edges, comp int
	}{{3, false, 109, 4}, {5, false, 175, 2}, {8, false, 275, 1}, {5, true, 125, 5}} {
		g := KNN(X, c.k, c.mutual)
		checkInt(t, "knn edges", g.Edges(), c.edges)
		checkInt(t, "knn components", g.Components(), c.comp)
	}
	// The two components of the 5-nearest-neighbour graph are the moons.
	g := KNN(X, 5, false)
	for i := range g.Nbr {
		for _, j := range g.Nbr[i] {
			if G[i] != G[j] {
				t.Error("an edge of the 5-NN graph joins the moons")
			}
		}
	}
	gg := Gaussian(X, 0.1)
	n := 0
	for i := range gg.Wt {
		for _, w := range gg.Wt[i] {
			if w > 0.01 {
				n++
			}
		}
	}
	checkInt(t, "Gaussian edges above 0.01", n/2, 137)
	check(t, "Gaussian largest degree", maxOf(gg.Degrees()), "4.2270")
}

func TestRings(t *testing.T) {
	X, G := cluster.Rings(cluster.NewRng(20261223), 150, []float64{1, 3}, 0.1)
	g := KNN(X, 10, false)
	checkInt(t, "10-NN edges", g.Edges(), 1674)
	checkInt(t, "10-NN components", g.Components(), 2)
	D := SqDist(X)
	across, tenth := math.Inf(1), 0.0
	for i := range X {
		var row []float64
		for j := range X {
			if j == i {
				continue
			}
			row = append(row, D[i][j])
			if G[i] != G[j] {
				across = min(across, D[i][j])
			}
		}
		sort.Float64s(row)
		tenth = max(tenth, row[9])
	}
	check(t, "least distance across", math.Sqrt(across), "1.4506")
	check(t, "largest tenth neighbour distance", math.Sqrt(tenth), "1.0872")
	lab, _ := NJW(cluster.NewRng(2), g, nil, 2, 20)
	check(t, "NJW ARI on the 10-NN graph", cluster.ARI(lab, G), "1")
	km, _, _ := cluster.KMeans(cluster.NewRng(2), X, 2, 20, true)
	check(t, "k-means ARI", cluster.ARI(km, G), "-0.0012")
	checkInt(t, "k-means misplaced", Misplaced(km, G), 143)

	gr := Gaussian(X, 0.5)
	ev, U := Smallest(SymLaplacian(gr))
	check(t, "Gaussian lambda_1", math.Abs(ev[0]), "0.0000")
	check(t, "Gaussian lambda_2", ev[1], "0.0013")
	check(t, "Gaussian lambda_3", ev[2], "0.0131")
	lab, T := NJW(cluster.NewRng(2), gr, U, 2, 20)
	check(t, "NJW ARI on the Gaussian graph", cluster.ARI(lab, G), "1")
	minIn, maxOut := 1.0, 0.0
	for i := range T {
		for j := range T {
			c := T[i][0]*T[j][0] + T[i][1]*T[j][1]
			if G[i] == G[j] {
				minIn = min(minIn, c)
			} else {
				maxOut = max(maxOut, math.Abs(c))
			}
		}
	}
	check(t, "arc of a ring in degrees", math.Acos(minIn)*180/math.Pi, "0.61")
	check(t, "least angle between the rings in degrees", math.Acos(maxOut)*180/math.Pi, "89.17")
}

func TestMoons(t *testing.T) {
	X, G := Moons(cluster.NewRng(20261901), 100, 0.08)
	km, _, _ := cluster.KMeans(cluster.NewRng(2), X, 2, 20, true)
	check(t, "k-means ARI", cluster.ARI(km, G), "0.2564")
	checkInt(t, "k-means misplaced", Misplaced(km, G), 49)
	lab, _ := NJW(cluster.NewRng(2), Gaussian(X, 0.1), nil, 2, 20)
	check(t, "sigma 0.1 ARI", cluster.ARI(lab, G), "1")
	lab, _ = NJW(cluster.NewRng(2), Gaussian(X, 0.15), nil, 2, 20)
	checkInt(t, "sigma 0.15 misplaced", Misplaced(lab, G), 3)
	lab, _ = NJW(cluster.NewRng(2), KNN(X, 5, false), nil, 2, 20)
	checkInt(t, "5-NN misplaced", Misplaced(lab, G), 21)
	check(t, "5-NN ARI", cluster.ARI(lab, G), "0.6223")
}

func blobs() ([][]float64, []int) {
	return cluster.Blobs(cluster.NewRng(20261902), [][2]float64{{0, 0}, {4, 0}, {2, 3.4}}, []int{50, 50, 50}, 0.7)
}

func TestBlobs(t *testing.T) {
	X, G := blobs()
	want := map[float64][]string{
		0.7: {"0.0000", "0.0025", "0.0099", "0.4600"},
		2.0: {"0.0000", "0.3565", "0.3972", "0.9049"},
	}
	for _, s := range []float64{0.5, 0.7, 1, 2} {
		ev, _ := Smallest(SymLaplacian(Gaussian(X, s)))
		if w, ok := want[s]; ok {
			for i := range w {
				check(t, fmt.Sprint("sigma ", s, " eigenvalue"), math.Abs(ev[i]), w[i])
			}
		}
		top := 0
		for i := 1; i+1 < len(ev); i++ {
			if ev[i+1]-ev[i] > ev[top+1]-ev[top] {
				top = i
			}
		}
		if top != 2 {
			t.Errorf("sigma %v: the largest jump is after lambda_%d, not lambda_3", s, top+1)
		}
	}
	lab, _ := NJW(cluster.NewRng(3), Gaussian(X, 0.7), nil, 3, 20)
	km, _, _ := cluster.KMeans(cluster.NewRng(3), X, 3, 20, true)
	checkInt(t, "NJW misplaced", Misplaced(lab, G), 1)
	checkInt(t, "k-means misplaced", Misplaced(km, G), 1)
	bad := func(l []int) []int {
		C := Contingency(l, G, 3, 3)
		var out []int
		for i := range l {
			// the class that holds most of the cluster of point i
			top := 0
			for c := range 3 {
				if C[l[i]][c] > C[l[i]][top] {
					top = c
				}
			}
			if top != G[i] {
				out = append(out, i)
			}
		}
		return out
	}
	a, b := bad(lab), bad(km)
	if len(a) != 1 || len(b) != 1 || a[0] != b[0] {
		t.Errorf("misplaced points %v and %v", a, b)
	}
}

func TestPerturbation(t *testing.T) {
	X, G := blobs()
	g := Gaussian(X, 0.7)
	inside, between := Split(g, G)
	checkInt(t, "components inside", inside.Components(), 3)
	dOut := maxOf(between.Degrees())
	check(t, "d_out", dOut, "4.3203")
	check(t, "2 d_out", 2*dOut, "8.6406")
	var ts []float64
	for i := 0; i <= 20; i++ {
		ts = append(ts, float64(i)/20)
	}
	P := Perturb(g, G, 3, ts)
	check(t, "lambda_4(L_0)", P[0].Delta, "1.7174")
	lo, hi := math.Inf(1), 0.0
	for _, p := range P[1:] {
		if p.Sin > p.Bound {
			t.Errorf("t = %v: the bound fails", p.T)
		}
		lo, hi = min(lo, p.Bound/p.Sin), max(hi, p.Bound/p.Sin)
		if p.NormE > 2*p.T*dOut {
			t.Errorf("t = %v: ||E|| > 2 d_out", p.T)
		}
	}
	check(t, "least bound over sine", lo, "7.7")
	check(t, "largest bound over sine", hi, "19.6")
	check(t, "t=0.05 sine", P[1].Sin, "0.0181")
	check(t, "t=0.05 bound", P[1].Bound, "0.1399")
	if !(P[6].Bound < 1 && P[7].Bound > 1) {
		t.Errorf("the bound passes 1 elsewhere: %v %v", P[6].Bound, P[7].Bound)
	}
	check(t, "t=1 sine", P[20].Sin, "0.1572")
	check(t, "t=1 ||E||", P[20].NormE, "4.7626")
	check(t, "t=1 delta", P[20].Delta, "1.5488")
}

func TestDigits(t *testing.T) {
	d, err := dataset.Digits("../data")
	if err != nil {
		t.Fatal(err)
	}
	truth := make([]int, len(d.Label))
	sizes := make([]int, 10)
	for i, l := range d.Label {
		truth[i] = int(l[0] - '0')
		sizes[truth[i]]++
	}
	checkInt(t, "images", len(d.X), 1797)
	checkInt(t, "pixels", len(d.X[0]), 64)
	sort.Ints(sizes)
	checkInt(t, "smallest class", sizes[0], 174)
	checkInt(t, "largest class", sizes[9], 183)
	g := KNN(d.X, 10, false)
	checkInt(t, "edges", g.Edges(), 12339)
	checkInt(t, "components", g.Components(), 1)
	ev, U, res := SmallestSym(g, 12, 200, 1)
	for i, w := range []string{"0.0000", "0.0028", "0.0061", "0.0080", "0.0092", "0.0121", "0.0127", "0.0184", "0.0208", "0.0337", "0.0373"} {
		check(t, fmt.Sprint("lambda_", i+1), math.Abs(ev[i]), w)
	}
	for i := 0; i < 10; i++ {
		if res[i] > 1e-12 {
			t.Errorf("residual %d = %g", i+1, res[i])
		}
	}
	gaps := make([]float64, 11)
	for i := range gaps {
		gaps[i] = ev[i+1] - ev[i]
	}
	check(t, "lambda_12", ev[11], "0.0548")
	check(t, "jump after lambda_9", gaps[8], "0.0130")
	check(t, "jump after lambda_10", gaps[9], "0.0035")
	if maxOf(gaps) != gaps[10] {
		t.Error("the largest jump is not after the eleventh eigenvalue")
	}
	V := make([][]float64, len(U))
	for i := range U {
		V[i] = U[i][:10]
	}
	lab, _ := NJW(cluster.NewRng(1), g, V, 10, 20)
	check(t, "NJW ARI", cluster.ARI(lab, truth), "0.8192")
	checkInt(t, "NJW misplaced", Misplaced(lab, truth), 202)
	C := Contingency(lab, truth, 10, 10)
	var ones []int
	pure := 0
	for c := range C {
		if C[c][1] > 0 && C[c][1] >= 9 {
			ones = append(ones, C[c][1])
		}
		top, sum := 0, 0
		for _, x := range C[c] {
			top, sum = max(top, x), sum+x
		}
		if float64(top) >= 0.9*float64(sum) {
			pure++
		}
	}
	sort.Sort(sort.Reverse(sort.IntSlice(ones)))
	if fmt.Sprint(ones) != "[98 57 27]" {
		t.Errorf("the ones fall into %v", ones)
	}
	checkInt(t, "clusters with 90 percent of one digit", pure, 7)
	km, _, _ := cluster.KMeans(cluster.NewRng(1), d.X, 10, 20, true)
	check(t, "k-means ARI", cluster.ARI(km, truth), "0.6717")
	checkInt(t, "k-means misplaced", Misplaced(km, truth), 367)
}

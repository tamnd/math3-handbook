package limits

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f with error %g", name, got, want, tol)
	}
}

// random returns a step function with k blocks of random lengths and random values.
func random(k int, r *Rand) Step {
	w := Step{make([]float64, k), matrix(k)}
	sum := 0.0
	for i := range k {
		w.Len[i] = r.Float() + 0.01
		sum += w.Len[i]
		for j := range i + 1 {
			w.V[i][j] = r.Float()
			w.V[j][i] = w.V[i][j]
		}
	}
	for i := range w.Len {
		w.Len[i] /= sum
	}
	return w
}

// ten are the ten graphs of the exercise with their densities in the graphon xy.
var ten = []struct {
	name string
	h    Small
	want float64
}{
	{"K2", Path(1), 1. / 4}, {"path with 2 edges", Path(2), 1. / 12}, {"path with 3 edges", Path(3), 1. / 36},
	{"K3", Complete(3), 1. / 27}, {"star with 3 edges", Bipartite(1, 3), 1. / 32}, {"C4", Cycle(4), 1. / 81},
	{"C5", Cycle(5), 1. / 243}, {"C6", Cycle(6), 1. / 729}, {"K4", Complete(4), 1. / 256},
	{"K2,3", Bipartite(2, 3), 1. / 432},
}

func TestExamples(t *testing.T) {
	w := Step{[]float64{1. / 3, 2. / 3}, [][]float64{{1, .5}, {.5, .5}}}
	near(t, "path of the figure", Density(Path(2), w), 17./54, 1e-12)
	g := matrix(5)
	for _, e := range [][2]int{{0, 1}, {0, 2}, {1, 2}, {2, 3}, {3, 4}} {
		g[e[0]][e[1]], g[e[1]][e[0]] = 1, 1
	}
	near(t, "triangle in 5 vertices", Density(Complete(3), Equal(g)), 6./125, 1e-12)
	near(t, "path in 5 vertices", Density(Path(2), Equal(g)), 22./125, 1e-12)
	near(t, "C4 in K2", Density(Cycle(4), Equal([][]float64{{0, 1}, {1, 0}})), 1./8, 1e-12)
	b := Equal([][]float64{{1, .5}, {.5, 0}})
	near(t, "edge, two blocks", Density(Path(1), b), .5, 1e-12)
	near(t, "triangle, two blocks", Density(Complete(3), b), 7./32, 1e-12)
	u := Equal([][]float64{{.3, -.4}, {-.4, .2}})
	near(t, "cut norm", CutNorm(u), .1, 1e-12)
	near(t, "edge in the difference", Density(Path(1), u), -.075, 1e-12)
	near(t, "checkerboard", CutNorm(Equal([][]float64{{1, -1}, {-1, 1}})), .25, 1e-12)
	c := Equal([][]float64{{.5, 1, 0, .5}, {1, .5, .5, 0}, {0, .5, .5, 1}, {.5, 0, 1, .5}})
	near(t, "edge, four blocks", Density(Path(1), c), .5, 1e-12)
	near(t, "triangle, four blocks", Density(Complete(3), c), .125, 1e-12)
}

// The density in a graph is the same as the count of all maps in a blow-up with groups of m vertices.
func TestBlowUp(t *testing.T) {
	r := Rand(5)
	for _, h := range []Small{Path(2), Complete(3), Cycle(4), Cycle(5), Bipartite(2, 3)} {
		g, _ := Sample(func(x, y float64) float64 { return .6 }, 4, &r)
		const m = 2
		big := matrix(4 * m)
		for i := range big {
			for j := range big {
				big[i][j] = g.V[i/m][j/m]
			}
		}
		n, count := 4*m, 0
		at := make([]int, len(h.N))
		for {
			ok := true
			for v, ns := range h.N {
				for _, u := range ns {
					ok = ok && big[at[u]][at[v]] == 1
				}
			}
			if ok {
				count++
			}
			v := 0
			for ; v < len(at); v++ {
				if at[v]++; at[v] < n {
					break
				}
				at[v] = 0
			}
			if v == len(at) {
				break
			}
		}
		near(t, "density", Density(h, g), float64(count)/math.Pow(float64(n), float64(len(h.N))), 1e-12)
	}
}

func TestSidorenko(t *testing.T) {
	r := Rand(2)
	for range 300 {
		w := random(2+int(4*r.Float()), &r)
		p := Density(Path(1), w)
		for _, h := range []Small{Cycle(4), Cycle(6), Path(3), Bipartite(2, 3), Bipartite(1, 4)} {
			if d := Density(h, w); d < math.Pow(p, float64(h.Edges()))-1e-12 {
				t.Errorf("density %g below the bound for p = %g", d, p)
			}
		}
	}
}

func TestCutSearch(t *testing.T) {
	r := Rand(3)
	for range 50 {
		u := random(8, &r)
		for i := range u.V {
			for j := range u.V {
				u.V[i][j] = 2*u.V[i][j] - 1
			}
		}
		low, norm := CutSearch(u, 20, &r), CutNorm(u)
		if low > norm+1e-12 || low < .9*norm {
			t.Errorf("search %g, cut norm %g", low, norm)
		}
		if d := math.Abs(Density(Path(1), u)); d > norm+1e-12 {
			t.Errorf("edge density %g above the cut norm %g", d, norm)
		}
	}
}

func TestTenGraphs(t *testing.T) {
	r := Rand(1)
	mean := make([]float64, len(ten))
	const tries = 10
	for s := range tries {
		g, _ := Sample(Product, 100, &r)
		for i, x := range ten {
			d := Density(x.h, g)
			if s == 0 {
				t.Logf("%-18s first sample %.5f, limit %.5f", x.name, d, x.want)
			}
			mean[i] += d / tries
		}
	}
	for i, x := range ten {
		t.Logf("%-18s mean %.5f", x.name, mean[i])
		near(t, x.name, mean[i], x.want, .25*x.want+.001)
	}
}

func TestSamples(t *testing.T) {
	r := Rand(1)
	for _, n := range []int{20, 80, 320} {
		g, x := Sample(Product, n, &r)
		cut := CutSearch(Minus(g, Product, x), 20, &r)
		l1 := 0.0
		for _, row := range Minus(g, Product, x).V {
			for _, v := range row {
				l1 += math.Abs(v) / float64(n*n)
			}
		}
		t.Logf("n = %d: K2 %.4f, K3 %.4f, C4 %.4f, cut %.4f, L1 %.4f", n, Density(Path(1), g),
			Density(Complete(3), g), Density(Cycle(4), g), cut, l1)
		near(t, "edge", Density(Path(1), g), .25, .5/math.Sqrt(float64(n)))
	}
	g := Growing(320, &r)
	near(t, "edges of the growing graph", Density(Path(1), g), .5, .01)
	near(t, "triangles of the growing graph", Density(Complete(3), g), 1./6, .01)
}

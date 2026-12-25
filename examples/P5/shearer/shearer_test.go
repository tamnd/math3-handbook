package shearer

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", name, got, want)
	}
}

func list(t *testing.T, name string, got, want []float64) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("%s has length %d, want %d", name, len(got), len(want))
	}
	for i := range got {
		near(t, name, got[i], want[i], 0.0006)
	}
}

func complete(n int) []uint32 {
	var e [][2]int
	for i := range n {
		for j := range i {
			e = append(e, [2]int{j, i})
		}
	}
	return Graph(n, e)
}

func cycle(n int) [][2]int {
	var e [][2]int
	for i := range n {
		e = append(e, [2]int{i, (i + 1) % n})
	}
	return e
}

func cube() []uint32 {
	var e [][2]int
	for v := range 8 {
		for i := range 3 {
			if v>>i&1 == 0 {
				e = append(e, [2]int{v, v | 1<<i})
			}
		}
	}
	return Graph(8, e)
}

func TestTables(t *testing.T) {
	h := SubsetEntropies([]string{"000", "001", "011", "111"})
	list(t, "three bits", h, []float64{0, 0.811, 1, 1.5, 0.811, 1.5, 1.5, 2})
	list(t, "h", Averages(h), []float64{0.874, 0.75, 0.667})
	list(t, "g", LowerAverages(h), []float64{0.5, 0.563, 0.667})
	h = SubsetEntropies([]string{"0000", "0001", "0011", "0111", "1111"})
	list(t, "h, stairs", Averages(h), []float64{0.846, 0.723, 0.641, 0.580})
	list(t, "g, stairs", LowerAverages(h), []float64{0.4, 0.438, 0.492, 0.580})
	h = SubsetEntropies([]string{"0000", "0011", "0101", "0110", "1001", "1010", "1100", "1111"})
	list(t, "h, parity", Averages(h), []float64{1, 1, 1, 0.75})
	list(t, "g, parity", LowerAverages(h), []float64{0, 0.5, 0.667, 0.75})
	if !Submodular(h) {
		t.Error("the entropies are not submodular")
	}
}

func TestShadows(t *testing.T) {
	near(t, "bound", math.Sqrt(4*6*9), 14.697, 0.001)
	if got := LargestStack(4, 6, 9); got != 12 {
		t.Errorf("largest stack %d, want 12", got)
	}
	if got := LargestStack(4, 9, 6); got != 12 {
		t.Errorf("largest stack %d, want 12", got)
	}
	want := map[int][2]int{1: {7, 5}, 2: {19, 9}, 3: {27, 9}}
	for r, w := range want {
		points, shadow := 0, 0
		for x := -2; x <= 2; x++ {
			for y := -2; y <= 2; y++ {
				if x*x+y*y <= r {
					shadow++
				}
				for z := -2; z <= 2; z++ {
					if x*x+y*y+z*z <= r {
						points++
					}
				}
			}
		}
		if points != w[0] || shadow != w[1] {
			t.Errorf("ball %d: %d points and shadow %d", r, points, shadow)
		}
	}
}

func TestGraphs(t *testing.T) {
	triangle := cycle(3)
	for n, want := range map[int]float64{5: 14.907, 10: 142.302} {
		if got := Homomorphisms(3, triangle, complete(n)); got != n*(n-1)*(n-2) {
			t.Errorf("K_%d: %d triples", n, got)
		}
		m := float64(n * (n - 1) / 2)
		near(t, "triangle bound", math.Sqrt2/3*math.Pow(m, 1.5), want, 0.001)
	}
	if got := Homomorphisms(5, cycle(5), complete(5)); got != 1020 {
		t.Errorf("C_5 to K_5: %d", got)
	}
	near(t, "bound for C_5", math.Pow(20, 2.5), 1789, 0.5)
	if got := Homomorphisms(4, cycle(4), complete(2)); got != 2 {
		t.Errorf("C_4 to K_2: %d", got)
	}
	// K_14 and one vertex with 9 neighbours: 100 edges and 400 triangles.
	g := append(complete(14), 0)
	for v := range 9 {
		g[v] |= 1 << 14
		g[14] |= 1 << v
	}
	if got := Homomorphisms(3, triangle, g); got != 6*400 {
		t.Errorf("100 edges: %d triples", got)
	}
}

func TestIndependent(t *testing.T) {
	all := func(g []uint32) int { return IndependentSets(g, 1<<len(g)-1) }
	k33 := Sides([]uint32{7, 7, 7})
	for _, c := range []struct {
		name  string
		near  []uint32
		d     float64
		count int
		bound float64
	}{
		{"C_6", Graph(6, cycle(6)), 2, 18, 18.520},
		{"K_33", k33, 3, 15, 15},
		{"cube", cube(), 3, 35, 36.993},
		{"K_4", complete(4), 3, 5, 6.082},
		{"C_5", Graph(5, cycle(5)), 2, 11, 11.386},
		{"K_3", complete(3), 2, 4, 4.304},
	} {
		if got := all(c.near); got != c.count {
			t.Errorf("%s has %d independent sets, want %d", c.name, got, c.count)
		}
		b := math.Pow(math.Pow(2, c.d+1)-1, float64(len(c.near))/(2*c.d))
		near(t, "bound for "+c.name, b, c.bound, 0.001)
	}
	// The neighbourhood of one vertex of the cube is empty in 18 of 35 sets.
	c := cube()
	if got := IndependentSets(c, 255&^c[0]); got != 18 {
		t.Errorf("empty neighbourhood in %d sets", got)
	}
}

func TestCubic(t *testing.T) {
	for k, want := range map[int]struct {
		classes, connected, most int
	}{3: {1, 1, 15}, 4: {1, 1, 35}, 5: {2, 2, 84}, 6: {6, 5, 225}} {
		connected, most := 0, 0
		var counts []int
		for _, g := range Cubic(k) {
			near := Sides(g)
			n := IndependentSets(near, 1<<(2*k)-1)
			counts = append(counts, n)
			most = max(most, n)
			if Connected(near) {
				connected++
			}
		}
		t.Logf("%d vertices: %v, bound %.2f", 2*k, counts, math.Pow(15, float64(k)/3))
		if len(counts) != want.classes || connected != want.connected || most != want.most {
			t.Errorf("k = %d: %d classes, %d connected, largest %d", k, len(counts), connected, most)
		}
	}
}

func TestMatchings(t *testing.T) {
	persons := []uint32{0b00011, 0b00111, 0b01110, 0b11100, 0b11000}
	blocks := []uint32{7, 7, 7, 56, 56, 56}
	hexagon := []uint32{0b011, 0b110, 0b101}
	stairs := []uint32{0b111, 0b011, 0b100}
	for _, c := range []struct {
		rows  []uint32
		count int
		bound float64
	}{{persons, 8, 12}, {blocks, 36, 36}, {hexagon, 2, 2.828}, {stairs, 2, 2.570}} {
		if got := Matchings(c.rows); got != c.count {
			t.Errorf("%b has %d matchings, want %d", c.rows, got, c.count)
		}
		near(t, "bound", Bregman(c.rows), c.bound, 0.001)
	}
	for n, want := range map[int]int{4: 9, 8: 14833} {
		rows := make([]uint32, n)
		for i := range rows {
			rows[i] = (1<<n - 1) &^ (1 << i)
		}
		if got := Matchings(rows); got != want {
			t.Errorf("%d derangements of %d, want %d", got, n, want)
		}
		t.Logf("n = %d: bound %.2f, quotient %.3f", n, Bregman(rows), float64(want)/Bregman(rows))
	}
}

func TestFixedOrders(t *testing.T) {
	// The bound from the chain rule in a fixed order of the five persons.
	rows := [][]int{{0, 1}, {0, 1, 2}, {1, 2, 3}, {2, 3, 4}, {3, 4}}
	var all [][]int
	for _, s := range permutations(5) {
		ok := true
		for i, j := range s {
			ok = ok && i-j <= 1 && j-i <= 1
		}
		if ok {
			all = append(all, s)
		}
	}
	bound := func(turn []int) float64 {
		sum := 0.0
		for _, s := range all {
			for i, seats := range rows {
				free := 0
				for _, j := range seats {
					for k := range s {
						if s[k] == j && turn[k] >= turn[i] {
							free++
						}
					}
				}
				sum += math.Log2(float64(free)) / float64(len(all))
			}
		}
		return sum
	}
	near(t, "natural order", bound([]int{0, 1, 2, 3, 4}), 4, 1e-9)
	least, mean := math.Inf(1), 0.0
	for _, turn := range permutations(5) {
		b := bound(turn)
		least = min(least, b)
		mean += b / 120
	}
	near(t, "best order", math.Exp2(least), 10.09, 0.005)
	near(t, "random order", math.Exp2(mean), 12, 1e-9)
}

func TestLatin(t *testing.T) {
	bound := 1.0
	for n, want := range []int{1, 2, 12, 576, 161280} {
		n++
		if got := LatinSquares(n); got != want {
			t.Errorf("%d Latin squares of order %d, want %d", got, n, want)
		}
		bound = 1
		for r := 1; r <= n; r++ {
			f, _ := math.Lgamma(float64(r + 1))
			bound *= math.Exp(f * float64(n) / float64(r))
		}
		if float64(want) > bound*(1+1e-9) {
			t.Errorf("order %d above the bound %.2f", n, bound)
		}
		t.Logf("order %d: bound %.2f", n, bound)
	}
}

func TestSums(t *testing.T) {
	for _, c := range []struct {
		a, b    int
		h, dist float64
	}{{4, 4, 2.656, 0.656}, {4, 8, 3.328, 0.828}, {8, 8, 3.702, 0.702}, {2, 2, 1.5, 0.5}, {1, 4, 2, 1}} {
		h, d := Difference(c.a, c.b)
		near(t, "entropy of the difference", h, c.h, 0.0006)
		near(t, "distance", d, c.dist, 0.0006)
	}
}

func TestNotEntropic(t *testing.T) {
	f := make([]float64, 16)
	for s := 1; s < 16; s++ {
		f[s] = 4
	}
	for _, s := range []int{1, 2, 4, 8} {
		f[s] = 2
	}
	for _, s := range []int{5, 9, 6, 10, 12} {
		f[s] = 3
	}
	if !Submodular(f) {
		t.Error("f violates an inequality of Shannon")
	}
	if n, ok := Elemental(f); n != 24 || !ok {
		t.Errorf("%d cases, all true: %v", n, ok)
	}
	left, right := ZhangYeung(f)
	near(t, "left side", left, 2, 1e-12)
	near(t, "right side", right, 1, 1e-12)
}

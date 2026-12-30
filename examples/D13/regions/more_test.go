package regions

import (
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/arrangement"
)

// acyclic counts the orientations of the edges (loops and parallel edges allowed) with no directed cycle.
func acyclic(n int, edges [][2]int) int {
	count := 0
	for o := 0; o < 1<<len(edges); o++ {
		out := make([][]int, n)
		bad := false
		for k, e := range edges {
			u, v := e[0], e[1]
			if u == v {
				bad = true
			}
			if o>>k&1 == 1 {
				u, v = v, u
			}
			out[u] = append(out[u], v)
		}
		if bad {
			continue
		}
		state := make([]int, n)
		var cyc func(u int) bool
		cyc = func(u int) bool {
			state[u] = 1
			for _, v := range out[u] {
				if state[v] == 1 || (state[v] == 0 && cyc(v)) {
					return true
				}
			}
			state[u] = 2
			return false
		}
		ok := true
		for u := range n {
			if state[u] == 0 && cyc(u) {
				ok = false
				break
			}
		}
		if ok {
			count++
		}
	}
	return count
}

func TestOrientations(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 1))
	for trial := range 60 {
		n := 2 + trial%4
		var edges [][2]int
		for range r.IntN(7) {
			u, v := r.IntN(n), r.IntN(n)
			if u != v {
				edges = append(edges, [2]int{u, v})
			}
		}
		// parallel edges give one hyperplane, and the orientations must agree on them
		R, _ := Counts(arrangement.Graphical(n, edges))
		if R != acyclic(n, edges) {
			t.Fatalf("%v: %d regions, %d acyclic orientations", edges, R, acyclic(n, edges))
		}
	}
	if acyclic(3, [][2]int{{0, 1}, {1, 1}}) != 0 {
		t.Fatal("a loop is a cycle")
	}
	// the triangle has six acyclic orientations
	if acyclic(3, [][2]int{{0, 1}, {1, 2}, {0, 2}}) != 6 {
		t.Fatal("triangle")
	}
}

// Two regions of the braid arrangement are separated by exactly one hyperplane x_i = x_j exactly when i and j
// are neighbours in the order of the coordinates: the walls are the swaps of neighbours.
func TestBraidWalls(t *testing.T) {
	for n := 2; n <= 4; n++ {
		a := arrangement.Braid(n)
		rs := Regions(a)
		walls := 0
		for x := range rs {
			for y := range x {
				d := 0
				for k := range a.H {
					if rs[x][k] != rs[y][k] {
						d++
					}
				}
				if d == 1 {
					walls++
				}
			}
		}
		// each of the n! orders has n - 1 neighbour swaps, and each wall is counted from both sides
		fact := 1
		for k := 2; k <= n; k++ {
			fact *= k
		}
		if walls != fact*(n-1)/2 {
			t.Fatalf("n=%d: %d pairs of adjacent regions", n, walls)
		}
	}
}

func vecs(rows ...[]int64) [][]*big.Rat {
	var out [][]*big.Rat
	for _, r := range rows {
		v := make([]*big.Rat, len(r))
		for i, x := range r {
			v[i] = big.NewRat(x, 1)
		}
		out = append(out, v)
	}
	return out
}

func connected(m int, rank func(uint) int) bool {
	// x ~ y when x = y or a circuit holds both; circuits are the minimal dependent sets
	full := uint(1)<<m - 1
	rel := make([][]bool, m)
	for i := range rel {
		rel[i] = make([]bool, m)
		rel[i][i] = true
	}
	for s := uint(1); s <= full; s++ {
		if rank(s) != popcount(s)-1 {
			continue
		}
		circuit := true
		for i := range m {
			if s>>i&1 == 1 && rank(s&^(1<<i)) != popcount(s)-1 {
				circuit = false
			}
		}
		if !circuit {
			continue
		}
		for i := range m {
			for j := range m {
				if s>>i&1 == 1 && s>>j&1 == 1 {
					rel[i][j] = true
				}
			}
		}
	}
	for i := range m {
		for j := range m {
			if !rel[i][j] {
				return false
			}
		}
	}
	return true
}

func TestBeta(t *testing.T) {
	if Beta(0, UniformRank(0)) != 0 || Beta(1, UniformRank(0)) != 0 || Beta(1, UniformRank(1)) != 1 {
		t.Fatal("empty, loop, coloop")
	}
	if Beta(2, UniformRank(1)) != 1 || Beta(2, UniformRank(2)) != 0 {
		t.Fatal("two elements")
	}
	k4 := vecs([]int64{1, -1, 0, 0}, []int64{1, 0, -1, 0}, []int64{1, 0, 0, -1}, []int64{0, 1, -1, 0}, []int64{0, 1, 0, -1}, []int64{0, 0, 1, -1})
	if b := Beta(6, VectorRank(k4)); b != 2 {
		t.Fatalf("beta of K4 is %d", b)
	}
	// uniform matroids: beta(U_{r,m}) = C(m-2, r-1), and beta(M*) = beta(M) for m >= 2
	for m := 1; m <= 7; m++ {
		for rk := 0; rk <= m; rk++ {
			b := Beta(m, UniformRank(rk))
			if m >= 2 && b != binom(int64(m-2), int64(rk-1)) {
				t.Fatalf("U_{%d,%d}: %d", rk, m, b)
			}
			if m >= 2 && b != Beta(m, UniformRank(m-rk)) {
				t.Fatalf("dual of U_{%d,%d}", rk, m)
			}
		}
	}
	// random vector matroids: deletion and contraction, sign, and positivity exactly when connected
	r := rand.New(rand.NewPCG(9, 9))
	for range 200 {
		m := 1 + r.IntN(6)
		var rows [][]int64
		for range m {
			rows = append(rows, []int64{int64(r.IntN(3) - 1), int64(r.IntN(3) - 1), int64(r.IntN(3) - 1)})
		}
		vs := vecs(rows...)
		rank := VectorRank(vs)
		b := Beta(m, rank)
		if b < 0 {
			t.Fatalf("negative beta %d", b)
		}
		full := uint(1)<<m - 1
		loopOnly := m == 1 && rank(1) == 0
		if (b > 0) != (connected(m, rank) && !loopOnly) {
			t.Fatalf("%v: beta %d, connected %v", rows, b, connected(m, rank))
		}
		e := uint(1) << (m - 1)
		rest := full &^ e
		loop := rank(e) == 0
		coloop := rank(rest) == rank(full)-1
		if m >= 2 && !loop && !coloop {
			del := func(s uint) int { return rank(s) }
			con := func(s uint) int { return rank(s|e) - 1 }
			if b != Beta(m-1, del)+Beta(m-1, con) {
				t.Fatalf("deletion and contraction fail for %v", rows)
			}
		}
	}
}

// The hyperplane at infinity: for K4, K5 and a random central arrangement, every choice of H gives an
// arrangement with half the regions and beta(M) relatively bounded regions.
func TestInfinity(t *testing.T) {
	complete := func(n int) [][2]int {
		var e [][2]int
		for i := range n {
			for j := i + 1; j < n; j++ {
				e = append(e, [2]int{i, j})
			}
		}
		return e
	}
	check := func(a arrangement.Arr) {
		var normals [][]*big.Rat
		for _, h := range a.H {
			normals = append(normals, h.A)
		}
		beta := Beta(len(a.H), VectorRank(normals))
		R, _ := Counts(a)
		for k := range a.H {
			d := AtInfinity(a, k)
			Rd, Bd := Counts(d)
			if 2*Rd != R || int64(Bd) != beta {
				t.Fatalf("%v at %d: %d regions, %d bounded; beta %d", a.Key(), k, Rd, Bd, beta)
			}
		}
	}
	check(arrangement.Graphical(4, complete(4)))
	check(arrangement.Graphical(5, complete(5)))
	var hs []arrangement.Hyperplane
	for _, v := range [][]int64{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {1, 2, 0}} {
		hs = append(hs, hyp(v, 0))
	}
	check(arrangement.New(3, hs))
}

func TestParking(t *testing.T) {
	for n := 1; n <= 6; n++ {
		count := 0
		Words(n, n+1, func(w []int) {
			p := Parking(w)
			if p {
				count++
			}
			if p != (RoundPark(w) == n+1) {
				t.Fatalf("%v: parking %v, empty seat %d", w, p, RoundPark(w))
			}
			// adding 1 to every preference (n+1 goes to 1) moves the empty seat by 1
			s := make([]int, n)
			for i, v := range w {
				s[i] = v%(n+1) + 1
			}
			if RoundPark(s) != RoundPark(w)%(n+1)+1 {
				t.Fatalf("shift of %v", w)
			}
		})
		if int64(count) != pow(int64(n+1), int64(n-1)) {
			t.Fatalf("n=%d: %d parking functions", n, count)
		}
	}
}

// order returns the relations of the region of the Shi arrangement with the sign vector s: above[i][j] when
// x_i > x_j, and far[i][j] when x_i - x_j > 1.
func order(a arrangement.Arr, s []int) (above, far [][]bool) {
	n := a.N
	above, far = make([][]bool, n), make([][]bool, n)
	for i := range n {
		above[i], far[i] = make([]bool, n), make([]bool, n)
	}
	for k, h := range a.H {
		i, j := -1, -1
		for c, r := range h.A {
			if r.Sign() != 0 {
				if i < 0 {
					i = c
				} else {
					j = c
				}
			}
		}
		c := new(big.Rat).Quo(h.B, h.A[i])
		sg := s[k] * h.A[i].Sign()
		if c.Sign() == 0 {
			above[i][j], above[j][i] = sg > 0, sg < 0
		} else {
			far[i][j] = sg > 0
		}
	}
	return above, far
}

// The labelling of Pak and Stanley for n <= 4, and each step of the solution of its exercise.
func TestPakStanley(t *testing.T) {
	for n := 1; n <= 4; n++ {
		a := arrangement.Shi(n)
		seen := map[string]bool{}
		for _, s := range Regions(a) {
			lab := ShiLabel(a, s)
			above, far := order(a, s)
			// step 1: lambda_a counts the b below a with b < a, and the b > a with x_b < x_a - 1
			for i := range n {
				c := 0
				for j := range n {
					if above[i][j] && (j < i || far[i][j]) {
						c++
					}
				}
				if c != lab[i] {
					t.Fatalf("step 1 fails at %v", lab)
				}
			}
			// step 2: lab + 1 is a parking function
			p := make([]int, n)
			for i, v := range lab {
				p[i] = v + 1
			}
			if !Parking(p) {
				t.Fatalf("%v is not a parking function", p)
			}
			// step 3: if i is above j and counts j, then lab[i] > lab[j]
			for i := range n {
				for j := range n {
					if above[i][j] && (j < i || far[i][j]) && lab[i] <= lab[j] {
						t.Fatalf("step 3 fails at %v", lab)
					}
				}
			}
			// step 4: let m be the smallest index with the largest label; no element above m counts m
			mx := slices.Max(lab)
			m := slices.Index(lab, mx)
			for i := range n {
				if above[i][m] && (m < i || far[i][m]) {
					t.Fatalf("step 4 fails at %v", lab)
				}
			}
			// step 5: the region comes back from the label alone
			ab, fa := rebuild(lab)
			for i := range n {
				for j := range n {
					if i != j && ab[i][j] != above[i][j] || i < j && fa[i][j] != far[i][j] {
						t.Fatalf("step 5 fails at %v", lab)
					}
				}
			}
			k := string(rune('0' + 0))
			for _, v := range lab {
				k += string(rune('0' + v))
			}
			if seen[k] {
				t.Fatalf("label %v occurs twice", lab)
			}
			seen[k] = true
		}
		if int64(len(seen)) != pow(int64(n+1), int64(n-1)) {
			t.Fatalf("n=%d: %d labels", n, len(seen))
		}
	}
}

// rebuild finds the region of the Shi arrangement from its label, as in step 5 of the exercise: take the
// smallest index s with the largest label, rebuild the region of the other indices, and put s after the
// lam[s] smallest of them in the order of the numbers z_b = x_b (b < s) and z_b = x_b + 1 (b > s).
func rebuild(lam []int) (above, far [][]bool) {
	n := len(lam)
	above, far = make([][]bool, n), make([][]bool, n)
	for i := range n {
		above[i], far[i] = make([]bool, n), make([]bool, n)
	}
	if n <= 1 {
		return above, far
	}
	s := slices.Index(lam, slices.Max(lam))
	rest := append(append([]int(nil), lam[:s]...), lam[s+1:]...)
	ab, fa := rebuild(rest)
	idx := func(b int) int { // the place of b among the other indices
		if b > s {
			return b - 1
		}
		return b
	}
	for i := range n {
		for j := range n {
			if i != s && j != s {
				above[i][j], far[i][j] = ab[idx(i)][idx(j)], fa[idx(i)][idx(j)]
			}
		}
	}
	less := func(b, c int) bool { // z_b < z_c
		switch {
		case (b < s) == (c < s):
			return above[c][b]
		case b < s:
			return !far[b][c]
		default:
			return far[c][b]
		}
	}
	var others []int
	for b := range n {
		if b != s {
			others = append(others, b)
		}
	}
	slices.SortFunc(others, func(b, c int) int {
		if less(b, c) {
			return -1
		}
		return 1
	})
	low := map[int]bool{}
	for _, b := range others[:lam[s]] {
		low[b] = true
	}
	for _, a := range others {
		if a > s {
			above[s][a], above[a][s] = true, false
			far[s][a] = low[a]
		} else {
			above[s][a], above[a][s] = low[a], !low[a]
			far[a][s] = false
		}
	}
	return above, far
}

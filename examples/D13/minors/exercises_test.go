package minors

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// sizes returns how many sets of each size the list holds.
func sizes(sets []Set) map[int]int {
	out := map[int]int{}
	for _, s := range sets {
		out[s.Len()]++
	}
	return out
}

// isCircuit reports whether s is one of the circuits in the list.
func isCircuit(list []Set, s Set) bool {
	for _, c := range list {
		if c == s {
			return true
		}
	}
	return false
}

// exr:mdm-u25-dual and exr:mdm-k4-cocircuits: U_{2,5} has 10 circuits of size 3 and 5 cocircuits of size 4;
// M(K_4) has 4 cocircuits of size 3 and 3 of size 4.
func TestExerciseCocircuits(t *testing.T) {
	u := matroid.Uniform(2, 5)
	if c, d := sizes(u.Circuits()), sizes(Dual(u).Circuits()); len(c) != 1 || c[3] != 10 || len(d) != 1 || d[4] != 5 {
		t.Fatalf("U_{2,5}: %v %v", c, d)
	}
	k4 := matroid.Graphic(4, Complete(4))
	if d := sizes(Dual(k4).Circuits()); len(d) != 2 || d[3] != 4 || d[4] != 3 {
		t.Fatalf("K_4 cocircuits %v", d)
	}
}

// exr:mdm-k4-self-dual: the map that sends each edge of K_4 to the edge with no common end sends the circuits of
// M(K_4) onto the cocircuits.
func TestExerciseK4SelfDual(t *testing.T) {
	edges := Complete(4)
	k4 := matroid.Graphic(4, edges)
	p := make([]int, len(edges))
	for i, e := range edges {
		for j, f := range edges {
			if e[0] != f[0] && e[0] != f[1] && e[1] != f[0] && e[1] != f[1] {
				p[i] = j
			}
		}
	}
	circ, cocirc := k4.Circuits(), Dual(k4).Circuits()
	if len(circ) != len(cocirc) {
		t.Fatal("counts differ")
	}
	for _, c := range circ {
		if !isCircuit(cocirc, image(p, c)) {
			t.Fatalf("circuit %b", c)
		}
	}
}

// exr:mdm-binary-dual: the matrix with the columns (1,0), (0,1), (1,1), (1,0) over F_2 has the dual given by the
// columns (1,1), (1,0), (1,0), (0,1); the elements 1, 4 are parallel in M and 2, 3 in the dual.
func TestExerciseBinaryDual(t *testing.T) {
	m := flats.Vectors(2, [][]int{{1, 0}, {0, 1}, {1, 1}, {1, 0}})
	d := flats.Vectors(2, [][]int{{1, 1}, {1, 0}, {1, 0}, {0, 1}})
	if !Equal(Dual(m), d) || m.Rk[Set(0b1001)] != 1 || d.Rk[Set(0b0110)] != 1 {
		t.Fatal("binary dual")
	}
}

// exr:mdm-loop-components: the columns (1,0), (2,0), (0,1), (0,0), (1,1) have the components {1,2,3,5} and {4}.
func TestExerciseLoopComponents(t *testing.T) {
	m := flats.Vectors(101, [][]int{{1, 0}, {2, 0}, {0, 1}, {0, 0}, {1, 1}})
	cs := Components(m)
	ok := len(cs) == 2
	for _, c := range cs {
		ok = ok && (c == Set(0b10111) || c == Set(0b01000))
	}
	if !ok {
		t.Fatalf("components %v", cs)
	}
}

// exr:mdm-uniform-minors: U_{k,n} \ e = U_{k,n-1} for k < n, U_{n,n} \ e = U_{n-1,n-1}, U_{k,n} / e = U_{k-1,n-1}
// for k >= 1 and U_{0,n} / e = U_{0,n-1}.
func TestExerciseUniformMinors(t *testing.T) {
	for n := 1; n <= 6; n++ {
		for k := 0; k <= n; k++ {
			u := matroid.Uniform(k, n)
			dk, ck := k, k-1
			if k == n {
				dk = n - 1
			}
			if k == 0 {
				ck = 0
			}
			if !Equal(Delete(u, 1), matroid.Uniform(dk, n-1)) || !Equal(Contract(u, 1), matroid.Uniform(ck, n-1)) {
				t.Fatalf("U_{%d,%d}", k, n)
			}
		}
	}
}

// exr:mdm-rank-two-f3: the columns (1,0), (0,1), (1,x), (1,y) over F_3 give U_{2,4} exactly for (x,y) = (1,2) and
// (2,1).
func TestExerciseRankTwoF3(t *testing.T) {
	var good [][2]int
	for x := range 3 {
		for y := range 3 {
			if Equal(flats.Vectors(3, [][]int{{1, 0}, {0, 1}, {1, x}, {1, y}}), matroid.Uniform(2, 4)) {
				good = append(good, [2]int{x, y})
			}
		}
	}
	if len(good) != 2 || good[0] != [2]int{1, 2} || good[1] != [2]int{2, 1} {
		t.Fatalf("got %v", good)
	}
}

// exr:mdm-binary-count: 1, 2, 4, 8, 16, 32 binary classes on 0..5 elements; the 6 classes on 5 elements that are not
// binary are 3 of rank 2 and 3 of rank 3, each with a minor U_{2,4}.
func TestExerciseBinaryCount(t *testing.T) {
	want := []int{1, 2, 4, 8, 16, 32}
	for n := range 6 {
		bin, rank := 0, map[int]int{}
		for _, m := range flats.Classes(n) {
			if Represent(m, 2) != nil {
				bin++
			} else {
				rank[m.Rank()]++
				if !HasU24(m) {
					t.Fatal("no U_{2,4} minor")
				}
			}
		}
		if bin != want[n] || (n == 5 && (len(rank) != 2 || rank[2] != 3 || rank[3] != 3)) {
			t.Fatalf("n = %d: %d binary, others by rank %v", n, bin, rank)
		}
	}
}

// exr:mdm-ingleton-graph: for the four edges of a 4-cycle both sides are 10; for the four elements of U_{2,4} the
// sides are 8 and 10.
func TestExerciseIngleton(t *testing.T) {
	c4 := matroid.Graphic(4, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}})
	if l, r := Ingleton(c4, 1, 2, 4, 8); l != 10 || r != 10 {
		t.Fatalf("C_4: %d %d", l, r)
	}
	if l, r := Ingleton(matroid.Uniform(2, 4), 1, 2, 4, 8); l != 8 || r != 10 {
		t.Fatalf("U_{2,4}: %d %d", l, r)
	}
}

// exr:mdm-sum-flats: the number of flats of M_1 + M_2 is the product of the numbers of flats.
func TestExerciseSumFlats(t *testing.T) {
	ms := classes(3)
	for _, a := range ms {
		for _, b := range ms {
			if len(flats.Of(Sum(a, b)).Sets) != len(flats.Of(a).Sets)*len(flats.Of(b).Sets) {
				t.Fatal("flats of a sum")
			}
		}
	}
}

// exr:mdm-mod-p: the columns of def:mtd-fano give F_7^- over F_p for p = 3, 5, 7, 11, 101 and F_7 for p = 2.
func TestExerciseModP(t *testing.T) {
	for _, p := range []int{3, 5, 7, 11} {
		if !Equal(flats.Vectors(p, fanoCols), nonFano()) {
			t.Fatalf("p = %d", p)
		}
	}
	if Equal(fano(), nonFano()) {
		t.Fatal("p = 2")
	}
}

// exr:mdm-wheel: for n = 3, 4, 5, M(W_n) is isomorphic to its dual and connected, and each element lies in a
// circuit with 3 elements and in a cocircuit with 3 elements.
func TestExerciseWheel(t *testing.T) {
	for n := 3; n <= 5; n++ {
		m := matroid.Graphic(n+1, Wheel(n))
		if Iso(m, Dual(m)) == nil || !Connected(m) {
			t.Fatalf("W_%d", n)
		}
		for e := range m.N {
			in3 := func(list []Set) bool {
				for _, c := range list {
					if c.Len() == 3 && c&(1<<uint(e)) != 0 {
						return true
					}
				}
				return false
			}
			if !in3(m.Circuits()) || !in3(Dual(m).Circuits()) {
				t.Fatalf("W_%d element %d", n, e)
			}
		}
	}
}

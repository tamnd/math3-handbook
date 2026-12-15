package lgv

import (
	"math/big"
	"math/rand"
	"testing"
)

func ints(rows [][]int64) [][]*big.Int {
	m := make([][]*big.Int, len(rows))
	for i, r := range rows {
		for _, x := range r {
			m[i] = append(m[i], big.NewInt(x))
		}
	}
	return m
}

// The graph of fig:lgv-path-matrix: sources 0, 1, 2, inner vertices 3, 4 and
// sinks 5, 6, 7. Its path matrix is ((2, 1, 0), (2, 3, 1), (0, 1, 2)), with
// the determinant 6, and the families that do not meet have the weights 4
// and 2.
func TestFigureGraph(t *testing.T) {
	w := func(x int64) *big.Int { return big.NewInt(x) }
	edges := []Edge{{0, 5, w(1)}, {0, 3, w(1)}, {1, 3, w(2)}, {1, 4, w(1)}, {2, 4, w(1)}, {2, 7, w(1)},
		{3, 5, w(1)}, {3, 6, w(1)}, {4, 6, w(1)}, {4, 7, w(1)}}
	src, snk := []int{0, 1, 2}, []int{5, 6, 7}
	m := PathMatrix(8, edges, src, snk)
	want := ints([][]int64{{2, 1, 0}, {2, 3, 1}, {0, 1, 2}})
	for i := range m {
		for j := range m[i] {
			if m[i][j].Cmp(want[i][j]) != 0 {
				t.Fatalf("entry (%d, %d) is %v, not %v", i, j, m[i][j], want[i][j])
			}
		}
	}
	if d, f := Det(m), SignedFamilies(8, edges, src, snk); d.Int64() != 6 || f.Int64() != 6 {
		t.Fatalf("det %v and families %v, not 6", d, f)
	}
}

func TestDet(t *testing.T) {
	cases := []struct {
		m [][]int64
		d int64
	}{
		{[][]int64{}, 1},
		{[][]int64{{0, 1}, {1, 0}}, -1},
		{[][]int64{{0, 0, 1}, {0, 1, 0}, {1, 0, 0}}, -1},
		{[][]int64{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 0},
		{[][]int64{{2, -1, 0, 0}, {-1, 2, -1, 0}, {0, -1, 2, -1}, {0, 0, -1, 2}}, 5},
		{[][]int64{{0, 2, 1}, {3, 0, 4}, {5, 6, 0}}, 2*20 + 1*18 - 0},
	}
	for _, c := range cases {
		if d := Det(ints(c.m)); d.Int64() != c.d {
			t.Errorf("det %v = %v, not %d", c.m, d, c.d)
		}
	}
}

// thm:lgv-lemma on grids with random sources and sinks, also with random
// weights: the determinant of the path matrix is the signed sum over the
// families that do not meet.
func TestLemmaOnGrids(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		w, h := 1+r.Intn(3), 1+r.Intn(3)
		n, edges := Grid(w, h)
		if trial%2 == 1 {
			for i := range edges {
				edges[i].W = big.NewInt(int64(1 + r.Intn(3)))
			}
		}
		k := 1 + r.Intn(3)
		if 2*k > n {
			continue
		}
		perm := r.Perm(n)
		src, snk := perm[:k], perm[k:2*k]
		d := Det(PathMatrix(n, edges, src, snk))
		if f := SignedFamilies(n, edges, src, snk); d.Cmp(f) != 0 {
			t.Fatalf("grid %dx%d, sources %v, sinks %v: det %v, families %v", w, h, src, snk, d, f)
		}
	}
}

// prop:lgv-log-concave-binomial: C(n, k)^2 - C(n, k-1) C(n, k+1) is the number
// of pairs of paths that do not meet, and it is positive.
func TestTwoPaths(t *testing.T) {
	for n := 1; n <= 7; n++ {
		for k := 0; k <= n; k++ {
			// A1 = (0, 1), A2 = (1, 0), B1 = (k, n-k+1), B2 = (k+1, n-k) in a grid
			w, h := k+1, n-k+1
			at := func(x, y int) int { return y*(w+1) + x }
			gn, edges := Grid(w, h)
			src := []int{at(0, 1), at(1, 0)}
			snk := []int{at(k, n-k+1), at(k+1, n-k)}
			f := SignedFamilies(gn, edges, src, snk)
			d := new(big.Int).Mul(Binom(n, k), Binom(n, k))
			d.Sub(d, new(big.Int).Mul(Binom(n, k-1), Binom(n, k+1)))
			if f.Cmp(d) != 0 || d.Sign() <= 0 {
				t.Fatalf("n=%d k=%d: families %v, formula %v", n, k, f, d)
			}
		}
	}
}

// thm:lgv-macmahon-box: the count of plane partitions, the determinant and
// MacMahon's product agree for a, b, c <= 5.
func TestBox(t *testing.T) {
	for a := 1; a <= 5; a++ {
		for b := 1; b <= 5; b++ {
			for c := 1; c <= 5; c++ {
				pp := PlanePartitions(a, b, c)
				d := Det(BoxMatrix(a, b, c))
				m := MacMahon(a, b, c)
				if pp.Cmp(d) != 0 || !m.IsInt() || m.Num().Cmp(pp) != 0 {
					t.Fatalf("a=%d b=%d c=%d: count %v, det %v, product %v", a, b, c, pp, d, m)
				}
			}
		}
	}
	if PlanePartitions(2, 3, 2).Int64() != 50 || PlanePartitions(3, 3, 3).Int64() != 980 {
		t.Fatal("PP(2,3,2) = 50 and PP(3,3,3) = 980")
	}
}

// The families of paths of the box: on a grid, the families from
// A_i = (i, -i) to B_i = (i + b, c - i) that do not meet are as many as the
// plane partitions.
func TestBoxFamilies(t *testing.T) {
	for a := 1; a <= 3; a++ {
		for b := 1; b <= 3; b++ {
			for c := 1; c <= 3; c++ {
				w, h := a+b, a+c // shift y by a so that all points are in the grid
				at := func(x, y int) int { return (y+a)*(w+1) + x }
				n, edges := Grid(w, h)
				var src, snk []int
				for i := 1; i <= a; i++ {
					src = append(src, at(i, -i))
					snk = append(snk, at(i+b, c-i))
				}
				f := SignedFamilies(n, edges, src, snk)
				if pp := PlanePartitions(a, b, c); f.Cmp(pp) != 0 {
					t.Fatalf("a=%d b=%d c=%d: families %v, plane partitions %v", a, b, c, f, pp)
				}
			}
		}
	}
}

// thm:lgv-catalan-hankel and the Motzkin numbers: det(C_{i+j}) = det(C_{i+j+1})
// = 1, det(C_{i+j+2}) = n + 1, det(M_{i+j}) = 1, and det(M_{i+j+1}) runs
// through 1, 0, -1, -1, 0, 1 with period 6.
func TestHankel(t *testing.T) {
	c, m := Catalan(30), Motzkin(30)
	period := []int64{1, 0, -1, -1, 0, 1}
	for n := 1; n <= 12; n++ {
		if Det(Hankel(c, n, 0)).Int64() != 1 || Det(Hankel(c, n, 1)).Int64() != 1 {
			t.Fatalf("Catalan Hankel determinant of order %d is not 1", n)
		}
		if Det(Hankel(c, n, 2)).Int64() != int64(n+1) {
			t.Fatalf("det(C_{i+j+2}) of order %d is not %d", n, n+1)
		}
		if Det(Hankel(m, n, 0)).Int64() != 1 || Det(Hankel(m, n, 1)).Int64() != period[(n-1)%6] {
			t.Fatalf("Motzkin Hankel determinants of order %d", n)
		}
	}
}

// thm:lgv-tableau-count against a direct count, and the hook content formula
// n(n^2 - 1)/3 for the shape (2, 1).
func TestTableaux(t *testing.T) {
	shapes := [][]int{{1}, {2}, {1, 1}, {2, 1}, {3, 1}, {2, 2}, {3, 2, 1}, {2, 2, 2}, {4, 2}, {3, 3, 1}}
	for _, lambda := range shapes {
		for n := 1; n <= 5; n++ {
			d := Det(TableauMatrix(lambda, n))
			if want := CountTableaux(lambda, n); d.Int64() != int64(want) {
				t.Fatalf("shape %v, n=%d: det %v, count %d", lambda, n, d, want)
			}
		}
	}
	for n := 1; n <= 8; n++ {
		if got := CountTableaux([]int{2, 1}, n); got != n*(n*n-1)/3 {
			t.Fatalf("shape (2, 1), n=%d: %d", n, got)
		}
	}
}

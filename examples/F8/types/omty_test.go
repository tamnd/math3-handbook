package types

import (
	"math/big"
	"testing"
)

func check(t *testing.T, name string, pieces func(int) *big.Int, want []int64) {
	t.Helper()
	for i, w := range want {
		n := i + 1
		if got := CountTypes(n, pieces); got.Cmp(big.NewInt(w)) != 0 {
			t.Errorf("%s: %d-types = %v, want %d", name, n, got, w)
		}
	}
}

func TestStirling(t *testing.T) {
	want := [][]int64{{1}, {0, 1}, {0, 1, 1}, {0, 1, 3, 1}, {0, 1, 7, 6, 1}, {0, 1, 15, 25, 10, 1}}
	for n, row := range want {
		for k, w := range row {
			if got := Stirling(n, k); got.Cmp(big.NewInt(w)) != 0 {
				t.Errorf("S(%d, %d) = %v, want %d", n, k, got, w)
			}
		}
	}
}

func TestOrders(t *testing.T) {
	check(t, "dense order", Orders, []int64{1, 3, 13, 75, 541, 4683})
}

func TestSets(t *testing.T) {
	check(t, "infinite set", Sets, []int64{1, 2, 5, 15, 52})
}

func TestRandomGraph(t *testing.T) {
	check(t, "random graph", Graphs, []int64{1, 3, 15, 127, 1895})
}

func TestTriangleFree(t *testing.T) {
	for k, w := range []int64{1, 2, 7, 41, 388, 5789} {
		if got := TriangleFree(k + 1); got.Cmp(big.NewInt(w)) != 0 {
			t.Errorf("triangle-free graphs on %d points = %v, want %d", k+1, got, w)
		}
	}
	check(t, "triangle-free graph", TriangleFree, []int64{1, 3, 14, 98, 1004, 14967})
}

func TestVectorSpaces(t *testing.T) {
	cases := []struct {
		q    int
		want []int64
	}{
		{2, []int64{2, 5, 16, 67, 374}},
		{3, []int64{2, 6, 28, 212, 2664}},
	}
	for _, c := range cases {
		pieces := func(k int) *big.Int { return DistinctSubspaces(c.q, k) }
		check(t, "vector space", pieces, c.want)
		for i, w := range c.want {
			n := i + 1
			if got := Galois(c.q, n); got.Cmp(big.NewInt(w)) != 0 {
				t.Errorf("Galois(%d, %d) = %v, want %d", c.q, n, got, w)
			}
			if got := AllSubspaces(c.q, n); got.Cmp(big.NewInt(w)) != 0 {
				t.Errorf("subspaces of F_%d^%d = %v, want %d", c.q, n, got, w)
			}
		}
	}
}

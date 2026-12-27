package matchpoly

import (
	"math/big"
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/C7/flows"
	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func cost(c []int64, x []*big.Rat) *big.Rat { return polyhedra.Dot(polyhedra.Vec(c...), x) }

func TestPrint(t *testing.T) {
	for _, n := range []int{20, 40, 60, 80} {
		for seed := range uint64(5) {
			_, c := Points(n, seed)
			start := time.Now()
			rounds, p, err := Cheapest(Complete(n), c)
			if err != nil {
				t.Fatal(err)
			}
			for i, r := range rounds {
				t.Log(n, seed, i, r.Cost, r.Cuts, Halves(r.X), p, time.Since(start))
			}
		}
	}
}

func TestK4K6(t *testing.T) {
	for _, n := range []int{4, 6} {
		p := Complete(n).PerfectMatchings()
		t.Log(n, len(p), polyhedra.Dim(p))
		for _, c := range Complete(n).Candidates(p) {
			t.Log(c)
		}
	}
	p := Prism().PerfectMatchings()
	t.Log(len(p), polyhedra.Dim(p))
	tree, _ := flows.CutTree(6, Example())
	T := []bool{true, true, true, true, true, true}
	for _, s := range Splits(6, tree, T) {
		t.Log(s)
	}
	t.Log(Isolated(Complete(4), 12))
	s, a, b := Hexagon()
	if !reflect.DeepEqual(s, Mul(a, b)) {
		t.Fatal("hexagon")
	}
	_ = rand.New
	_ = slices.Sort[[]int]
	_ = rat
	_ = cost
}

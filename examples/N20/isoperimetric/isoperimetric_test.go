package isoperimetric

import (
	"math"
	"testing"
)

func TestScratch(t *testing.T) {
	l := []Point{{0, 0}, {3, 0}, {3, 1}, {1, 1}, {1, 3}, {0, 3}}
	for seed := 1; seed < 6; seed++ {
		per, q := Random(l, seed, 10)
		t.Log(seed, per, len(q), Area(q), 2*math.Sqrt(math.Pi*5))
	}
	for _, k := range []int{3, 4, 5, 6, 8, 12, 24} {
		p := Regular(k, 1)
		t.Log(k, Area(p), First(p, 1./32), First(p, 1./64), First(p, 1./128))
	}
	q := Steiner([]Point{{0, 0}, {1, 0}, {0, 1}})
	t.Log(q, Perimeter(q))
}

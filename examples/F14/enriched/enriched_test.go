package enriched

import (
	"math"
	"math/rand/v2"
	"reflect"
	"testing"
)

var inf = math.Inf(1)

// The town of the chapter, with the points a, b, c, d.
var town = [][]float64{{0, 2, 7, inf}, {inf, 0, 3, inf}, {9, inf, 0, 1}, {5, inf, inf, 0}}

func table(p []float64, d func(x, y float64) float64) [][]float64 {
	t := make([][]float64, len(p))
	for i, x := range p {
		for _, y := range p {
			t[i] = append(t[i], d(x, y))
		}
	}
	return t
}

func dist(x, y float64) float64   { return math.Abs(x - y) }
func oneWay(x, y float64) float64 { return max(y-x, 0) }

func TestTown(t *testing.T) {
	want := [][]float64{{0, 2, 5, 6}, {9, 0, 3, 4}, {6, 8, 0, 1}, {5, 7, 10, 0}}
	got := Closure(town)
	if !reflect.DeepEqual(got, want) {
		t.Errorf("best trips %v, want %v", got, want)
	}
	if !IsSpace(got) || IsSpace(town) {
		t.Error("the closure is a Lawvere metric space and the table of the streets is not")
	}
	if !reflect.DeepEqual(Closure(got), got) {
		t.Error("the closure of a Lawvere metric space changes it")
	}
}

func TestFourFriends(t *testing.T) {
	d := table([]float64{0, 1, 4, 6}, dist)
	terms, sup := Yoneda(d, 1, 3)
	if want := []float64{5, 5, 0, 0}; sup != 5 || !reflect.DeepEqual(terms, want) {
		t.Errorf("from 1 to 6: terms %v, supremum %v", terms, sup)
	}
	terms, sup = Yoneda(d, 3, 1)
	if want := []float64{0, 0, 1, 5}; sup != 5 || !reflect.DeepEqual(terms, want) {
		t.Errorf("from 6 to 1: terms %v, supremum %v", terms, sup)
	}
}

// Random streets, some of them missing: the formula holds with infinite and
// one-way distances.
func TestYonedaRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(14, 7))
	for range 300 {
		w := make([][]float64, 6)
		for x := range w {
			for range w {
				l := inf
				if r.IntN(3) == 0 {
					l = float64(r.IntN(20))
				}
				w[x] = append(w[x], l)
			}
		}
		d := Closure(w)
		for x := range d {
			for y := range d {
				if _, sup := Yoneda(d, x, y); sup != d[x][y] {
					t.Fatalf("d = %v: supremum %v for the points %d and %d", d, sup, x, y)
				}
			}
		}
	}
}

func TestGapAtRootTwo(t *testing.T) {
	const rounding = 1e-12
	points := []float64{1, 1.5, 1.4, 1.42, 1.41}
	at := func(d func(x, y float64) float64, p float64) (fail, unit float64) {
		var f, g []float64
		for _, x := range points {
			f, g = append(f, d(x, p)), append(g, d(p, x))
		}
		return Pair(table(points, d), f, g)
	}
	if fail, unit := at(dist, math.Sqrt2); fail > rounding || unit < 0.008 || unit > 0.009 {
		t.Errorf("gap: a rule fails by %v, minimum %v", fail, unit)
	}
	if fail, unit := at(oneWay, math.Sqrt2); fail > rounding || unit < 0.004 || unit > 0.005 {
		t.Errorf("gap on the one-way line: a rule fails by %v, minimum %v", fail, unit)
	}
	if fail, unit := at(dist, 1.4); fail > rounding || unit != 0 {
		t.Errorf("pair of the point 1.4: a rule fails by %v, minimum %v", fail, unit)
	}
	// Half of the distance to 1 is no pair: from 1 to 1.5 the third rule fails.
	half := []float64{0, 0.25, 0.2, 0.21, 0.205}
	if fail, unit := Pair(table(points, dist), half, half); unit != 0 || math.Abs(fail-0.25) > rounding {
		t.Errorf("half the distance: a rule fails by %v, minimum %v", fail, unit)
	}
}

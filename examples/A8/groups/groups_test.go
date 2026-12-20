package groups

import (
	"reflect"
	"testing"
)

// The orders and the classes printed on the page "The groups of this book": each class as (order of its
// elements, size).
var want = map[string]struct {
	order   int
	classes []Class
}{
	"C6":      {6, []Class{{1, 1}, {2, 1}, {3, 1}, {3, 1}, {6, 1}, {6, 1}}},
	"S3":      {6, []Class{{1, 1}, {2, 3}, {3, 2}}},
	"D4":      {8, []Class{{1, 1}, {2, 1}, {2, 2}, {2, 2}, {4, 2}}},
	"Q8":      {8, []Class{{1, 1}, {2, 1}, {4, 2}, {4, 2}, {4, 2}}},
	"A4":      {12, []Class{{1, 1}, {2, 3}, {3, 4}, {3, 4}}},
	"S4":      {24, []Class{{1, 1}, {2, 3}, {2, 6}, {3, 8}, {4, 6}}},
	"A5":      {60, []Class{{1, 1}, {2, 15}, {3, 20}, {5, 12}, {5, 12}}},
	"S5":      {120, []Class{{1, 1}, {2, 10}, {2, 15}, {3, 20}, {4, 30}, {5, 24}, {6, 20}}},
	"F20":     {20, []Class{{1, 1}, {2, 5}, {4, 5}, {4, 5}, {5, 4}}},
	"SL2(F3)": {24, []Class{{1, 1}, {2, 1}, {3, 4}, {3, 4}, {4, 6}, {6, 4}, {6, 4}}},
	"GL2(F3)": {48, []Class{{1, 1}, {2, 1}, {2, 12}, {3, 8}, {4, 6}, {6, 8}, {8, 6}, {8, 6}}},
}

func TestBook(t *testing.T) {
	book := Book()
	if len(book) != len(want) {
		t.Fatalf("%d groups, want %d", len(book), len(want))
	}
	for _, g := range book {
		G := Generate(g.Gens...)
		w, ok := want[g.Name]
		if !ok {
			t.Fatalf("%s: not on the page", g.Name)
		}
		if len(G) != w.order {
			t.Errorf("%s: order %d, want %d", g.Name, len(G), w.order)
		}
		cs := Classes(G)
		if !reflect.DeepEqual(cs, w.classes) {
			t.Errorf("%s: classes %v, want %v", g.Name, cs, w.classes)
		}
		// The class equation: the sizes add up to the order, and each size divides the order.
		sum := 0
		for _, c := range cs {
			sum += c.Size
			if len(G)%c.Size != 0 {
				t.Errorf("%s: a class of size %d does not divide %d", g.Name, c.Size, len(G))
			}
		}
		if sum != len(G) {
			t.Errorf("%s: class sizes add up to %d, want %d", g.Name, sum, len(G))
		}
	}
}

// The Sylow 2-subgroup of SL2(F3) is Q8: the two generators of Q8 have determinant 1.
func TestQ8InSL2(t *testing.T) {
	sl := map[string]bool{}
	for _, x := range Generate(Book()[9].Gens...) {
		sl[key(x)] = true
	}
	for _, x := range Generate(Book()[3].Gens...) {
		if !sl[key(x)] {
			t.Errorf("an element of Q8 is not in SL2(F3)")
		}
	}
}

// The center of SL2(F3) is {1, -1}: two classes of size 1.
func TestCenterSL2(t *testing.T) {
	G := Generate(Book()[9].Gens...)
	n := 0
	for _, c := range Classes(G) {
		if c.Size == 1 {
			n++
		}
	}
	if n != 2 {
		t.Errorf("center of SL2(F3) has %d elements, want 2", n)
	}
}

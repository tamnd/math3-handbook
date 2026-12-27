package randomgraph

import (
	"slices"
	"testing"
)

func TestDigitsEdges(t *testing.T) {
	var got [][2]int
	for i := range 8 {
		for j := i + 1; j < 8; j++ {
			if DigitsAdj(i, j) {
				got = append(got, [2]int{i, j})
			}
		}
	}
	want := [][2]int{{0, 1}, {0, 3}, {0, 5}, {0, 7}, {1, 2}, {1, 3}, {1, 6}, {1, 7},
		{2, 4}, {2, 5}, {2, 6}, {2, 7}}
	if !slices.Equal(got, want) {
		t.Fatalf("edges %v", got)
	}
	var n5, n6 []int
	for w := range 8 {
		if DigitsAdj(5, w) {
			n5 = append(n5, w)
		}
		if DigitsAdj(6, w) {
			n6 = append(n6, w)
		}
	}
	if !slices.Equal(n5, []int{0, 2}) || !slices.Equal(n6, []int{1, 2}) {
		t.Fatalf("neighbors %v %v", n5, n6)
	}
}

func TestWitnesses(t *testing.T) {
	cases := []struct {
		U, V        []int
		least, form int
	}{
		{[]int{0, 1}, []int{2}, 3, 11},
		{[]int{0, 1, 3}, []int{2}, 11, 27},
		{[]int{1, 2}, []int{0, 3}, 6, 22},
		{[]int{3, 5}, []int{0, 1}, 40, 104},
		{[]int{2}, []int{0, 1}, 4, 12},
	}
	for _, c := range cases {
		z := Witness(DigitsAdj, 1<<20, c.U, c.V)
		if z != c.least {
			t.Errorf("least witness for %v %v: %d", c.U, c.V, z)
		}
		f := Formula(c.U, c.V)
		if f != c.form || !IsWitness(DigitsAdj, f, c.U, c.V) {
			t.Errorf("formula for %v %v: %d", c.U, c.V, f)
		}
	}
}

func TestBound(t *testing.T) {
	below1 := []int{5, 28, 111, 363}
	below01 := []int{13, 48, 153, 448}
	for m := 1; m <= 4; m++ {
		if n := FirstBelow(m, 1, 5000); n != below1[m-1] {
			t.Errorf("m=%d below 1 from %d", m, n)
		}
		if n := FirstBelow(m, 0.01, 5000); n != below01[m-1] {
			t.Errorf("m=%d below 0.01 from %d", m, n)
		}
	}
}

func TestPaley(t *testing.T) {
	want := map[int][3]bool{
		5: {true, false, false}, 9: {true, true, false}, 13: {true, true, false},
		17: {true, true, false}, 25: {true, true, false}, 29: {true, true, true},
		37: {true, true, true}, 41: {true, true, true}, 49: {true, true, true},
	}
	for q, w := range want {
		g, err := Paley(q)
		if err != nil {
			t.Fatal(err)
		}
		if Edges(g) != q*(q-1)/4 {
			t.Errorf("P%d has %d edges", q, Edges(g))
		}
		for m := 1; m <= 3; m++ {
			if HasExtension(g, m) != w[m-1] {
				t.Errorf("P%d, m=%d: %v", q, m, !w[m-1])
			}
		}
	}
	if _, err := Paley(7); err == nil {
		t.Error("P7 accepted")
	}
}

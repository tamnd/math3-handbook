package ramsey

import "testing"

func TestPartyProblem(t *testing.T) {
	col, ok := Search(5, 3, 3)
	if !ok || !IsGood(col, 3, 3) {
		t.Fatal("expected a coloring of K_5 with no monochromatic triangle")
	}
	if _, ok := Search(6, 3, 3); ok {
		t.Fatal("K_6 must have a monochromatic triangle")
	}
	if got := Count(5, 3, 3); got != 12 {
		t.Errorf("Count(5, 3, 3) = %d, want 12", got)
	}
	if got := Count(6, 3, 3); got != 0 {
		t.Errorf("Count(6, 3, 3) = %d, want 0", got)
	}
}

func TestPentagon(t *testing.T) {
	if !IsGood(Circulant(5, []int{1, 4}), 3, 3) {
		t.Error("the pentagon and the pentagram have a monochromatic triangle")
	}
}

func TestR34(t *testing.T) {
	col, ok := Search(8, 3, 4)
	if !ok || !IsGood(col, 3, 4) {
		t.Fatal("expected a coloring of K_8 with no red K_3 and no blue K_4")
	}
	if _, ok := Search(9, 3, 4); ok {
		t.Fatal("R(3, 4) = 9")
	}
	if !IsGood(Circulant(8, []int{1, 4, 7}), 3, 4) {
		t.Error("the coloring of exercise ram-r34 is not good")
	}
}

func TestR35(t *testing.T) {
	if !IsGood(Circulant(13, []int{1, 5, 8, 12}), 3, 5) {
		t.Error("the circulant coloring of K_13 is not good")
	}
	if testing.Short() {
		t.Skip("the search on K_13 takes about a minute")
	}
	col, ok := Search(13, 3, 5)
	if !ok || !IsGood(col, 3, 5) {
		t.Fatal("expected a coloring of K_13 with no red K_3 and no blue K_5")
	}
}

func TestPaley17(t *testing.T) {
	col := Paley(17)
	for i := range col {
		for j := range col {
			if col[i][j] != col[j][i] {
				t.Fatal("Paley(17) is not symmetric")
			}
		}
	}
	if !IsGood(col, 4, 4) {
		t.Error("Paley(17) has a monochromatic K_4")
	}
	if !HasMono(col, Red, 3) || !HasMono(col, Blue, 3) {
		t.Error("Paley(17) should have triangles of both colors")
	}
}

func TestSchur(t *testing.T) {
	cases := []struct {
		n, r int
		want bool
	}{
		{4, 2, true}, {5, 2, false}, {13, 3, true}, {14, 3, false},
	}
	for _, c := range cases {
		color, ok := Schur(c.n, c.r)
		if ok != c.want {
			t.Errorf("Schur(%d, %d) found = %v, want %v", c.n, c.r, ok, c.want)
			continue
		}
		if ok {
			classes := make([][]int, c.r)
			for x := 1; x <= c.n; x++ {
				classes[color[x-1]] = append(classes[color[x-1]], x)
			}
			for _, a := range classes {
				if !SumFree(a) {
					t.Errorf("Schur(%d, %d) gives the class %v, which is not sum-free", c.n, c.r, a)
				}
			}
		}
	}
	for _, a := range [][]int{{1, 4, 10, 13}, {2, 3, 11, 12}, {5, 6, 7, 8, 9}} {
		if !SumFree(a) {
			t.Errorf("%v is not sum-free", a)
		}
	}
	if SumFree([]int{2, 4}) {
		t.Error("{2, 4} is not sum-free, since 2 + 2 = 4")
	}
}

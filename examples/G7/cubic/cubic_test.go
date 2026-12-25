package cubic

import (
	"maps"
	"math/rand/v2"
	"testing"
)

func TestField(t *testing.T) {
	for _, f := range []Field{Four(), Prime(5), Prime(7)} {
		for a := range f.Q {
			for b := range f.Q {
				for c := range f.Q {
					if f.Mul[a][f.Add[b][c]] != f.Add[f.Mul[a][b]][f.Mul[a][c]] ||
						f.Mul[a][f.Mul[b][c]] != f.Mul[f.Mul[a][b]][c] {
						t.Fatalf("q = %d: the rules fail for %d, %d, %d", f.Q, a, b, c)
					}
				}
				if a != 0 && b != 0 && f.Mul[a][b] == 0 {
					t.Fatalf("q = %d: %d * %d = 0", f.Q, a, b)
				}
			}
		}
	}
}

func TestLines(t *testing.T) {
	for _, c := range []struct {
		name                   string
		f                      Field
		F                      Cubic
		lines, points, eckardt int
	}{
		{"Fermat", Four(), Fermat(), 27, 45, 45},
		{"Fermat", Prime(5), Fermat(), 3, 31, 0},
		{"Fermat", Prime(7), Fermat(), 27, 99, 18},
		{"Fermat", Prime(13), Fermat(), 27, 261, 18},
		{"Clebsch", Four(), Clebsch(Four()), 27, 45, 45},
		{"Clebsch", Prime(7), Clebsch(Prime(7)), 15, 85, 10},
		{"Clebsch", Prime(11), Clebsch(Prime(11)), 27, 199, 10},
		{"Cayley", Four(), Cayley(), 9, 29, 5},
		{"Cayley", Prime(5), Cayley(), 9, 41, 4},
		{"Cayley", Prime(7), Cayley(), 9, 71, 4},
	} {
		if n := len(Lines(c.f, c.F)); n != c.lines {
			t.Errorf("%s over F_%d: %d lines, want %d", c.name, c.f.Q, n, c.lines)
		}
		n := len(Points(c.f, c.F))
		if n != c.points {
			t.Errorf("%s over F_%d: %d points, want %d", c.name, c.f.Q, n, c.points)
		}
		if q := c.f.Q; c.lines == 27 && n != q*q+7*q+1 {
			t.Errorf("%s over F_%d: %d points against the formula", c.name, q, n)
		}
		if n := Eckardt(c.f, c.F); n != c.eckardt {
			t.Errorf("%s over F_%d: %d points on three lines, want %d", c.name, c.f.Q, n, c.eckardt)
		}
	}
	for q, f := range map[int]Field{4: Four(), 5: Prime(5), 7: Prime(7)} {
		if n := len(AllLines(f)); n != (q*q+1)*(q*q+q+1) {
			t.Errorf("%d lines over F_%d", n, q)
		}
	}
}

func TestConfiguration(t *testing.T) {
	lines := Classes()
	if len(lines) != 27 {
		t.Fatalf("%d classes", len(lines))
	}
	for i, x := range lines {
		meet := 0
		for j, y := range lines {
			if d := Dot(x, y); i == j && d != -1 || i != j && d != 0 && d != 1 {
				t.Fatalf("the product of %v and %v is %d", x, y, d)
			} else if d == 1 {
				meet++
			}
		}
		if meet != 10 {
			t.Errorf("%v meets %d lines", x, meet)
		}
	}
	for _, c := range []struct{ n, d, want int }{{2, 1, 135}, {2, 0, 216}, {3, 1, 45}, {4, 1, 0}, {6, 0, 72}, {7, 0, 0}} {
		if got := Families(lines, c.n, c.d); got != c.want {
			t.Errorf("%d sets of %d lines with product %d, want %d", got, c.n, c.d, c.want)
		}
	}
	if n := DoubleSixes(); n != 36 {
		t.Errorf("%d double-sixes, want 36", n)
	}
	if n := Group(); n != 51840 {
		t.Errorf("%d symmetries, want 51840", n)
	}
}

func TestSmooth(t *testing.T) {
	f := Prime(7)
	for _, c := range []struct {
		name string
		F    Cubic
		want bool
	}{
		{"Fermat", Fermat(), true},
		{"Clebsch", Clebsch(f), true},
		{"Cayley", Cayley(), false},
		{"xyz = w^3", Cubic{{1, 0, 1, 2}, {6, 3, 3, 3}}, false},
	} {
		if got := Smooth(f, c.F); got != c.want {
			t.Errorf("%s: smooth = %v", c.name, got)
		}
	}
	if Smooth(Prime(5), Clebsch(Prime(5))) {
		t.Error("the surface of Clebsch is smooth modulo 5")
	}
}

// The numbers of lines over F_7 of 1000 random smooth surfaces, as in the
// solution of the exercise. The seed is fixed.
func TestRandom(t *testing.T) {
	f, rng := Prime(7), rand.New(rand.NewPCG(7, 11))
	got, sum, singular := map[int]int{}, 0, 0
	for n := 0; n < 1000; {
		F := Random(f, rng)
		if !Smooth(f, F) {
			singular++
			continue
		}
		k := len(Lines(f, F))
		got[k]++
		sum += k
		n++
	}
	want := map[int]int{0: 447, 1: 318, 2: 109, 3: 87, 5: 35, 7: 1, 9: 3}
	if !maps.Equal(got, want) || sum != 1006 || singular != 221 {
		t.Errorf("%v, sum %d, %d not smooth", got, sum, singular)
	}
}

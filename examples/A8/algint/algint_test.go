package algint

import (
	"math/big"
	"slices"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
	"github.com/tamnd/math3-handbook/examples/A8/chartab"
	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

func book(name string) characters.Classes {
	for _, b := range groups.Book() {
		if b.Name == name {
			return characters.ClassesOf(fingroup.Closure(b.Gens...))
		}
	}
	panic(name)
}

// cycleType is the cycle type of p on the points 0, ..., n-1.
func cycleType(p groups.Perm, n int) string {
	seen := make([]bool, n)
	var t []int
	for i := range n {
		l := 0
		for j := i; !seen[j]; j = p[j] {
			seen[j], l = true, l+1
		}
		if l > 0 {
			t = append(t, l)
		}
	}
	sort.Sort(sort.Reverse(sort.IntSlice(t)))
	s := ""
	for _, x := range t {
		s += string(rune('0' + x))
	}
	return s
}

// setup builds the table of a group of the book and its central characters, with the class of each cycle type.
func setup(t *testing.T, name string) (characters.Classes, [][]characters.Cyc, [][]characters.Cyc, map[string][]int) {
	cl := book(name)
	T, err := chartab.Table(cl)
	if err != nil {
		t.Fatal(err)
	}
	if err := chartab.Check(cl, T); err != nil {
		t.Fatal(err)
	}
	omega, err := Central(cl, T)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	types := map[string][]int{}
	for k, x := range cl.Rep {
		s := cycleType(cl.G.Elems[x], len(cl.G.Elems[x]))
		types[s] = append(types[s], k)
	}
	return cl, T, omega, types
}

// elemOrder is the order of the element x of the group of cl.
func elemOrder(cl characters.Classes, x int) int {
	n, y := 1, x
	for y != 0 {
		y = cl.G.Table[y][x]
		n++
	}
	return n
}

func integer(t *testing.T, a characters.Cyc) int64 {
	r, ok := a.Rational()
	if !ok || !r.IsInt() {
		t.Fatalf("%v is not an integer", a.C)
	}
	return r.Num().Int64()
}

// big cells are the cells with degree and class size both larger than 1.
func bigCells(t *testing.T, cl characters.Classes, T [][]characters.Cyc) []Cell {
	cells, err := ClassLemma(cl, T)
	if err != nil {
		t.Fatal(err)
	}
	var out []Cell
	for _, c := range cells {
		if integer(t, T[c.Row][0]) > 1 && cl.Size[c.Class] > 1 {
			out = append(out, c)
		}
	}
	return out
}

func TestAverage(t *testing.T) {
	// a = (1 + z)/2 in Q(z), z a primitive fifth root of 1. Its companions are the roots of Phi_5(2x - 1)/16.
	a := characters.Int(5, 1).Add(characters.Zeta(5, 1)).Scale(big.NewRat(1, 2))
	p, err := CompanionPoly(a)
	if err != nil {
		t.Fatal(err)
	}
	want := []*big.Rat{big.NewRat(1, 16), big.NewRat(-1, 4), big.NewRat(1, 1), big.NewRat(-3, 2), big.NewRat(1, 1)}
	for i := range want {
		if p[i].Cmp(want[i]) != 0 {
			t.Errorf("coefficient %d is %v, want %v", i, p[i], want[i])
		}
	}
	if ok, _ := Integral(a); ok {
		t.Error("(1 + z)/2 passed as an algebraic integer")
	}
}

func TestS4(t *testing.T) {
	cl, T, omega, types := setup(t, "S4")
	cols := []int{types["1111"][0], types["211"][0], types["22"][0], types["31"][0], types["4"][0]}
	var got []string
	for _, row := range omega {
		s := ""
		for _, c := range cols {
			s += big.NewInt(integer(t, row[c])).String() + ","
		}
		got = append(got, s)
	}
	sort.Strings(got)
	want := []string{"1,-2,-1,0,2,", "1,-6,3,8,-6,", "1,0,3,-4,0,", "1,2,-1,0,-2,", "1,6,3,8,6,"}
	if !slices.Equal(got, want) {
		t.Errorf("central characters of S4: %v", got)
	}
	cells := bigCells(t, cl, T)
	if len(cells) != 3 {
		t.Fatalf("S4 has %d cells, want 3", len(cells))
	}
	for _, c := range cells {
		deg := integer(t, T[c.Row][0])
		if deg == 2 && (c.Zero || c.Class != types["22"][0]) {
			t.Errorf("degree 2: %+v", c)
		}
		if deg == 3 && (!c.Zero || c.Class != types["31"][0]) {
			t.Errorf("degree 3: %+v", c)
		}
	}
}

func TestA5(t *testing.T) {
	cl, T, omega, types := setup(t, "A5")
	// The two cells of Section 7.4: degree 3 on the class of 20 elements, degree 5 on the classes of 12.
	cells := bigCells(t, cl, T)
	if len(cells) != 5 {
		t.Errorf("A5 has %d cells, want 5", len(cells))
	}
	found3, found5 := 0, 0
	for _, c := range cells {
		if !c.Zero {
			t.Errorf("A5 cell %+v is not 0", c)
		}
		deg := integer(t, T[c.Row][0])
		if deg == 3 && c.Class == types["311"][0] && cl.Size[c.Class] == 20 {
			found3++
		}
		if deg == 5 && slices.Contains(types["5"], c.Class) && cl.Size[c.Class] == 12 {
			found5++
		}
	}
	if found3 != 2 || found5 != 2 {
		t.Errorf("A5: %d cells of degree 3 on the class of 20, %d of degree 5 on the classes of 12", found3, found5)
	}
	// The central character of degree 3 at a 5-cycle is 4 phi = 2 + 2 sqrt 5, a root of x^2 - 4x - 16.
	for n, chi := range T {
		if integer(t, chi[0]) != 3 {
			continue
		}
		for _, k := range types["5"] {
			w := omega[n][k]
			v := w.Mul(w).Sub(w.Scale(big.NewRat(4, 1))).Sub(characters.Int(w.M, 16))
			if !characters.Equal(v, characters.Int(w.M, 0)) {
				t.Errorf("omega = %v is not a root of x^2 - 4x - 16", w.C)
			}
		}
	}
}

func TestS5(t *testing.T) {
	cl, T, omega, types := setup(t, "S5")
	for _, row := range omega {
		for _, w := range row {
			integer(t, w)
		}
	}
	cells := bigCells(t, cl, T)
	if len(cells) != 4 {
		t.Errorf("S5 has %d cells, want 4", len(cells))
	}
	for _, c := range cells {
		deg := integer(t, T[c.Row][0])
		ok := (deg == 4 && c.Class == types["221"][0]) || (deg == 5 && c.Class == types["5"][0])
		if !ok || !c.Zero {
			t.Errorf("S5 cell %+v of degree %d", c, deg)
		}
	}
}

func TestGL2F3(t *testing.T) {
	cl, T, omega, _ := setup(t, "GL2(F3)")
	cells := bigCells(t, cl, T)
	if len(cells) != 4 {
		t.Errorf("GL2(F3) has %d cells, want 4", len(cells))
	}
	for _, c := range cells {
		if integer(t, T[c.Row][0]) != 3 || cl.Size[c.Class] != 8 || !c.Zero {
			t.Errorf("GL2(F3) cell %+v", c)
		}
	}
	// At an element of order 8 the faithful characters of degree 2 give omega = 6 chi(g)/2 = 3 i sqrt 2 or its
	// conjugate, with square -18.
	count := 0
	for n, chi := range T {
		for k, x := range cl.Rep {
			if integer(t, chi[0]) != 2 || elemOrder(cl, x) != 8 {
				continue
			}
			w := omega[n][k]
			if r, ok := w.Rational(); ok {
				if r.Sign() != 0 {
					t.Errorf("omega %v at order 8", r)
				}
				continue
			}
			if !characters.Equal(w.Mul(w), characters.Int(w.M, -18)) {
				t.Errorf("omega^2 = %v, want -18", w.Mul(w).C)
			}
			count++
		}
	}
	if count != 4 {
		t.Errorf("%d values 3 i sqrt 2 at order 8, want 4", count)
	}
}

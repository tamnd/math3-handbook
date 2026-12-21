package chartab

import (
	"math/big"
	"slices"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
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

func table(t *testing.T, name string, cl characters.Classes) [][]characters.Cyc {
	T, err := Table(cl)
	if err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	if err := Check(cl, T); err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	return T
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

// ints is T as integers, with the columns in the order cols; it fails when a value is not an integer.
func ints(t *testing.T, T [][]characters.Cyc, cols []int) [][]int64 {
	var out [][]int64
	for _, chi := range T {
		var row []int64
		for _, c := range cols {
			q, ok := chi[c].Rational()
			if !ok || !q.IsInt() {
				t.Fatalf("the value %v is not an integer", chi[c].C)
			}
			row = append(row, q.Num().Int64())
		}
		out = append(out, row)
	}
	return out
}

func sameRows(a, b [][]int64) bool {
	key := func(rows [][]int64) []string {
		var ks []string
		for _, r := range rows {
			ks = append(ks, fmtRow(r))
		}
		sort.Strings(ks)
		return ks
	}
	return slices.Equal(key(a), key(b))
}

func fmtRow(r []int64) string {
	s := ""
	for _, x := range r {
		s += big.NewInt(x).String() + ","
	}
	return s
}

func TestS3ClassMatrix(t *testing.T) {
	cl := book("S3")
	byType := map[string]int{}
	for k, x := range cl.Rep {
		byType[cycleType(cl.G.Elems[x], 3)] = k
	}
	basis := []int{byType["111"], byType["21"], byType["3"]}
	a := Constants(cl)
	want := [][]int64{{0, 1, 0}, {3, 0, 3}, {0, 2, 0}}
	for j := range 3 {
		for k := range 3 {
			if got := a[basis[1]][basis[j]][basis[k]]; got != want[j][k] {
				t.Errorf("M[%d][%d] = %d, want %d", j, k, got, want[j][k])
			}
		}
	}
	if p := Prime(Exponent(cl), 6); p != 7 {
		t.Errorf("the prime for S3 is %d, not 7", p)
	}
	T := table(t, "S3", cl)
	if got := ints(t, T, basis); !sameRows(got, [][]int64{{1, 1, 1}, {1, -1, 1}, {2, 0, -1}}) {
		t.Errorf("S3 table %v", got)
	}
}

func TestS4(t *testing.T) {
	cl := book("S4")
	types := []string{"1111", "211", "22", "31", "4"}
	cols := make([]int, 5)
	for k, x := range cl.Rep {
		cols[slices.Index(types, cycleType(cl.G.Elems[x], 4))] = k
	}
	T := table(t, "S4", cl)
	want := [][]int64{
		{1, 1, 1, 1, 1},
		{1, -1, 1, 1, -1},
		{2, 0, 2, -1, 0},
		{3, 1, -1, 0, -1},
		{3, -1, -1, 0, 1},
	}
	got := ints(t, T, cols)
	if !sameRows(got, want) {
		t.Errorf("S4 table %v", got)
	}
	// The centralizer orders are the sums of the squares down the columns: 24, 4, 8, 3, 4.
	for c, w := range []int64{24, 4, 8, 3, 4} {
		s := int64(0)
		for _, row := range got {
			s += row[c] * row[c]
		}
		if s != w {
			t.Errorf("column %d: sum of squares %d, want %d", c, s, w)
		}
	}
	// The class matrix of the transpositions has the eigenvalues 6 chi((12))/chi(1): 6, -6, 0, 2, -2, all distinct,
	// and the central characters are its eigenvectors.
	a := Constants(cl)
	tr := cols[1]
	var eig []string
	for _, row := range got {
		lambda := big.NewRat(6*row[1], row[0])
		w := make([]*big.Rat, 5)
		for i, c := range cols {
			w[c] = big.NewRat(int64(cl.Size[c])*row[i], row[0])
		}
		for j := range 5 {
			s := new(big.Rat)
			for k := range 5 {
				s.Add(s, new(big.Rat).Mul(big.NewRat(a[tr][j][k], 1), w[k]))
			}
			if s.Cmp(new(big.Rat).Mul(lambda, w[j])) != 0 {
				t.Errorf("row %v is not an eigenvector of the transposition matrix", row)
			}
		}
		eig = append(eig, lambda.String())
	}
	sort.Strings(eig)
	if !slices.Equal(eig, []string{"-2/1", "-6/1", "0/1", "2/1", "6/1"}) {
		t.Errorf("eigenvalues %v", eig)
	}
	// A 3-cycle is the product of two transpositions in 3 ways, and a 4-cycle in 4 ways.
	if a[tr][tr][cols[3]] != 3 || a[tr][tr][cols[4]] != 0 || a[tr][cols[3]][cols[4]] != 4 {
		t.Errorf("a(t, t, 3-cycle) = %d, a(t, t, 4-cycle) = %d, a(t, 3-cycle, 4-cycle) = %d",
			a[tr][tr][cols[3]], a[tr][tr][cols[4]], a[tr][cols[3]][cols[4]])
	}
}

func TestA5(t *testing.T) {
	cl := book("A5")
	T := table(t, "A5", cl)
	if d := Degrees(cl, T); !slices.Equal(d, []int64{1, 3, 3, 4, 5}) {
		t.Errorf("A5 degrees %v", d)
	}
	phi := characters.Int(30, 1).Add(characters.Zeta(30, 6)).Add(characters.Zeta(30, 24))
	phi2 := characters.Int(30, 1).Sub(phi)
	if !characters.Equal(phi.Mul(phi), phi.Add(characters.Int(30, 1))) {
		t.Error("phi^2 is not phi + 1")
	}
	var inv, five []int
	for k, x := range cl.Rep {
		switch cycleType(cl.G.Elems[x], 5) {
		case "221":
			inv = append(inv, k)
		case "5":
			five = append(five, k)
		}
	}
	if len(five) != 2 || cl.Size[five[0]] != 12 || cl.Size[five[1]] != 12 {
		t.Fatalf("the 5-cycles are not two classes of 12")
	}
	golden := 0
	for _, chi := range T {
		a, b := chi[five[0]], chi[five[1]]
		if (characters.Equal(a, phi) && characters.Equal(b, phi2)) ||
			(characters.Equal(a, phi2) && characters.Equal(b, phi)) {
			golden++
		}
	}
	if golden != 2 {
		t.Errorf("%d rows take the values (1 + sqrt 5)/2 and (1 - sqrt 5)/2", golden)
	}
	a := Constants(cl)
	for _, k := range five {
		if a[inv[0]][inv[0]][k] != 5 {
			t.Errorf("a 5-cycle is the product of two involutions in %d ways", a[inv[0]][inv[0]][k])
		}
	}
}

func TestDegrees(t *testing.T) {
	for _, c := range []struct {
		name string
		want []int64
	}{
		{"C6", []int64{1, 1, 1, 1, 1, 1}},
		{"S5", []int64{1, 1, 4, 4, 5, 5, 6}},
		{"F20", []int64{1, 1, 1, 1, 4}},
		{"SL2(F3)", []int64{1, 1, 1, 2, 2, 2, 3}},
		{"GL2(F3)", []int64{1, 1, 2, 2, 2, 3, 3, 4}},
	} {
		cl := book(c.name)
		if d := Degrees(cl, table(t, c.name, cl)); !slices.Equal(d, c.want) {
			t.Errorf("%s degrees %v, want %v", c.name, d, c.want)
		}
	}
	// Two characters of GL2(F3) of degree 2 take the value i sqrt 2 = z^3 + z^9, z = exp(2 pi i/24), at an element
	// of order 8.
	cl := book("GL2(F3)")
	isqrt2 := characters.Zeta(24, 3).Add(characters.Zeta(24, 9))
	if !characters.Equal(isqrt2.Mul(isqrt2), characters.Int(24, -2)) {
		t.Error("(i sqrt 2)^2 is not -2")
	}
	n := 0
	for _, chi := range table(t, "GL2(F3)", cl) {
		for _, v := range chi {
			if characters.Equal(v, isqrt2) {
				n++
			}
		}
	}
	if n != 2 {
		t.Errorf("i sqrt 2 occurs %d times in the table of GL2(F3)", n)
	}
}

// sameTable tells whether some bijection of the columns that keeps the class sizes carries the rows of A onto the
// rows of B.
func sameTable(A, B [][]int64, sa, sb []int) bool {
	r := len(sa)
	perm := make([]int, r)
	used := make([]bool, r)
	var try func(c int) bool
	try = func(c int) bool {
		if c == r {
			C := make([][]int64, len(B))
			for i, row := range B {
				for _, d := range perm {
					C[i] = append(C[i], row[d])
				}
			}
			return sameRows(A, C)
		}
		for d := range r {
			if !used[d] && sa[c] == sb[d] {
				used[d], perm[c] = true, d
				if try(c + 1) {
					return true
				}
				used[d] = false
			}
		}
		return false
	}
	return len(sa) == len(sb) && try(0)
}

func TestD4Q8(t *testing.T) {
	cd, cq := book("D4"), book("Q8")
	all := func(cl characters.Classes) []int {
		var c []int
		for k := range cl.Rep {
			c = append(c, k)
		}
		return c
	}
	D := ints(t, table(t, "D4", cd), all(cd))
	Q := ints(t, table(t, "Q8", cq), all(cq))
	if !sameTable(D, Q, cd.Size, cq.Size) {
		t.Errorf("D4 %v and Q8 %v have different tables", D, Q)
	}
	twos := func(cl characters.Classes) int {
		n := 0
		for _, g := range cl.G.Elems {
			if groups.Order(g) == 2 {
				n++
			}
		}
		return n
	}
	if twos(cd) != 5 || twos(cq) != 1 {
		t.Errorf("D4 has %d elements of order 2 and Q8 has %d", twos(cd), twos(cq))
	}
}

func TestDihedral(t *testing.T) {
	d5 := characters.ClassesOf(fingroup.Closure(groups.Cycles(5, []int{0, 1, 2, 3, 4}),
		groups.Cycles(5, []int{1, 4}, []int{2, 3})))
	d6 := characters.ClassesOf(fingroup.Closure(groups.Cycles(6, []int{0, 1, 2, 3, 4, 5}),
		groups.Cycles(6, []int{1, 5}, []int{2, 4})))
	if d := Degrees(d5, table(t, "D5", d5)); !slices.Equal(d, []int64{1, 1, 2, 2}) {
		t.Errorf("D5 degrees %v", d)
	}
	if d := Degrees(d6, table(t, "D6", d6)); !slices.Equal(d, []int64{1, 1, 1, 1, 2, 2}) {
		t.Errorf("D6 degrees %v", d)
	}
	// On the rotation r = (0 1 2 3 4) the two characters of degree 2 of D5 take the values 2 cos(2 pi k/5) =
	// z^k + z^-k for k = 1, 2, with z = exp(2 pi i/5).
	T := table(t, "D5", d5)
	r := d5.Of[d5.G.Index(groups.Cycles(5, []int{0, 1, 2, 3, 4}))]
	M := T[0][0].M
	c1 := characters.Zeta(M, M/5).Add(characters.Zeta(M, -M/5))
	c2 := characters.Zeta(M, 2*M/5).Add(characters.Zeta(M, -2*M/5))
	u, v := T[2][r], T[3][r]
	if !(characters.Equal(u, c1) && characters.Equal(v, c2)) && !(characters.Equal(u, c2) && characters.Equal(v, c1)) {
		t.Error("the characters of degree 2 of D5 do not take 2 cos(2 pi/5) and 2 cos(4 pi/5) at r")
	}
}

func TestCommutingPairs(t *testing.T) {
	for _, b := range groups.Book() {
		cl := characters.ClassesOf(fingroup.Closure(b.Gens...))
		table(t, b.Name, cl)
		if n, want := CommutingPairs(cl), len(cl.Rep)*len(cl.G.Elems); n != want {
			t.Errorf("%s: %d commuting pairs, want %d", b.Name, n, want)
		}
	}
}

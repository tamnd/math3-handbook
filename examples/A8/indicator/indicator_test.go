package indicator

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
	"github.com/tamnd/math3-handbook/examples/A8/chartab"
	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
	"github.com/tamnd/math3-handbook/examples/A8/symmetric"
)

func book(name string) characters.Classes {
	for _, b := range groups.Book() {
		if b.Name == name {
			return characters.ClassesOf(fingroup.Closure(b.Gens...))
		}
	}
	panic(name)
}

func isReal(chi []characters.Cyc) bool {
	for _, v := range chi {
		if !characters.Equal(v, v.Conj()) {
			return false
		}
	}
	return true
}

// TestBook computes nu for every group of the book, checks that nu is 0 exactly for the rows that are not real, and
// checks the count of square roots at each class, as in exr:fsi-every-table.
func TestBook(t *testing.T) {
	want := map[string][]int64{
		"C6":      {0, 0, 0, 0, 1, 1},
		"S3":      {1, 1, 1},
		"D4":      {1, 1, 1, 1, 1},
		"Q8":      {-1, 1, 1, 1, 1},
		"A4":      {0, 0, 1, 1},
		"S4":      {1, 1, 1, 1, 1},
		"A5":      {1, 1, 1, 1, 1},
		"S5":      {1, 1, 1, 1, 1, 1, 1},
		"F20":     {0, 0, 1, 1, 1},
		"SL2(F3)": {-1, 0, 0, 0, 0, 1, 1},
		"GL2(F3)": {0, 0, 1, 1, 1, 1, 1, 1},
	}
	for _, b := range groups.Book() {
		cl := book(b.Name)
		T, err := chartab.Table(cl)
		if err != nil {
			t.Fatalf("%s: %v", b.Name, err)
		}
		nu, err := Indicators(cl, T)
		if err != nil {
			t.Fatalf("%s: %v", b.Name, err)
		}
		nreal, classes := 0, 0
		for n, chi := range T {
			if (nu[n] == 0) == isReal(chi) {
				t.Errorf("%s: row %d has nu = %d", b.Name, n, nu[n])
			}
			if isReal(chi) {
				nreal++
			}
		}
		for c, x := range cl.Rep {
			y := 0
			for i := range cl.G.Elems {
				if cl.G.Table[x][i] == 0 {
					y = i
				}
			}
			if cl.Of[y] == c {
				classes++
			}
		}
		if nreal != classes {
			t.Errorf("%s: %d real rows but %d real classes", b.Name, nreal, classes)
		}
		if err := CheckRoots(cl, T, nu); err != nil {
			t.Errorf("%s: %v", b.Name, err)
		}
		got := slices.Clone(nu)
		slices.Sort(got)
		if !slices.Equal(got, want[b.Name]) {
			t.Errorf("%s: nu = %v, want %v", b.Name, nu, want[b.Name])
		}
		t.Logf("%s: degrees %v, nu %v, roots %v", b.Name, chartab.Degrees(cl, T), nu, Roots(cl))
	}
}

// TestQ8 checks the row of degree 2 of Q8 and the counts 2 and 6 of square roots of 1 and of -1.
func TestQ8(t *testing.T) {
	cl := book("Q8")
	T, _ := chartab.Table(cl)
	nu, _ := Indicators(cl, T)
	deg := chartab.Degrees(cl, T)
	for n := range T {
		if (deg[n] == 2) != (nu[n] == -1) {
			t.Errorf("row %d of degree %d has nu = %d", n, deg[n], nu[n])
		}
	}
	r := Roots(cl)
	var ones []int64
	for c := range cl.Rep {
		if r[c] != 0 {
			ones = append(ones, r[c])
		}
	}
	slices.Sort(ones)
	if !slices.Equal(ones, []int64{2, 6}) {
		t.Errorf("square roots %v", r)
	}
}

// TestSymmetric checks nu(chi^lambda) = 1 for n <= 7, and that the number of permutations with square 1 is the sum
// of the degrees and the sum of the f^lambda for n <= 8.
func TestSymmetric(t *testing.T) {
	want := []int64{1, 2, 4, 10, 26, 76, 232, 764}
	for n := 1; n <= 8; n++ {
		count := int64(0)
		var perm func(p []int, k int)
		perm = func(p []int, k int) {
			if k == len(p) {
				for i, x := range p {
					if p[x] != i {
						return
					}
				}
				count++
				return
			}
			for i := k; i < len(p); i++ {
				p[k], p[i] = p[i], p[k]
				perm(p, k+1)
				p[k], p[i] = p[i], p[k]
			}
		}
		p := make([]int, n)
		for i := range p {
			p[i] = i
		}
		perm(p, 0)
		parts, T := symmetric.Table(n)
		var degrees, paths int64
		for i, lam := range parts {
			degrees += T[i][len(T[i])-1].Num().Int64()
			paths += PathCount(lam)
		}
		if count != want[n-1] || Involutions(n) != count || degrees != count || paths != count {
			t.Errorf("n = %d: count %d, rule %d, degrees %d, paths %d", n, count, Involutions(n), degrees, paths)
		}
		if n <= 7 {
			for i, v := range SymmetricIndicators(n) {
				if v.Cmp(big.NewRat(1, 1)) != 0 {
					t.Errorf("n = %d: nu(chi^%v) = %v", n, parts[i], v)
				}
			}
		}
	}
	if Involutions(9) != 2620 || Involutions(10) != 9496 {
		t.Errorf("a(9) = %d, a(10) = %d", Involutions(9), Involutions(10))
	}
}

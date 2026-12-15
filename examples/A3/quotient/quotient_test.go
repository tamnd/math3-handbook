package quotient

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/cayley"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/A3/subgroups"
)

// group builds the permutation group on the points 1, ..., n with the
// given generators, and returns its table and a function that finds the
// number of an element written in cycle notation.
func group(n int, gens ...string) ([][]int, func(string) int) {
	ps := make([]perm.Perm, len(gens))
	for i, s := range gens {
		ps[i] = perm.MustParse(s, n)
	}
	g := cayley.Closure(perm.Identity(n), ps, perm.Mul, perm.Perm.Key)
	idx := func(s string) int { return g.Index[perm.MustParse(s, n).Key()] }
	return g.Table(), idx
}

func cyclic(n int) [][]int {
	t := make([][]int, n)
	for a := range t {
		t[a] = make([]int, n)
		for b := range t[a] {
			t[a][b] = (a + b) % n
		}
	}
	return t
}

func isV4(q [][]int) bool {
	if len(q) != 4 || !cayley.IsAbelian(q) {
		return false
	}
	for a := range q {
		if q[a][a] != 0 {
			return false
		}
	}
	return true
}

func TestD4ModCenter(t *testing.T) {
	tb, idx := group(4, "(1 2 3 4)", "(2 4)")
	z := Center(tb)
	if len(z) != 2 || z[1] != idx("(1 3)(2 4)") {
		t.Fatalf("center of D4 = %v", z)
	}
	if !IsNormal(tb, []int{idx("(1 2 3 4)"), idx("(2 4)")}, []int{z[1]}) {
		t.Fatal("the center of D4 is not normal")
	}
	cosets, q := Table(tb, z)
	if len(cosets) != 4 || !isV4(q) || !cayley.IsLatin(q) {
		t.Fatalf("D4/Z = %v, %v", cosets, q)
	}
}

func TestS3(t *testing.T) {
	tb, idx := group(3, "(1 2 3)", "(1 2)")
	gens := []int{idx("(1 2 3)"), idx("(1 2)")}
	a3 := subgroups.Generated(tb, []int{idx("(1 2 3)")})
	if !IsNormal(tb, gens, []int{idx("(1 2 3)")}) || !WellDefined(tb, a3) {
		t.Fatal("A3 should be normal in S3")
	}
	if _, q := Table(tb, a3); len(q) != 2 || q[1][1] != 0 {
		t.Fatalf("S3/A3 = %v", q)
	}
	h := subgroups.Generated(tb, []int{idx("(1 2)")})
	if IsNormal(tb, gens, []int{idx("(1 2)")}) || WellDefined(tb, h) {
		t.Fatal("<(1 2)> should not be normal in S3")
	}
	if len(Center(tb)) != 1 || len(Commutator(tb)) != 3 {
		t.Fatal("S3 has trivial center and commutator subgroup A3")
	}
}

// TestNormalCounts compares the test by generators with the full test
// gNg^(-1) = N, and counts the normal subgroups.
func TestNormalCounts(t *testing.T) {
	cases := []struct {
		name   string
		n      int
		gens   []string
		normal int
	}{
		{"S3", 3, []string{"(1 2 3)", "(1 2)"}, 3},
		{"D4", 4, []string{"(1 2 3 4)", "(2 4)"}, 6},
		{"A4", 4, []string{"(1 2 3)", "(1 2)(3 4)"}, 3},
		{"S4", 4, []string{"(1 2 3 4)", "(1 2)"}, 4},
	}
	for _, c := range cases {
		tb, idx := group(c.n, c.gens...)
		var gg []int
		for _, s := range c.gens {
			gg = append(gg, idx(s))
		}
		inv := Inverse(tb)
		count := 0
		for _, h := range subgroups.All(tb) {
			full := true
			for g := range tb {
				for _, x := range h {
					y := tb[tb[g][x]][inv[g]]
					found := false
					for _, z := range h {
						found = found || z == y
					}
					full = full && found
				}
			}
			if IsNormal(tb, gg, h) != full || WellDefined(tb, h) != full {
				t.Fatalf("%s: the tests disagree on %v", c.name, h)
			}
			if full {
				count++
			}
		}
		if count != c.normal {
			t.Errorf("%s has %d normal subgroups, want %d", c.name, count, c.normal)
		}
	}
}

func TestCommutators(t *testing.T) {
	d4, _ := group(4, "(1 2 3 4)", "(2 4)")
	a4, _ := group(4, "(1 2 3)", "(1 2)(3 4)")
	s4, _ := group(4, "(1 2 3 4)", "(1 2)")
	d6, _ := group(6, "(1 2 3 4 5 6)", "(2 6)(3 5)")
	d5, _ := group(5, "(1 2 3 4 5)", "(2 5)(3 4)")
	for _, c := range []struct {
		name         string
		tb           [][]int
		center, comm int
	}{
		{"D4", d4, 2, 2}, {"A4", a4, 1, 4}, {"S4", s4, 1, 12}, {"D6", d6, 2, 3}, {"D5", d5, 1, 5},
	} {
		if z, k := len(Center(c.tb)), len(Commutator(c.tb)); z != c.center || k != c.comm {
			t.Errorf("%s: center %d, commutator %d", c.name, z, k)
		}
	}
}

// TestCorrespondence checks that the subgroups of Z/24 that contain <4>
// match the subgroups of Z/24 / <4>, which is cyclic of order 4.
func TestCorrespondence(t *testing.T) {
	tb := cyclic(24)
	n := subgroups.Generated(tb, []int{4})
	count := 0
	for _, h := range subgroups.All(tb) {
		if len(h)%len(n) == 0 && subgroups.Key(subgroups.Generated(tb, append(h, n...))) == subgroups.Key(h) {
			count++
		}
	}
	_, q := Table(tb, n)
	if count != 3 || len(subgroups.All(q)) != 3 {
		t.Fatalf("%d subgroups above <4>, quotient has %d", count, len(subgroups.All(q)))
	}
}

// TestZ12ToZ4 checks the fibres of reduction modulo 4.
func TestZ12ToZ4(t *testing.T) {
	tb := cyclic(12)
	kernel := subgroups.Generated(tb, []int{4})
	cosets, q := Table(tb, kernel)
	for i, c := range cosets {
		for _, x := range c {
			if x%4 != cosets[i][0]%4 {
				t.Fatalf("coset %v mixes residues", c)
			}
		}
	}
	if len(q) != 4 || subgroups.Key(subgroups.Generated(q, []int{1})) != "0,1,2,3" {
		t.Fatal("Z/12 / <4> should be cyclic of order 4")
	}
}

func TestS4ModV(t *testing.T) {
	tb, idx := group(4, "(1 2 3 4)", "(1 2)")
	v := subgroups.Generated(tb, []int{idx("(1 2)(3 4)"), idx("(1 3)(2 4)")})
	if len(v) != 4 || !IsNormal(tb, []int{idx("(1 2 3 4)"), idx("(1 2)")}, v) {
		t.Fatalf("V = %v is not a normal subgroup of order 4", v)
	}
	cosets, q := Table(tb, v)
	if len(cosets) != 6 || cayley.IsAbelian(q) || !cayley.IsLatin(q) {
		t.Fatalf("S4/V has %d cosets, abelian %v", len(cosets), cayley.IsAbelian(q))
	}
	// The permutations that fix 4 meet every coset of V once.
	s3 := subgroups.Generated(tb, []int{idx("(1 2 3)"), idx("(1 2)")})
	_, class := Classes(tb, v)
	seen := map[int]bool{}
	for _, x := range s3 {
		seen[class[x]] = true
	}
	if len(s3) != 6 || len(seen) != 6 {
		t.Fatalf("S3 meets %d cosets of V", len(seen))
	}
}

func TestQ8(t *testing.T) {
	// Q8 as permutations of its own eight elements, from the left regular
	// action: i and j generate it.
	tb, _ := group(8, "(1 2 3 4)(5 6 7 8)", "(1 5 3 7)(2 8 4 6)")
	if len(tb) != 8 {
		t.Fatalf("|Q8| = %d", len(tb))
	}
	z, k := Center(tb), Commutator(tb)
	if len(z) != 2 || subgroups.Key(z) != subgroups.Key(k) {
		t.Fatalf("Z(Q8) = %v, Q8' = %v", z, k)
	}
	if _, q := Table(tb, z); !isV4(q) {
		t.Fatal("Q8/Z is not V4")
	}
}

package mobiuslat

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/lattice"
)

// small returns every lattice with at most maxN elements, one of each type.
func small(maxN int) []*Lat {
	var out []*Lat
	for n := 1; n <= maxN; n++ {
		for _, l := range lattice.All(n) {
			out = append(out, FromLattice(l))
		}
	}
	return out
}

func equal(a, b []int64) bool {
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// TestFourWays checks that the recursion, Weisner's theorem, the sets of atoms and Crapo's theorem for each element a
// give the same Möbius function on every lattice with at most 7 elements.
func TestFourWays(t *testing.T) {
	count := 0
	for _, L := range small(7) {
		count++
		from := L.MuFrom(L.Bot)
		if !equal(from, L.MuWeisner()) || !equal(from, L.MuAtoms()) {
			t.Fatalf("Weisner or atoms differ on a lattice with %d elements", L.N)
		}
		to := L.MuTo(L.Top)
		if to[L.Bot] != from[L.Top] {
			t.Fatalf("the two recursions differ")
		}
		for a := range L.N {
			if got := L.Crapo(a, from, to); got != from[L.Top] {
				t.Fatalf("Crapo with a = %d: got %d, want %d", a, got, from[L.Top])
			}
		}
	}
	if count != 1+1+1+2+5+15+53 {
		t.Fatalf("got %d lattices", count)
	}
}

// TestWeisnerGeneral checks both forms of Weisner's theorem for each z: the sum of μ(0̂, x) over x ∨ a = z is 0 for
// a > 0̂, and the sum of μ(x, 1̂) over x ∧ a = w is 0 for a < 1̂.
func TestWeisnerGeneral(t *testing.T) {
	for _, L := range small(7) {
		from, to := L.MuFrom(L.Bot), L.MuTo(L.Top)
		for a := range L.N {
			for z := range L.N {
				var s, d int64
				for x := range L.N {
					if L.Join[x][a] == z {
						s += from[x]
					}
					if L.Meet[x][a] == z {
						d += to[x]
					}
				}
				if a != L.Bot && s != 0 || a != L.Top && d != 0 {
					t.Fatalf("Weisner fails")
				}
			}
		}
	}
}

// TestCrapoSteps checks the two steps of the proof of Crapo's theorem: the pairs x ≤ y with x ∨ a ≠ 1̂ give the sum
// 0, and for y with y ∧ a ≠ 0̂ the sum of μ(0̂, x) over x ≤ y with x ∨ a = 1̂ is 0.
func TestCrapoSteps(t *testing.T) {
	for _, L := range small(7) {
		from, to := L.MuFrom(L.Bot), L.MuTo(L.Top)
		for a := range L.N {
			var s1 int64
			for x := range L.N {
				for y := range L.N {
					if L.Leq[x][y] && L.Join[x][a] != L.Top {
						s1 += from[x] * to[y]
					}
				}
			}
			if s1 != 0 {
				t.Fatalf("step 1 fails")
			}
			for y := range L.N {
				if L.Meet[y][a] == L.Bot {
					continue
				}
				var s2 int64
				for x := range L.N {
					if L.Leq[x][y] && L.Join[x][a] == L.Top {
						s2 += from[x]
					}
				}
				if s2 != 0 {
					t.Fatalf("step 2 fails")
				}
			}
		}
	}
}

// TestModularComplements checks that in a modular lattice two different complements of an element are never
// comparable, and counts the lattices with at most 7 elements in which some element has two comparable complements.
func TestModularComplements(t *testing.T) {
	comparable := 0
	for n := 1; n <= 7; n++ {
		for _, l := range lattice.All(n) {
			L := FromLattice(l)
			found := false
			for a := range L.N {
				c := L.Complements(a)
				for _, x := range c {
					for _, y := range c {
						if x != y && L.Leq[x][y] {
							found = true
						}
					}
				}
			}
			if found && l.IsModular() {
				t.Fatalf("a modular lattice with comparable complements")
			}
			if found {
				comparable++
			}
		}
	}
	if comparable != 27 {
		t.Fatalf("%d lattices with two comparable complements of one element, the text says 27", comparable)
	}
}

// TestSign checks Rota's sign theorem on the semimodular lattices with at most 7 elements and on Π_n, n ≤ 5, and
// that μ(0̂, x) ≠ 0 exactly when x is a join of atoms.
func TestSign(t *testing.T) {
	check := func(L *Lat, rank []int) {
		mu := L.Mu()
		atoms := L.Atoms()
		for x := range L.N {
			for y := range L.N {
				if !L.Leq[x][y] {
					continue
				}
				v := mu[x][y]
				if (rank[y]-rank[x])%2 == 1 {
					v = -v
				}
				if v < 0 {
					t.Fatalf("sign fails")
				}
			}
			s := L.Bot
			for _, a := range atoms {
				if L.Leq[a][x] {
					s = L.Join[s][a]
				}
			}
			if (mu[L.Bot][x] != 0) != (s == x) {
				t.Fatalf("μ(0̂, x) ≠ 0 is not the same as x a join of atoms")
			}
		}
	}
	semi := 0
	for n := 1; n <= 7; n++ {
		for _, l := range lattice.All(n) {
			if !l.IsSemimodular() {
				continue
			}
			semi++
			rank, ok := l.Rank()
			if !ok {
				t.Fatalf("a semimodular lattice without rank")
			}
			check(FromLattice(l), rank)
		}
	}
	for n := 1; n <= 5; n++ {
		L, ps := Partitions(n)
		rank := make([]int, L.N)
		for i, p := range ps {
			nb := 0
			for _, b := range p {
				nb = max(nb, b+1)
			}
			rank[i] = n - nb
		}
		check(L, rank)
	}
	if semi != 34 {
		t.Fatalf("%d semimodular lattices with at most 7 elements, the text says 34", semi)
	}
}

// TestPartitions checks μ(0̂, 1̂) = (-1)^(n-1) (n-1)! in Π_n for n ≤ 7 by the recursion, Weisner, atoms and Crapo.
func TestPartitions(t *testing.T) {
	fact := int64(1)
	for n := 1; n <= 7; n++ {
		if n > 1 {
			fact *= int64(n - 1)
		}
		want := fact
		if (n-1)%2 == 1 {
			want = -want
		}
		L, _ := Partitions(n)
		from := L.MuFrom(L.Bot)
		if from[L.Top] != want {
			t.Fatalf("Π_%d: got %d, want %d", n, from[L.Top], want)
		}
		if w := L.MuWeisner(); w[L.Top] != want {
			t.Fatalf("Π_%d by Weisner", n)
		}
		if a := L.MuAtoms(); a[L.Top] != want {
			t.Fatalf("Π_%d by atoms", n)
		}
		to := L.MuTo(L.Top)
		atom := L.Bot
		if at := L.Atoms(); len(at) > 0 {
			atom = at[0]
		}
		if c := L.Crapo(atom, from, to); c != want {
			t.Fatalf("Π_%d by Crapo", n)
		}
	}
}

// TestCrosscuts checks the crosscut theorem for every crosscut of every lattice with at most 7 elements, and the
// forms with a set X ⊆ L \ {0̂} that holds all atoms and a set X ⊆ L \ {1̂} that holds all coatoms.
func TestCrosscuts(t *testing.T) {
	for _, L := range small(7) {
		want := L.MuFrom(L.Bot)[L.Top]
		atoms, coatoms := L.Atoms(), L.Coatoms()
		if L.N >= 3 && (!L.IsCrosscut(atoms) || !L.IsCrosscut(coatoms)) {
			t.Fatalf("atoms or coatoms are not a crosscut")
		}
		if L.N <= 2 && (L.IsCrosscut(atoms) || L.IsCrosscut(coatoms)) {
			t.Fatalf("a crosscut in a lattice with at most 2 elements")
		}
		for mask := 0; mask < 1<<L.N; mask++ {
			var C []int
			for x := range L.N {
				if mask>>x&1 == 1 {
					C = append(C, x)
				}
			}
			if L.IsCrosscut(C) && L.SpanSum(C, true, true) != want {
				t.Fatalf("crosscut theorem fails")
			}
			hasAll := func(want []int, avoid int) bool {
				if mask>>avoid&1 == 1 {
					return false
				}
				for _, a := range want {
					if mask>>a&1 == 0 {
						return false
					}
				}
				return true
			}
			if hasAll(atoms, L.Bot) && L.SpanSum(C, true, false) != want {
				t.Fatalf("atom form fails")
			}
			if hasAll(coatoms, L.Top) && L.SpanSum(C, false, true) != want {
				t.Fatalf("coatom form fails")
			}
		}
	}
}

// TestNBB checks the theorem of Blass and Sagan for every total order of the atoms of each lattice with at most 7
// elements.
func TestNBB(t *testing.T) {
	var perms func(k int) [][]int
	perms = func(k int) [][]int {
		if k == 0 {
			return [][]int{{}}
		}
		var out [][]int
		for _, p := range perms(k - 1) {
			for i := 0; i <= len(p); i++ {
				q := append(append(append([]int{}, p[:i]...), k-1), p[i:]...)
				out = append(out, q)
			}
		}
		return out
	}
	for _, L := range small(7) {
		want := L.MuFrom(L.Bot)[L.Top]
		for _, r := range perms(len(L.Atoms())) {
			if got := L.NBBSum(r); got != want {
				t.Fatalf("NBB: got %d, want %d", got, want)
			}
		}
	}
}

// TestIdempotents checks that the e_x are orthogonal idempotents with x = sum of e_y over y ≤ x, for the product ∧,
// and the dual statement for the product ∨, on every lattice with at most 6 elements.
func TestIdempotents(t *testing.T) {
	for _, L := range small(6) {
		mu := L.Mu()
		for x := range L.N {
			ex := L.Idempotent(mu, x)
			fx := make([]int64, L.N)
			for y := range L.N {
				fx[y] = mu[x][y]
			}
			sum, sumf := make([]int64, L.N), make([]int64, L.N)
			for y := range L.N {
				ey := L.Idempotent(mu, y)
				fy := make([]int64, L.N)
				for z := range L.N {
					fy[z] = mu[y][z]
				}
				p, q := L.MulMeet(ex, ey), L.MulJoin(fx, fy)
				for z := range L.N {
					var w, v int64
					if x == y {
						w, v = ex[z], fx[z]
					}
					if p[z] != w || q[z] != v {
						t.Fatalf("not orthogonal idempotents")
					}
				}
				if L.Leq[y][x] {
					for z := range L.N {
						sum[z] += ey[z]
					}
				}
				if L.Leq[x][y] {
					for z := range L.N {
						sumf[z] += fy[z]
					}
				}
			}
			for z := range L.N {
				var w int64
				if z == x {
					w = 1
				}
				if sum[z] != w || sumf[z] != w {
					t.Fatalf("x is not the sum of the e_y")
				}
			}
		}
	}
}

// TestClosures checks the proposition on closure operators for every closure operator of every lattice with at most
// 7 elements.
func TestClosures(t *testing.T) {
	total := 0
	for _, L := range small(7) {
		mu := L.Mu()
		for _, clo := range L.Closures() {
			total++
			if !L.ClosureCheck(clo, mu) {
				t.Fatalf("closure proposition fails")
			}
		}
	}
	// the Boolean lattice B_3 has 61 closure operators, as Chapter 4 counts
	b3, _ := Posets(3)[0].DownSets()
	if got := len(b3.Closures()); got != 61 {
		t.Fatalf("B_3 has %d closure operators", got)
	}
	t.Logf("closure operators checked: %d", total)
}

// TestDownSets checks μ in J(P) and the reciprocity theorem for every poset with at most 5 elements.
func TestDownSets(t *testing.T) {
	for n := 0; n <= 5; n++ {
		for _, P := range Posets(n) {
			J, ds := P.DownSets()
			mu := J.Mu()
			for i := range J.N {
				for j := range J.N {
					if !J.Leq[i][j] {
						continue
					}
					diff := ds[j] &^ ds[i]
					want := int64(0)
					if P.IsAntichain(diff) {
						want = 1
						for d := diff; d > 0; d &= d - 1 {
							want = -want
						}
					}
					if mu[i][j] != want {
						t.Fatalf("μ in J(P) fails")
					}
				}
			}
			// μ^m(∅, P) by powers of the matrix of μ
			pow := make([][]int64, J.N)
			for i := range J.N {
				pow[i] = make([]int64, J.N)
				pow[i][i] = 1
			}
			for m := 1; m <= 4; m++ {
				next := make([][]int64, J.N)
				for i := range J.N {
					next[i] = make([]int64, J.N)
					for k := range J.N {
						for j := range J.N {
							next[i][j] += pow[i][k] * mu[k][j]
						}
					}
				}
				pow = next
				omega := P.OrderPolyAt(-m)
				strict := P.CountMaps(m, true)
				if n%2 == 1 {
					strict = -strict
				}
				if omega.Cmp(new(big.Rat).SetInt64(strict)) != 0 {
					t.Fatalf("reciprocity fails")
				}
				if omega.Cmp(new(big.Rat).SetInt64(pow[J.Bot][J.Top])) != 0 {
					t.Fatalf("Ω(P, -m) is not μ^m(∅, P)")
				}
			}
		}
	}
}

// TestMeetDeterminant checks det [f(x ∧ y)] = product of g(x) on every lattice with at most 6 elements, and the
// formulas for the matrices of gcd(i, j)^k and lcm(i, j) for n ≤ 12.
func TestMeetDeterminant(t *testing.T) {
	for _, L := range small(6) {
		mu := L.Mu()
		f := func(x int) *big.Rat { return big.NewRat(int64(3*x*x+x+2), int64(x+1)) }
		xs := make([]int, L.N)
		for i := range xs {
			xs[i] = i
		}
		got := MeetDet(xs, func(x, y int) int { return L.Meet[x][y] }, f)
		want := big.NewRat(1, 1)
		for x := range L.N {
			g := new(big.Rat)
			for y := range L.N {
				g.Add(g, new(big.Rat).Mul(big.NewRat(mu[y][x], 1), f(y)))
			}
			want.Mul(want, g)
		}
		if got.Cmp(want) != 0 {
			t.Fatalf("meet determinant fails")
		}
	}
	for n := 1; n <= 12; n++ {
		xs := make([]int, n)
		for i := range xs {
			xs[i] = i + 1
		}
		for k := 1; k <= 3; k++ {
			got := MeetDet(xs, Gcd, func(x int) *big.Rat {
				return new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(x)), big.NewInt(int64(k)), nil))
			})
			want := big.NewInt(1)
			for i := 1; i <= n; i++ {
				want.Mul(want, Jordan(i, k))
			}
			if got.Cmp(new(big.Rat).SetInt(want)) != 0 {
				t.Fatalf("gcd^%d determinant for n = %d", k, n)
			}
		}
		// lcm(i, j) = i j / gcd(i, j)
		a := make([][]*big.Rat, n)
		for i := range n {
			a[i] = make([]*big.Rat, n)
			for j := range n {
				a[i][j] = big.NewRat(int64((i+1)*(j+1)/Gcd(i+1, j+1)), 1)
			}
		}
		got := Det(a)
		want := big.NewInt(1)
		for i := 1; i <= n; i++ {
			v := big.NewInt(int64(i))
			m := i
			for p := 2; p <= m; p++ {
				if m%p == 0 {
					for m%p == 0 {
						m /= p
					}
					v.Mul(v, big.NewInt(int64(1-p)))
				}
			}
			want.Mul(want, v)
		}
		if got.Cmp(new(big.Rat).SetInt(want)) != 0 {
			t.Fatalf("lcm determinant for n = %d: got %v, want %v", n, got, want)
		}
	}
}

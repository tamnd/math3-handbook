package minors

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// fano and nonFano are F_7 and F_7^- with the columns of def:mtd-fano.
var fanoCols = [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 0}, {1, 0, 1}, {0, 1, 1}, {1, 1, 1}}

func fano() *matroid.Matroid    { return flats.Vectors(2, fanoCols) }
func nonFano() *matroid.Matroid { return flats.Vectors(101, fanoCols) }

// classes returns the matroids with at most n elements, one from each class of isomorphic matroids.
func classes(n int) []*matroid.Matroid {
	var out []*matroid.Matroid
	for k := range n + 1 {
		out = append(out, flats.Classes(k)...)
	}
	return out
}

// all returns the matroids with at most six elements, one from each class, and some larger named matroids.
func all() []*matroid.Matroid {
	return append(classes(6), fano(), nonFano(), matroid.Vamos(), matroid.Graphic(4, Complete(4)),
		matroid.Graphic(6, Bipartite(3, 3)), matroid.Graphic(5, Wheel(4)))
}

// thm:mdm-dual: r* has the laws of rank, the bases of M* are the complements of the bases of M, and M** = M.
func TestDual(t *testing.T) {
	for _, m := range all() {
		rk := make([]int, len(m.Rk))
		for a := range rk {
			rk[a] = DualRank(m, Set(a))
		}
		if err := RankLaws(m.N, rk); err != nil {
			t.Fatal(err)
		}
		d := Dual(m)
		if !slices.Equal(d.Rk, rk) || d.Rank() != m.N-m.Rank() || !Equal(Dual(d), m) {
			t.Fatalf("dual of %v", m.Indep)
		}
		var comp []Set
		for _, b := range m.Bases() {
			comp = append(comp, Full(m.N)&^b)
		}
		slices.Sort(comp)
		if got := d.Bases(); !slices.Equal(got, comp) {
			t.Fatalf("bases of the dual: %v, want %v", got, comp)
		}
	}
}

// prop:mdm-cocircuits: the circuits of M* are the complements of the hyperplanes of M, and they are the minimal sets
// that meet every base of M.
func TestCocircuits(t *testing.T) {
	for _, m := range all() {
		var hyp []Set
		for _, f := range flats.Of(m).Sets {
			if m.Rk[f] == m.Rank()-1 {
				hyp = append(hyp, Full(m.N)&^f)
			}
		}
		slices.Sort(hyp)
		meets := func(s Set) bool {
			for _, b := range m.Bases() {
				if s&b == 0 {
					return false
				}
			}
			return true
		}
		var minimal []Set
		for s := Set(0); s <= Full(m.N); s++ {
			if !meets(s) {
				continue
			}
			ok := true
			for i := range m.N {
				if s.Has(i) && meets(s&^(1<<uint(i))) {
					ok = false
				}
			}
			if ok {
				minimal = append(minimal, s)
			}
		}
		co := Dual(m).Circuits()
		if !slices.Equal(co, hyp) || !slices.Equal(co, minimal) {
			t.Fatalf("cocircuits %v, hyperplanes %v, minimal %v", co, hyp, minimal)
		}
	}
}

// prop:mdm-minors: (M \ e)* = M* / e and (M / e)* = M* \ e; a minor does not depend on the order of the steps; the
// contraction of a loop is its deletion.
func TestMinors(t *testing.T) {
	for _, m := range classes(5) {
		for e := range m.N {
			x := Set(1) << uint(e)
			if !Equal(Dual(Delete(m, x)), Contract(Dual(m), x)) || !Equal(Dual(Contract(m, x)), Delete(Dual(m), x)) {
				t.Fatal("duals of minors")
			}
			if !m.Indep[x] && !Equal(Contract(m, x), Delete(m, x)) {
				t.Fatal("contraction of a loop")
			}
		}
		all := Full(m.N)
		for c := Set(0); c <= all; c++ {
			for d := all &^ c; ; d = (d - 1) & (all &^ c) {
				n := Minor(m, c, d)
				a := Contract(Delete(m, d), Squeeze(all&^d, c))
				b := Delete(Contract(m, c), Squeeze(all&^c, d))
				if !Equal(n, a) || !Equal(n, b) {
					t.Fatalf("order of the steps, c = %b, d = %b", c, d)
				}
				if d == 0 {
					break
				}
			}
		}
	}
}

// prop:mdm-contraction-flats: X is a flat of M / e exactly when X + e is a flat of M, so L(M / e) is the interval of
// the flats of M that contain e.
func TestContractionFlats(t *testing.T) {
	for _, m := range all() {
		for e := range m.N {
			x := Set(1) << uint(e)
			keep := Full(m.N) &^ x
			F, G := flats.Of(m), flats.Of(Contract(m, x))
			above, aboveCl := 0, 0
			for _, f := range F.Sets {
				if f.Has(e) {
					above++
				}
				if f&m.Closure(x) == m.Closure(x) {
					aboveCl++
				}
			}
			for _, g := range G.Sets {
				if F.Index(Spread(keep, g)|x) < 0 {
					t.Fatal("flat of the contraction")
				}
			}
			if above != G.N || aboveCl != above {
				t.Fatal("interval above cl(e)")
			}
		}
	}
}

// thm:mdm-binary: the four conditions agree, and in the proof of (4) => (1) the least gap is at least 2. No circuit
// meets a cocircuit in exactly one element.
func TestBinary(t *testing.T) {
	for _, m := range all() {
		one := Represent(m, 2) != nil
		if Parity(m) != one || AllBinaryOf(m) != one || HasU24(m) == one {
			t.Fatalf("Tutte's conditions disagree for %v", m.Indep)
		}
		if !one && LeastGap(m) < 2 {
			t.Fatal("gap below 2")
		}
		for _, c := range m.Circuits() {
			for _, d := range Dual(m).Circuits() {
				if (c & d).Len() == 1 {
					t.Fatal("a circuit and a cocircuit meet in one element")
				}
			}
		}
	}
}

// def:mdm-connected and prop:mdm-components: the relation is transitive; the components are the minimal nonempty
// separators; M and M* have the same components; loops and coloops are components with one element.
func TestComponents(t *testing.T) {
	for _, m := range all() {
		for x := range m.N {
			for y := range m.N {
				for z := range m.N {
					if Related(m, x, y) && Related(m, y, z) && !Related(m, x, z) {
						t.Fatal("not transitive")
					}
				}
			}
		}
		var minimal []Set
		for s := Set(1); s <= Full(m.N); s++ {
			if !Separator(m, s) {
				continue
			}
			ok := true
			for u := (s - 1) & s; u != 0; u = (u - 1) & s {
				if Separator(m, u) {
					ok = false
				}
			}
			if ok {
				minimal = append(minimal, s)
			}
		}
		comp := Components(m)
		got := slices.Sorted(slices.Values(comp))
		if !slices.Equal(got, minimal) || !slices.Equal(comp, Components(Dual(m))) {
			t.Fatalf("components %v, minimal separators %v", got, minimal)
		}
		co := Dual(m)
		for e := range m.N {
			x := Set(1) << uint(e)
			if (!m.Indep[x] || !co.Indep[x]) && !slices.Contains(comp, x) {
				t.Fatal("a loop or a coloop is not a component")
			}
		}
	}
}

// thm:mdm-connected: if M is connected with at least two elements, then M \ e or M / e is connected.
func TestConnected(t *testing.T) {
	for _, m := range all() {
		if m.N < 2 || !Connected(m) {
			continue
		}
		for e := range m.N {
			x := Set(1) << uint(e)
			if !Connected(Delete(m, x)) && !Connected(Contract(m, x)) {
				t.Fatalf("both minors are disconnected, %v, e = %d", m.Indep, e)
			}
		}
	}
	// A direct sum of two matroids with elements is not connected, and its components are those of the parts.
	u := matroid.Uniform(1, 2)
	s := Sum(u, matroid.Uniform(2, 3))
	if Connected(s) || !slices.Equal(Components(s), []Set{0b00011, 0b11100}) {
		t.Fatal("direct sum")
	}
}

// lem:mdm-ingleton: each matroid with at most six elements is representable over the field with five elements, so
// Ingleton's inequality must hold in it. With at most four elements all quadruples of sets are tested; with five or
// six, the quadruples of disjoint sets.
func TestIngleton(t *testing.T) {
	for _, m := range classes(6) {
		if Represent(m, 5) == nil {
			t.Fatal("not representable over the field with five elements")
		}
		n := Full(m.N)
		if m.N <= 4 {
			for a := Set(0); a <= n; a++ {
				for b := Set(0); b <= n; b++ {
					for c := Set(0); c <= n; c++ {
						for d := Set(0); d <= n; d++ {
							if l, r := Ingleton(m, a, b, c, d); l > r {
								t.Fatal("Ingleton fails")
							}
						}
					}
				}
			}
			continue
		}
		var walk func(i int, s [4]Set)
		walk = func(i int, s [4]Set) {
			if i == m.N {
				if l, r := Ingleton(m, s[0], s[1], s[2], s[3]); l > r {
					t.Fatal("Ingleton fails")
				}
				return
			}
			walk(i+1, s)
			for k := range 4 {
				u := s
				u[k] |= 1 << uint(i)
				walk(i+1, u)
			}
		}
		walk(0, [4]Set{})
	}
}

// Represent returns vectors whose matroid is m, and it finds a matrix over the field with two elements exactly when
// some family of vectors in F_2^r gives a matroid isomorphic to m. The second part lists, for n <= 5, all
// families of n vectors in F_2^r, in increasing order, for each rank r.
func TestRepresent(t *testing.T) {
	for _, m := range all() {
		for _, p := range []int{2, 3, 5} {
			if vs := Represent(m, p); vs != nil && !Equal(flats.Vectors(p, vs), m) {
				t.Fatal("wrong vectors")
			}
		}
	}
	for n := range 6 {
		seen := map[uint64]bool{}
		for r := 0; r <= n; r++ {
			vec := make([]uint32, n)
			var walk func(i int, lo uint32)
			walk = func(i int, lo uint32) {
				if i == n {
					b := matroid.Binary(vec)
					if b.Rank() == r {
						seen[uint64(matroid.Canonical(n, family(b)))] = true
					}
					return
				}
				for v := lo; v < 1<<uint(r); v++ {
					vec[i] = v
					walk(i+1, v)
				}
			}
			walk(0, 0)
		}
		count := 0
		for _, m := range flats.Classes(n) {
			if Represent(m, 2) != nil {
				count++
				if !seen[uint64(matroid.Canonical(n, family(m)))] {
					t.Fatal("search finds a matrix that the list does not")
				}
			}
		}
		if count != len(seen) {
			t.Fatalf("n = %d: %d binary classes by search, %d by the list", n, count, len(seen))
		}
	}
}

// family returns the independent sets of m as a matroid.Family, for m.N <= 6.
func family(m *matroid.Matroid) matroid.Family {
	var f matroid.Family
	for s, ok := range m.Indep {
		if ok {
			f |= 1 << uint(s)
		}
	}
	return f
}

// The steps of the proof of thm:mdm-binary: e is in the fundamental cocircuit D(b, B) exactly when b is in C(e, B);
// under the parity condition each cocircuit D is the sum mod 2 of the sets D(b, B) with b in D and B; and for a
// matroid that is not binary the least gap of LeastGap is exactly 2.
func TestBinarySteps(t *testing.T) {
	for _, m := range all() {
		full := Full(m.N)
		co := Dual(m)
		par := Parity(m)
		for _, b := range m.Bases() {
			fund := make([]Set, m.N)
			for x := range m.N {
				if b.Has(x) {
					fund[x] = Fundamental(co, full&^b, x)
				}
			}
			for x := range m.N {
				if !b.Has(x) {
					continue
				}
				for e := range m.N {
					if !b.Has(e) && fund[x].Has(e) != Fundamental(m, b, e).Has(x) {
						t.Fatal("D(b, B) and C(e, B) disagree")
					}
				}
			}
			if par {
				for _, d := range co.Circuits() {
					sum := Set(0)
					for x := range m.N {
						if b.Has(x) && d.Has(x) {
							sum ^= fund[x]
						}
					}
					if sum != d {
						t.Fatal("a cocircuit is not a sum of fundamental cocircuits")
					}
				}
			}
		}
		if !par && LeastGap(m) != 2 {
			t.Fatal("least gap is not 2")
		}
	}
}

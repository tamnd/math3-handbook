package downsets

import (
	"math/big"
	"math/rand/v2"
	"strings"
	"testing"
)

// upTo returns one poset of each class with at most n elements.
func upTo(n int) []*Poset {
	var out []*Poset
	for k := 0; k <= n; k++ {
		out = append(out, All(k)...)
	}
	return out
}

func TestDedekind(t *testing.T) {
	want := []int{2, 3, 6, 20, 168, 7581}
	for n, w := range want {
		if got := Boolean(n).CountDownSets(); got != w {
			t.Errorf("down-sets of B_%d: got %d, want %d", n, got, w)
		}
	}
	// The bounds 2^b <= count <= (n + 2)^b with b the largest binomial coefficient.
	b := []int64{1, 1, 2, 3, 6, 10}
	for n, w := range want {
		lo := new(big.Int).Lsh(big.NewInt(1), uint(b[n]))
		hi := new(big.Int).Exp(big.NewInt(int64(n+2)), big.NewInt(b[n]), nil)
		c := big.NewInt(int64(w))
		if lo.Cmp(c) > 0 || c.Cmp(hi) > 0 {
			t.Errorf("n = %d: %v <= %v <= %v fails", n, lo, c, hi)
		}
		if bn := Boolean(n); bn.Width() != int(b[n]) || bn.Height() != n+1 {
			t.Errorf("B_%d: width %d, height %d", n, bn.Width(), bn.Height())
		}
	}
}

func TestAllPosets(t *testing.T) {
	want := []int{1, 1, 2, 5, 16, 63, 318}
	for n, w := range want {
		if got := len(All(n)); got != w {
			t.Errorf("posets with %d elements: got %d, want %d", n, got, w)
		}
	}
}

func TestBirkhoff(t *testing.T) {
	for _, p := range upTo(6) {
		l, downs := p.Lattice()
		if !l.IsDistributive() {
			t.Fatalf("J(P) is not distributive")
		}
		// The join-irreducible elements are the principal down-sets, and Irr(J(P)) is isomorphic to P.
		q, irr := l.Irr()
		if len(irr) != p.N || !Isomorphic(p, q) {
			t.Fatalf("Irr(J(P)) is not isomorphic to P, for a poset with %d elements", p.N)
		}
		for _, j := range irr {
			d := downs[j]
			top := 0
			for x := range p.N {
				if d>>uint(x)&1 == 1 && d&^(p.Below[x]|1<<uint(x)) == 0 {
					top++
				}
			}
			if top != 1 {
				t.Fatalf("a join-irreducible down-set is not principal")
			}
		}
		for _, j := range irr {
			if j == l.Bot {
				t.Fatalf("the least element is listed as join-irreducible")
			}
		}
		// The map x -> {j in Irr(L) : j <= x} is an isomorphism onto J(Irr(L)).
		phi := l.Birkhoff()
		onto := map[uint64]bool{}
		for x := range l.N {
			if !q.IsDownSet(phi[x]) {
				t.Fatalf("phi(x) is not a down-set")
			}
			onto[phi[x]] = true
			for y := range l.N {
				if l.Leq[x][y] != (phi[x]&phi[y] == phi[x]) {
					t.Fatalf("phi does not keep the order both ways")
				}
				if phi[l.Join[x][y]] != phi[x]|phi[y] || phi[l.Meet[x][y]] != phi[x]&phi[y] {
					t.Fatalf("phi does not keep joins and meets")
				}
			}
		}
		if len(onto) != q.CountDownSets() {
			t.Fatalf("phi is not onto J(Irr(L))")
		}
		// J(P) is graded of rank |P|, and its maximal chains number e(P).
		bs := l.ChainCounts()
		if len(bs)-1 != p.N || bs[p.N].Cmp(p.Extensions()) != 0 {
			t.Fatalf("maximal chains of J(P): length %d, number %v, e(P) = %v", len(bs)-1, bs[p.N], p.Extensions())
		}
		// The meet-irreducible elements form a poset isomorphic to P.
		if !Isomorphic(l.Sub(l.MeetIrreducibles()), p) {
			t.Fatalf("the meet-irreducible elements do not form a copy of P")
		}
		// J of the dual is the dual of J.
		ld, _ := p.Dual().Lattice()
		if ld.N != l.N || !Isomorphic(ld.Sub(seq(ld.N)), l.Sub(seq(l.N)).Dual()) {
			t.Fatalf("J(P*) is not the dual of J(P)")
		}
	}
}

func TestDistributiveCounts(t *testing.T) {
	want := []int{1, 1, 1, 2, 3, 5, 8}
	got := make([]int, len(want))
	for _, p := range upTo(6) {
		if c := p.CountDownSets(); c <= len(want) {
			got[c-1]++
		}
	}
	for n := range want {
		if got[n] != want[n] {
			t.Errorf("distributive lattices with %d elements: got %d, want %d", n+1, got[n], want[n])
		}
	}
}

func TestMaps(t *testing.T) {
	small := upTo(3)
	sawInjectiveNotEmbedding := false
	for _, p := range small {
		lp, dp := p.Lattice()
		indexP := map[uint64]int{}
		for i, d := range dp {
			indexP[d] = i
		}
		for _, q := range small {
			lq, dq := q.Lattice()
			maps := p.Maps(q)
			homs := BoundedHoms(lq, lp)
			if len(maps) != len(homs) {
				t.Fatalf("|P| = %d, |Q| = %d: %d maps, %d bounded homomorphisms", p.N, q.N, len(maps), len(homs))
			}
			for _, f := range maps {
				h := make([]int, lq.N)
				for i, d := range dq {
					h[i] = indexP[Pullback(f, d)]
				}
				if !IsBoundedHom(lq, lp, h) {
					t.Fatalf("the pullback is not a bounded homomorphism")
				}
				injective, surjective, embedding := true, true, true
				hit := make([]bool, q.N)
				for x := range p.N {
					hit[f[x]] = true
					for y := range p.N {
						if x != y && f[x] == f[y] {
							injective = false
						}
						if q.Leq(f[x], f[y]) && !p.Leq(x, y) {
							embedding = false
						}
					}
				}
				for _, b := range hit {
					surjective = surjective && b
				}
				hInj := true
				img := map[int]bool{}
				for _, v := range h {
					if img[v] {
						hInj = false
					}
					img[v] = true
				}
				hSurj := len(img) == lp.N
				if surjective != hInj || embedding != hSurj {
					t.Fatalf("f %v: surjective %v, embedding %v; pullback injective %v, surjective %v", f, surjective, embedding, hInj, hSurj)
				}
				if injective && !embedding {
					sawInjectiveNotEmbedding = true
				}
			}
			// Different maps give different pullbacks: the down-sets of Q separate the points.
			pulls := map[string]bool{}
			for _, f := range maps {
				h := make([]int, lq.N)
				for i, d := range dq {
					h[i] = indexP[Pullback(f, d)]
				}
				pulls[key(h)] = true
			}
			if len(pulls) != len(maps) {
				t.Fatalf("two maps have the same pullback")
			}
		}
	}
	if !sawInjectiveNotEmbedding {
		t.Errorf("no injective map that is not an order embedding was found")
	}
}

func key(h []int) string {
	b := make([]byte, len(h))
	for i, v := range h {
		b[i] = byte(v)
	}
	return string(b)
}

func TestZeta(t *testing.T) {
	for _, p := range upTo(5) {
		l, _ := p.Lattice()
		for m := 1; m <= 5; m++ {
			z := l.Zeta(m)
			if z.Cmp(p.Omega(m)) != 0 || z.Int64() != int64(p.OmegaBrute(m)) || z.Cmp(l.ZetaPoly(int64(m))) != 0 {
				t.Fatalf("|P| = %d, m = %d: Z = %v, Omega = %v, brute %d, poly %v", p.N, m, z, p.Omega(m), p.OmegaBrute(m), l.ZetaPoly(int64(m)))
			}
		}
		one := int64(0)
		if l.N == 1 {
			one = 1
		}
		if l.ZetaPoly(1).Int64() != 1 || l.ZetaPoly(0).Int64() != one || l.ZetaPoly(-1).Int64() != l.Mobius() {
			t.Fatalf("values at 1, 0, -1: %v %v %v, mu = %d", l.ZetaPoly(1), l.ZetaPoly(0), l.ZetaPoly(-1), l.Mobius())
		}
		if len(l.ChainCounts())-1 != p.N {
			t.Fatalf("the degree of Z(J(P), m) is not |P|")
		}
	}
	// Omega(2 + 1, m) = m^2 (m + 1) / 2, and Z(B_n, m) = m^n.
	p21, _ := New(3, func(x, y int) bool { return x == 0 && y == 1 })
	for m := 1; m <= 6; m++ {
		if got := p21.Omega(m).Int64(); got != int64(m*m*(m+1)/2) {
			t.Errorf("Omega(2 + 1, %d) = %d", m, got)
		}
		for n := 0; n <= 4; n++ {
			bl, _ := FromPoset(Boolean(n))
			want := new(big.Int).Exp(big.NewInt(int64(m)), big.NewInt(int64(n)), nil)
			if bl.Zeta(m).Cmp(want) != 0 {
				t.Errorf("Z(B_%d, %d) = %v", n, m, bl.Zeta(m))
			}
		}
	}
}

func TestMaximumAntichains(t *testing.T) {
	for _, p := range upTo(6) {
		l, _ := p.AntichainLattice()
		if !l.IsDistributive() {
			t.Fatalf("the lattice of maximum antichains is not distributive")
		}
	}
	// The doubled poset Q has a lattice of maximum antichains isomorphic to J(P).
	for _, p := range upTo(5) {
		q := p.Doubled()
		if q.Width() != p.N && p.N > 0 {
			t.Fatalf("the width of Q is not |P|")
		}
		la, as := q.AntichainLattice()
		lj, downs := p.Lattice()
		if la.N != lj.N {
			t.Fatalf("|A(Q)| = %d, |J(P)| = %d", la.N, lj.N)
		}
		// A_S has x⁺ for x in S and x⁻ for x not in S.
		idx := map[uint64]int{}
		for i, a := range as {
			idx[a] = i
		}
		for i, s := range downs {
			var a uint64
			for x := range p.N {
				if s>>uint(x)&1 == 1 {
					a |= 1 << uint(2*x+1)
				} else {
					a |= 1 << uint(2*x)
				}
			}
			k, ok := idx[a]
			if !ok && p.N > 0 {
				t.Fatalf("A_S is not a maximum antichain")
			}
			for j, s2 := range downs {
				var a2 uint64
				for x := range p.N {
					if s2>>uint(x)&1 == 1 {
						a2 |= 1 << uint(2*x+1)
					} else {
						a2 |= 1 << uint(2*x)
					}
				}
				if p.N > 0 && la.Leq[k][idx[a2]] != lj.Leq[i][j] {
					t.Fatalf("the order of the antichains is not inclusion of the down-sets")
				}
			}
		}
	}
}

func TestStable(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 2026))
	perms := permutations(5)
	for range 200 {
		pr := Random(5, rng)
		all := pr.Stable()
		count := 0
		for _, m := range perms {
			if pr.IsStable(m) {
				count++
			}
		}
		if count != len(all) || len(all) == 0 {
			t.Fatalf("stable matchings: search %d, brute %d", len(all), count)
		}
		for _, a := range all {
			if !pr.IsStable(a) {
				t.Fatalf("a listed matching is not stable")
			}
			for _, b := range all {
				j, m := pr.Join(a, b), pr.Meet(a, b)
				if !isPerm(j) || !isPerm(m) || !pr.IsStable(j) || !pr.IsStable(m) {
					t.Fatalf("the join or the meet is not a stable matching")
				}
				// j is the least upper bound in the order of the proposers.
				for _, c := range all {
					if pr.Below(a, c) && pr.Below(b, c) && !pr.Below(j, c) {
						t.Fatalf("the join is not the least upper bound")
					}
					if pr.Below(c, a) && pr.Below(c, b) && !pr.Below(c, m) {
						t.Fatalf("the meet is not the greatest lower bound")
					}
					l := pr.Meet(a, pr.Join(b, c))
					r := pr.Join(pr.Meet(a, b), pr.Meet(a, c))
					if key(l) != key(r) {
						t.Fatalf("the distributive law fails")
					}
				}
				// Each receiver gets the worse of its two proposers in the join.
				for p := range 5 {
					r := j[p]
					pa, pb := inverse(a)[r], inverse(b)[r]
					worse := pa
					if pr.RankR[r][pb] > pr.RankR[r][pa] {
						worse = pb
					}
					if worse != p {
						t.Fatalf("a receiver does not get the worse partner in the join")
					}
				}
			}
		}
		g := pr.GaleShapley()
		for _, a := range all {
			if !pr.Below(a, g) {
				t.Fatalf("the matching of Gale and Shapley is not the greatest")
			}
		}
	}
}

func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, q := range permutations(n - 1) {
		for i := 0; i <= len(q); i++ {
			r := append(append(append([]int(nil), q[:i]...), n-1), q[i:]...)
			out = append(out, r)
		}
	}
	return out
}

func isPerm(m []int) bool {
	seen := make([]bool, len(m))
	for _, v := range m {
		if seen[v] {
			return false
		}
		seen[v] = true
	}
	return true
}

func inverse(m []int) []int {
	inv := make([]int, len(m))
	for p, r := range m {
		inv[r] = p
	}
	return inv
}

func TestGadget(t *testing.T) {
	for _, p := range upTo(5) {
		if p.N == 0 {
			continue
		}
		pr := Gadget(p)
		all := pr.Stable()
		states := map[uint64]bool{}
		for _, m := range all {
			s, ok := GadgetState(m)
			if !ok {
				t.Fatalf("a stable matching has a pair across two gadgets")
			}
			if !p.IsDownSet(s) {
				t.Fatalf("the set of gadgets in state 1 is not a down-set")
			}
			states[s] = true
		}
		if len(states) != len(all) || len(all) != p.CountDownSets() {
			t.Fatalf("|P| = %d: %d stable matchings, %d down-sets", p.N, len(all), p.CountDownSets())
		}
		// M is below M' for the proposers exactly when the state set of M' is inside that of M. The join and the
		// meet are stable, and they obey the distributive law; these lattices have up to 20 elements.
		for _, a := range all {
			sa, _ := GadgetState(a)
			for _, b := range all {
				sb, _ := GadgetState(b)
				if pr.Below(a, b) != (sb&sa == sb) {
					t.Fatalf("the order of the matchings is not reverse inclusion")
				}
				if !pr.IsStable(pr.Join(a, b)) || !pr.IsStable(pr.Meet(a, b)) {
					t.Fatalf("the join or the meet is not stable")
				}
				for _, c := range all {
					if key(pr.Meet(a, pr.Join(b, c))) != key(pr.Join(pr.Meet(a, b), pr.Meet(a, c))) {
						t.Fatalf("the distributive law fails")
					}
				}
			}
		}
	}
}

func TestBounds(t *testing.T) {
	for _, p := range upTo(6) {
		w, h, c := p.Width(), p.Height(), p.CountDownSets()
		if 1<<uint(w) > c {
			t.Fatalf("2^w > |J(P)|")
		}
		hi, prod := 1, 1
		chains := p.ChainCover()
		if len(chains) != w {
			t.Fatalf("the chain cover has %d chains, the width is %d", len(chains), w)
		}
		for _, ch := range chains {
			hi *= h + 1
			prod *= len(ch) + 1
		}
		if c > prod || prod > hi {
			t.Fatalf("|J(P)| = %d, product %d, (h + 1)^w = %d", c, prod, hi)
		}
		// The coordinates of the chains give an embedding into a product of w chains that keeps joins and meets.
		downs := p.DownSets()
		for _, d := range downs {
			vd := Coordinates(chains, d)
			for _, e := range downs {
				ve := Coordinates(chains, e)
				leq := true
				for i := range vd {
					leq = leq && vd[i] <= ve[i]
				}
				if leq != (d&e == d) {
					t.Fatalf("the coordinates do not give an order embedding")
				}
				vu, vi := Coordinates(chains, d|e), Coordinates(chains, d&e)
				for i := range vd {
					if vu[i] != max(vd[i], ve[i]) || vi[i] != min(vd[i], ve[i]) {
						t.Fatalf("union and intersection are not max and min")
					}
				}
			}
		}
		// The standard example inside J(P): D_i = ↓a_i and E_j = ↓(A minus a_j), with D_i ⊆ E_j exactly when i != j.
		if p.N == 0 {
			continue
		}
		a := p.MaxAntichains()[0]
		var elems []int
		for x := range p.N {
			if a>>uint(x)&1 == 1 {
				elems = append(elems, x)
			}
		}
		down := func(s uint64) uint64 {
			var d uint64
			for x := range p.N {
				if s>>uint(x)&1 == 1 {
					d |= p.Below[x] | 1<<uint(x)
				}
			}
			return d
		}
		for i, x := range elems {
			di := down(1 << uint(x))
			for j, y := range elems {
				ej := down(a &^ (1 << uint(y)))
				if (di&ej == di) != (i != j) {
					t.Fatalf("the standard example fails")
				}
			}
		}
	}
}

func TestPreorders(t *testing.T) {
	want := []int{1, 1, 4, 29, 355}
	for n, w := range want {
		pre := Preorders(n)
		if len(pre) != w || SetSublattices(n) != w {
			t.Errorf("n = %d: %d preorders, %d sublattices, want %d", n, len(pre), SetSublattices(n), w)
		}
		fams := map[uint64]bool{}
		for _, r := range pre {
			fams[PreorderFamily(n, r)] = true
		}
		if len(fams) != w {
			t.Errorf("n = %d: different preorders give the same family", n)
		}
	}
}

func TestExamples(t *testing.T) {
	// The divisors of 360: 24 elements, the join-irreducible elements are the six prime powers.
	d, p := Divisors(360)
	l, err := FromPoset(p)
	if err != nil || len(d) != 24 || !l.IsDistributive() {
		t.Fatalf("divisors of 360")
	}
	q, irr := l.Irr()
	var got []int
	for _, j := range irr {
		got = append(got, d[j])
	}
	if key(got) != key([]int{2, 3, 4, 5, 8, 9}) {
		t.Errorf("join-irreducible divisors of 360: %v", got)
	}
	three, _ := New(6, func(x, y int) bool { return x < y && (y < 3 || (x >= 3 && y < 5)) })
	if !Isomorphic(q, three) || three.Extensions().Int64() != 60 {
		t.Errorf("Irr(D_360) is not 3 + 2 + 1, or e = %v", three.Extensions())
	}
	// The divisors of 72.
	d, p = Divisors(72)
	l, _ = FromPoset(p)
	_, irr = l.Irr()
	got = nil
	for _, j := range irr {
		got = append(got, d[j])
	}
	if key(got) != key([]int{2, 3, 4, 8, 9}) || len(d) != 12 {
		t.Errorf("join-irreducible divisors of 72: %v", got)
	}
	// 2 + 1 and the zigzag a < b > c < d.
	p21, _ := New(3, func(x, y int) bool { return x == 0 && y == 1 })
	zig, _ := New(4, func(x, y int) bool { return (x == 0 && y == 1) || (x == 2 && y == 1) || (x == 2 && y == 3) })
	if p21.CountDownSets() != 6 || zig.CountDownSets() != 8 || zig.Extensions().Int64() != 5 || zig.Width() != 2 {
		t.Errorf("2 + 1: %d, zigzag: %d down-sets, %v extensions", p21.CountDownSets(), zig.CountDownSets(), zig.Extensions())
	}
	// Partitions in an a x b box: binomial(a + b, a) down-sets of the grid; 10 and 5 maximal chains for 2 x 3.
	for a := 1; a <= 4; a++ {
		for b := 1; b <= 4; b++ {
			want := new(big.Int).Binomial(int64(a+b), int64(a)).Int64()
			if got := Grid(a, b).CountDownSets(); int64(got) != want {
				t.Errorf("box %d x %d: %d, want %d", a, b, got, want)
			}
		}
	}
	if Grid(2, 3).Extensions().Int64() != 5 {
		t.Errorf("e(2 x 3) = %v", Grid(2, 3).Extensions())
	}
	// A distributive lattice with 7 elements: P = (1 + 2) with a new top.
	p7, _ := New(4, func(x, y int) bool { return (x == 1 && y == 2) || (y == 3 && x < 3) })
	if p7.CountDownSets() != 7 {
		t.Errorf("(1 + 2) with a top: %d down-sets", p7.CountDownSets())
	}
	// D_360 is graded of rank 6 and has 60 maximal chains.
	_, p = Divisors(360)
	l, _ = FromPoset(p)
	if bs := l.ChainCounts(); len(bs)-1 != 6 || bs[6].Int64() != 60 {
		t.Errorf("maximal chains of D_360: %v", bs)
	}
	// The map f from the antichain {1, 2, 3, 4} (here 0, 1, 2, 3) onto 2 + 1 (a = 0 < b = 1, c = 2): f(1) = a,
	// f(2) = b, f(3) = f(4) = c. The image of f* is the six sets below, written with the elements 1, ..., 4.
	f := []int{0, 1, 2, 2}
	var img []string
	for _, d := range p21.DownSets() {
		e := Pullback(f, d)
		w := ""
		for x := range 4 {
			if e>>uint(x)&1 == 1 {
				w += string(rune('1' + x))
			}
		}
		img = append(img, w)
	}
	if strings.Join(img, " ") != " 1 34 12 134 1234" {
		t.Errorf("image of f*: %q", strings.Join(img, " "))
	}
}

func TestStableExample(t *testing.T) {
	// The problem of size 4 of Section 5.7: proposers A, B, C, D and receivers 1, 2, 3, 4, numbered from 0.
	pr := NewProblem([][]int{{0, 2, 1, 3}, {2, 0, 1, 3}, {3, 1, 2, 0}, {1, 3, 2, 0}},
		[][]int{{3, 2, 0, 1}, {0, 2, 1, 3}, {2, 0, 3, 1}, {1, 2, 3, 0}})
	want := [][]int{{1, 3, 2, 0}, {2, 3, 1, 0}, {0, 3, 1, 2}, {2, 1, 3, 0}, {0, 1, 3, 2}, {0, 2, 3, 1}}
	all := pr.Stable()
	if len(all) != len(want) {
		t.Fatalf("%d stable matchings", len(all))
	}
	found := map[string]bool{}
	for _, m := range all {
		found[key(m)] = true
	}
	for _, m := range want {
		if !found[key(m)] {
			t.Errorf("missing %v", m)
		}
	}
	if key(pr.Join(want[2], want[3])) != key(want[4]) || key(pr.Meet(want[2], want[3])) != key(want[1]) {
		t.Errorf("M_3 join M_4 or M_3 meet M_4 is wrong")
	}
	if key(pr.GaleShapley()) != key(want[5]) {
		t.Errorf("Gale-Shapley gives %v", pr.GaleShapley())
	}
	leq := make([][]bool, 6)
	for i := range want {
		leq[i] = make([]bool, 6)
		for j := range want {
			leq[i][j] = pr.Below(want[i], want[j])
		}
	}
	l, _ := NewLattice(leq)
	q, irr := l.Irr()
	diamond, _ := New(4, func(x, y int) bool { return x < y && !(x == 1 && y == 2) })
	if key(irr) != key([]int{1, 2, 3, 5}) || !Isomorphic(q, diamond) {
		t.Errorf("join-irreducible matchings %v", irr)
	}
}

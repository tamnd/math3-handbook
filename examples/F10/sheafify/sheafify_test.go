package sheafify

import (
	"math/rand"
	"testing"
)

func chain(n int) *Cat { return Poset(n, func(a, b int) bool { return a <= b }) }

// five returns the poset y < d < x1, x2 < c, with y = 0, d = 1, x1 = 2,
// x2 = 3 and c = 4, and the topology J_X for X = {y, x1, x2}.
func five() (*Cat, Topology) {
	up := [][]int{{0, 1, 2, 3, 4}, {1, 2, 3, 4}, {2, 4}, {3, 4}, {4}}
	C := Poset(5, func(a, b int) bool {
		for _, v := range up[a] {
			if v == b {
				return true
			}
		}
		return false
	})
	return C, PosetTopology(C, []bool{true, false, true, true, false})
}

// fiveP is the presheaf of the five stages: one element at y, two at the
// other stages, identities between d, x1, x2 and c.
func fiveP(C *Cat) Presheaf {
	size := []int{1, 2, 2, 2, 2}
	P := Presheaf{Size: size, Act: make([][]int, C.Arrows())}
	for f := range C.Dom {
		P.Act[f] = make([]int, size[C.Cod[f]])
		for x := range P.Act[f] {
			if C.Dom[f] != 0 {
				P.Act[f][x] = x
			}
		}
	}
	return P
}

// random returns a quotient of a sum of k representables by the
// congruence that r random identifications generate.
func random(C *Cat, rng *rand.Rand, k, r int) Presheaf {
	S := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for i := 0; i < k; i++ {
		Y := C.Representable(rng.Intn(C.Objects))
		for f := range C.Dom {
			for _, v := range Y.Act[f] {
				S.Act[f] = append(S.Act[f], v+S.Size[C.Dom[f]])
			}
		}
		for c := range S.Size {
			S.Size[c] += Y.Size[c]
		}
	}
	up := make([][]int, C.Objects)
	for c := range up {
		up[c] = make([]int, S.Size[c])
		for x := range up[c] {
			up[c][x] = x
		}
	}
	for i := 0; i < r; i++ {
		c := rng.Intn(C.Objects)
		if S.Size[c] > 1 {
			up[c][find(up[c], rng.Intn(S.Size[c]))] = find(up[c], rng.Intn(S.Size[c]))
		}
	}
	for grew := true; grew; {
		grew = false
		for f := range C.Dom {
			c, d := C.Cod[f], C.Dom[f]
			for x := 0; x < S.Size[c]; x++ {
				a, b := find(up[d], S.Act[f][x]), find(up[d], S.Act[f][find(up[c], x)])
				if a != b {
					up[d][a] = b
					grew = true
				}
			}
		}
	}
	num := make([]map[int]int, C.Objects)
	Q := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := range num {
		num[c] = map[int]int{}
		for x := range up[c] {
			if _, ok := num[c][find(up[c], x)]; !ok {
				num[c][find(up[c], x)] = len(num[c])
			}
		}
		Q.Size[c] = len(num[c])
	}
	for f := range C.Dom {
		c, d := C.Cod[f], C.Dom[f]
		Q.Act[f] = make([]int, Q.Size[c])
		for x := 0; x < S.Size[c]; x++ {
			Q.Act[f][num[c][find(up[c], x)]] = num[d][find(up[d], S.Act[f][x])]
		}
	}
	return Q
}

type site struct {
	name string
	C    *Cat
}

func sites() []site {
	two, _ := OpenSets([]uint{0, 1, 2, 3})
	fiveC, _ := five()
	idem := Monoid([][]int{{0, 1}, {1, 1}}, 0)
	z2 := Monoid([][]int{{0, 1}, {1, 0}}, 0)
	grpd := Concrete([]int{2, 2, 1}, []Fn{{0, 0, []int{1, 0}}, {0, 1, []int{0, 1}}, {1, 0, []int{0, 1}}})
	return []site{{"chain2", chain(2)}, {"chain3", chain(3)}, {"two points", two}, {"five", fiveC},
		{"graphs", Graphs()}, {"idempotent", idem}, {"Z/2", z2}, {"groupoid", grpd}}
}

func sizes(P Presheaf) []int { return append([]int(nil), P.Size...) }

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

func TestSites(t *testing.T) {
	for _, s := range sites() {
		if err := s.C.Check(); err != nil {
			t.Fatal(s.name, err)
		}
	}
	if err := InjOp(3).Check(); err != nil {
		t.Fatal(err)
	}
}

// The constant presheaf with two values on the discrete space {p, q}.
func TestTwoPoints(t *testing.T) {
	C, J := OpenSets([]uint{0, 1, 2, 3}) // empty, {p}, {q}, X
	P := C.Constant(2)
	A := C.PlusOf(P, J)
	B := C.PlusOf(A.P, J)
	if !equal(sizes(A.P), []int{1, 2, 2, 2}) || !equal(sizes(B.P), []int{1, 2, 2, 4}) {
		t.Fatal(sizes(A.P), sizes(B.P))
	}
	if C.IsSeparated(P, J) || !C.IsSeparated(A.P, J) || C.IsSheaf(A.P, J) || !C.IsSheaf(B.P, J) {
		t.Fatal("steps")
	}
}

func TestFive(t *testing.T) {
	C, J := five()
	P := fiveP(C)
	if err := C.CheckPresheaf(P); err != nil {
		t.Fatal(err)
	}
	A := C.PlusOf(P, J)
	B := C.PlusOf(A.P, J)
	if !equal(sizes(A.P), []int{1, 1, 2, 2, 2}) || !equal(sizes(B.P), []int{1, 1, 2, 2, 4}) {
		t.Fatal(sizes(A.P), sizes(B.P))
	}
	if C.IsSheaf(A.P, J) || !C.IsSheaf(B.P, J) {
		t.Fatal("steps")
	}
	for c := 0; c < C.Objects; c++ {
		if J[c][0] {
			t.Fatal("a stage of the five is covered by the empty sieve")
		}
	}
}

// thm:shfs-plus and the formula with the smallest covering sieve.
func TestPlus(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	runs, twoSteps := 0, 0
	for _, s := range sites() {
		C := s.C
		for _, J := range C.Topologies() {
			for i := 0; i < 12; i++ {
				P := random(C, rng, 1+rng.Intn(2), rng.Intn(4))
				if err := C.CheckPresheaf(P); err != nil {
					t.Fatal(err)
				}
				A := C.PlusOf(P, J)
				if err := C.CheckPresheaf(A.P); err != nil {
					t.Fatal(s.name, err)
				}
				if !C.IsNatural(P, A.P, A.Eta) {
					t.Fatal(s.name, "eta is not natural")
				}
				if !C.IsSeparated(A.P, J) {
					t.Fatal(s.name, "P+ is not separated")
				}
				if C.IsSeparated(P, J) && !C.IsSheaf(A.P, J) {
					t.Fatal(s.name, "P separated, P+ not a sheaf")
				}
				if C.IsSheaf(P, J) && !IsIso(P, A.P, A.Eta) {
					t.Fatal(s.name, "P a sheaf, eta not iso")
				}
				for c := 0; c < C.Objects; c++ {
					if n := len(C.Families(P, C.MinCover(J, c))); n != A.P.Size[c] {
						t.Fatal(s.name, "smallest cover", n, A.P.Size[c])
					}
				}
				if !C.IsSheaf(A.P, J) {
					twoSteps++
				}
				B := C.PlusOf(A.P, J)
				if !C.IsSheaf(B.P, J) {
					t.Fatal(s.name, "P++ is not a sheaf")
				}
				runs++
			}
		}
	}
	t.Log("presheaves tested:", runs, "with P+ not a sheaf:", twoSteps)
}

// The universal property: maps aP -> F correspond to maps P -> F.
func TestUniversal(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for _, s := range sites()[:5] {
		C := s.C
		for _, J := range C.Topologies() {
			P := random(C, rng, 1, rng.Intn(3))
			aP, eta := C.Sheafify(P, J)
			for _, F := range []Presheaf{func() Presheaf { F, _ := C.Sheafify(C.Constant(2), J); return F }(),
				func() Presheaf { O, _ := C.Omega(J); return O }()} {
				if !C.IsSheaf(F, J) {
					t.Fatal(s.name, "test object is not a sheaf")
				}
				big, small := C.Nats(aP, F), C.Nats(P, F)
				seen := map[string]bool{}
				for _, m := range big {
					seen[keyMap(Compose(m, eta))] = true
				}
				if len(big) != len(small) || len(seen) != len(big) {
					t.Fatal(s.name, "universal property", len(big), len(small), len(seen))
				}
			}
		}
	}
}

func keyMap(m Map) string {
	b := []byte{}
	for _, r := range m {
		for _, v := range r {
			b = append(b, byte(v))
		}
		b = append(b, 255)
	}
	return string(b)
}

// prop:shfs-local-iso on quotient maps and inclusions, and the covering
// sieves as the sieves that a makes isomorphisms.
func TestLocalIso(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	count := map[bool]int{}
	defer func() { t.Log("inclusions made isomorphisms and not:", count[true], count[false]) }()
	for _, s := range sites() {
		C := s.C
		for _, J := range C.Topologies() {
			for i := 0; i < 8; i++ {
				P := random(C, rng, 2, rng.Intn(3))
				A := C.PlusOf(P, J)
				// eta is locally injective and locally surjective
				if !C.LocallyInjective(P, A.Eta, J) || !C.LocallySurjective(P, A.P, A.Eta, J) {
					t.Fatal(s.name, "eta")
				}
				// the inclusion of the subpresheaf generated by one element
				c := rng.Intn(C.Objects)
				if P.Size[c] == 0 {
					continue
				}
				sub, incl := generated(C, P, c, rng.Intn(P.Size[c]))
				aS, _ := C.Sheafify(sub, J)
				aP, _ := C.Sheafify(P, J)
				iso := IsIso(aS, aP, C.SheafifyMap(sub, P, incl, J))
				local := C.LocallySurjective(sub, P, incl, J)
				if iso != local {
					t.Fatal(s.name, "inclusion", iso, local)
				}
				count[iso]++
			}
			for c := 0; c < C.Objects; c++ {
				Y := C.Representable(c)
				for _, S := range C.Sieves(c) {
					sub, incl := sieveSub(C, Y, c, S)
					aS, _ := C.Sheafify(sub, J)
					aY, _ := C.Sheafify(Y, J)
					if IsIso(aS, aY, C.SheafifyMap(sub, Y, incl, J)) != J[c][S] {
						t.Fatal(s.name, "covering sieve", S)
					}
				}
			}
		}
	}
}

// generated returns the subpresheaf of P generated by x in P(c), and its
// inclusion.
func generated(C *Cat, P Presheaf, c, x int) (Presheaf, Map) {
	in := make([]map[int]bool, C.Objects)
	for d := range in {
		in[d] = map[int]bool{}
	}
	for _, f := range C.Into(c) {
		in[C.Dom[f]][P.Act[f][x]] = true
	}
	return restrict(C, P, in)
}

func sieveSub(C *Cat, Y Presheaf, c int, S Sieve) (Presheaf, Map) {
	in := make([]map[int]bool, C.Objects)
	for d := range in {
		in[d] = map[int]bool{}
	}
	pos := map[int]int{}
	count := make([]int, C.Objects)
	for _, f := range C.Into(c) {
		pos[f] = count[C.Dom[f]]
		count[C.Dom[f]]++
	}
	for _, f := range S.Members() {
		in[C.Dom[f]][pos[f]] = true
	}
	return restrict(C, Y, in)
}

// restrict returns the subpresheaf with the elements in, which must be
// closed under the action, and its inclusion.
func restrict(C *Cat, P Presheaf, in []map[int]bool) (Presheaf, Map) {
	incl := make(Map, C.Objects)
	at := make([]map[int]int, C.Objects)
	Q := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for d := range in {
		at[d] = map[int]int{}
		incl[d] = []int{}
		for x := 0; x < P.Size[d]; x++ {
			if in[d][x] {
				at[d][x] = len(incl[d])
				incl[d] = append(incl[d], x)
			}
		}
		Q.Size[d] = len(incl[d])
	}
	for f := range C.Dom {
		Q.Act[f] = []int{}
		for _, x := range incl[C.Cod[f]] {
			k, ok := at[C.Dom[f]][P.Act[f][x]]
			if !ok {
				panic("not closed")
			}
			Q.Act[f] = append(Q.Act[f], k)
		}
	}
	return Q, incl
}

// The four topologies on graphs of Chapter 2 and the graph with the edges
// u -> v, u -> v and v -> v.
func TestGraphs(t *testing.T) {
	C := Graphs()
	G := Graph(2, [][2]int{{0, 1}, {0, 1}, {1, 1}})
	none := []map[Sieve]bool{{}, {}}
	st := []map[Sieve]bool{{}, {Sieve(1<<2 | 1<<3): true}}
	empty := []map[Sieve]bool{{0: true}, {}}
	all := []map[Sieve]bool{{0: true}, {0: true}}
	want := [][]int{{2, 3}, {2, 4}, {1, 3}, {1, 1}}
	for i, gen := range [][]map[Sieve]bool{none, st, empty, all} {
		J := C.Generated(gen)
		if !C.IsTopology(J) {
			t.Fatal("not a topology", i)
		}
		aG, _ := C.Sheafify(G, J)
		if !equal(sizes(aG), want[i]) {
			t.Fatal("graph", i, sizes(aG))
		}
	}
	t.Log("graphs have", len(C.Topologies()), "topologies")
}

// The exercise on the chain [2]: P(1) = {a, b, c}, P(0) = {u, v}, with
// a·i = b·i = u and c·i = v.
func TestChainTwo(t *testing.T) {
	C := chain(2) // arrows: 0 -> 0, 0 -> 1, 1 -> 1
	P := Presheaf{Size: []int{2, 3}, Act: make([][]int, 3)}
	for f := range C.Dom {
		switch {
		case C.Dom[f] == 0 && C.Cod[f] == 0:
			P.Act[f] = []int{0, 1}
		case C.Dom[f] == 1:
			P.Act[f] = []int{0, 1, 2}
		default:
			P.Act[f] = []int{0, 0, 1}
		}
	}
	if err := C.CheckPresheaf(P); err != nil {
		t.Fatal(err)
	}
	got := map[[2]int]bool{}
	for _, J := range C.Topologies() {
		aP, _ := C.Sheafify(P, J)
		got[[2]int{aP.Size[0], aP.Size[1]}] = true
	}
	for _, w := range [][2]int{{2, 3}, {1, 3}, {2, 2}, {1, 1}} {
		if !got[w] {
			t.Fatal("chain", got)
		}
	}
}

// One plus step is enough on a groupoid.
func TestGroupoid(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	C := sites()[7].C
	for _, J := range C.Topologies() {
		for i := 0; i < 30; i++ {
			P := random(C, rng, 1+rng.Intn(3), rng.Intn(4))
			if !C.IsSheaf(C.PlusOf(P, J).P, J) {
				t.Fatal("groupoid")
			}
		}
	}
}

// The nonempty finite sets with injections, cut at three elements.
func TestInjOp(t *testing.T) {
	C := InjOp(3)
	if C.Arrows() != 20 || !C.Square() || !C.IsTopology(C.Atomic()) {
		t.Fatal("InjOp", C.Arrows())
	}
	for c := 0; c < C.Objects; c++ {
		Y := C.Representable(c)
		terminal := true
		for d := 0; d < C.Objects; d++ {
			if Y.Size[d] != 1 {
				terminal = false
			}
		}
		if terminal {
			t.Fatal("terminal object", c)
		}
	}
	J := C.Atomic()
	one := C.Constant(1)
	if !C.IsSheaf(one, J) {
		t.Fatal("1 is not a sheaf")
	}
	Y := C.Representable(0)
	bang := make(Map, C.Objects)
	for d := range bang {
		bang[d] = make([]int, Y.Size[d])
	}
	if !C.LocallySurjective(Y, one, bang, J) {
		t.Fatal("y(1) -> 1")
	}
	O, closed := C.Omega(J)
	for c := range closed {
		if len(closed[c]) != 2 {
			t.Fatal("closed sieves of the atomic topology", c, len(closed[c]))
		}
	}
	_ = O
}

// Omega is a sheaf and classifies the subsheaves of small sheaves.
func TestOmega(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for _, s := range sites() {
		C := s.C
		for _, J := range C.Topologies() {
			O, _ := C.Omega(J)
			if err := C.CheckPresheaf(O); err != nil || !C.IsSheaf(O, J) {
				t.Fatal(s.name, "Omega", err)
			}
			P := random(C, rng, 1, rng.Intn(3))
			F, _ := C.Sheafify(P, J)
			if n := subsheaves(C, F, J); n != len(C.Nats(F, O)) {
				t.Fatal(s.name, "classifier", n)
			}
		}
	}
	C, J := OpenSets([]uint{0, 1, 2, 3})
	_, closed := C.Omega(J)
	if len(closed[3]) != 4 || len(closed[0]) != 1 {
		t.Fatal("discrete space")
	}
}

// subsheaves counts the subpresheaves of F that are sheaves.
func subsheaves(C *Cat, F Presheaf, J Topology) int {
	total := 0
	for _, s := range F.Size {
		total += s
	}
	if total > 16 {
		panic("too big")
	}
	n := 0
	for mask := 0; mask < 1<<total; mask++ {
		in := make([]map[int]bool, C.Objects)
		k := 0
		for c := range in {
			in[c] = map[int]bool{}
			for x := 0; x < F.Size[c]; x++ {
				if mask&(1<<k) != 0 {
					in[c][x] = true
				}
				k++
			}
		}
		closed := true
		for f := range C.Dom {
			for x := range in[C.Cod[f]] {
				if !in[C.Dom[f]][F.Act[f][x]] {
					closed = false
				}
			}
		}
		if !closed {
			continue
		}
		A, _ := restrict(C, F, in)
		if C.IsSheaf(A, J) {
			n++
		}
	}
	return n
}

// Epis of sheaves are the locally surjective maps: test against the maps
// into Omega.
func TestEpi(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	count := map[bool]int{}
	defer func() { t.Log("epis and other maps:", count[true], count[false]) }()
	for _, s := range sites()[:6] {
		C := s.C
		for _, J := range C.Topologies() {
			O, _ := C.Omega(J)
			F, _ := C.Sheafify(random(C, rng, 1, rng.Intn(3)), J)
			G, _ := C.Sheafify(random(C, rng, 1, rng.Intn(3)), J)
			toO := C.Nats(G, O)
			for _, phi := range C.Nats(F, G) {
				epi := true
				seen := map[string]bool{}
				for _, psi := range toO {
					k := keyMap(Compose(psi, phi))
					if seen[k] {
						epi = false
					}
					seen[k] = true
				}
				if epi != C.LocallySurjective(F, G, phi, J) {
					t.Fatal(s.name, "epi")
				}
				count[epi]++
			}
		}
	}
}

// Two subsheaves of 1 on the discrete space {p, q} whose union is not a
// sheaf.
func TestUnion(t *testing.T) {
	C, J := OpenSets([]uint{0, 1, 2, 3})
	one := C.Constant(1)
	in := []map[int]bool{{0: true}, {0: true}, {0: true}, {}} // the union of A and B
	U, _ := restrict(C, one, in)
	if C.IsSheaf(U, J) {
		t.Fatal("union")
	}
	aU, _ := C.Sheafify(U, J)
	if !equal(sizes(aU), []int{1, 1, 1, 1}) {
		t.Fatal(sizes(aU))
	}
}

func TestPairOrbits(t *testing.T) {
	for n := 4; n <= 6; n++ {
		if k := PairOrbits(n); k != 7 {
			t.Fatal(n, k)
		}
	}
	if PairOrbits(3) != 6 {
		t.Fatal("n = 3")
	}
}

// The closed sieves on the three spaces with two points, and a presheaf
// that is not separated and that one plus step makes a sheaf.
func TestTwoPointSpaces(t *testing.T) {
	for _, s := range []struct {
		opens []uint
		want  []int
	}{
		{[]uint{0, 1, 2, 3}, []int{1, 2, 2, 4}},
		{[]uint{0, 1, 3}, []int{1, 2, 3}},
		{[]uint{0, 3}, []int{1, 2}},
	} {
		C, J := OpenSets(s.opens)
		_, closed := C.Omega(J)
		for c := range closed {
			if len(closed[c]) != s.want[c] {
				t.Fatal("closed sieves", s.opens, c, len(closed[c]))
			}
		}
	}
	C, J := OpenSets([]uint{0, 1, 2, 3})
	P := Presheaf{Size: []int{2, 1, 1, 1}, Act: make([][]int, C.Arrows())}
	for f := range C.Dom {
		P.Act[f] = make([]int, P.Size[C.Cod[f]])
		if C.Dom[f] == C.Cod[f] {
			for x := range P.Act[f] {
				P.Act[f][x] = x
			}
		}
	}
	if err := C.CheckPresheaf(P); err != nil {
		t.Fatal(err)
	}
	if C.IsSeparated(P, J) || !C.IsSheaf(C.PlusOf(P, J).P, J) {
		t.Fatal("one step")
	}
}

package operators

import (
	"fmt"
	"testing"
)

// vPoset is the poset 0 < 2, 1 < 2.
func vPoset() *Cat {
	return Poset(3, func(a, b int) bool { return a == b || b == 2 })
}

// diamond is the poset 0 < 1, 0 < 2, 1 < 3, 2 < 3.
func diamond() *Cat {
	return Poset(4, func(a, b int) bool { return a&^b == 0 })
}

// graphG is the graph of Chapter 3 with the vertices u, v and the edges
// u -> v, u -> v, v -> v.
func graphG() Presheaf {
	return Presheaf{
		Size: []int{2, 3},
		Act:  [][]int{{0, 1}, {0, 1, 2}, {0, 0, 1}, {1, 1, 1}},
	}
}

// twoPoint returns the opens of the discrete space {p, q}, coded as the
// bit masks 0, 1, 2, 3 under inclusion, with the topology of open covers,
// and the presheaf with two elements at each open.
func twoPoint() (*Cat, Topology, Presheaf) {
	C := Poset(4, func(a, b int) bool { return a&^b == 0 })
	J := make(Topology, 4)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			u := 0
			for _, f := range S.Members() {
				u |= C.Dom[f]
			}
			if u == c {
				J[c][S] = true
			}
		}
	}
	P := Presheaf{Size: []int{2, 2, 2, 2}, Act: make([][]int, C.Arrows())}
	for f := range P.Act {
		P.Act[f] = []int{0, 1}
	}
	return C, J, P
}

func TestCounts(t *testing.T) {
	cases := []struct {
		name string
		C    *Cat
		want int
	}{
		{"one object", Chain(1), 2},
		{"two discrete objects", Poset(2, func(a, b int) bool { return a == b }), 4},
		{"chain 2", Chain(2), 4},
		{"chain 3", Chain(3), 8},
		{"chain 4", Chain(4), 16},
		{"V poset", vPoset(), 8},
		{"diamond", diamond(), 16},
		{"graphs", Graphs(), 4},
	}
	for _, tc := range cases {
		ops := tc.C.Operators()
		tops := tc.C.Topologies()
		if len(ops) != tc.want || len(tops) != tc.want {
			t.Errorf("%s: %d operators, %d topologies, want %d", tc.name, len(ops), len(tops), tc.want)
		}
		for _, j := range ops {
			J := tc.C.Covering(j)
			if !tc.C.IsTopology(J) {
				t.Errorf("%s: covering sieves of an operator are no topology", tc.name)
			}
			if !Equal(tc.C.FromTopology(J), j) {
				t.Errorf("%s: operator not recovered from its topology", tc.name)
			}
			for c := range j {
				for S, T := range j[c] {
					if S&^T != 0 {
						t.Errorf("%s: S is not below j(S)", tc.name)
					}
				}
			}
		}
		for _, J := range tops {
			j := tc.C.FromTopology(J)
			if !tc.C.IsOperator(j) || Index(ops, j) < 0 {
				t.Errorf("%s: operator of a topology is missing", tc.name)
			}
		}
	}
}

func TestGraphOperators(t *testing.T) {
	C := Graphs()
	ops := C.Operators()
	none := []bool{false, false}
	vert := []bool{true, false}
	all := []bool{true, true}
	if n := len(C.Subterminals()); n != 3 {
		t.Fatalf("%d subterminal graphs, want 3", n)
	}
	id, top := C.Implies(all), C.Implies(none)
	nn, orv := C.NotNot(), C.Or(vert)
	if !Equal(id, C.Or(none)) || !Equal(top, C.Or(all)) || !Equal(nn, C.Implies(vert)) {
		t.Fatal("named operators on graphs disagree")
	}
	for _, j := range []Op{id, nn, orv, top} {
		if Index(ops, j) < 0 {
			t.Fatal("named operator not in the list")
		}
	}
	if Index(ops, nn) == Index(ops, orv) || Index(ops, id) == Index(ops, top) {
		t.Fatal("named operators should differ")
	}
	if !Leq(id, nn) || !Leq(id, orv) || !Leq(nn, top) || !Leq(orv, top) || Leq(nn, orv) || Leq(orv, nn) {
		t.Fatal("the operators on graphs do not form a diamond")
	}
	if !Equal(Meet(nn, orv), id) {
		t.Fatal("meet of not not and v or is not the identity")
	}
	// The join is the smallest operator above both.
	for _, k := range ops {
		if Leq(nn, k) && Leq(orv, k) && !Equal(k, top) {
			t.Fatal("join of not not and v or is not true")
		}
	}
}

func TestPosetOperators(t *testing.T) {
	for _, C := range []*Cat{Chain(3), vPoset(), diamond()} {
		ops := C.Operators()
		n := C.Objects
		seen := map[int]int{}
		for mask := 0; mask < 1<<n; mask++ {
			X := make([]bool, n)
			for p := range X {
				X[p] = mask&(1<<p) != 0
			}
			i := Index(ops, C.FromTopology(C.PosetTopology(X)))
			if i < 0 {
				t.Fatal("J_X gives no operator")
			}
			seen[i]++
		}
		if len(seen) != len(ops) {
			t.Fatalf("%d operators of the form J_X, want %d", len(seen), len(ops))
		}
		// not not is J_X for the minimal elements.
		minimal := make([]bool, n)
		for p := range minimal {
			minimal[p] = true
			for _, f := range C.Into(p) {
				if C.Dom[f] != p {
					minimal[p] = false
				}
			}
		}
		if !Equal(C.NotNot(), C.FromTopology(C.PosetTopology(minimal))) {
			t.Fatal("not not is not J of the minimal elements")
		}
		// open for U is J_U, closed for U is J of the rest.
		for _, U := range C.Subterminals() {
			rest := make([]bool, n)
			for p := range rest {
				rest[p] = !U[p]
			}
			if !Equal(C.Implies(U), C.FromTopology(C.PosetTopology(U))) {
				t.Fatal("open operator is not J_U")
			}
			if !Equal(C.Or(U), C.FromTopology(C.PosetTopology(rest))) {
				t.Fatal("closed operator is not J of the rest")
			}
		}
	}
}

func TestOpenOrClosed(t *testing.T) {
	for _, tc := range []struct {
		name string
		C    *Cat
		want int
	}{{"chain 3", Chain(3), 6}, {"V poset", vPoset(), 8}} {
		ops := tc.C.Operators()
		got := map[int]bool{}
		for _, U := range tc.C.Subterminals() {
			got[Index(ops, tc.C.Implies(U))] = true
			got[Index(ops, tc.C.Or(U))] = true
		}
		if len(got) != tc.want {
			t.Errorf("%s: %d open or closed, want %d", tc.name, len(got), tc.want)
		}
	}
}

func TestClosure(t *testing.T) {
	C := Graphs()
	G := graphG()
	var subs []Sub
	for mask := 0; mask < 1<<5; mask++ {
		A := Sub{{mask&1 != 0, mask&2 != 0}, {mask&4 != 0, mask&8 != 0, mask&16 != 0}}
		if C.IsSub(G, A) {
			subs = append(subs, A)
		}
	}
	key := func(A Sub) string { return fmt.Sprint(A) }
	for _, j := range C.Operators() {
		for _, A := range subs {
			B := C.Closure(j, G, A)
			if !C.IsSub(G, B) || key(C.Closure(j, G, B)) != key(B) {
				t.Fatal("closure is not an idempotent subgraph")
			}
			for c := range A {
				for x := range A[c] {
					if A[c][x] && !B[c][x] {
						t.Fatal("A is not inside its closure")
					}
				}
			}
			for _, A2 := range subs {
				M := Sub{make([]bool, 2), make([]bool, 3)}
				for c := range M {
					for x := range M[c] {
						M[c][x] = A[c][x] && A2[c][x]
					}
				}
				B2 := C.Closure(j, G, A2)
				CM := C.Closure(j, G, M)
				for c := range M {
					for x := range M[c] {
						if CM[c][x] != (B[c][x] && B2[c][x]) {
							t.Fatal("closure does not keep meets")
						}
					}
				}
			}
		}
	}
}

func TestAssociated(t *testing.T) {
	C := Graphs()
	G := graphG()
	vert := []bool{true, false}
	for _, tc := range []struct {
		name       string
		j          Op
		quot, want []int
	}{
		{"not not", C.NotNot(), []int{2, 2}, []int{2, 4}},
		{"v or", C.Or(vert), []int{1, 3}, []int{1, 3}},
		{"true", C.Implies([]bool{false, false}), []int{1, 1}, []int{1, 1}},
		{"identity", C.Implies([]bool{true, true}), []int{2, 3}, []int{2, 3}},
	} {
		Q, _ := C.Quotient(tc.j, G)
		A := C.Associated(tc.j, G)
		if fmt.Sprint(Q.Size) != fmt.Sprint(tc.quot) || fmt.Sprint(A.Size) != fmt.Sprint(tc.want) {
			t.Errorf("%s: quotient %v, sheaf %v", tc.name, Q.Size, A.Size)
		}
		if !C.IsSeparated(tc.j, Q) || !C.IsSheaf(tc.j, A) {
			t.Errorf("%s: steps do not give a separated object and a sheaf", tc.name)
		}
		PP := C.Plus(tc.j, C.Plus(tc.j, G))
		if fmt.Sprint(PP.Size) != fmt.Sprint(A.Size) {
			t.Errorf("%s: plus twice gives %v", tc.name, PP.Size)
		}
	}

	S2, J, P := twoPoint()
	if !S2.IsTopology(J) {
		t.Fatal("open covers are no topology")
	}
	j := S2.FromTopology(J)
	Q, _ := S2.Quotient(j, P)
	P1 := S2.Plus(j, P)
	P2 := S2.Plus(j, P1)
	A := S2.Associated(j, P)
	got := fmt.Sprint(Q.Size, P1.Size, P2.Size, A.Size)
	if got != "[1 2 2 2] [1 2 2 2] [1 2 2 4] [1 2 2 4]" {
		t.Errorf("two points: %s", got)
	}
}

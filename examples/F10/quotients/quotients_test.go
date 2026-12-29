package quotients

import "testing"

// chain returns the poset 0 < 1 < ... < n-1 as a category.
func chain(n int) *Cat {
	C := &Cat{Objects: n, Id: make([]int, n)}
	at := map[[2]int]int{}
	for a := 0; a < n; a++ {
		for b := a; b < n; b++ {
			at[[2]int{a, b}] = len(C.Dom)
			C.Dom, C.Cod = append(C.Dom, a), append(C.Cod, b)
		}
	}
	C.Comp = make([][]int, len(C.Dom))
	for f := range C.Comp {
		C.Comp[f] = make([]int, len(C.Dom))
		for g := range C.Comp[f] {
			C.Comp[f][g] = None
			if C.Dom[f] == C.Cod[g] {
				C.Comp[f][g] = at[[2]int{C.Dom[g], C.Cod[f]}]
			}
		}
	}
	for a := 0; a < n; a++ {
		C.Id[a] = at[[2]int{a, a}]
	}
	return C
}

func checkPresentation(t *testing.T, C *Cat, P Presheaf) {
	t.Helper()
	if err := C.CheckPresheaf(P); err != nil {
		t.Fatal(err)
	}
	pr := C.Present(P)
	for _, X := range []Presheaf{pr.A, pr.B} {
		if err := C.CheckPresheaf(X); err != nil {
			t.Fatal(err)
		}
	}
	if err := C.CheckMap(pr.A, P, pr.E); err != nil {
		t.Fatal(err)
	}
	for _, m := range []Map{pr.U, pr.V} {
		if err := C.CheckMap(pr.B, pr.A, m); err != nil {
			t.Fatal(err)
		}
	}
	eu, ev := C.Compose(pr.E, pr.U), C.Compose(pr.E, pr.V)
	for c := range eu {
		for b := range eu[c] {
			if eu[c][b] != ev[c][b] {
				t.Fatalf("e does not coequalize U and V at %d", c)
			}
		}
	}
	Q, q := C.Coequalizer(pr.B, pr.A, pr.U, pr.V)
	// the map Q -> P that e induces
	ind := make(Map, C.Objects)
	for c := range ind {
		ind[c] = make([]int, Q.Size[c])
		for x, y := range q[c] {
			ind[c][y] = pr.E[c][x]
		}
	}
	if err := C.CheckMap(Q, P, ind); err != nil {
		t.Fatal(err)
	}
	if !C.IsIso(Q, P, ind) {
		t.Fatalf("the coequalizer has sizes %v, not %v", Q.Size, P.Size)
	}
	// The same quotient from the kernel pair of e, covered by representables.
	K, p1, p2 := C.KernelPair(pr.A, pr.E)
	Q2, _, err := C.Quotient(pr.A, K, p1, p2)
	if err != nil {
		t.Fatal(err)
	}
	if !sameSizes(Q2, P) {
		t.Fatalf("the quotient by the kernel pair has sizes %v", Q2.Size)
	}
}

func sameSizes(P, Q Presheaf) bool {
	for c := range P.Size {
		if P.Size[c] != Q.Size[c] {
			return false
		}
	}
	return true
}

func TestPresentGraphs(t *testing.T) {
	C := Graphs()
	checkPresentation(t, C, Graph(3, []int{0, 1, 2}, []int{1, 2, 0}))
	checkPresentation(t, C, Graph(3, []int{0, 0, 1}, []int{0, 1, 1}))
	checkPresentation(t, C, Graph(2, nil, nil))
	checkPresentation(t, C, Graph(0, nil, nil))
}

func TestPresentChain(t *testing.T) {
	C := chain(3)
	// P(2) = {0, 1} -> P(1) = {0, 1, 2} -> P(0) = {0}; the arrows of the chain act.
	P := Presheaf{Size: []int{1, 3, 2}, Act: make([][]int, C.Arrows())}
	for f := range C.Dom {
		d, c := C.Dom[f], C.Cod[f]
		P.Act[f] = make([]int, P.Size[c])
		for x := range P.Act[f] {
			switch {
			case d == c:
				P.Act[f][x] = x
			case d == 0:
				P.Act[f][x] = 0
			default: // 1 -> 2
				P.Act[f][x] = 2 * x
			}
		}
	}
	checkPresentation(t, C, P)
}

func TestEffective(t *testing.T) {
	C := Graphs()
	X := Graph(4, []int{0, 1, 2}, []int{1, 2, 3})
	Y := Graph(2, []int{0, 1}, []int{1, 0})
	m := Map{{0, 1, 0, 1}, {0, 1, 0}}
	if err := C.CheckMap(X, Y, m); err != nil {
		t.Fatal(err)
	}
	K, p1, p2 := C.KernelPair(X, m)
	if err := C.CheckPresheaf(K); err != nil {
		t.Fatal(err)
	}
	Q, q, err := C.Quotient(X, K, p1, p2)
	if err != nil {
		t.Fatal(err)
	}
	K2, s1, s2 := C.KernelPair(X, q)
	if !C.SameRelation(X, K, p1, p2, K2, s1, s2) {
		t.Fatal("the kernel pair of the quotient is not K")
	}
	if Q.Size[0] != 2 || Q.Size[1] != 2 {
		t.Fatalf("the quotient has sizes %v", Q.Size)
	}
}

func TestNotTransitive(t *testing.T) {
	C := chain(1)
	P := Presheaf{Size: []int{3}, Act: [][]int{{0, 1, 2}}}
	pairs := [][2]int{{0, 0}, {1, 1}, {2, 2}, {0, 1}, {1, 0}, {1, 2}, {2, 1}}
	R := Presheaf{Size: []int{len(pairs)}, Act: [][]int{make([]int, len(pairs))}}
	r1, r2 := Map{make([]int, len(pairs))}, Map{make([]int, len(pairs))}
	for i, p := range pairs {
		R.Act[0][i] = i
		r1[0][i], r2[0][i] = p[0], p[1]
	}
	if _, _, err := C.Quotient(P, R, r1, r2); err == nil {
		t.Fatal("a relation that is not transitive was accepted")
	}
}

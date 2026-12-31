package structures

import (
	"math/big"
	"testing"
)

// The four tables of Section 11.1, each on the indices 0, 1, 2, 3.
var (
	// Z4: the integers modulo 4 under addition, names 0, 1, 2, 3.
	Z4 = Op{{0, 1, 2, 3}, {1, 2, 3, 0}, {2, 3, 0, 1}, {3, 0, 1, 2}}
	// Rot: the numbers 1, -1, i, -i under multiplication, in this order.
	Rot = Op{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 1, 0}, {3, 2, 0, 1}}
	// U8: the units 1, 3, 5, 7 modulo 8 under multiplication, in this order.
	U8 = Op{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}}
	// V4: the Klein four-group with the names e, a, b, c, in this order.
	V4 = Op{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}}
)

// Section 11.1: Z4 and Rot are isomorphic, U8 and V4 are isomorphic, and Z4 and V4 are not.
func TestOpeningTables(t *testing.T) {
	for name, op := range map[string]Op{"Z4": Z4, "Rot": Rot, "U8": U8, "V4": V4} {
		if !IsGroup(op) {
			t.Errorf("%s is not a group table", name)
		}
	}
	if n := len(Isos(Z4, Rot)); n != 2 {
		t.Errorf("%d isomorphisms Z4 -> Rot, want 2", n)
	}
	if n := len(Isos(U8, V4)); n != 6 {
		t.Errorf("%d isomorphisms U8 -> V4, want 6", n)
	}
	for _, pair := range [][2]Op{{Z4, V4}, {Z4, U8}, {Rot, V4}, {Rot, U8}} {
		if n := len(Isos(pair[0], pair[1])); n != 0 {
			t.Errorf("%d isomorphisms between a cyclic table and a Klein table, want 0", n)
		}
	}
	// The isomorphism 0 -> 1, 1 -> i, 2 -> -1, 3 -> -i of exercise exr:sipr-opening-iso.
	if !Respects(Perm{0, 2, 1, 3}, Z4, Rot) {
		t.Errorf("0 -> 1, 1 -> i, 2 -> -1, 3 -> -i does not respect the tables")
	}
	if !HasElementOfOrder4(Z4, 0) || HasElementOfOrder4(V4, 0) {
		t.Errorf("element of order 4: Z4 should have one and V4 none")
	}
}

// Section 11.5 and exercise exr:sipr-magma-count: 16 tables on 2 names in 10 classes, 19683 tables on 3 names in
// 3330 classes; the associative ones are 8 tables in 5 classes and 113 tables in 24 classes.
func TestMagmaClasses(t *testing.T) {
	cases := []struct{ n, tables, classes, assoc, assocClasses int }{
		{2, 16, 10, 8, 5},
		{3, 19683, 3330, 113, 24},
	}
	for _, c := range cases {
		ops := AllOps(c.n)
		if len(ops) != c.tables {
			t.Errorf("n=%d: %d tables, want %d", c.n, len(ops), c.tables)
		}
		classes := Classes(ops)
		if len(classes) != c.classes {
			t.Errorf("n=%d: %d classes, want %d", c.n, len(classes), c.classes)
		}
		var assoc []Op
		for _, op := range ops {
			if Associative(op) {
				assoc = append(assoc, op)
			}
		}
		if len(assoc) != c.assoc {
			t.Errorf("n=%d: %d associative tables, want %d", c.n, len(assoc), c.assoc)
		}
		if k := len(Classes(assoc)); k != c.assocClasses {
			t.Errorf("n=%d: %d associative classes, want %d", c.n, k, c.assocClasses)
		}
	}
}

// Orbit and stabilizer: each class has n!/|Aut| tables, so the sum of 1/|Aut| over the classes is
// (number of tables)/n!: 16/2 = 8 and 19683/6 = 6561/2.
func TestOrbitStabilizer(t *testing.T) {
	want := map[int]*big.Rat{2: big.NewRat(8, 1), 3: big.NewRat(6561, 2)}
	fact := map[int]int{2: 2, 3: 6}
	for n, w := range want {
		classes := Classes(AllOps(n))
		for _, class := range classes {
			if len(class)*len(Aut(class[0])) != fact[n] {
				t.Errorf("n=%d: class of %d tables with %d automorphisms", n, len(class), len(Aut(class[0])))
			}
		}
		if got := SumInverseAut(classes); got.Cmp(w) != 0 {
			t.Errorf("n=%d: sum of 1/|Aut| = %s, want %s", n, got, w)
		}
	}
}

// Section 11.5 and exercise exr:sipr-sixteen: 16 group tables on 4 names, 12 cyclic with 2 automorphisms each and 4
// of Klein with 6 automorphisms each, so 16 = 24/2 + 24/6.
func TestGroupTablesOnFour(t *testing.T) {
	gs := GroupOps(4)
	if len(gs) != 16 {
		t.Fatalf("%d group tables on 4 names, want 16", len(gs))
	}
	cyclic, klein := 0, 0
	for _, g := range gs {
		auts := len(Aut(g))
		if HasElementOfOrder4(g, Unit(g)) {
			cyclic++
			if auts != 2 || len(Isos(g, Z4)) != 2 {
				t.Errorf("cyclic table with %d automorphisms", auts)
			}
		} else {
			klein++
			if auts != 6 || len(Isos(g, V4)) != 6 {
				t.Errorf("Klein table with %d automorphisms", auts)
			}
		}
	}
	if cyclic != 12 || klein != 4 {
		t.Errorf("%d cyclic and %d Klein tables, want 12 and 4", cyclic, klein)
	}
	if k := len(Classes(gs)); k != 2 {
		t.Errorf("%d classes of group tables, want 2", k)
	}
	// Each group table is fixed by its operation: the unit and the inverses are determined by it.
	for _, g := range gs {
		if Unit(g) < 0 {
			t.Errorf("group table without a unit")
		}
	}
}

// Section 11.5: the partial orders on 2 names are 3 in 2 classes, with 2 and 1 automorphisms; on 3 names they are
// 19 in 5 classes. A bijection that is monotone need not have a monotone inverse.
func TestPartialOrders(t *testing.T) {
	two := PartialOrders(2)
	if len(two) != 3 {
		t.Errorf("%d partial orders on 2 names, want 3", len(two))
	}
	k, auts := OrderClasses(two)
	if k != 2 || auts[0]*auts[1] != 2 {
		t.Errorf("%d classes with automorphisms %v, want 2 classes with 2 and 1", k, auts)
	}
	if n := len(PartialOrders(3)); n != 19 {
		t.Errorf("%d partial orders on 3 names, want 19", n)
	}
	if k, _ := OrderClasses(PartialOrders(3)); k != 5 {
		t.Errorf("%d classes of partial orders on 3 names, want 5", k)
	}
	discrete := Rel{{true, false}, {false, true}}
	chain := Rel{{true, true}, {false, true}}
	id := Perm{0, 1}
	if !Monotone(id, discrete, chain) || Monotone(id, chain, discrete) {
		t.Errorf("the identity should be monotone from discrete to chain and not back")
	}
	if n := len(OrderIsos(discrete, chain)); n != 0 {
		t.Errorf("%d isomorphisms from the discrete order to the chain, want 0", n)
	}
}

// Section 11.7: in the precategory with objects the natural numbers and maps Fin m -> Fin n, the object n has n!
// automorphisms, and one path to itself since the natural numbers form a set.
func TestSkeletonAutomorphisms(t *testing.T) {
	for n, want := range []int{1, 1, 2, 6, 24} {
		if got := len(Perms(n)); got != want {
			t.Errorf("%d permutations of Fin %d, want %d", got, n, want)
		}
	}
}

// Carry is an action: carrying by p and then by q is carrying by q after p, and the inverse carries back.
func TestCarryAction(t *testing.T) {
	p, q := Perm{1, 2, 0}, Perm{0, 2, 1}
	qp := Perm{q[p[0]], q[p[1]], q[p[2]]}
	for _, op := range AllOps(3)[:500] {
		if !Equal(Carry(Carry(op, p), q), Carry(op, qp)) {
			t.Fatalf("carry is not an action")
		}
		if !Equal(Carry(Carry(op, p), Inverse(p)), op) {
			t.Fatalf("carry by the inverse does not undo carry")
		}
		if !Respects(p, op, Carry(op, p)) {
			t.Fatalf("p does not respect op and its carried table")
		}
	}
}

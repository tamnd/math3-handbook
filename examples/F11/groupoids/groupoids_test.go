package groupoids

import (
	"fmt"
	"math/big"
	"testing"
)

func TestSymmetric(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 2, 3: 6, 4: 24} {
		if got := len(Symmetric(n)); got != want {
			t.Errorf("|S_%d| = %d, want %d", n, got, want)
		}
	}
	if !Equal(Symmetric(3)[0], Identity(3)) {
		t.Errorf("the identity does not come first")
	}
}

// S_3 on three points: one component, and each loop group has 2 elements.
func TestOnPoints(t *testing.T) {
	a := OnPoints(3)
	if !a.Laws() {
		t.Fatalf("the groupoid laws fail")
	}
	got := a.LoopOrders()
	if len(got) != 1 || got[0] != [2]int{3, 2} {
		t.Errorf("components and loop groups %v, want [[3 2]]", got)
	}
	if s := a.MassSum(); s.Cmp(big.NewRat(1, 2)) != 0 {
		t.Errorf("mass sum %v, want 1/2", s)
	}
}

// S_3 by conjugation: three components of sizes 1, 2 and 3, with loop groups of orders 6, 3 and 2.
func TestConjugation(t *testing.T) {
	a := Conjugation(3)
	if !a.Laws() {
		t.Fatalf("the groupoid laws fail")
	}
	got := fmt.Sprint(a.LoopOrders())
	if want := "[[1 6] [2 3] [3 2]]"; got != want {
		t.Errorf("components and loop groups %s, want %s", got, want)
	}
	if s := a.MassSum(); s.Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("mass sum %v, want 1", s)
	}
}

// The loop group at x of the conjugation groupoid is the centralizer of x.
func TestCentralizers(t *testing.T) {
	a := Conjugation(3)
	elems := Symmetric(3)
	for x := range elems {
		var cent int
		for _, g := range elems {
			if Equal(Compose(g, elems[x]), Compose(elems[x], g)) {
				cent++
			}
		}
		if cent != len(a.LoopGroup(x)) {
			t.Errorf("at %v: centralizer %d, loop group %d", elems[x], cent, len(a.LoopGroup(x)))
		}
	}
}

// Along an arrow g from x to y, conjugation by g sends the loop group at x onto the loop group at y.
func TestLoopGroupsConjugate(t *testing.T) {
	for _, a := range []Action{OnPoints(3), Conjugation(3), OnPoints(4)} {
		for x := 0; x < a.Points; x++ {
			for y := 0; y < a.Points; y++ {
				for _, g := range a.Arrows(x, y) {
					gy := a.LoopGroup(y)
					for _, h := range a.LoopGroup(x) {
						k := Compose(Compose(Inverse(g), h), g)
						found := false
						for _, l := range gy {
							found = found || Equal(k, l)
						}
						if !found {
							t.Errorf("conjugate of %v by %v is not in the loop group at %d", h, g, y)
						}
					}
					if len(gy) != len(a.LoopGroup(x)) {
						t.Errorf("loop groups at %d and %d differ in size", x, y)
					}
				}
			}
		}
	}
}

// The sum over the components of 1/|G_x| is |X|/|G|.
func TestMassFormula(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for _, a := range []Action{OnPoints(n), Conjugation(n)} {
			want := big.NewRat(int64(a.Points), int64(len(a.Group)))
			if s := a.MassSum(); s.Cmp(want) != 0 {
				t.Errorf("n = %d: mass sum %v, want %v", n, s, want)
			}
		}
	}
}

func TestUnitalOps(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 4, 3: 243} {
		ops := UnitalOps(n)
		if len(ops) != want {
			t.Errorf("n = %d: %d operations with a unit, want %d", n, len(ops), want)
		}
		for _, op := range ops {
			if _, ok := op.Unit(); !ok {
				t.Errorf("n = %d: an operation without a unit", n)
			}
		}
	}
}

// region interchange-test
// The pairs with the interchange law: 4 on two elements and 27 on three. In each pair the units agree, the two
// operations agree, and the operation is commutative and associative.
func TestInterchangePairs(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 4, 3: 27} {
		pairs := InterchangePairs(n)
		if len(pairs) != want {
			t.Errorf("n = %d: %d pairs, want %d", n, len(pairs), want)
		}
		for _, p := range pairs {
			e1, _ := p[0].Unit()
			e2, _ := p[1].Unit()
			if e1 != e2 || !SameOp(p[0], p[1]) || !p[0].Commutative() || !p[0].Associative() {
				t.Errorf("n = %d: a pair that is not one commutative monoid: %v", n, p)
			}
		}
	}
}

// endregion

// Without the interchange law, two operations with units can differ: on two elements there are 4 operations with a
// unit and 16 pairs, and only the 4 diagonal pairs satisfy the law.
func TestNotAllPairs(t *testing.T) {
	ops := UnitalOps(2)
	if len(ops)*len(ops) != 16 {
		t.Fatalf("16 pairs expected")
	}
	for i, p := range ops {
		for j, q := range ops {
			if Interchange(p, q) != (i == j) {
				t.Errorf("pair %d, %d: interchange %v", i, j, Interchange(p, q))
			}
		}
	}
}

func ExampleAction_LoopOrders() {
	fmt.Println(OnPoints(3).LoopOrders(), OnPoints(3).MassSum())
	fmt.Println(Conjugation(3).LoopOrders(), Conjugation(3).MassSum())
	fmt.Println(len(InterchangePairs(2)), len(InterchangePairs(3)))
	// Output:
	// [[3 2]] 1/2
	// [[1 6] [2 3] [3 2]] 1/1
	// 4 27
}

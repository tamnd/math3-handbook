package monad

import (
	"reflect"
	"testing"
)

// cyclic returns the table of the group Z/k.
func cyclic(k int) Action {
	mul := make([][]int, k)
	for i := range mul {
		mul[i] = make([]int, k)
		for j := range mul[i] {
			mul[i][j] = (i + j) % k
		}
	}
	return Action{Mul: mul, E: 0}
}

// TestLaws checks the laws of the maybe, power set and G × − monads.
func TestLaws(t *testing.T) {
	for n := 0; n <= 3; n++ {
		if err := CheckLaws(Maybe{}, n); err != nil {
			t.Error(err)
		}
		if err := CheckLaws(cyclic(3), n); err != nil {
			t.Error(err)
		}
	}
	for n := 0; n <= 2; n++ {
		if err := CheckLaws(Power{}, n); err != nil {
			t.Error(err)
		}
	}
	if got := len(Power{}.Mult(2)); got != 16 {
		t.Errorf("P(P(X)) has %d elements on a 2-set, want 16", got)
	}
}

// broken is the maybe monad with a wrong multiplication.
type broken struct{ Maybe }

func (broken) Mult(n int) []int {
	m := identity(n + 2)
	m[n+1] = n
	if n > 0 {
		m[0] = n // sends the point 0 to nothing
	}
	return m
}

// TestBroken checks that CheckLaws finds a wrong multiplication.
func TestBroken(t *testing.T) {
	if CheckLaws(broken{}, 2) == nil {
		t.Error("a wrong multiplication passed the laws")
	}
}

// TestKleisliPartial composes two partial maps on a 4-set, as Kleisli
// arrows of the maybe monad and as partial maps.
func TestKleisliPartial(t *testing.T) {
	f := []int{1, 3, -1, 0}
	g := []int{2, -1, 3, 1}
	want := []int{-1, 1, -1, 2}
	if got := ComposePartial(f, g); !reflect.DeepEqual(got, want) {
		t.Errorf("g ∘ f = %v, want %v", got, want)
	}
	maybe := func(p []int) []int { // -1 becomes the new point 4
		q := append([]int{}, p...)
		for i := range q {
			if q[i] < 0 {
				q[i] = 4
			}
		}
		return q
	}
	if got := Kleisli(Maybe{}, 4, maybe(f), maybe(g)); !reflect.DeepEqual(got, maybe(want)) {
		t.Errorf("Kleisli composite %v, want %v", got, maybe(want))
	}
}

// TestKleisliPower composes two relations on a 2-set as Kleisli arrows of
// the power set monad.
func TestKleisliPower(t *testing.T) {
	f := []int{0b11, 0b00} // 0 is related to 0 and 1, and 1 to nothing
	g := []int{0b10, 0b01} // 0 to 1, and 1 to 0
	if got := Kleisli(Power{}, 2, f, g); !reflect.DeepEqual(got, []int{0b11, 0b00}) {
		t.Errorf("relation composite %v", got)
	}
}

// TestKleisliList composes two maps into lists.
func TestKleisliList(t *testing.T) {
	f := func(x int) []int { return []int{x, x + 1} }
	g := func(y int) []int { return []int{10 * y, 10*y + 1} }
	if got := ListKleisli(f, g)(1); !reflect.DeepEqual(got, []int{10, 11, 20, 21}) {
		t.Errorf("list composite %v", got)
	}
	unit := func(x int) []int { return []int{x} }
	if got := ListKleisli(unit, g)(2); !reflect.DeepEqual(got, g(2)) {
		t.Errorf("the unit is not a left identity: %v", got)
	}
}

// TestAlgebras counts the algebras of the monads on small sets.
func TestAlgebras(t *testing.T) {
	cases := []struct {
		name string
		T    Monad
		n    int
		want int
	}{
		{"maybe", Maybe{}, 3, 3}, // the pointed sets: a base point
		{"power", Power{}, 2, 2}, // the 2 orders of a 2-chain
		{"power", Power{}, 3, 6}, // the 6 labelled 3-chains
		{"Z/2", cyclic(2), 2, 2}, // the trivial action and the swap
		{"Z/2", cyclic(2), 3, 4}, // 1 + 3 transpositions
		{"Z/3", cyclic(3), 3, 3}, // the trivial action and two 3-cycles
	}
	for _, c := range cases {
		if got := len(Algebras(c.T, c.n)); got != c.want {
			t.Errorf("%s on %d points: %d algebras, want %d", c.name, c.n, got, c.want)
		}
	}
	// Each power set algebra on 3 points is the join of a chain.
	for _, a := range Algebras(Power{}, 3) {
		leq := func(x, y int) bool { return a[1<<x|1<<y] == y }
		for x := 0; x < 3; x++ {
			for y := 0; y < 3; y++ {
				if !leq(x, y) && !leq(y, x) {
					t.Errorf("%v is not a chain", a)
				}
			}
		}
	}
}

// TestListMonoids lists the list algebras on a 2-set: there are 4, one
// for each monoid structure, and 2 up to isomorphism.
func TestListMonoids(t *testing.T) {
	words := Lists(2, 3)
	if len(words) != 15 {
		t.Fatalf("%d lists of length at most 3", len(words))
	}
	algs := ListAlgebras(2, 3)
	if len(algs) != 4 {
		t.Fatalf("%d list algebras on a 2-set, want 4", len(algs))
	}
	index := map[string]int{}
	for i, w := range words {
		index[key(w)] = i
	}
	classes := map[string]bool{}
	for _, a := range algs {
		e := a[index[key([]int{})]]
		op := func(x, y int) int { return a[index[key([]int{x, y})]] }
		for x := 0; x < 2; x++ {
			if op(e, x) != x || op(x, e) != x {
				t.Errorf("%d is not a unit", e)
			}
			for y := 0; y < 2; y++ {
				for z := 0; z < 2; z++ {
					if op(op(x, y), z) != op(x, op(y, z)) {
						t.Errorf("the product is not associative")
					}
				}
			}
		}
		// Swap 0 and 1 so that the unit is 0, then record the table.
		s := func(x int) int { return x ^ e }
		var table [4]int
		for x := 0; x < 2; x++ {
			for y := 0; y < 2; y++ {
				table[2*x+y] = s(op(s(x), s(y)))
			}
		}
		classes[key(table[:])] = true
	}
	if len(classes) != 2 {
		t.Errorf("%d monoids up to isomorphism, want 2", len(classes))
	}
}

// TestUltrafilters checks that a set with n points has n ultrafilters,
// all principal.
func TestUltrafilters(t *testing.T) {
	for n := 1; n <= 4; n++ {
		us := Ultrafilters(n)
		if len(us) != n {
			t.Errorf("%d ultrafilters on %d points", len(us), n)
		}
		for x, u := range us {
			if u != Principal(n, x) {
				t.Errorf("ultrafilter %d on %d points is not principal", x, n)
			}
		}
	}
}

// TestState labels a list with the state monad.
func TestState(t *testing.T) {
	got, next := Label([]string{"a", "b", "c"})(5)
	if !reflect.DeepEqual(got, []string{"5:a", "6:b", "7:c"}) || next != 8 {
		t.Errorf("Label gave %v and %d", got, next)
	}
	p := Bind(Tick(), func(int) State[int, int] { return Tick() })
	if v, s := p(0); v != 1 || s != 2 {
		t.Errorf("two ticks gave %d and %d", v, s)
	}
}

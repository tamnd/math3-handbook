package univalence

import (
	"fmt"
	"math/big"
	"testing"
)

// Section 4.8: "and" carried along the exchange is "or", and back.
func TestAndOr(t *testing.T) {
	if !EqualOp(CarryOp(Exch, And), Or) {
		t.Errorf("and along exch = %v, want %v", CarryOp(Exch, And), Or)
	}
	if !EqualOp(CarryOp(Exch, Or), And) {
		t.Errorf("or along exch = %v, want %v", CarryOp(Exch, Or), And)
	}
	if !EqualOp(CarryOp(Identity(2), And), And) {
		t.Errorf("and along the identity changed")
	}
	// The unit 1 of "and" goes to the unit 0 of "or".
	if Exch[1] != 0 {
		t.Errorf("exch(1) = %d, want 0", Exch[1])
	}
}

// Exercise exr:uafe-transport-maps: the four maps 2 -> 2 under exch o f o exch.
func TestFourMaps(t *testing.T) {
	want := map[string]Map{
		"id":   {0, 1},
		"exch": {1, 0},
		"c0":   {1, 1},
		"c1":   {0, 0},
	}
	from := map[string]Map{"id": {0, 1}, "exch": {1, 0}, "c0": {0, 0}, "c1": {1, 1}}
	for name, f := range from {
		if got := CarryMap(Exch, f); !Equal(got, want[name]) {
			t.Errorf("%s along exch = %v, want %v", name, got, want[name])
		}
	}
	if n := len(Maps(2, 2)); n != 4 {
		t.Errorf("%d maps 2 -> 2, want 4", n)
	}
}

// Exercise exr:uafe-count-maps: maps Fin 3 -> Fin 2.
func TestCountMaps(t *testing.T) {
	byK := map[int]int{}
	for _, f := range Maps(3, 2) {
		byK[FiberSizes(f, 2)[1]]++
	}
	for k, want := range map[int]int{0: 1, 1: 3, 2: 3, 3: 1} {
		if byK[k] != want {
			t.Errorf("%d maps with fiber size %d over 1, want %d", byK[k], k, want)
		}
	}
	cs := Classes(3, 2)
	if len(cs) != 4 {
		t.Fatalf("%d classes, want 4", len(cs))
	}
	stab := map[int]int{}
	for _, c := range cs {
		stab[FiberSizes(c.Rep, 2)[1]] = c.Stabilizer
		if c.Size*c.Stabilizer != 6 {
			t.Errorf("class %v: size %d times stabilizer %d is not 6", c.Rep, c.Size, c.Stabilizer)
		}
	}
	for k, want := range map[int]int{0: 6, 1: 2, 2: 2, 3: 6} {
		if stab[k] != want {
			t.Errorf("stabilizer for k = %d is %d, want %d", k, stab[k], want)
		}
	}
	if s := MassSum(cs); s.Cmp(big.NewRat(8, 6)) != 0 || s.Cmp(big.NewRat(4, 3)) != 0 {
		t.Errorf("mass sum %v, want 4/3", s)
	}
}

// Example ex:uafe-fin3: n! permutations, and the two composites.
func TestPermutations(t *testing.T) {
	want := map[int]int{0: 1, 1: 1, 2: 2, 3: 6, 4: 24, 5: 120, 6: 720}
	for n, w := range want {
		if got := len(Permutations(n)); got != w {
			t.Errorf("%d permutations of Fin %d, want %d", got, n, w)
		}
	}
	sigma := Perm{1, 2, 0} // 0 -> 1 -> 2 -> 0
	tau := Perm{1, 0, 2}   // exchanges 0 and 1
	// tau o sigma: first sigma, then tau.
	if got := Compose(sigma, tau); !Equal(got, Perm{0, 2, 1}) {
		t.Errorf("tau o sigma = %v, want [0 2 1]", got)
	}
	if got := Compose(tau, sigma); !Equal(got, Perm{2, 1, 0}) {
		t.Errorf("sigma o tau = %v, want [2 1 0]", got)
	}
	if got := Compose(tau, tau); !Equal(got, Identity(3)) {
		t.Errorf("tau o tau = %v, want the identity", got)
	}
}

// Exercises exr:uafe-natural-endo and exr:uafe-lem-exch.
func TestExchange(t *testing.T) {
	c := Commuting(Exch)
	if len(c) != 2 || !Equal(c[0], Identity(2)) || !Equal(c[1], Exch) {
		t.Errorf("maps commuting with exch: %v, want [[0 1] [1 0]]", c)
	}
	f := FixedPointFree(2)
	if len(f) != 1 || !Equal(f[0], Exch) {
		t.Errorf("fixed-point-free maps 2 -> 2: %v, want [[1 0]]", f)
	}
}

// Example ex:uafe-family-fin: maps Fin 5 -> Fin 3.
func TestFibers(t *testing.T) {
	all := Maps(5, 3)
	if len(all) != 243 {
		t.Fatalf("%d maps, want 243", len(all))
	}
	for _, f := range all {
		sum := 0
		for _, s := range FiberSizes(f, 3) {
			sum += s
		}
		if sum != 5 {
			t.Errorf("fiber sizes of %v add up to %d, want 5", f, sum)
		}
	}
	if got := FiberSizes(Map{0, 0, 1, 2, 2}, 3); !Equal(got, Map{2, 1, 2}) {
		t.Errorf("fiber sizes %v, want [2 1 2]", got)
	}
}

func ExampleCarryOp() {
	fmt.Println(CarryOp(Exch, And))
	fmt.Println(CarryMap(Exch, Map{0, 0}))
	// Output:
	// [[0 1] [1 1]]
	// [1 1]
}

func ExampleClasses() {
	cs := Classes(3, 2)
	for _, c := range cs {
		fmt.Println(c.Rep, c.Size, c.Stabilizer)
	}
	fmt.Println(MassSum(cs))
	// Output:
	// [0 0 0] 1 6
	// [0 0 1] 3 2
	// [0 1 1] 3 2
	// [1 1 1] 1 6
	// 4/3
}

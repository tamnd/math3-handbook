package finitetopos

import "fmt"

// The worked examples of Chapter 5.
func Example() {
	C := Graphs()
	edge := Graph(2, []int{0}, []int{1})
	fmt.Println("P(edge):", C.PowerSizes(edge))
	all, fun := FunctionalRelations(3, 2)
	fmt.Println("relations, functions:", all, fun)
	eq, atoms := EqualizerOfInverseImages(5, []int{0, 1}, []int{1, 2})
	fmt.Printf("equalizer: %d sets, atoms %b\n", len(eq), atoms)
	p, q := []int{0, 1, 1, 2, 2}, []int{0, 0, 1, 2, 2, 2}
	sum, prod := SumAndProduct(3, p)
	fmt.Println("slice:", SlicePower(3, p), SliceExp(3, p, q), sum, prod)
	fmt.Println("P(3-cycle):", Cycles(PowerPerm(Cycle(3))))
	fmt.Println("3-cycle^2-cycle:", Cycles(ExpPerm(Cycle(2), Cycle(3))))
	fmt.Println("sum:", Add([]int{4, 4, 2, 2}, []int{3, 3, 5, 5}))
	// Output:
	// P(edge): [4 20]
	// relations, functions: 64 8
	// equalizer: 8 sets, atoms [111 1000 10000]
	// slice: [2 4 4] [2 1 9] 5 4
	// P(3-cycle): [1 1 3 3]
	// 3-cycle^2-cycle: [3 6]
	// sum: [7 7 7 7]
}

// The table of ⇒ on the five sieves on the object E of edges.
func ExampleCat_Implies() {
	C := Graphs()
	name := map[uint64]string{14: "1", 12: "st", 4: "s", 8: "t", 0: "0"}
	order := []uint64{14, 12, 4, 8, 0}
	for _, S := range order {
		fmt.Print(name[S], ":")
		for _, T := range order {
			fmt.Print(" ", name[C.Implies(1, S, T)])
		}
		fmt.Println()
	}
	// Output:
	// 1: 1 st s t 0
	// st: 1 1 s t 0
	// s: 1 1 1 t t
	// t: 1 1 s 1 s
	// 0: 1 1 1 1 1
}

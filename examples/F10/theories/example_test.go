package theories

import "fmt"

// Example prints the normal form of the formula of Section 10.3.
func Example() {
	fmt.Println(nested)
	for _, r := range NormalForm(nested) {
		fmt.Println("  ", r)
	}
	// Output:
	// ∃y (R(x, y) ∧ (S(y) ∨ ∃z T(y, z)))
	//    ∃y (R(x, y) ∧ S(y))
	//    ∃y ∃z (R(x, y) ∧ T(y, z))
}

// Example_patterns prints the number of patterns of two injective tuples
// of lengths m and n, which is the number of orbits of the permutations.
func Example_patterns() {
	for m := 1; m <= 3; m++ {
		fmt.Println(Matchings(m, 1), Matchings(m, 2), Matchings(m, 3))
	}
	// Output:
	// 2 3 4
	// 3 7 13
	// 4 13 34
}

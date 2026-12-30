package arrangement

import "fmt"

// The (Compute) exercise of Chapter 12: the arrangement x_i - x_j = 1 for i < j.
func ExampleLinial() {
	for n := 1; n <= 5; n++ {
		a := Linial(n)
		fmt.Println(n, a.CharMobius(), a.Regions())
	}
	// Output:
	// 1 t 1
	// 2 t^2 - t 2
	// 3 t^3 - 3t^2 + 3t 7
	// 4 t^4 - 6t^3 + 15t^2 - 14t 36
	// 5 t^5 - 10t^4 + 45t^3 - 100t^2 + 90t 246
}

// Shi for n = 3: the counts over the fields with 5, 7 and 11 elements.
func ExampleArr_Count() {
	a := Shi(3)
	fmt.Println(a.CharMobius())
	for _, p := range []int64{5, 7, 11} {
		fmt.Println(p, a.Count(p))
	}
	// Output:
	// t^3 - 6t^2 + 9t
	// 5 20
	// 7 112
	// 11 704
}

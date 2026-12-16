// Package dynprog holds the dynamic programs of Chapter 8 of D12.
package dynprog

// FibNaive computes the Fibonacci number F(n) by the recursion, in exponential time.
// It also counts the calls in *calls.
func FibNaive(n int, calls *int) int {
	*calls++
	if n < 2 {
		return n
	}
	return FibNaive(n-1, calls) + FibNaive(n-2, calls)
}

// FibMemo computes F(n) top down, storing each value the first time it is found.
func FibMemo(n int) int {
	memo := map[int]int{}
	// region fib-memo
	var f func(k int) int
	f = func(k int) int {
		if k < 2 {
			return k
		}
		if v, ok := memo[k]; ok { // solved before: look it up
			return v
		}
		memo[k] = f(k-1) + f(k-2)
		return memo[k]
	}
	// endregion fib-memo
	return f(n)
}

// FibTable computes F(n) bottom up in O(n) steps and O(1) space.
func FibTable(n int) int {
	// region fib-table
	a, b := 0, 1 // F(k) and F(k+1), for k = 0
	for k := 0; k < n; k++ {
		a, b = b, a+b
	}
	return a
	// endregion fib-table
}

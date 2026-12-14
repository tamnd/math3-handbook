package rref

// ForwardOps counts the arithmetic operations (each +, -, * and / is one)
// that Solve uses to eliminate below the pivots of an n by n system,
// right side included, when no pivot is zero.
func ForwardOps(n int) int {
	ops := 0
	for k := 0; k < n-1; k++ {
		for i := k + 1; i < n; i++ {
			ops++ // the multiplier
			for j := k + 1; j < n; j++ {
				ops += 2 // one product, one difference
			}
			ops += 2 // the same on the right side
		}
	}
	return ops
}

// BackOps counts the operations of BackSubstitute on an n by n system.
func BackOps(n int) int {
	ops := 0
	for i := n - 1; i >= 0; i-- {
		for j := i + 1; j < n; j++ {
			ops += 2
		}
		ops++ // the division
	}
	return ops
}

// GaussJordanOps counts the operations that Gauss-Jordan elimination
// needs on an n by n+1 augmented matrix with nonzero pivots, when it
// clears each pivot column above and below the pivot and does no
// arithmetic on the entries it knows become 0 or 1.
func GaussJordanOps(n int) int {
	ops := 0
	for k := 0; k < n; k++ {
		ops += n - k // scale the rest of the pivot row
		for i := 0; i < n; i++ {
			if i != k {
				ops += 2 * (n - k) // one product, one difference each
			}
		}
	}
	return ops
}

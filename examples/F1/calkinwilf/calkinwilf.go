// Package calkinwilf lists the positive rational numbers, each exactly once,
// by the levels of the Calkin-Wilf tree, as in Section 10.3 of F1 Proofs.
//
// The root of the tree is 1/1, and the fraction a/b has the two children
// a/(a+b) on the left and (a+b)/b on the right. The text prints the regions
// between a line "// region <name>" and the next line "// endregion".
package calkinwilf

// Frac is the fraction A/B, with A >= 1 and B >= 1.
type Frac struct{ A, B uint64 }

// First gives the first n fractions of the tree, level by level, and each
// level from left to right.
func First(n int) []Frac {
	// region levels
	list := []Frac{{1, 1}} // the root
	for i := 0; len(list) < n; i++ {
		a, b := list[i].A, list[i].B
		list = append(list, Frac{a, a + b}, Frac{a + b, b}) // the children of list[i]
	}
	return list[:n]
	// endregion
}

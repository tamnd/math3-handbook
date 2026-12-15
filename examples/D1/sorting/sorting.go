// Package sorting implements insertion sort and merge sort with a counter of comparisons, for D1, Chapter 16.
// A comparison is one test of the form a <= b between two elements of the input.
package sorting

import "math"

// InsertionSort sorts a in place into increasing order and returns the number of comparisons.
func InsertionSort(a []int) int {
	comps := 0
	// region insertion
	for i := 1; i < len(a); i++ {
		x := a[i] // a[0:i] is sorted; insert x into it
		j := i
		for j > 0 {
			comps++
			if a[j-1] <= x {
				break
			}
			a[j] = a[j-1] // shift a larger element one place to the right
			j--
		}
		a[j] = x
	}
	// endregion
	return comps
}

// MergeSort returns a sorted copy of a and the number of comparisons. The input is not changed.
func MergeSort(a []int) ([]int, int) {
	// region mergesort
	if len(a) <= 1 {
		return append([]int(nil), a...), 0
	}
	m := len(a) / 2
	left, c1 := MergeSort(a[:m])
	right, c2 := MergeSort(a[m:])
	out, c3 := Merge(left, right)
	return out, c1 + c2 + c3
	// endregion
}

// Merge merges the sorted slices x and y into one sorted slice, and returns it with the number of comparisons.
func Merge(x, y []int) ([]int, int) {
	out := make([]int, 0, len(x)+len(y))
	comps, i, j := 0, 0, 0
	// region merge
	for i < len(x) && j < len(y) {
		comps++
		if x[i] <= y[j] {
			out = append(out, x[i])
			i++
		} else {
			out = append(out, y[j])
			j++
		}
	}
	out = append(out, x[i:]...) // one of the two rests is empty
	out = append(out, y[j:]...)
	// endregion
	return out, comps
}

// Inversions returns the number of pairs i < j with a[i] > a[j], by checking all pairs.
func Inversions(a []int) int {
	inv := 0
	for i := range a {
		for j := i + 1; j < len(a); j++ {
			if a[i] > a[j] {
				inv++
			}
		}
	}
	return inv
}

// IsSorted reports whether a is in increasing order.
func IsSorted(a []int) bool {
	for i := 1; i < len(a); i++ {
		if a[i-1] > a[i] {
			return false
		}
	}
	return true
}

// MergeWorst returns n ceil(log2 n) - 2^ceil(log2 n) + 1, the largest number of comparisons of MergeSort on
// n elements, for n >= 1.
func MergeWorst(n int) int {
	k, p := 0, 1
	for p < n {
		k++
		p *= 2
	}
	return n*k - p + 1
}

// FitExponent returns the slope of the least squares line through the points (ln n, ln t). If t is about C n^e,
// the slope is about e.
func FitExponent(ns []int, ts []float64) float64 {
	var sx, sy, sxx, sxy float64
	for i, n := range ns {
		x, y := math.Log(float64(n)), math.Log(ts[i])
		sx += x
		sy += y
		sxx += x * x
		sxy += x * y
	}
	k := float64(len(ns))
	return (k*sxy - sx*sy) / (k*sxx - sx*sx)
}

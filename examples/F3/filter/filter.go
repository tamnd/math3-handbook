// Package filter lists the filters and the ultrafilters on a finite set,
// for F3, Chapter 9. The subsets of S = {0, 1, ..., n-1} are coded as bit
// masks: the subset A has the code whose bit x is set when x is in A. A
// family of subsets of S is a bit mask over these codes.
package filter

import "math/bits"

// MaxN is the largest n for which Filters and Ultrafilters search all the
// families of subsets. There are 2^(2^n) families, so n = 4 gives 65536.
const MaxN = 4

// Family is a family of subsets of {0, ..., n-1}: bit a is set when the
// subset with code a is a member. It holds up to 64 subsets, so n <= 6.
type Family uint64

// Has reports whether the subset with code a is a member of f.
func (f Family) Has(a uint) bool { return f>>a&1 == 1 }

// IsFilter reports whether f is a filter on {0, ..., n-1}: it contains the
// whole set and not the empty set, and it is closed under supersets and
// under intersections.
func IsFilter(n int, f Family) bool {
	// region filter
	full := uint(1)<<n - 1 // the code of the whole set S
	if !f.Has(full) || f.Has(0) {
		return false
	}
	for a := uint(0); a <= full; a++ {
		if !f.Has(a) {
			continue
		}
		for b := uint(0); b <= full; b++ {
			if a&b == a && !f.Has(b) { // a is a subset of b
				return false
			}
			if f.Has(b) && !f.Has(a&b) { // the intersection is missing
				return false
			}
		}
	}
	return true
	// endregion
}

// IsUltra reports whether f is an ultrafilter on {0, ..., n-1}: a filter
// that contains each subset or its complement.
func IsUltra(n int, f Family) bool {
	// region ultra
	if !IsFilter(n, f) {
		return false
	}
	full := uint(1)<<n - 1
	for a := uint(0); a <= full; a++ {
		if !f.Has(a) && !f.Has(full&^a) { // neither a nor S \ a
			return false
		}
	}
	return true
	// endregion
}

// Filters returns all the filters on {0, ..., n-1}, in the order of their
// codes. It tests each of the 2^(2^n) families, so it needs n <= MaxN.
func Filters(n int) []Family {
	if n < 0 || n > MaxN {
		panic("filter: n out of range")
	}
	// region filters
	var out []Family
	m := uint(1) << n // the number of subsets of S
	for f := uint64(0); f < uint64(1)<<m; f++ {
		if IsFilter(n, Family(f)) {
			out = append(out, Family(f))
		}
	}
	return out
	// endregion
}

// Ultrafilters returns the ultrafilters on {0, ..., n-1}.
func Ultrafilters(n int) []Family {
	var out []Family
	for _, f := range Filters(n) {
		if IsUltra(n, f) {
			out = append(out, f)
		}
	}
	return out
}

// Principal returns the principal filter of the set with code a: the
// family of the subsets of {0, ..., n-1} that contain a.
func Principal(n int, a uint) Family {
	var f Family
	for b := uint(0); b < uint(1)<<n; b++ {
		if a&b == a {
			f |= 1 << b
		}
	}
	return f
}

// Kernel returns the code of the intersection of the members of f.
func Kernel(n int, f Family) uint {
	k := uint(1)<<n - 1
	for a := uint(0); a < uint(1)<<n; a++ {
		if f.Has(a) {
			k &= a
		}
	}
	return k
}

// Size returns the number of members of f.
func Size(f Family) int { return bits.OnesCount64(uint64(f)) }

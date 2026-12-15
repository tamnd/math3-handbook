package permstat

import "github.com/tamnd/math3-handbook/examples/D2/poly"

// Foata returns the image of w under the bijection of Foata
// (alg:pst-foata), which satisfies Inv(Foata(w)) = Maj(w) and keeps the
// last entry.
func Foata(w []int) []int {
	var u []int
	// region foata
	for _, x := range w {
		if len(u) > 0 {
			big := u[len(u)-1] > x // the side of x of the last letter of u
			var out []int
			start := 0
			for i, y := range u {
				if (y > x) == big { // y ends a block: move it to the front
					out = append(out, y)
					out = append(out, u[start:i]...)
					start = i + 1
				}
			}
			u = out
		}
		u = append(u, x)
	}
	// endregion
	return u
}

// FoataInverse undoes Foata, one letter at a time from the right.
func FoataInverse(u []int) []int {
	u = append([]int(nil), u...)
	w := make([]int, len(u))
	for n := len(u); n > 0; n-- {
		x := u[n-1]
		w[n-1] = x
		u = u[:n-1]
		if len(u) == 0 {
			break
		}
		big := u[0] > x // the first letter of a block is on this side of x
		var out []int
		for i := 0; i < len(u); {
			j := i + 1
			for j < len(u) && (u[j] > x) != big {
				j++
			}
			out = append(out, u[i+1:j]...) // move the first letter to the end
			out = append(out, u[i])
			i = j
		}
		u = out
	}
	return w
}

// Fundamental returns the word of the fundamental transformation: write each
// cycle of w with its largest element first, put the cycles in increasing
// order of their largest elements, and erase the parentheses.
func Fundamental(w []int) []int {
	var u []int
	// region fundamental
	for m := 1; m <= len(w); m++ {
		big := true // is m the largest element of its cycle?
		for j := w[m-1]; j != m; j = w[j-1] {
			if j > m {
				big = false
				break
			}
		}
		if big { // write the cycle of m, starting at m
			u = append(u, m)
			for j := w[m-1]; j != m; j = w[j-1] {
				u = append(u, j)
			}
		}
	}
	// endregion
	return u
}

// FundamentalInverse cuts the word u before each left-to-right maximum and
// reads each piece as a cycle.
func FundamentalInverse(u []int) []int {
	w := make([]int, len(u))
	m, start := 0, 0
	for i := 0; i <= len(u); i++ {
		if i == len(u) || u[i] > m {
			if i > start { // close the cycle u[start:i]
				for j := start; j < i; j++ {
					next := start
					if j+1 < i {
						next = j + 1
					}
					w[u[j]-1] = u[next]
				}
			}
			if i < len(u) {
				m, start = u[i], i
			}
		}
	}
	return w
}

// EulerianRow returns the Eulerian polynomial A_n(x), the sum of A(n, k) x^k,
// from the recurrence A(n, k) = k A(n-1, k) + (n-k+1) A(n-1, k-1).
func EulerianRow(n int) poly.Poly {
	row := []int64{0, 1} // A_1(x) = x
	for m := 2; m <= n; m++ {
		next := make([]int64, m+1)
		for k := 1; k <= m; k++ {
			if k < len(row) {
				next[k] += int64(k) * row[k]
			}
			next[k] += int64(m-k+1) * row[k-1]
		}
		row = next
	}
	return poly.New(row...)
}

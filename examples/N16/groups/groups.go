// Package groups counts the borders of the balls in a group, builds points of
// Ledrappier's system and averages colorings over squares, for Chapter 12 of
// N16.
package groups

// region growth

// BallGrowth returns the number size[n] of the elements of the ball of
// radius n, for n from 0 to max, and the number out[n][i] of the x in this
// ball for which gens[i] times x is outside. The list gens must contain the
// inverse of each of its elements.
func BallGrowth[G comparable](one G, mul func(a, b G) G, gens []G, max int) (size []int, out [][]int) {
	length := map[G]int{one: 0}
	sphere := []G{one}
	for n := 0; n <= max; n++ {
		size = append(size, len(length))
		count := make([]int, len(gens))
		var next []G
		for _, x := range sphere {
			for i, g := range gens {
				y := mul(g, x)
				d, seen := length[y]
				if !seen {
					length[y] = n + 1
					next = append(next, y)
				}
				if !seen || d == n+1 {
					count[i]++
				}
			}
		}
		out = append(out, count)
		sphere = next
	}
	return size, out
}

// endregion

// Lamp is the element (A, Pos) of the lamplighter group. The bit k+32 of
// Set says whether A contains k, for -32 <= k < 32.
type Lamp struct {
	Set uint64
	Pos int
}

// LampMul returns the product (A, k)(B, l) = (A + (B moved by k), k + l).
func LampMul(x, y Lamp) Lamp {
	b := y.Set
	if x.Pos >= 0 {
		b <<= x.Pos
	} else {
		b >>= -x.Pos
	}
	return Lamp{x.Set ^ b, x.Pos + y.Pos}
}

// LampGens returns the generators t, 1/t and a. The step t moves the lamp
// lighter, and a changes the lamp at 0.
func LampGens() []Lamp {
	return []Lamp{{0, 1}, {0, -1}, {1 << 32, 0}}
}

// FreeMul returns the reduced product of two reduced words. The letters are
// a, b and their inverses A, B.
func FreeMul(x, y string) string {
	for len(x) > 0 && len(y) > 0 && x[len(x)-1]^y[0] == 'a'^'A' {
		x, y = x[:len(x)-1], y[1:]
	}
	return x + y
}

// region ledrappier

// Ledrappier returns the only square x[j][i] with 0 <= i, j < n of a point
// of Ledrappier's system that has the row bottom for j = 0 and the entries
// right[j-1] at the end of the rows j = 1, ..., n-1.
func Ledrappier(bottom, right []int) [][]int {
	n := len(bottom)
	x := [][]int{bottom}
	for j := 1; j < n; j++ {
		row := make([]int, n)
		for i := 0; i < n-1; i++ {
			row[i] = x[j-1][i] ^ x[j-1][i+1]
		}
		row[n-1] = right[j-1]
		x = append(x, row)
	}
	return x
}

// endregion

// SumTable returns the table s with s[j][i] equal to the sum of the c[l][k]
// with l < j and k < i.
func SumTable(c [][]int) [][]int {
	s := [][]int{make([]int, len(c[0])+1)}
	for j, row := range c {
		next := make([]int, len(row)+1)
		sum := 0
		for i, v := range row {
			sum += v
			next[i+1] = s[j][i+1] + sum
		}
		s = append(s, next)
	}
	return s
}

// Bits returns a source of fair bits: the top bits of the numbers of the
// generator SplitMix64 with the given seed.
func Bits(seed uint64) func() int {
	return func() int {
		seed += 0x9e3779b97f4a7c15
		z := seed
		z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
		z = (z ^ z>>27) * 0x94d049bb133111eb
		return int((z ^ z>>31) >> 63)
	}
}

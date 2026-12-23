// Package codes has Meshalkin's code between two Bernoulli shifts of the
// same entropy, and the distance of two processes seen in blocks. It belongs
// to Chapter 9 of N16.
package codes

import "math/big"

// Unknown stands for a bit that lies outside the text.
const Unknown = -1

// A Bracket is a symbol of the first source: a type and a bit.
type Bracket struct {
	Open bool
	Bit  int
}

// A Pair is a symbol of the second source. An open bracket has no bits, and
// its fields First and Second are 0.
type Pair struct {
	Open          bool
	First, Second int
}

// region encode

// Encode applies Meshalkin's code to a finite text. If the partner of a close
// bracket is before the text, its first bit is Unknown. The number open counts
// the open brackets without a partner in the text.
func Encode(x []Bracket) (y []Pair, open int) {
	y = make([]Pair, len(x))
	var stack []int
	for j, s := range x {
		if s.Open {
			stack = append(stack, s.Bit)
			y[j] = Pair{Open: true}
			continue
		}
		y[j] = Pair{First: Unknown, Second: s.Bit}
		if n := len(stack); n > 0 {
			y[j].First = stack[n-1]
			stack = stack[:n-1]
		}
	}
	return y, len(stack)
}

// endregion

// Decode undoes Encode. It reads the text from right to left. If the partner
// of an open bracket is after the text, its bit is Unknown. The number closed
// counts the close brackets without a partner in the text.
func Decode(y []Pair) (x []Bracket, closed int) {
	x = make([]Bracket, len(y))
	var stack []int
	for i := len(y) - 1; i >= 0; i-- {
		s := y[i]
		if !s.Open {
			stack = append(stack, s.First)
			x[i] = Bracket{Bit: s.Second}
			continue
		}
		x[i] = Bracket{Open: true, Bit: Unknown}
		if n := len(stack); n > 0 {
			x[i].Bit = stack[n-1]
			stack = stack[:n-1]
		}
	}
	return x, len(stack)
}

// Differ returns the number of places where the blocks a and b differ. The
// blocks have n symbols from 0 to k-1 and are written as numbers in base k.
func Differ(a, b, n, k int) int {
	c := 0
	for range n {
		if a%k != b%k {
			c++
		}
		a, b = a/k, b/k
	}
	return c
}

// BlockDistance returns the least mean share of differing places over the
// couplings of two laws of blocks of n symbols from 0 to k-1. The laws are
// given by whole numbers with the same sum: mu[a] is the weight of the block a.
// It solves the transport problem exactly, by cheapest paths.
func BlockDistance(mu, nu []int64, n, k int) *big.Rat {
	m := len(mu)
	left := append([]int64(nil), mu...)
	right := append([]int64(nil), nu...)
	flow := make([][]int64, m)
	for a := range flow {
		flow[a] = make([]int64, m)
	}
	total, cost := int64(0), int64(0)
	for _, w := range mu {
		total += w
	}
	for {
		dist, from := cheapest(left, flow, n, k)
		end := -1
		for b := range m {
			if right[b] > 0 && dist[m+b] >= 0 && (end < 0 || dist[m+b] < dist[m+end]) {
				end = b
			}
		}
		if end < 0 {
			break
		}
		// Find the largest amount that fits on the path, and move it.
		amount := right[end]
		v := m + end
		for from[v] >= 0 {
			u := from[v]
			if u >= m {
				amount = min(amount, flow[v][u-m])
			}
			v = u
		}
		amount = min(amount, left[v])
		left[v] -= amount
		right[end] -= amount
		for v = m + end; from[v] >= 0; v = from[v] {
			u := from[v]
			if u < m {
				flow[u][v-m] += amount
			} else {
				flow[v][u-m] -= amount
			}
		}
		cost += amount * int64(dist[m+end])
	}
	return big.NewRat(cost, total*int64(n))
}

// cheapest returns the cost of the cheapest path to each block from a block
// of the first law with weight left, and the last step of each path. The
// numbers 0 to m-1 are the blocks of the first law, and m to 2m-1 those of the
// second. The cost -1 means that there is no path.
func cheapest(left []int64, flow [][]int64, n, k int) (dist, from []int) {
	m := len(left)
	const none = 1 << 30
	dist, from = make([]int, 2*m), make([]int, 2*m)
	for v := range dist {
		dist[v], from[v] = none, -1
		if v < m && left[v] > 0 {
			dist[v] = 0
		}
	}
	for changed := true; changed; {
		changed = false
		for a := range m {
			for b := range m {
				c := Differ(a, b, n, k)
				if dist[a] < none && dist[a]+c < dist[m+b] {
					dist[m+b], from[m+b], changed = dist[a]+c, a, true
				}
				if flow[a][b] > 0 && dist[m+b] < none && dist[m+b]-c < dist[a] {
					dist[a], from[a], changed = dist[m+b]-c, m+b, true
				}
			}
		}
	}
	for v := range dist {
		if dist[v] == none {
			dist[v] = -1
		}
	}
	return dist, from
}

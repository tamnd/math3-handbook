// Package process holds the programs of D11, Chapter 3: two processes that must stop, each with the quantity
// that proves it. Pentagon runs the process of IMO 1986, Problem 3, on five integers with a positive sum, and F is
// its monovariant, which falls by at least twice the sum at every step. Coins runs the process of IMO 2019,
// Problem 5: with k coins showing heads, turn over the k-th coin. The text quotes the parts between a line
// "// region <name>" and the line "// endregion".
package process

// F is the monovariant of the pentagon: the sum over the five places of the square of the difference of the two
// neighbours.
func F(x [5]int) int {
	f := 0
	for i := 0; i < 5; i++ {
		d := x[(i+1)%5] - x[(i+4)%5]
		f += d * d
	}
	return f
}

// Pentagon runs the process from x, always at the first negative number, and returns the list of states, from x
// to the state with no negative number. It gives up after limit steps and then reports false.
func Pentagon(x [5]int, limit int) ([][5]int, bool) {
	// region pentagon
	states := [][5]int{x}
	for step := 0; step < limit; step++ {
		i := 0
		for i < 5 && x[i] >= 0 {
			i++
		}
		if i == 5 {
			return states, true // no negative number: the process stops
		}
		y := x[i]
		x[(i+4)%5] += y
		x[i] = -y
		x[(i+1)%5] += y
		states = append(states, x)
	}
	return states, false
	// endregion
}

// Steps returns L(c), the number of steps of the coin process from c until every coin shows tails. The entry
// c[i] is true when coin i+1 shows heads.
func Steps(c []bool) int {
	// region coins
	c = append([]bool(nil), c...)
	k := 0 // the number of heads
	for _, h := range c {
		if h {
			k++
		}
	}
	steps := 0
	for k > 0 {
		c[k-1] = !c[k-1] // turn over the k-th coin
		if c[k-1] {
			k++
		} else {
			k--
		}
		steps++
	}
	return steps
	// endregion
}

// Total returns the sum of L(c) over all 2^n configurations of n coins.
func Total(n int) int {
	sum := 0
	c := make([]bool, n)
	for m := 0; m < 1<<n; m++ {
		for i := range c {
			c[i] = m>>i&1 == 1
		}
		sum += Steps(c)
	}
	return sum
}

package circuits

import (
	"math/big"
	"math/rand/v2"
)

// Random returns a circuit with n inputs and size gates, each with a random type and two random
// earlier wires. Its output is the last gate. If xor is false, no gate has the type Xor or Iff.
func Random(r *rand.Rand, n, size int, xor bool) *Circuit {
	c := &Circuit{N: n}
	w := 0
	for range size {
		o := Op(r.IntN(16))
		for !xor && (o == Xor || o == Iff) {
			o = Op(r.IntN(16))
		}
		m := 2 + n + len(c.Gates)
		w = c.Add(o, r.IntN(m), r.IntN(m))
	}
	c.Out = []int{w}
	return c
}

// FromTable returns the circuit of the proof of the bound 13 * 2^n / n in Section 6.4. Its
// inputs are first the variables y_1, ..., y_{n-k}, then z_1, ..., z_k. The value at an input is
// table[i], where i is the numeral of the input with the first variable as the highest digit.
// One gate gives each function of the variables z, and gates with the meaning "if y then g else
// f" select the right one.
func FromTable(n, k int, table []bool) *Circuit {
	c := &Circuit{N: n}
	rows := 1 << k
	wire := make(map[uint64]int, 1<<rows) // the wire of each function of z that is known
	tables := []uint64{0, 1<<rows - 1}
	wire[0], wire[1<<rows-1] = 0, 1
	for j := range k {
		var t uint64
		for i := range rows {
			t |= uint64(i>>(k-1-j)&1) << i
		}
		wire[t] = c.Input(n - k + 1 + j)
		tables = append(tables, t)
	}
	add := func(t uint64, o Op, a, b uint64) {
		if _, ok := wire[t]; !ok {
			wire[t] = c.Add(o, wire[a], wire[b])
			tables = append(tables, t)
		}
	}
	for i := 0; i < len(tables); i++ {
		for j := 0; j < i; j++ {
			a, b := tables[i], tables[j]
			full := uint64(1<<rows - 1)
			for o := range Op(16) {
				var t uint64
				for bit, m := range []uint64{^a & ^b, ^a & b, a & ^b, a & b} {
					if o>>bit&1 == 1 {
						t |= m & full
					}
				}
				add(t, o, a, b)
			}
		}
	}
	level := make([]int, 1<<(n-k))
	for i := range level {
		var t uint64
		for z := range rows {
			if table[i*rows+z] {
				t |= 1 << z
			}
		}
		level[i] = wire[t]
	}
	for j := n - k; j >= 1; j-- {
		y := c.Input(j)
		next := make([]int, len(level)/2)
		for i := range next {
			low, high := level[2*i], level[2*i+1]
			next[i] = c.Add(Xor, c.Add(And, y, c.Add(Xor, low, high)), low)
		}
		level = next
	}
	c.Out = []int{level[0]}
	return c
}

// Sequences returns 16^s ((n+1+s)!/(n+1)!)^2, the number of the circuits with n inputs and s
// gates in a row.
func Sequences(n, s int) *big.Int {
	p := big.NewInt(1)
	for i := 1; i <= s; i++ {
		m := big.NewInt(int64(n + 1 + i))
		p.Mul(p, m).Mul(p, m).Mul(p, big.NewInt(16))
	}
	return p
}

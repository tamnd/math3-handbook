// Package circuits has the programs of Chapter 6 of D14: circuits with gates of two inputs, the
// least number of gates for the functions of three variables, circuits from the table of a
// function, and Barrington's programs with permutations of five points.
package circuits

// Op is a function of two bits. The bit 2a+b of the number is its value at (a, b).
type Op uint8

// Some of the 16 functions of two bits.
const (
	And Op = 0b1000
	Or  Op = 0b1110
	Xor Op = 0b0110
	Iff Op = 0b1001
	Not Op = 0b0011 // the negation of the first bit
)

// Apply returns the value of o at (a, b).
func (o Op) Apply(a, b bool) bool {
	i := 0
	if a {
		i = 2
	}
	if b {
		i++
	}
	return o>>i&1 == 1
}

// Gate applies Op to the values of two earlier wires.
type Gate struct {
	Op   Op
	A, B int
}

// Circuit has the wires 0 and 1 for the constants, the wires 2, ..., N+1 for the inputs, and one
// more wire for each gate, in the order of the gates.
type Circuit struct {
	N     int
	Gates []Gate
	Out   []int
}

// Input returns the wire of the variable x_i, for i = 1, ..., N.
func (c *Circuit) Input(i int) int { return i + 1 }

// Add adds a gate and returns its wire.
func (c *Circuit) Add(o Op, a, b int) int {
	c.Gates = append(c.Gates, Gate{o, a, b})
	return c.N + 1 + len(c.Gates)
}

// Eval returns the values of the output wires at x.
func (c *Circuit) Eval(x []bool) []bool {
	v := make([]bool, 2, 2+c.N+len(c.Gates))
	v[1] = true
	v = append(v, x[:c.N]...)
	for _, g := range c.Gates {
		v = append(v, g.Op.Apply(v[g.A], v[g.B]))
	}
	out := make([]bool, len(c.Out))
	for i, w := range c.Out {
		out[i] = v[w]
	}
	return out
}

// Depth returns the largest number of gates on a way from an input to an output.
func (c *Circuit) Depth() int {
	d := make([]int, 2+c.N, 2+c.N+len(c.Gates))
	for _, g := range c.Gates {
		d = append(d, 1+max(d[g.A], d[g.B]))
	}
	depth := 0
	for _, w := range c.Out {
		depth = max(depth, d[w])
	}
	return depth
}

// Majority returns the circuit of Section 6.1 with four gates for the majority of three bits.
func Majority() *Circuit {
	c := &Circuit{N: 3}
	d := c.Add(Xor, c.Input(1), c.Input(2))
	e := c.Add(Xor, c.Input(2), c.Input(3))
	c.Out = []int{c.Add(Xor, c.Add(And, d, e), c.Input(2))}
	return c
}

// Adder returns a circuit that adds two numbers of n >= 1 bits. The inputs are first the bits of
// one number, then those of the other, from the lowest bit up. It has 5n-3 gates.
func Adder(n int) *Circuit {
	c := &Circuit{N: 2 * n}
	x, y := c.Input(1), c.Input(n+1)
	c.Out = append(c.Out, c.Add(Xor, x, y))
	carry := c.Add(And, x, y)
	for i := 2; i <= n; i++ {
		x, y = c.Input(i), c.Input(n+i)
		d := c.Add(Xor, x, y)
		e := c.Add(Xor, y, carry)
		c.Out = append(c.Out, c.Add(Xor, d, carry))
		carry = c.Add(Xor, c.Add(And, d, e), y)
	}
	c.Out = append(c.Out, carry)
	return c
}

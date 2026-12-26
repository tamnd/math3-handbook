package circuits

import "slices"

// Perm is a permutation of the points 0, ..., 4. The text calls them 1, ..., 5.
type Perm [5]int

// One is the permutation that moves nothing.
var One = Perm{0, 1, 2, 3, 4}

// Then returns the product pq in the order of the text: first p, then q.
func (p Perm) Then(q Perm) Perm {
	var r Perm
	for i := range r {
		r[i] = q[p[i]]
	}
	return r
}

// Inverse returns the inverse of p.
func (p Perm) Inverse() Perm {
	var r Perm
	for i, j := range p {
		r[j] = i
	}
	return r
}

// Conjugate returns the product of the inverse of t, p and t, in this order.
func (p Perm) Conjugate(t Perm) Perm { return t.Inverse().Then(p).Then(t) }

// Cycle returns the 5-cycle that goes through the points of p in their order.
func Cycle(p Perm) Perm {
	var r Perm
	for i := range p {
		r[p[i]] = p[(i+1)%5]
	}
	return r
}

// The two cycles of the text and their commutator.
var (
	Alpha = Cycle(Perm{0, 1, 2, 3, 4})
	Beta  = Cycle(Perm{0, 2, 4, 3, 1})
	Gamma = Alpha.Then(Beta).Then(Alpha.Inverse()).Then(Beta.Inverse())
)

// Conjugator returns a t with p.Conjugate(t) = q for two 5-cycles p and q.
func Conjugator(p, q Perm) Perm {
	var t Perm
	for i, a, b := 0, 0, 0; i < 5; i, a, b = i+1, p[a], q[b] {
		t[a] = b
	}
	return t
}

// Step is one instruction: it uses Yes if the wire is 1, and No if the wire is 0. The wire is a
// constant or an input.
type Step struct {
	Wire    int
	Yes, No Perm
}

// region program

// Program returns instructions whose product is s if the wire w is 1, and One if w is 0. Here s
// is a 5-cycle. No gate may be Xor or Iff.
func (c *Circuit) Program(w int, s Perm) []Step {
	if w < 2+c.N { // a constant or an input
		return []Step{{w, s, One}}
	}
	g := c.Gates[w-2-c.N]
	for i := range 4 {
		a, b := i >= 2, i%2 == 1 // the place i of the table of the gate
		switch g.Op {
		case 1 << i: // 1 only at (a, b)
			return c.both(g, a, b, s)
		case 15 ^ 1<<i: // 0 only at (a, b)
			return negate(c.both(g, a, b, s.Inverse()), s)
		}
	}
	switch g.Op { // the function depends on at most one of its bits
	case 0, 15:
		return c.Program(int(g.Op&1), s)
	case 0b1100, 0b0011:
		return c.literal(g.A, g.Op == 0b1100, s)
	case 0b1010, 0b0101:
		return c.literal(g.B, g.Op == 0b1010, s)
	}
	panic("circuits: replace the gates Xor and Iff first")
}

// both gives s if the wires of g have the values a and b, and One if not.
func (c *Circuit) both(g Gate, a, b bool, s Perm) []Step {
	t := Conjugator(Gamma, s)
	p, q := Alpha.Conjugate(t), Beta.Conjugate(t) // the commutator of p and q is s
	return slices.Concat(c.literal(g.A, a, p), c.literal(g.B, b, q),
		c.literal(g.A, a, p.Inverse()), c.literal(g.B, b, q.Inverse()))
}

// endregion program

// literal gives s if the wire w has the value v, and One if not.
func (c *Circuit) literal(w int, v bool, s Perm) []Step {
	if v {
		return c.Program(w, s)
	}
	return negate(c.Program(w, s.Inverse()), s)
}

// negate multiplies the last instruction by s. A program with the values One and the inverse of
// s gets the values s and One.
func negate(p []Step, s Perm) []Step {
	last := &p[len(p)-1]
	last.Yes, last.No = last.Yes.Then(s), last.No.Then(s)
	return p
}

// Run returns the product of the program at the input x.
func Run(p []Step, x []bool) Perm {
	r := One
	for _, s := range p {
		if s.Wire == 1 || s.Wire >= 2 && x[s.Wire-2] {
			r = r.Then(s.Yes)
		} else {
			r = r.Then(s.No)
		}
	}
	return r
}

// WithoutXor returns a circuit with the same values in which three gates replace each gate Xor
// or Iff. The depth grows by a factor of at most 2.
func (c *Circuit) WithoutXor() *Circuit {
	d := &Circuit{N: c.N}
	wire := make([]int, 2+c.N, 2+c.N+len(c.Gates))
	for i := range wire {
		wire[i] = i
	}
	for _, g := range c.Gates {
		a, b := wire[g.A], wire[g.B]
		switch g.Op {
		case Xor: // a and not b, or not a and b
			wire = append(wire, d.Add(Or, d.Add(0b0100, a, b), d.Add(0b0010, a, b)))
		case Iff: // both, or none
			wire = append(wire, d.Add(Or, d.Add(And, a, b), d.Add(0b0001, a, b)))
		default:
			wire = append(wire, d.Add(g.Op, a, b))
		}
	}
	for _, w := range c.Out {
		d.Out = append(d.Out, wire[w])
	}
	return d
}

package pcp

import "math/bits"

// region quadratic

// Equation is a quadratic equation over F_2: the sum of z_i z_j over the pairs (i, j) in A is B. The pair
// (i, j) is the bit i*s+j of A, for i and j from 0 to s-1. A pair (i, i) stands for z_i.
type Equation struct {
	A uint32
	B uint8
}

// System is a list of equations in s variables, with s at most 4.
type System struct {
	S  int
	Eq []Equation
}

// Proof has the two tables. F has 2^s bits, and G has 2^(s*s) bits.
type Proof struct{ F, G []uint8 }

// Coins are the random choices of one run: two points, two matrices and a set of equations.
type Coins struct{ Y, Z, B, D, C uint32 }

// Accept is one run of the verifier. It reads eight bits of the proof.
func (sys System) Accept(p Proof, c Coins) bool {
	y, z, b := p.F[c.Y], p.F[c.Z], p.G[c.B]
	if y^z != p.F[c.Y^c.Z] || b^p.G[c.D] != p.G[c.B^c.D] {
		return false // a table is not linear
	}
	if y&z != p.G[c.B^Outer(sys.S, c.Y, c.Z)]^b {
		return false // the tables do not belong together
	}
	var sum Equation // the sum of the equations in the set C
	for i, e := range sys.Eq {
		if c.C>>i&1 == 1 {
			sum.A ^= e.A
			sum.B ^= e.B
		}
	}
	return p.G[c.B^sum.A]^b == sum.B
}

// endregion quadratic

// Outer is the matrix with the entries y_i z_j.
func Outer(s int, y, z uint32) uint32 {
	var m uint32
	for i := range s {
		if y>>i&1 == 1 {
			m |= z << (i * s)
		}
	}
	return m
}

// LinearProof has the table of the linear function with the coefficients u, and the table of the linear
// function with the coefficient matrix w.
func LinearProof(s int, u, w uint32) Proof {
	dot := func(a uint32) func(int) int { return func(x int) int { return bits.OnesCount32(a&uint32(x)) & 1 } }
	return Proof{Table(s, dot(u)), Table(s*s, dot(w))}
}

// Honest is the proof for the solution z.
func Honest(s int, z uint32) Proof { return LinearProof(s, z, Outer(s, z, z)) }

// Count runs the verifier with all coins. It returns the numbers of the runs that reject, and of all runs.
func (sys System) Count(p Proof) (rejected, all int) {
	points, matrices := uint32(1)<<sys.S, uint32(1)<<(sys.S*sys.S)
	for y := range points {
		for z := range points {
			for b := range matrices {
				for d := range matrices {
					for c := range uint32(1) << len(sys.Eq) {
						all++
						if !sys.Accept(p, Coins{y, z, b, d, c}) {
							rejected++
						}
					}
				}
			}
		}
	}
	return rejected, all
}

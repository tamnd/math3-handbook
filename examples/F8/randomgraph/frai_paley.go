package randomgraph

import "fmt"

// A Field is the finite field with Q = P or Q = P*P elements. An element
// a + b x is stored as the number a + b P, where x*x = R for a number R
// that is not a square modulo P.
type Field struct {
	P, Q, R int
}

// NewField returns the field with q elements, for q a prime or the square of
// an odd prime.
func NewField(q int) (Field, error) {
	for p := 2; p <= q; p++ {
		if !prime(p) {
			continue
		}
		if p == q {
			return Field{P: p, Q: q}, nil
		}
		if p*p == q && p > 2 {
			for r := 2; r < p; r++ {
				if !squareMod(r, p) {
					return Field{P: p, Q: q, R: r}, nil
				}
			}
		}
	}
	return Field{}, fmt.Errorf("randomgraph: no field with %d elements here", q)
}

func prime(p int) bool {
	if p < 2 {
		return false
	}
	for d := 2; d*d <= p; d++ {
		if p%d == 0 {
			return false
		}
	}
	return true
}

func squareMod(r, p int) bool {
	for a := 1; a < p; a++ {
		if a*a%p == r%p {
			return true
		}
	}
	return false
}

// Sub returns u - v.
func (f Field) Sub(u, v int) int {
	if f.Q == f.P {
		return ((u-v)%f.P + f.P) % f.P
	}
	a := ((u%f.P-v%f.P)%f.P + f.P) % f.P
	b := ((u/f.P-v/f.P)%f.P + f.P) % f.P
	return a + b*f.P
}

// Mul returns u v.
func (f Field) Mul(u, v int) int {
	if f.Q == f.P {
		return u * v % f.P
	}
	a, b := u%f.P, u/f.P
	c, d := v%f.P, v/f.P
	re := (a*c + b*d*f.R) % f.P
	im := (a*d + b*c) % f.P
	return re + im*f.P
}

// Paley returns the Paley graph on the field with q elements: u and v are
// joined if u - v is a nonzero square. It needs q = 1 modulo 4.
func Paley(q int) (Graph, error) {
	f, err := NewField(q)
	if err != nil {
		return Graph{}, err
	}
	if q%4 != 1 {
		return Graph{}, fmt.Errorf("randomgraph: %d is not 1 modulo 4", q)
	}
	sq := make([]bool, q)
	for a := 1; a < q; a++ {
		sq[f.Mul(a, a)] = true
	}
	g := Graph{N: q, Adj: make([][]bool, q)}
	for u := range q {
		g.Adj[u] = make([]bool, q)
		for v := range q {
			g.Adj[u][v] = sq[f.Sub(u, v)]
		}
	}
	return g, nil
}

// Edges returns the number of edges of g.
func Edges(g Graph) int {
	e := 0
	for u := range g.N {
		for v := u + 1; v < g.N; v++ {
			if g.Adj[u][v] {
				e++
			}
		}
	}
	return e
}

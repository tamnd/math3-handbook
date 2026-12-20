package isogeny

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// Graph is a graph of 2-isogenies over F_p. Its vertices are j-invariants,
// each with one curve; Edges[j] lists the j-invariants of the codomains of
// the 2-isogenies with kernel {O, (e, 0)}, one for each root e of f in F_p.
type Graph struct {
	P     int64
	Curve map[int64]*ellcurve.Curve[*big.Int]
	Edges map[int64][]int64
}

func jValue(c *ellcurve.Curve[*big.Int]) (int64, error) {
	j, err := c.J()
	if err != nil {
		return 0, err
	}
	return j.Int64(), nil
}

// region graph
// TwoGraph explores the component of c in the graph of 2-isogenies over
// F_p: from each curve it takes every root e of f in F_p, applies Velu to
// {O, (e, 0)}, and records the j-invariant of the image. A queue keeps the
// curves still to visit.
func TwoGraph(c *ellcurve.Curve[*big.Int], p int64) (*Graph, error) {
	ff := ellcurve.Fp(p)
	g := &Graph{P: p, Curve: map[int64]*ellcurve.Curve[*big.Int]{}, Edges: map[int64][]int64{}}
	j0, err := jValue(c)
	if err != nil {
		return nil, err
	}
	g.Curve[j0] = c
	queue := []int64{j0}
	for len(queue) > 0 {
		j := queue[0]
		queue = queue[1:]
		e := g.Curve[j]
		two, _ := Roots(e, ff)
		for _, r := range two {
			d, err := Velu(e, OrderTwo(r))
			if err != nil {
				return nil, err
			}
			jd, err := jValue(d)
			if err != nil {
				return nil, err
			}
			g.Edges[j] = append(g.Edges[j], jd)
			if _, seen := g.Curve[jd]; !seen {
				g.Curve[jd] = d
				queue = append(queue, jd)
			}
		}
	}
	return g, nil
}

// endregion

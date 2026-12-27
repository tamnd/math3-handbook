package matching

import "fmt"

// CheckPerfect returns an error unless m is a perfect matching of g, d is a dual solution, and both have the same value.
// Then m is a cheapest perfect matching. The numbers of d are doubled.
func CheckPerfect(g Graph, m []int, d Dual) error {
	// region check
	hit := make([]int, g.N) // the edges of m at each vertex
	cost := 0
	for _, e := range m {
		hit[g.Edges[e].U]++
		hit[g.Edges[e].V]++
		cost += g.Edges[e].Cost
	}
	for v, k := range hit {
		if k != 1 {
			return fmt.Errorf("%d edges of the matching are at the vertex %d", k, v)
		}
	}
	load := make([]int, len(g.Edges)) // the sum of the variables at each edge
	for i, e := range g.Edges {
		load[i] = d.Y[e.U] + d.Y[e.V]
	}
	for _, s := range d.Sets {
		in := make([]bool, g.N)
		for _, v := range s.V {
			in[v] = true
		}
		if size := count(in); s.Y < 0 || size%2 == 0 || size < 3 {
			return fmt.Errorf("the set %v with the number %d is not allowed", s.V, s.Y)
		}
		for i, e := range g.Edges {
			if in[e.U] != in[e.V] {
				load[i] += s.Y
			}
		}
	}
	for i, e := range g.Edges {
		if load[i] > 2*e.Cost {
			return fmt.Errorf("the edge %v carries %d halves", e, load[i])
		}
	}
	if d.Value() != 2*cost {
		return fmt.Errorf("the matching costs %d and the dual value is %d halves", cost, d.Value())
	}
	return nil
	// endregion
}

func count(in []bool) int {
	k := 0
	for _, b := range in {
		if b {
			k++
		}
	}
	return k
}

// CheckBarrier returns an error unless the removal of the vertices u leaves more odd components than u has elements.
// Then g has no perfect matching.
func CheckBarrier(g Graph, u []int) error {
	gone := make([]bool, g.N)
	for _, v := range u {
		gone[v] = true
	}
	odd := 0
	for v := range g.N {
		if gone[v] {
			continue
		}
		size, stack := 0, []int{v}
		gone[v] = true
		for len(stack) > 0 {
			x := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			size++
			for _, e := range g.Edges {
				for _, p := range [][2]int{{e.U, e.V}, {e.V, e.U}} {
					if p[0] == x && !gone[p[1]] {
						gone[p[1]], stack = true, append(stack, p[1])
					}
				}
			}
		}
		odd += size % 2
	}
	if odd <= len(u) {
		return fmt.Errorf("%d odd components and %d vertices", odd, len(u))
	}
	return nil
}

// CheckHeaviest returns an error unless m is a matching, d is a dual solution for the largest weight, and both have the
// same value.
func CheckHeaviest(g Graph, m []int, d Dual) error {
	hit, weight, bound := make([]bool, g.N), 0, 0
	for _, i := range m {
		e := g.Edges[i]
		if hit[e.U] || hit[e.V] {
			return fmt.Errorf("two edges meet at an end of %v", e)
		}
		hit[e.U], hit[e.V] = true, true
		weight += e.Cost
	}
	load := make([]int, len(g.Edges))
	for i, e := range g.Edges {
		load[i] = d.Y[e.U] + d.Y[e.V]
	}
	for _, y := range d.Y {
		if y < 0 {
			return fmt.Errorf("a vertex has the number %d", y)
		}
		bound += y
	}
	for _, s := range d.Sets {
		in := make([]bool, g.N)
		for _, v := range s.V {
			in[v] = true
		}
		if s.Y < 0 || count(in)%2 == 0 {
			return fmt.Errorf("the set %v is not allowed", s)
		}
		bound += s.Y * (count(in) - 1) / 2
		for i, e := range g.Edges {
			if in[e.U] && in[e.V] {
				load[i] += s.Y
			}
		}
	}
	for i, e := range g.Edges {
		if load[i] < 2*e.Cost {
			return fmt.Errorf("the edge %v carries only %d halves", e, load[i])
		}
	}
	if bound != 2*weight {
		return fmt.Errorf("the weight is %d and the bound is %d halves", weight, bound)
	}
	return nil
}

// CheckAssignment returns an error unless job is an assignment, no pair costs less than the sum of its prices, and the
// cost is the sum of all prices.
func CheckAssignment(c [][]int, job, u, v []int) error {
	used, sum := make([]bool, len(c)), 0
	for i, j := range job {
		if used[j] {
			return fmt.Errorf("two persons have the job %d", j)
		}
		used[j] = true
		sum += c[i][j] - u[i] - v[j]
		for k := range c {
			if u[i]+v[k] > c[i][k] {
				return fmt.Errorf("the pair %d, %d costs less than its prices", i, k)
			}
		}
	}
	if len(job) != len(c) || sum != 0 {
		return fmt.Errorf("the cost and the prices differ by %d", sum)
	}
	return nil
}

// Package blueprint reads the dependency graph of a blueprint and plans the work on it, as in Section 10.2 of F4
// Formal Mathematics.
//
// A graph file has one node on each line: the label of the node with a colon at its end, then the labels of the
// nodes that its statement and its proof use. Lines that start with # are comments. Order checks that the graph has
// no cycle and returns the nodes in an order in which each node comes after the nodes it uses. Ready returns the
// frontier: the nodes that are not done and whose uses are all done. Simulate lets k workers prove the nodes, one
// node a day each, and returns what each worker does on each day.
//
// The text prints the regions between a line "// region <name>" and the next line "// endregion".
package blueprint

import (
	"bufio"
	"fmt"
	"io"
	"sort"
	"strings"
)

// Graph is a dependency graph. Uses[v] lists the nodes that v uses; Nodes keeps the order of the file.
type Graph struct {
	Nodes []string
	Uses  map[string][]string
}

// Parse reads a graph file. Each node is defined once, and each node that is used must be defined.
func Parse(r io.Reader) (*Graph, error) {
	g := &Graph{Uses: map[string][]string{}}
	sc := bufio.NewScanner(r)
	for n := 1; sc.Scan(); n++ {
		f := strings.Fields(sc.Text())
		if len(f) == 0 || strings.HasPrefix(f[0], "#") {
			continue
		}
		if !strings.HasSuffix(f[0], ":") {
			return nil, fmt.Errorf("line %d: the label must end with a colon", n)
		}
		v := strings.TrimSuffix(f[0], ":")
		if _, ok := g.Uses[v]; ok {
			return nil, fmt.Errorf("line %d: node %s is defined twice", n, v)
		}
		g.Nodes = append(g.Nodes, v)
		g.Uses[v] = f[1:]
	}
	if err := sc.Err(); err != nil {
		return nil, err
	}
	for _, v := range g.Nodes {
		for _, u := range g.Uses[v] {
			if _, ok := g.Uses[u]; !ok {
				return nil, fmt.Errorf("node %s uses %s, which is not defined", v, u)
			}
		}
	}
	return g, nil
}

// region order
// Order returns the nodes so that each node comes after the nodes it uses (Kahn's method). It fails when the graph
// has a cycle, and then it names the nodes that it could not place.
func Order(g *Graph) ([]string, error) {
	missing := map[string]int{} // the number of uses of v that are not placed yet
	usedBy := map[string][]string{}
	for _, v := range g.Nodes {
		missing[v] = len(g.Uses[v])
		for _, u := range g.Uses[v] {
			usedBy[u] = append(usedBy[u], v)
		}
	}
	var queue, order []string
	for _, v := range g.Nodes {
		if missing[v] == 0 {
			queue = append(queue, v)
		}
	}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		order = append(order, u)
		for _, v := range usedBy[u] {
			missing[v]--
			if missing[v] == 0 {
				queue = append(queue, v)
			}
		}
	}
	if len(order) < len(g.Nodes) {
		var left []string
		for _, v := range g.Nodes {
			if missing[v] > 0 {
				left = append(left, v)
			}
		}
		return nil, fmt.Errorf("the graph has a cycle among %s", strings.Join(left, " "))
	}
	return order, nil
}

// endregion

// region frontier
// Ready returns the frontier: the nodes that are not done and whose uses are all done, in the order of the file.
func Ready(g *Graph, done map[string]bool) []string {
	var front []string
	for _, v := range g.Nodes {
		if done[v] {
			continue
		}
		ok := true
		for _, u := range g.Uses[v] {
			ok = ok && done[u]
		}
		if ok {
			front = append(front, v)
		}
	}
	return front
}

// Simulate gives the work to k workers. Each day each worker takes one node of the frontier and proves it by the
// end of the day. The nodes with the longest chain of nodes above them go first. Simulate returns the nodes of each
// day; it assumes that the graph has no cycle.
func Simulate(g *Graph, k int) [][]string {
	height := Heights(g)
	done := map[string]bool{}
	var days [][]string
	for len(done) < len(g.Nodes) {
		front := Ready(g, done)
		sort.SliceStable(front, func(i, j int) bool { return height[front[i]] > height[front[j]] })
		if len(front) > k {
			front = front[:k]
		}
		for _, v := range front {
			done[v] = true
		}
		days = append(days, front)
	}
	return days
}

// endregion

// Heights gives each node the number of nodes on the longest chain that starts at it and goes up through the nodes
// that use it. The largest height is the length of the longest chain of the graph, and no number of workers can
// finish in fewer days. It assumes that the graph has no cycle.
func Heights(g *Graph) map[string]int {
	order, err := Order(g)
	if err != nil {
		panic(err)
	}
	h := map[string]int{}
	for i := len(order) - 1; i >= 0; i-- {
		v := order[i]
		if h[v] == 0 {
			h[v] = 1
		}
		for _, u := range g.Uses[v] {
			if h[v]+1 > h[u] {
				h[u] = h[v] + 1
			}
		}
	}
	return h
}

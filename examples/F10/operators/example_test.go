package operators

import (
	"fmt"
	"strings"
)

// name writes a sieve on E of the category of graphs: 0 for the empty
// sieve, 1 for the maximal sieve, and else the letters of s and t.
func name(R Sieve) string {
	switch {
	case R.Has(IdE):
		return "1"
	case R == 0:
		return "0"
	}
	out := ""
	if R.Has(S) {
		out += "s"
	}
	if R.Has(T) {
		out += "t"
	}
	return out
}

// Example_graphs prints the four operators on the truth values of graphs
// at the stage E, and their values at V.
func Example_graphs() {
	C := Graphs()
	ops := C.Operators()
	fmt.Println(len(ops), "operators,", len(C.Topologies()), "topologies")
	named := []struct {
		label string
		j     Op
	}{
		{"identity", C.Implies([]bool{true, true})},
		{"not not", C.NotNot()},
		{"v or", C.Or([]bool{true, false})},
		{"true", C.Implies([]bool{false, false})},
	}
	for _, n := range named {
		var row []string
		for _, S := range C.Sieves(E) {
			row = append(row, name(S)+">"+name(n.j[E][S]))
		}
		emptyV := n.j[V][0] == C.Max(V)
		fmt.Printf("%-8s E: %s  V: empty covers %v\n", n.label, strings.Join(row, " "), emptyV)
	}
	// Output:
	// 4 operators, 4 topologies
	// identity E: 0>0 s>s t>t st>st 1>1  V: empty covers false
	// not not  E: 0>0 s>s t>t st>1 1>1  V: empty covers false
	// v or     E: 0>st s>st t>st st>st 1>1  V: empty covers true
	// true     E: 0>1 s>1 t>1 st>1 1>1  V: empty covers true
}

// Example_chain prints the two operators of the subterminal u = {0} on the
// chain 0 < 1 < 2 at the stage 2. A sieve on 2 is written as the set of
// stages k whose arrow k -> 2 it holds.
func Example_chain() {
	C := Chain(3)
	u := []bool{true, false, false}
	stages := func(S Sieve) string {
		var out []string
		for _, f := range S.Members() {
			out = append(out, fmt.Sprint(C.Dom[f]))
		}
		return "{" + strings.Join(out, ",") + "}"
	}
	for _, n := range []struct {
		label string
		j     Op
	}{{"u implies", C.Implies(u)}, {"u or", C.Or(u)}} {
		var row []string
		for _, S := range C.Sieves(2) {
			row = append(row, stages(S)+">"+stages(n.j[2][S]))
		}
		fmt.Printf("%-9s %s\n", n.label, strings.Join(row, " "))
	}
	ops := C.Operators()
	open := map[int]bool{}
	for _, U := range C.Subterminals() {
		open[Index(ops, C.Implies(U))] = true
		open[Index(ops, C.Or(U))] = true
	}
	fmt.Println(len(ops), "operators,", len(open), "open or closed")
	// Output:
	// u implies {}>{} {0}>{0,1,2} {0,1}>{0,1,2} {0,1,2}>{0,1,2}
	// u or      {}>{0} {0}>{0} {0,1}>{0,1} {0,1,2}>{0,1,2}
	// 8 operators, 6 open or closed
}

// Example_associated prints the sizes of the two steps of the associated
// sheaf for the graph with the vertices u, v and the edges u -> v, u -> v,
// v -> v, for the operator not not.
func Example_associated() {
	C := Graphs()
	G := graphG()
	j := C.NotNot()
	Q, cls := C.Quotient(j, G)
	A := C.Associated(j, G)
	fmt.Println("classes of edges:", cls[E])
	fmt.Println("vertices and edges:", G.Size, Q.Size, A.Size)
	// Output:
	// classes of edges: [0 0 1]
	// vertices and edges: [2 3] [2 2] [2 4]
}

package forcing_test

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F10/forcing"
)

// On the chain with three stages, "for all p in Ω, p or not p" holds only
// at the last stage 0, and its double negation holds at each stage.
func Example() {
	C := forcing.Chain(3)
	J := C.Trivial()
	O, closed := C.Omega(J)
	M := &forcing.Model{C: C, J: J, Sorts: []forcing.Presheaf{O}}
	M.Rels = []forcing.Relation{M.HoldsRel(0, closed)}
	p := forcing.Rel(0, "p")
	em := forcing.All("p", 0, forcing.Disj(p, forcing.Neg(p)))
	fmt.Println("truth values:", O.Size)
	fmt.Println("p or not p for all p:", M.Stages(em))
	fmt.Println("its double negation:", M.Stages(forcing.Neg(forcing.Neg(em))))
	// Output:
	// truth values: [2 3 4]
	// p or not p for all p: [0]
	// its double negation: [0 1 2]
}

package tdrf

import "github.com/tamnd/math3-handbook/examples/A10/chcx"

// Cyclic returns the free resolution Z -> Z of Z/n in the degrees -1 and 0.
func Cyclic(n int64) chcx.Complex {
	return chcx.Complex{Low: -1, Dims: []int{1, 1}, Diff: []chcx.Matrix{{{n}}}}
}

// Free returns the group Z^r in degree 0.
func Free(r int) chcx.Complex { return chcx.Complex{Dims: []int{r}} }

// Tensor returns the cohomology of the derived tensor product over Z of two
// bounded complexes of finitely generated free groups.
func Tensor(a, b chcx.Complex) (map[int]chcx.Group, error) {
	return chcx.Cohomology(chcx.Tensor(a, b))
}

// RHom returns the cohomology of the derived Hom of two such complexes.
func RHom(a, b chcx.Complex) (map[int]chcx.Group, error) {
	return chcx.Cohomology(chcx.Hom(a, b))
}

// Dual returns the complex Hom(a, Z).
func Dual(a chcx.Complex) chcx.Complex { return chcx.Hom(a, Free(1)) }

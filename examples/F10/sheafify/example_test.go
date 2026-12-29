package sheafify

import "fmt"

// The constant presheaf with two values on the discrete space {p, q}, at
// the stages empty, {p}, {q} and X: before the plus construction, after one
// step and after two.
func Example() {
	C, J := OpenSets([]uint{0, 1, 2, 3})
	P := C.Constant(2)
	A := C.PlusOf(P, J)
	B := C.PlusOf(A.P, J)
	fmt.Println(P.Size, A.P.Size, B.P.Size)
	fmt.Println(C.IsSheaf(A.P, J), C.IsSheaf(B.P, J))
	// Output:
	// [2 2 2 2] [1 2 2 2] [1 2 2 4]
	// false true
}

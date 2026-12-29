package quotients

import "fmt"

// The triangle with the vertices 0, 1, 2 and the edges 0 -> 1, 1 -> 2 and
// 2 -> 0, as a quotient of a sum of edges and vertices.
func Example() {
	C := Graphs()
	P := Graph(3, []int{0, 1, 2}, []int{1, 2, 0})
	pr := C.Present(P)
	Q, _ := C.Coequalizer(pr.B, pr.A, pr.U, pr.V)
	fmt.Println("A:", pr.A.Size, "B:", pr.B.Size, "quotient:", Q.Size)
	// Output:
	// A: [9 3] B: [6 0] quotient: [3 3]
}

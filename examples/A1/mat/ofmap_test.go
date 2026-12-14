package mat

import "testing"

// The rotation of the plane by 90 degrees, built from its values on e1, e2.
func TestMatrixOfRotation(t *testing.T) {
	rot := func(x Vec) Vec { return Vec{-x[1], x[0]} }
	a, err := MatrixOf(rot, 2, 2)
	if err != nil || !equal(a, Matrix{{0, -1}, {1, 0}}, 0) {
		t.Fatalf("matrix of the rotation = %v, %v", a, err)
	}
}

// A map of R^3 to R^2 with a matrix of size 2 by 3, Example ex:matrix-from-images.
func TestMatrixOfWide(t *testing.T) {
	f := func(x Vec) Vec { return Vec{x[0] + 2*x[1], 3*x[2] - x[0]} }
	a, err := MatrixOf(f, 3, 2)
	if err != nil || !equal(a, Matrix{{1, 2, 0}, {-1, 0, 3}}, 0) {
		t.Fatalf("matrix = %v, %v", a, err)
	}
	if _, err := MatrixOf(f, 3, 3); err != ErrSize {
		t.Fatalf("a wrong target size gives %v", err)
	}
}

// The map with matrix A = [[2, 1], [1, 2]] in the basis (1, 1), (1, -1) is
// diag(3, 1), the example of Section 6.5.
func TestMatrixInEigenbasis(t *testing.T) {
	a := Matrix{{2, 1}, {1, 2}}
	b := Matrix{{1, 1}, {1, -1}} // the basis B as columns
	images, _ := Mul(a, b)
	m, err := MatrixIn(b, images)
	if err != nil || !equal(m, Matrix{{3, 0}, {0, 1}}, 1e-12) {
		t.Fatalf("matrix in the eigenbasis = %v, %v", m, err)
	}
}

// In the standard basis C = I the matrix is the matrix of images itself.
func TestMatrixInStandard(t *testing.T) {
	images := Matrix{{1, 2, 3}, {4, 5, 6}}
	m, err := MatrixIn(Identity(2), images)
	if err != nil || !equal(m, images, 0) {
		t.Fatalf("matrix = %v, %v", m, err)
	}
}

// The coordinates found by MatrixIn rebuild the images: C M = images.
func TestMatrixInRebuilds(t *testing.T) {
	c := Matrix{{0, 2, 1}, {1, 1, 0}, {3, 0, 1}}
	images := Matrix{{1, 0}, {2, -1}, {0, 4}}
	m, err := MatrixIn(c, images)
	if err != nil {
		t.Fatal(err)
	}
	back, _ := Mul(c, m)
	if !equal(back, images, 1e-12) {
		t.Fatalf("C M = %v, want %v", back, images)
	}
}

func TestMatrixInErrors(t *testing.T) {
	if _, err := MatrixIn(Matrix{{1, 2}, {2, 4}}, Matrix{{1}, {1}}); err != ErrBasis {
		t.Fatalf("dependent columns give %v", err)
	}
	if _, err := MatrixIn(Matrix{{1, 0}}, Matrix{{1}}); err != ErrShape {
		t.Fatalf("a matrix C that is not square gives %v", err)
	}
}

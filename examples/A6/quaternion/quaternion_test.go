package quaternion

import (
	"errors"
	"fmt"
	"math/big"
	"math/rand/v2"
	"testing"
)

// legendre returns the Legendre symbol (a/p) by Euler's criterion
// a^((p-1)/2) mod p, computed without the package.
func legendre(a, p int64) int64 {
	a %= p
	if a < 0 {
		a += p
	}
	if a == 0 {
		return 0
	}
	r, b, e := int64(1), a, (p-1)/2
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
	}
	if r == 1 {
		return 1
	}
	return -1
}

func oddPrimes(limit int64) []int64 {
	var ps []int64
	for p := int64(3); p < limit; p += 2 {
		if _, err := NewFp(p); err == nil {
			ps = append(ps, p)
		}
	}
	return ps
}

// TestMulAgainstMatrices checks the table of (a, b)_Q against 2 x 2 matrices
// over Q(sqrt a) with a = 2: i = [r 0; 0 -r] with r^2 = 2, j = [0 b; 1 0].
// An element x0 + x1 i + x2 j + x3 ij is the matrix
// [x0 + x1 r, b(x2 + x3 r); x2 - x3 r, x0 - x1 r], with entries u + v r.
func TestMulAgainstMatrices(t *testing.T) {
	type qr [2]*big.Rat // u + v r with r^2 = 2
	mul := func(x, y qr) qr {
		u := new(big.Rat).Mul(x[0], y[0])
		u.Add(u, new(big.Rat).Mul(big.NewRat(2, 1), new(big.Rat).Mul(x[1], y[1])))
		v := new(big.Rat).Mul(x[0], y[1])
		v.Add(v, new(big.Rat).Mul(x[1], y[0]))
		return qr{u, v}
	}
	add := func(x, y qr) qr { return qr{new(big.Rat).Add(x[0], y[0]), new(big.Rat).Add(x[1], y[1])} }
	b := int64(-3)
	h, err := New[*big.Rat](Rat{}, big.NewRat(2, 1), big.NewRat(b, 1))
	if err != nil {
		t.Fatal(err)
	}
	mat := func(x Q[*big.Rat]) [2][2]qr {
		neg := func(z *big.Rat) *big.Rat { return new(big.Rat).Neg(z) }
		bb := big.NewRat(b, 1)
		return [2][2]qr{
			{{x[0], x[1]}, {new(big.Rat).Mul(bb, x[2]), new(big.Rat).Mul(bb, x[3])}},
			{{x[2], neg(x[3])}, {x[0], neg(x[1])}},
		}
	}
	rng := rand.New(rand.NewPCG(1, 2))
	for range 200 {
		x := h.Elem(rng.Int64N(11)-5, rng.Int64N(11)-5, rng.Int64N(11)-5, rng.Int64N(11)-5)
		y := h.Elem(rng.Int64N(11)-5, rng.Int64N(11)-5, rng.Int64N(11)-5, rng.Int64N(11)-5)
		mx, my, mz := mat(x), mat(y), mat(h.Mul(x, y))
		for r := range 2 {
			for c := range 2 {
				e := add(mul(mx[r][0], my[0][c]), mul(mx[r][1], my[1][c]))
				if e[0].Cmp(mz[r][c][0]) != 0 || e[1].Cmp(mz[r][c][1]) != 0 {
					t.Fatalf("Mul(%v, %v) disagrees with the matrices at (%d, %d)", x, y, r, c)
				}
			}
		}
	}
}

func TestAssociativeAndNorm(t *testing.T) {
	f, _ := NewFp(13)
	for _, ab := range [][2]int64{{-1, -1}, {2, 5}, {3, -7}} {
		h, err := New[int64](f, f.red(ab[0]), f.red(ab[1]))
		if err != nil {
			t.Fatal(err)
		}
		rng := rand.New(rand.NewPCG(uint64(ab[0]+20), uint64(ab[1]+20)))
		for range 300 {
			x := h.Elem(rng.Int64N(13), rng.Int64N(13), rng.Int64N(13), rng.Int64N(13))
			y := h.Elem(rng.Int64N(13), rng.Int64N(13), rng.Int64N(13), rng.Int64N(13))
			z := h.Elem(rng.Int64N(13), rng.Int64N(13), rng.Int64N(13), rng.Int64N(13))
			if !h.Equal(h.Mul(h.Mul(x, y), z), h.Mul(x, h.Mul(y, z))) {
				t.Fatalf("(%d,%d): (xy)z != x(yz) for %v %v %v", ab[0], ab[1], x, y, z)
			}
			nx, err1 := h.Norm(x)
			ny, err2 := h.Norm(y)
			nxy, err3 := h.Norm(h.Mul(x, y))
			if err := errors.Join(err1, err2, err3); err != nil {
				t.Fatal(err)
			}
			if nxy != f.Mul(nx, ny) {
				t.Fatalf("N(xy) = %d, N(x)N(y) = %d", nxy, f.Mul(nx, ny))
			}
		}
	}
}

func TestInverses(t *testing.T) {
	h, _ := New[*big.Rat](Rat{}, big.NewRat(-1, 1), big.NewRat(-1, 1))
	y, err := h.Inv(h.Elem(1, 1, 1, 0))
	if err != nil {
		t.Fatal(err)
	}
	// (1 + i + j)(1 - i - j) = 3 by the rules of H, so the inverse is (1 - i - j)/3.
	want := Q[*big.Rat]{big.NewRat(1, 3), big.NewRat(-1, 3), big.NewRat(-1, 3), big.NewRat(0, 1)}
	if !h.Equal(y, want) {
		t.Errorf("inverse of 1 + i + j: %v", y)
	}
	if _, err := h.Inv(h.Elem(0, 0, 0, 0)); !errors.Is(err, ErrNotInvertible) {
		t.Errorf("inverse of 0: err = %v", err)
	}
	// In (-1, -1)_{F_3} the element 1 + i + j has norm 3 = 0.
	f3, _ := NewFp(3)
	h3, _ := New[int64](f3, 2, 2)
	if _, err := h3.Inv(h3.Elem(1, 1, 1, 0)); !errors.Is(err, ErrNotInvertible) {
		t.Errorf("1 + i + j over F_3: err = %v", err)
	}
	// In (1, b)_Q the element 1 + i has norm 0.
	h1, _ := New[*big.Rat](Rat{}, big.NewRat(1, 1), big.NewRat(5, 1))
	if _, err := h1.Inv(h1.Elem(1, 1, 0, 0)); !errors.Is(err, ErrNotInvertible) {
		t.Errorf("1 + i in (1, 5): err = %v", err)
	}
}

func TestBadInput(t *testing.T) {
	for _, p := range []int64{-3, 0, 1, 9, 15, 49} {
		if _, err := NewFp(p); err == nil {
			t.Errorf("NewFp(%d) accepted a non-prime", p)
		}
	}
	f2, _ := NewFp(2)
	if _, err := New[int64](f2, 1, 1); err == nil {
		t.Error("New accepted characteristic 2")
	}
	if _, err := New[*big.Rat](Rat{}, big.NewRat(0, 1), big.NewRat(1, 1)); err == nil {
		t.Error("New accepted a = 0")
	}
	for _, c := range [][3]int64{{2, 1, 1}, {9, 1, 1}, {7, 0, 3}, {7, 3, 14}} {
		if _, err := Split(c[0], c[1], c[2]); err == nil {
			t.Errorf("Split%v accepted bad input", c)
		}
	}
}

func TestSplitAllPrimes(t *testing.T) {
	for _, p := range oddPrimes(60) {
		for a := int64(1); a < p; a++ {
			for _, b := range []int64{1, p - 1, 2 % p, a} {
				if b == 0 {
					continue
				}
				s, err := Split(p, a, b)
				if err != nil {
					t.Fatalf("Split(%d, %d, %d): %v", p, a, b, err)
				}
				// Check the image of random products, apart from the check in Split.
				f := s.F
				rng := rand.New(rand.NewPCG(uint64(p), uint64(a)))
				for range 20 {
					x := s.H.Elem(rng.Int64N(p), rng.Int64N(p), rng.Int64N(p), rng.Int64N(p))
					y := s.H.Elem(rng.Int64N(p), rng.Int64N(p), rng.Int64N(p), rng.Int64N(p))
					if s.Image(s.H.Mul(x, y)) != f.matMul(s.Image(x), s.Image(y)) {
						t.Fatalf("p=%d a=%d b=%d: image of xy", p, a, b)
					}
				}
			}
		}
	}
}

func TestCheckFails(t *testing.T) {
	s, err := Split(7, 6, 6)
	if err != nil {
		t.Fatal(err)
	}
	f := s.F
	bad := *s
	bad.I = Mat{{0, 1}, {1, 0}}
	bad.IJ = f.matMul(bad.I, bad.J)
	if bad.check() == nil {
		t.Error("check accepted I with I^2 = 1")
	}
	bad = *s
	bad.J = Mat{{1, 0}, {0, 1}}
	bad.IJ = f.matMul(bad.I, bad.J)
	if bad.check() == nil {
		t.Error("check accepted J = 1")
	}
	bad = *s
	bad.J = s.I // J^2 = a = b, but IJ = JI
	bad.IJ = f.matMul(bad.I, bad.J)
	if bad.check() == nil {
		t.Error("check accepted J = I")
	}
	bad = *s
	for y := range int64(7) {
		if (s.X*s.X+y*y+1)%7 != 0 {
			bad.Y = y
			break
		}
	}
	if bad.check() == nil {
		t.Error("check accepted a wrong zero of the norm form")
	}
	if s.check() != nil {
		t.Error("check rejected the right splitting")
	}
}

func TestCountZeros(t *testing.T) {
	for _, p := range oddPrimes(60) {
		for _, ab := range [][2]int64{{-1, -1}, {2, 3}, {-3, 5}} {
			n, err := CountZeros(p, ab[0], ab[1])
			if err != nil {
				t.Fatal(err)
			}
			if ab[0]%p == 0 || ab[1]%p == 0 {
				continue
			}
			if want := p - legendre(ab[0], p); int64(n) != want {
				t.Errorf("p=%d (a,b)=%v: %d zeros, want p - (a/p) = %d", p, ab, n, want)
			}
		}
	}
}

func TestRotation(t *testing.T) {
	h, _ := New[*big.Rat](Rat{}, big.NewRat(-1, 1), big.NewRat(-1, 1))
	// u = 1 + i + j + ij gives the rotation by 2 pi / 3 about i + j + ij,
	// which sends i -> j -> ij -> i.
	r, err := h.Conjugation(h.Elem(1, 1, 1, 1))
	if err != nil {
		t.Fatal(err)
	}
	for c := range 3 {
		for row := range 3 {
			want := int64(0)
			if row == (c+1)%3 {
				want = 1
			}
			if r[row][c].Cmp(big.NewRat(want, 1)) != 0 {
				t.Fatalf("rotation matrix %v", r)
			}
		}
	}
	// u = 1 + i: the rotation by pi/2 about i, with j -> ij and ij -> -j.
	r, _ = h.Conjugation(h.Elem(1, 1, 0, 0))
	want := [3][3]int64{{1, 0, 0}, {0, 0, -1}, {0, 1, 0}}
	for row := range 3 {
		for c := range 3 {
			if r[row][c].Cmp(big.NewRat(want[row][c], 1)) != 0 {
				t.Fatalf("rotation of 1 + i: %v", r)
			}
		}
	}
	if _, err := h.Conjugation(h.Elem(0, 0, 0, 0)); err == nil {
		t.Error("Conjugation accepted 0")
	}
}

// Example prints, for each odd prime p < 50, the zero x + y i + j of the
// norm form of (-1, -1)_{F_p}, with x^2 + y^2 + 1 = 0, and the matrix J.
func Example() {
	for _, p := range oddPrimes(50) {
		s, err := Split(p, -1, -1)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("p=%d x=%d y=%d J=%v\n", p, s.X, s.Y, s.J)
	}
	// Output:
	// p=3 x=1 y=1 J=[[1 1] [1 2]]
	// p=5 x=0 y=2 J=[[0 2] [2 0]]
	// p=7 x=2 y=3 J=[[2 3] [3 5]]
	// p=11 x=1 y=3 J=[[1 3] [3 10]]
	// p=13 x=0 y=5 J=[[0 5] [5 0]]
	// p=17 x=0 y=4 J=[[0 4] [4 0]]
	// p=19 x=1 y=6 J=[[1 6] [6 18]]
	// p=23 x=2 y=8 J=[[2 8] [8 21]]
	// p=29 x=0 y=12 J=[[0 12] [12 0]]
	// p=31 x=4 y=13 J=[[4 13] [13 27]]
	// p=37 x=0 y=6 J=[[0 6] [6 0]]
	// p=41 x=0 y=9 J=[[0 9] [9 0]]
	// p=43 x=1 y=16 J=[[1 16] [16 42]]
	// p=47 x=2 y=18 J=[[2 18] [18 45]]
}

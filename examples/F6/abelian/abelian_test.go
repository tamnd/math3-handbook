package abelian

import (
	"math/big"
	"math/rand"
	"testing"
)

// TestCokernel finds the kernel and the cokernel of the matrix
// [[2, 4, 4], [-6, 6, 12]]: Z^3 → Z^2. The cokernel is Z/2 ⊕ Z/6, and the
// kernel is spanned by one vector, a multiple of (2, -4, 3).
func TestCokernel(t *testing.T) {
	a := [][]int64{{2, 4, 4}, {-6, 6, 12}}
	kc := KernelCokernel(a)
	if kc.Coker.Free != 0 || len(kc.Coker.Invariant) != 2 ||
		kc.Coker.Invariant[0].Int64() != 2 || kc.Coker.Invariant[1].Int64() != 6 {
		t.Fatalf("cokernel %+v, want Z/2 ⊕ Z/6", kc.Coker)
	}
	if len(kc.Kernel) != 1 {
		t.Fatalf("kernel has %d basis vectors, want 1", len(kc.Kernel))
	}
	v := kc.Kernel[0]
	for i := range a {
		s := new(big.Int)
		for j := range v {
			s.Add(s, new(big.Int).Mul(big.NewInt(a[i][j]), v[j]))
		}
		if s.Sign() != 0 {
			t.Errorf("A v has entry %v in row %d, want 0", s, i)
		}
	}
	// v is (2, -4, 3) or its negative, since the kernel is a direct summand
	w := []int64{2, -4, 3}
	sign := int64(1)
	if v[0].Sign() < 0 {
		sign = -1
	}
	for j := range w {
		if v[j].Int64() != sign*w[j] {
			t.Errorf("kernel vector %v, want ±(2, -4, 3)", v)
		}
	}
}

// TestExact checks 0 → Z/4 → Z/12 → Z/3 → 0, with 1 ↦ 3 and reduction mod
// 3, and a sequence that is not exact.
func TestExact(t *testing.T) {
	zero := Group{}
	i := MustHom(Group{4}, Group{12}, [][]int64{{3}})
	p := MustHom(Group{12}, Group{3}, [][]int64{{1}})
	in := MustHom(zero, Group{4}, [][]int64{{}})
	out := MustHom(Group{3}, zero, [][]int64{})
	if !Exact(in, i, p, out) {
		t.Error("0 → Z/4 → Z/12 → Z/3 → 0 is not exact")
	}
	if _, err := NewHom(Group{4}, Group{12}, [][]int64{{1}}); err == nil {
		t.Error("1 ↦ 1 from Z/4 to Z/12 is accepted")
	}
	two := MustHom(Group{12}, Group{12}, [][]int64{{2}})
	if Exact(two, two) {
		t.Error("Z/12 → Z/12 → Z/12, both times 2, is exact")
	}
}

// ses6 is the diagram with both rows 0 → Z/2 → Z/6 → Z/3 → 0 and all three
// vertical maps multiplication by k.
func ses6(k int64) Snake {
	i := MustHom(Group{2}, Group{6}, [][]int64{{3}})
	p := MustHom(Group{6}, Group{3}, [][]int64{{1}})
	return Snake{I: i, P: p, I2: i, P2: p,
		A: MustHom(Group{2}, Group{2}, [][]int64{{k}}),
		B: MustHom(Group{6}, Group{6}, [][]int64{{k}}),
		C: MustHom(Group{3}, Group{3}, [][]int64{{k}})}
}

// TestSnakeZ6 runs the snake lemma for multiplication by 2 and by 3 on
// 0 → Z/2 → Z/6 → Z/3 → 0. By 2 the six orders are 2, 2, 1, 2, 2, 1; by 3
// they are 1, 3, 3, 1, 3, 3.
func TestSnakeZ6(t *testing.T) {
	want := map[int64][6]int{2: {2, 2, 1, 2, 2, 1}, 3: {1, 3, 3, 1, 3, 3}}
	for k, w := range want {
		got, err := ses6(k).Sequence()
		if err != nil {
			t.Fatalf("times %d: %v", k, err)
		}
		if got != w {
			t.Errorf("times %d: orders %v, want %v", k, got, w)
		}
	}
}

// TestSnakeZ4 runs the snake lemma on the rows 0 → Z/2 → Z/4 → Z/2 → 0
// with the vertical maps 0, 2 and 0. Here δ: Z/2 → Z/2 is bijective.
func TestSnakeZ4(t *testing.T) {
	i := MustHom(Group{2}, Group{4}, [][]int64{{2}})
	p := MustHom(Group{4}, Group{2}, [][]int64{{1}})
	s := Snake{I: i, P: p, I2: i, P2: p,
		A: MustHom(Group{2}, Group{2}, [][]int64{{0}}),
		B: MustHom(Group{4}, Group{4}, [][]int64{{2}}),
		C: MustHom(Group{2}, Group{2}, [][]int64{{0}})}
	got, err := s.Sequence()
	if err != nil {
		t.Fatal(err)
	}
	if got != [6]int{2, 2, 2, 2, 2, 2} {
		t.Errorf("orders %v, want all 2", got)
	}
	d, err := s.Delta([]int64{1})
	if err != nil || d != 1 {
		t.Errorf("δ(1) = %d, %v, want the class of 1", d, err)
	}
	// a diagram that does not commute is refused
	s.B = MustHom(Group{4}, Group{4}, [][]int64{{1}})
	if _, err := s.Sequence(); err == nil {
		t.Error("a diagram that does not commute is accepted")
	}
}

// TestFive draws random diagrams of Z/12-modules: each object is Z/12 and
// each map is multiplication by a scalar. The rows are drawn from the 72
// exact rows, the vertical maps v[0], v[1], v[3], v[4] from the units and
// v[2] from all of Z/12. Each diagram that meets the hypotheses has v[2]
// bijective.
func TestFive(t *testing.T) {
	gcd := func(a, b int64) int64 {
		for b != 0 {
			a, b = b, a%b
		}
		return a
	}
	var rows [][4]int64
	for x := 0; x < 12*12*12*12; x++ {
		r := [4]int64{int64(x % 12), int64(x / 12 % 12), int64(x / 144 % 12), int64(x / 1728)}
		ok := true
		for k := 0; k < 3; k++ { // im(r_k) = gcd(r_k, 12) Z/12, ker(r_{k+1}) = (12 / gcd) Z/12
			ok = ok && gcd(r[k], 12)*gcd(r[k+1], 12) == 12
		}
		if ok {
			rows = append(rows, r)
		}
	}
	if len(rows) != 72 {
		t.Fatalf("%d exact rows, want 72", len(rows))
	}
	z := Group{12}
	scalar := func(c int64) Hom { return MustHom(z, z, [][]int64{{c}}) }
	units := []int64{1, 5, 7, 11}
	rng := rand.New(rand.NewSource(9))
	met := 0
	for trial := 0; trial < 40000; trial++ {
		r, s := rows[rng.Intn(len(rows))], rows[rng.Intn(len(rows))]
		var f, g [4]Hom
		for k := range f {
			f[k], g[k] = scalar(r[k]), scalar(s[k])
		}
		var v [5]Hom
		for k := range v {
			v[k] = scalar(units[rng.Intn(4)])
		}
		v[2] = scalar(rng.Int63n(12))
		iso, err := Five(f, g, v)
		if err != nil {
			continue
		}
		met++
		if !iso {
			t.Fatalf("five lemma fails on %v, %v", r, s)
		}
	}
	if met == 0 {
		t.Error("no random diagram met the hypotheses")
	}
	t.Logf("%d of 40000 diagrams met the hypotheses", met)
}

// TestMonoEpi checks multiplication by 2 on Z/12: neither injective nor
// onto. On Z/7 it is bijective.
func TestMonoEpi(t *testing.T) {
	f := MustHom(Group{12}, Group{12}, [][]int64{{2}})
	if f.IsMono() || f.IsEpi() {
		t.Error("2 on Z/12 is injective or onto")
	}
	g := MustHom(Group{7}, Group{7}, [][]int64{{2}})
	if !g.IsMono() || !g.IsEpi() {
		t.Error("2 on Z/7 is not bijective")
	}
}

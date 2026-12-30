package invform

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A20/kacmoody"
)

func r(p, q int64) *big.Rat { return big.NewRat(p, q) }

// cases are the test matrices with their eps: sl_3, A_2^(2) with eps = (1, 1/4) as in Chapter 1 and with the
// normalized eps = (2, 1/2), A_1^(1), the hyperbolic (2, -3; -3, 2), and the affine A_2^(1) of rank 3.
var cases = []struct {
	name string
	a    [][]int
	eps  []*big.Rat
}{
	{"sl3", [][]int{{2, -1}, {-1, 2}}, []*big.Rat{r(1, 1), r(1, 1)}},
	{"A2(2)", [][]int{{2, -4}, {-1, 2}}, []*big.Rat{r(1, 1), r(1, 4)}},
	{"A2(2)normalized", [][]int{{2, -4}, {-1, 2}}, []*big.Rat{r(2, 1), r(1, 2)}},
	{"A1(1)", [][]int{{2, -2}, {-2, 2}}, []*big.Rat{r(1, 1), r(1, 1)}},
	{"hyperbolic3", [][]int{{2, -3}, {-3, 2}}, []*big.Rat{r(1, 1), r(1, 1)}},
	{"A2(1)", [][]int{{2, -1, -1}, {-1, 2, -1}, {-1, -1, 2}}, []*big.Rat{r(1, 1), r(1, 1), r(1, 1)}},
}

func mustNew(t *testing.T, a [][]int, eps []*big.Rat, h int) *Algebra {
	alg, err := New(a, eps, h)
	if err != nil {
		t.Fatal(err)
	}
	return alg
}

// degrees lists the degrees beta with 1 <= ht(beta) <= h and g_beta != 0.
func degrees(alg *Algebra, h int) [][]int {
	var out [][]int
	for k := 1; k <= h; k++ {
		for _, b := range compositions(alg.N, k) {
			if alg.dim(b) > 0 {
				out = append(out, b)
			}
		}
	}
	return out
}

// The dimensions agree with the program of Chapter 2.
func TestDims(t *testing.T) {
	for _, c := range cases {
		alg := mustNew(t, c.a, c.eps, 6)
		old := kacmoody.New(c.a, 6)
		for k := 1; k <= 6; k++ {
			for _, b := range compositions(alg.N, k) {
				if alg.dim(b) != old.Dim(b...) {
					t.Errorf("%s %v: %d, Chapter 2 gives %d", c.name, b, alg.dim(b), old.Dim(b...))
				}
			}
		}
	}
}

// The check of Section 3.2 for (2, -4; -1, 2) with eps = (1, 1/4): nu(alpha_i^vee) = eps_i alpha_i and
// (alpha_i | alpha_j) = a_ij / eps_i, which is 2, -4, -4, 8.
func TestCartanForm(t *testing.T) {
	for _, c := range cases {
		alg := mustNew(t, c.a, c.eps, 1)
		for i := 0; i < alg.N; i++ {
			unit := make([]int, alg.N)
			unit[i] = 1
			ai := alg.Root(unit)
			for k := range ai { // nu(alpha_i^vee) has the values (alpha_i^vee | basis vector k)
				if new(big.Rat).Mul(c.eps[i], ai[k]).Cmp(alg.g[i][k]) != 0 {
					t.Errorf("%s: nu(alpha_%d^vee) != eps alpha_%d", c.name, i, i)
				}
			}
			for j := 0; j < alg.N; j++ {
				uj := make([]int, alg.N)
				uj[j] = 1
				want := new(big.Rat).Quo(r(int64(c.a[i][j]), 1), c.eps[i])
				if got := alg.FormDual(ai, alg.Root(uj)); got.Cmp(want) != 0 {
					t.Errorf("%s: (alpha_%d | alpha_%d) = %v, want %v", c.name, i, j, got, want)
				}
			}
		}
	}
	alg := mustNew(t, [][]int{{2, -4}, {-1, 2}}, []*big.Rat{r(1, 1), r(1, 4)}, 1)
	want := [][]int64{{2, -4}, {-4, 8}}
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			ui, uj := make([]int, 2), make([]int, 2)
			ui[i], uj[j] = 1, 1
			if got := alg.FormDual(alg.Root(ui), alg.Root(uj)); got.Cmp(r(want[i][j], 1)) != 0 {
				t.Errorf("(2, -4; -1, 2): (alpha_%d | alpha_%d) = %v", i, j, got)
			}
		}
	}
}

// The Gram matrices are symmetric and invertible: the form pairs g_beta and g_{-beta} perfectly.
func TestGram(t *testing.T) {
	for _, c := range cases {
		alg := mustNew(t, c.a, c.eps, 6)
		for _, b := range degrees(alg, 6) {
			p := alg.Gram(b)
			cols := make([]Vec, len(p))
			for x := range p {
				cols[x] = Vec(p[x])
				for y := range p {
					if p[x][y].Cmp(p[y][x]) != 0 {
						t.Errorf("%s %v: Gram matrix not symmetric", c.name, b)
					}
				}
			}
			if rank(cols) != len(p) {
				t.Errorf("%s %v: Gram matrix singular", c.name, b)
			}
		}
	}
}

// region invariance
// basisAll lists the basis of g(A) in the degrees of height at most h, with h included.
func basisAll(alg *Algebra, h int) []Elem {
	var out []Elem
	for k := 0; k < alg.N+alg.M; k++ {
		out = append(out, alg.HBasis(k))
	}
	for _, b := range degrees(alg, h) {
		for s := 0; s < alg.dim(b); s++ {
			out = append(out, alg.NegBasis(b, s), alg.PosBasis(b, s))
		}
	}
	return out
}

// ([x, y] | z) = (x | [y, z]) and (x | y) = (y | x) for all basis elements of height at most 3.
func TestInvariance(t *testing.T) {
	for _, c := range cases {
		alg := mustNew(t, c.a, c.eps, 7)
		all := basisAll(alg, 3)
		for _, x := range all {
			for _, y := range all {
				if alg.Form(x, y).Cmp(alg.Form(y, x)) != 0 {
					t.Fatalf("%s: form not symmetric", c.name)
				}
				xy := alg.Bracket(x, y)
				for _, z := range all {
					l := alg.Form(xy, z)
					rr := alg.Form(x, alg.Bracket(y, z))
					if l.Cmp(rr) != 0 {
						t.Fatalf("%s: ([x, y] | z) = %v but (x | [y, z]) = %v", c.name, l, rr)
					}
				}
			}
		}
	}
}

// endregion

// [x, y] = (x | y) nu^{-1}(beta) for x in g_beta and y in g_{-beta} (Section 3.4).
func TestBracketNu(t *testing.T) {
	for _, c := range cases {
		alg := mustNew(t, c.a, c.eps, 5)
		for _, b := range degrees(alg, 4) {
			nb := alg.NuInv(alg.Root(b))
			for p := 0; p < alg.dim(b); p++ {
				for q := 0; q < alg.dim(b); q++ {
					x, y := alg.PosBasis(b, p), alg.NegBasis(b, q)
					got := alg.Bracket(x, y)
					f := alg.Form(x, y)
					for k := range got.H {
						if new(big.Rat).Mul(f, nb[k]).Cmp(got.H[k]) != 0 {
							t.Errorf("%s %v: [x, y] != (x | y) nu^{-1}(beta)", c.name, b)
						}
					}
				}
			}
		}
	}
}

// The example of Section 3.4: in A_1^(1) with eps = (1, 1), x = [e_0, e_1] and y = [f_1, f_0] have (x | y) = 2 and
// [x, y] = 2K with K = alpha_0^vee + alpha_1^vee.
func TestAffineExample(t *testing.T) {
	alg := mustNew(t, [][]int{{2, -2}, {-2, 2}}, []*big.Rat{r(1, 1), r(1, 1)}, 3)
	e0 := alg.Zero()
	alg.AddScaled(e0, r(-1, 1), alg.PosBasis([]int{1, 0}, 0))
	e1 := alg.Zero()
	alg.AddScaled(e1, r(-1, 1), alg.PosBasis([]int{0, 1}, 0))
	x := alg.Bracket(e0, e1)
	y := alg.Bracket(alg.NegBasis([]int{0, 1}, 0), alg.NegBasis([]int{1, 0}, 0))
	if f := alg.Form(x, y); f.Cmp(r(2, 1)) != 0 {
		t.Errorf("(x | y) = %v, want 2", f)
	}
	xy := alg.Bracket(x, y)
	want := []int64{2, 2, 0}
	for k, w := range want {
		if xy.H[k].Cmp(r(w, 1)) != 0 {
			t.Errorf("[x, y] has coordinate %v at %d, want %d", xy.H[k], k, w)
		}
	}
}

// region dualshift
// The lemma of Section 3.6 for z = e_i and z = f_i: sum_s e_{-a}^(s) (x) [z, e_a^(s)] equals
// sum_s [e_{-b}^(s), z] (x) e_b^(s), with b = a + alpha_i or b = a - alpha_i, both sides in g_{-a} (x) g_b.
func TestDualShift(t *testing.T) {
	for _, c := range cases {
		alg := mustNew(t, c.a, c.eps, 6)
		for _, a := range degrees(alg, 4) {
			for i := 0; i < alg.N; i++ {
				for _, sign := range []int{1, -1} {
					b := shift(a, i, sign)
					if alg.dim(b) == 0 {
						continue
					}
					ad := func(x Elem) Elem {
						if sign == 1 {
							return alg.AdE(i, x)
						}
						return alg.AdF(i, x)
					}
					z := func() Elem { // e_i = -omega(f_i), f_i
						unit := make([]int, alg.N)
						unit[i] = 1
						if sign == 1 {
							out := alg.Zero()
							alg.AddScaled(out, r(-1, 1), alg.PosBasis(unit, 0))
							return out
						}
						return alg.NegBasis(unit, 0)
					}()
					da, db := alg.Dual(a), alg.Dual(b)
					left := make([]Vec, alg.dim(a))  // left[s]: the coordinates in g_b paired with b_s of g_{-a}
					right := make([]Vec, alg.dim(a)) // the same for the right side
					for s := range left {
						left[s] = zeroVec(alg.dim(b))
						right[s] = zeroVec(alg.dim(b))
						left[s].addScaled(r(1, 1), alg.part(ad(da[s]).Pos, b))
					}
					for q := 0; q < alg.dim(b); q++ {
						w := alg.Bracket(alg.NegBasis(b, q), z) // [e_{-b}^(q), z] in g_{-a}
						v := alg.part(w.Neg, a)
						for s := range right {
							right[s].addScaled(v[s], alg.part(db[q].Pos, b))
						}
					}
					for s := range left {
						for k := range left[s] {
							if left[s][k].Cmp(right[s][k]) != 0 {
								t.Fatalf("%s a = %v, i = %d, sign %d: the two sides differ", c.name, a, i, sign)
							}
						}
					}
				}
			}
		}
	}
}

// endregion

// Casimir values (Lambda | Lambda + 2 rho) for three algebras, with the rho of Rho.
func TestCasimirValues(t *testing.T) {
	// sl_3 with the trace form: the adjoint module has highest weight theta = alpha_1 + alpha_2 and value 6 = 2h^vee.
	sl3 := mustNew(t, [][]int{{2, -1}, {-1, 2}}, []*big.Rat{r(1, 1), r(1, 1)}, 1)
	if v := sl3.CasimirValue(sl3.Root([]int{1, 1}), sl3.Rho()); v.Cmp(r(6, 1)) != 0 {
		t.Errorf("sl3, theta: %v, want 6", v)
	}
	// A_1^(1), normalized (eps = 1): Lambda_0 gives 0 and Lambda_1 gives 3/2.
	aff := mustNew(t, [][]int{{2, -2}, {-2, 2}}, []*big.Rat{r(1, 1), r(1, 1)}, 1)
	l0 := Weight{r(1, 1), r(0, 1), r(0, 1)}
	l1 := Weight{r(0, 1), r(1, 1), r(0, 1)}
	if v := aff.CasimirValue(l0, aff.Rho()); v.Sign() != 0 {
		t.Errorf("A1(1), Lambda_0: %v, want 0", v)
	}
	if v := aff.CasimirValue(l1, aff.Rho()); v.Cmp(r(3, 2)) != 0 {
		t.Errorf("A1(1), Lambda_1: %v, want 3/2", v)
	}
	// Another choice rho + c delta changes the value on Lambda by 2c(Lambda | delta) = 2c k, k the level.
	rho2 := aff.Rho()
	delta := aff.Root([]int{1, 1})
	for k := range rho2 {
		rho2[k] = new(big.Rat).Add(rho2[k], delta[k])
	}
	if v := aff.CasimirValue(l0, rho2); v.Cmp(r(2, 1)) != 0 {
		t.Errorf("A1(1), Lambda_0 with rho + delta: %v, want 2", v)
	}
	// The hyperbolic (2, -3; -3, 2): Lambda_1 with <Lambda_1, alpha_i^vee> = delta_1i gives -12/5.
	hyp := mustNew(t, [][]int{{2, -3}, {-3, 2}}, []*big.Rat{r(1, 1), r(1, 1)}, 1)
	if v := hyp.CasimirValue(Weight{r(1, 1), r(0, 1)}, hyp.Rho()); v.Cmp(r(-12, 5)) != 0 {
		t.Errorf("hyperbolic, Lambda_1: %v, want -12/5", v)
	}
}

// The normalized form of A_2^(2) (Section 3.5): eps = (2, 1/2), a_0 = 2, (Lambda_0 | Lambda_0) = 0,
// (alpha_0 | Lambda_0) = 1/2, (delta | Lambda_0) = 1, (delta | delta) = 0, (alpha_i^vee | d) = 2 delta_i0, (d | d) = 0.
func TestNormalizedTwisted(t *testing.T) {
	alg := mustNew(t, [][]int{{2, -4}, {-1, 2}}, []*big.Rat{r(2, 1), r(1, 2)}, 1)
	l0 := Weight{r(1, 1), r(0, 1), r(0, 1)}
	delta := alg.Root([]int{2, 1})
	a0 := alg.Root([]int{1, 0})
	checks := []struct {
		name string
		got  *big.Rat
		want *big.Rat
	}{
		{"(Lambda_0 | Lambda_0)", alg.FormDual(l0, l0), r(0, 1)},
		{"(alpha_0 | Lambda_0)", alg.FormDual(a0, l0), r(1, 2)},
		{"(delta | Lambda_0)", alg.FormDual(delta, l0), r(1, 1)},
		{"(delta | delta)", alg.FormDual(delta, delta), r(0, 1)},
		{"(alpha_0^vee | d)", alg.g[0][2], r(2, 1)},
		{"(alpha_1^vee | d)", alg.g[1][2], r(0, 1)},
		{"(d | d)", alg.g[2][2], r(0, 1)},
	}
	for _, c := range checks {
		if c.got.Cmp(c.want) != 0 {
			t.Errorf("%s = %v, want %v", c.name, c.got, c.want)
		}
	}
}

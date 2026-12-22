package sparse

import (
	"math"
	"math/cmplx"
	"testing"
)

func testSignal(n int) []float64 {
	f := make([]float64, n)
	for i := range f {
		t := (float64(i) + 0.5) / float64(n)
		switch {
		case t < 0.4:
			f[i] = 6 * t
		case t < 0.7:
			f[i] = -2
		default:
			f[i] = 3
		}
	}
	return f
}

func share(a [][]complex128, r *Rand, k, trials int) (g, b int) {
	real := Columns(a)
	for range trials {
		x := r.Sparse(len(a), k)
		y := Apply(a, Complex(x))
		z := Pursuit(a, y, k, 1e-9)
		if near(z, Complex(x)) {
			g++
		}
		if near(Complex(BasisPursuit(real, Real(y))), Complex(x)) {
			b++
		}
	}
	return
}
func near(x, y []complex128) bool {
	for i := range x {
		if cmplx.Abs(x[i]-y[i]) > 1e-6 {
			return false
		}
	}
	return true
}

func TestNum(t *testing.T) {
	x := make([]float64, 1000)
	s := 0.0
	for i := range x {
		x[i] = 1 / float64(i+1)
		s += x[i]
	}
	for _, k := range []int{1, 3, 10, 30, 100, 300} {
		t.Logf("k=%d tail %.5f bound %.5f", k, Tail(x, k), s/2/math.Sqrt(float64(k)))
	}
	n := 256
	f := testSignal(n)
	F := make([]float64, 0)
	for k := range n {
		var c complex128
		for j := range f {
			c += cmplx.Conj(Sinusoid(n, k, j)) * complex(f[j], 0)
		}
		F = append(F, cmplx.Abs(c))
	}
	h := Haar(f)
	nz := 0
	for _, v := range h {
		if math.Abs(v) > 1e-9 {
			nz++
		}
	}
	nf := Norm(Complex(f))
	t.Logf("norm %.4f haar nonzero %d", nf, nz)
	for _, k := range []int{5, 10, 20, 40} {
		t.Logf("k=%d samples %.4f fourier %.4f haar %.4f", k, Tail(f, k)/nf, Tail(F, k)/nf, Tail(h, k)/nf)
	}
	for seed := range 5 {
		r := Rand(seed + 1)
		for _, n := range []int{512, 1024} {
			f := testSignal(n)
			y := make([]float64, n)
			e0 := 0.0
			for i := range y {
				z := r.Normal()
				z *= 0.5
				y[i] = f[i] + z
				e0 += z * z
			}
			g, sg, l := Denoise(y)
			e := 0.0
			for i := range g {
				e += (g[i] - f[i]) * (g[i] - f[i])
			}
			kept := 0
			for _, v := range Haar(g)[1:] {
				if v != 0 {
					kept++
				}
			}
			or := 1.0
			for i, v := range Haar(f) {
				if i > 0 {
					or += min(v*v, .25)
				}
			}
			t.Logf("seed %d n %d sigma %.4f level %.4f kept %d err %.2f before %.2f oracle %.2f", seed+1, n, sg, l, kept, e, e0, or)
		}
	}
	l := math.Sqrt(2 * math.Log(1024))
	t.Logf("level %.4f risk0 %.6f risk8 %.4f total %.3f bound %.3f; hard bound", l, Risk(0, l), Risk(8, l), 1004*Risk(0, l)+20*Risk(8, l), (2*math.Log(1024)+1)*21)
	for _, N := range []float64{64, 1024, 1 << 20} {
		t.Logf("N %.0f level %.4f bound %.4f exact %.4f", N, math.Sqrt(2*math.Log(N)), 1/math.Sqrt(math.Pi*math.Log(N)), 1-math.Pow(1-2*Phi(-math.Sqrt(2*math.Log(N))), N))
	}
	cs, cc := Spikes(64, Sinusoid), Spikes(64, Cosine)
	t.Logf("mu %.6f %.6f", Coherence(cs), Coherence(cc))
	r := Rand(9)
	bad := 0
	for range 1000 {
		k := 1 + r.Int(4)
		x := Complex(r.Sparse(128, k))
		if !near(Pursuit(cs, Apply(cs, x), k, 1e-9), x) {
			bad++
		}
	}
	t.Logf("bad %d", bad)
	r = Rand(1)
	for k := 1; k <= 30; k++ {
		g, b := share(cc, &r, k, 50)
		t.Logf("k %d greedy %d bp %d", k, g, b)
	}
}

func TestLearnNum(t *testing.T) {
	for _, p := range []int{4, 5} {
		for seed := range 6 {
			r := Rand(seed + 1)
			bars := Bars(p)
			y := make([][]complex128, 200)
			for i := range y {
				y[i] = Apply(bars, Complex(r.Sparse(2*p, 2)))
			}
			d := make([][]complex128, 2*p)
			for j := range d {
				d[j] = append([]complex128(nil), y[j]...)
				n := complex(Norm(d[j]), 0)
				for i := range d[j] {
					d[j][i] /= n
				}
			}
			tot := 0.0
			for i := range y {
				tot += real(Dot(y[i], y[i]))
			}
			_, e := Learn(d, y, 2, 40)
			found := 0
			for _, b := range bars {
				for _, c := range d {
					if cmplx.Abs(Dot(b, c)) > 0.99 {
						found++
					}
				}
			}
			for i := range e {
				e[i] /= math.Sqrt(tot)
			}
			t.Logf("p %d seed %d found %d errs %.3f", p, seed+1, found, e)
		}
	}
}

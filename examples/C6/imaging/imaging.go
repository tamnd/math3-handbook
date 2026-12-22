// Package imaging computes the examples of C6 Chapter 8: masks and smoothing,
// Canny's edge detector (alg:imgp-canny), median filters, deconvolution, total
// variation denoising (alg:imgp-chambolle), the block transform of JPEG
// (alg:imgp-jpeg), and back-projection (alg:imgp-back-projection).
//
// An image is a slice of rows. The entry f[i][j] is the gray value in row i,
// counted from the top, and column j. All random numbers come from the
// generator Rand, which figs/C6 repeats, so that text, tests and figures show
// the same numbers.
package imaging

import (
	"math"
	"sort"
)

// Rand is the splitmix64 generator.
type Rand uint64

// Float returns a random number in [0, 1).
func (r *Rand) Float() float64 {
	*r += 0x9e3779b97f4a7c15
	z := uint64(*r)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	return float64((z^z>>31)>>11) / (1 << 53)
}

// Normal returns a random number with the standard normal law.
func (r *Rand) Normal() float64 {
	u := 1 - r.Float()
	return math.Sqrt(-2*math.Log(u)) * math.Cos(2*math.Pi*r.Float())
}

// Image is a list of rows of gray values.
type Image [][]float64

// New returns an image with m rows and n columns and the values f(i, j).
func New(m, n int, f func(i, j int) float64) Image {
	g := make(Image, m)
	for i := range g {
		g[i] = make([]float64, n)
		for j := range g[i] {
			if f != nil {
				g[i][j] = f(i, j)
			}
		}
	}
	return g
}

// At returns the value of f in row i and column j. Outside the image it
// returns the value of the nearest pixel.
func (f Image) At(i, j int) float64 {
	i = max(0, min(i, len(f)-1))
	return f[i][max(0, min(j, len(f[0])-1))]
}

// Noisy returns f plus white noise with standard deviation sigma.
func (f Image) Noisy(sigma float64, seed uint64) Image {
	r := Rand(seed)
	return New(len(f), len(f[0]), func(i, j int) float64 { return f[i][j] + sigma*r.Normal() })
}

// RMS returns the root of the mean square difference of f and g.
func RMS(f, g Image) float64 {
	s := 0.0
	for i := range f {
		for j := range f[i] {
			s += (f[i][j] - g[i][j]) * (f[i][j] - g[i][j])
		}
	}
	return math.Sqrt(s / float64(len(f)*len(f[0])))
}

// Filter returns the convolution of f with the mask h. The center of the mask
// is its middle entry, so h has an odd number of rows and of columns.
func Filter(f, h Image) Image {
	a, b := len(h)/2, len(h[0])/2
	return New(len(f), len(f[0]), func(i, j int) float64 {
		s := 0.0
		for k := range h {
			for l := range h[k] {
				s += h[k][l] * f.At(i-k+a, j-l+b)
			}
		}
		return s
	})
}

// Outer returns the mask with the entries u[k] v[l].
func Outer(u, v []float64) Image {
	return New(len(u), len(v), func(k, l int) float64 { return u[k] * v[l] })
}

// Separable filters the rows with v and then the columns with u.
func Separable(f Image, u, v []float64) Image {
	one := []float64{1}
	return Filter(Filter(f, Outer(one, v)), Outer(u, one))
}

// Gauss returns the weights exp(-k^2/2s^2) for |k| <= 3s, divided by their sum.
func Gauss(s float64) []float64 {
	r := int(math.Ceil(3 * s))
	w, sum := make([]float64, 2*r+1), 0.0
	for k := range w {
		w[k] = math.Exp(-float64((k-r)*(k-r)) / (2 * s * s))
		sum += w[k]
	}
	for k := range w {
		w[k] /= sum
	}
	return w
}

// Smooth applies the Gaussian filter of width s.
func Smooth(f Image, s float64) Image { return Separable(f, Gauss(s), Gauss(s)) }

// Median replaces each value by the median of the window with 2a+1 rows and
// 2b+1 columns around it.
func Median(f Image, a, b int) Image {
	return New(len(f), len(f[0]), func(i, j int) float64 {
		var w []float64
		for k := -a; k <= a; k++ {
			for l := -b; l <= b; l++ {
				w = append(w, f.At(i+k, j+l))
			}
		}
		sort.Float64s(w)
		return w[len(w)/2]
	})
}

// Equalize replaces each value by the share of the pixels with at most this
// value.
func Equalize(f Image) Image {
	var v []float64
	for _, row := range f {
		v = append(v, row...)
	}
	sort.Float64s(v)
	return New(len(f), len(f[0]), func(i, j int) float64 {
		at := sort.Search(len(v), func(k int) bool { return v[k] > f[i][j] })
		return float64(at) / float64(len(v))
	})
}

// Disc returns an image with m rows and n columns that is 1 on the pixels with
// a distance of at most r from (ci, cj), and 0 elsewhere.
func Disc(m, n int, ci, cj, r float64) Image {
	return New(m, n, func(i, j int) float64 {
		if math.Hypot(float64(i)-ci, float64(j)-cj) <= r {
			return 1
		}
		return 0
	})
}

package svd

import (
	"bufio"
	"fmt"
	"io"
	"math"
)

// ReadPGM reads a grey picture in the binary PGM format (P5, with values up
// to 255) as a matrix: one row of the matrix for each row of pixels, from 0
// for black to 255 for white.
func ReadPGM(r io.Reader) (Matrix, error) {
	br := bufio.NewReader(r)
	var magic string
	var w, h, max int
	if _, err := fmt.Fscan(br, &magic, &w, &h, &max); err != nil {
		return nil, err
	}
	if magic != "P5" || max != 255 || w <= 0 || h <= 0 {
		return nil, fmt.Errorf("svd: not a P5 picture with values up to 255")
	}
	if _, err := br.ReadByte(); err != nil { // the one white space after the header
		return nil, err
	}
	buf := make([]byte, w*h)
	if _, err := io.ReadFull(br, buf); err != nil {
		return nil, err
	}
	a := zeros(h, w)
	for i := range a {
		for j := range a[i] {
			a[i][j] = float64(buf[i*w+j])
		}
	}
	return a, nil
}

// WritePGM writes the matrix a as a binary PGM picture. Each entry is rounded
// and cut to the range from 0 to 255.
func WritePGM(w io.Writer, a Matrix) error {
	m, n := len(a), len(a[0])
	buf := make([]byte, 0, m*n)
	for i := range a {
		for j := range a[i] {
			buf = append(buf, byte(math.Max(0, math.Min(255, math.Round(a[i][j])))))
		}
	}
	if _, err := fmt.Fprintf(w, "P5\n%d %d\n255\n", n, m); err != nil {
		return err
	}
	_, err := w.Write(buf)
	return err
}

// Compress returns the sum of the first k terms σ_i u_i v_i^T of the singular
// value decomposition u, sigma, v: the best approximation of rank k.
func Compress(u Matrix, sigma []float64, v Matrix, k int) Matrix {
	// region compress
	m, n := len(u), len(v)
	b := zeros(m, n)
	for t := 0; t < k && t < len(sigma); t++ {
		for i := 0; i < m; i++ { // add σ_t u_t v_t^T, one row at a time
			c := sigma[t] * u[i][t]
			for j := 0; j < n; j++ {
				b[i][j] += c * v[j][t]
			}
		}
	}
	return b
	// endregion
}

// Package strings works with the layered string diagrams of Chapter 3 of F14.
// It checks that the layers of a diagram fit, applies the interchange move,
// lists the class of a diagram under the move, and writes an SVG picture.
package strings

import (
	"fmt"
	"slices"
)

// Box is a box of a signature. Source and Target are words in the letters.
type Box struct {
	Name           string
	Source, Target []string
}

// Layer is a box with At strands on its left. The word below the layer before
// it fixes the strands on the right.
type Layer struct {
	At  int
	Box *Box
}

// Diagram is a source word and a list of layers, from top to bottom.
type Diagram struct {
	Source []string
	Layers []Layer
}

// Words returns the words before, between and after the layers. The second
// value is false if some layer does not fit.
func (d Diagram) Words() ([][]string, bool) {
	words := [][]string{d.Source}
	for _, l := range d.Layers {
		w, end := words[len(words)-1], l.At+len(l.Box.Source)
		if l.At < 0 || end > len(w) || !slices.Equal(w[l.At:end], l.Box.Source) {
			return words, false
		}
		words = append(words, slices.Concat(w[:l.At], l.Box.Target, w[end:]))
	}
	return words, true
}

// Moves returns the diagrams that one interchange move makes from d.
func Moves(d Diagram) []Diagram {
	// region moves
	var out []Diagram
	for i := 1; i < len(d.Layers); i++ {
		f, g := d.Layers[i-1], d.Layers[i]
		swap := func(first, second int) {
			ls := slices.Clone(d.Layers)
			ls[i-1], ls[i] = Layer{first, g.Box}, Layer{second, f.Box}
			out = append(out, Diagram{d.Source, ls})
		}
		if f.At+len(f.Box.Target) <= g.At { // f is on the left
			swap(g.At-len(f.Box.Target)+len(f.Box.Source), f.At)
		}
		if g.At+len(g.Box.Source) <= f.At { // f is on the right
			swap(g.At, f.At-len(g.Box.Source)+len(g.Box.Target))
		}
	}
	return out
	// endregion
}

// Class returns all diagrams that moves make from d, with d first.
func Class(d Diagram) []Diagram {
	seen := map[string]bool{d.String(): true}
	out := []Diagram{d}
	for i := 0; i < len(out); i++ {
		for _, e := range Moves(out[i]) {
			if !seen[e.String()] {
				seen[e.String()] = true
				out = append(out, e)
			}
		}
	}
	return out
}

// String writes the layers as the name of the box and the strands on its left.
func (d Diagram) String() string {
	s := fmt.Sprint(d.Source)
	for _, l := range d.Layers {
		s += fmt.Sprintf(" %s@%d", l.Box.Name, l.At)
	}
	return s
}

// Tensor puts e to the right of d: first the layers of d, then those of e.
func Tensor(d, e Diagram) Diagram {
	words, _ := d.Words()
	below := len(words[len(words)-1])
	out := Diagram{slices.Concat(d.Source, e.Source), slices.Clone(d.Layers)}
	for _, l := range e.Layers {
		out.Layers = append(out.Layers, Layer{below + l.At, l.Box})
	}
	return out
}

// SVG draws the diagram with one row for each layer.
func (d Diagram) SVG() string {
	const dx, dy = 40, 60
	words, ok := d.Words()
	if !ok {
		return ""
	}
	wide := 1
	for _, w := range words {
		wide = max(wide, len(w))
	}
	x := func(row, i int) int { return dx * (2*i + 1 + wide - len(words[row])) / 2 }
	s := fmt.Sprintf("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 %d %d\">\n", wide*dx, dy*(len(d.Layers)+1))
	line := func(x0, y0, x1, y1 int) {
		s += fmt.Sprintf("<path d=\"M%d %dL%d %d\" stroke=\"black\"/>\n", x0, y0, x1, y1)
	}
	for r, l := range d.Layers {
		top, mid, bottom := r*dy+dy/2, r*dy+dy, r*dy+3*dy/2
		m, n := len(l.Box.Source), len(l.Box.Target)
		centre := (dx*(wide-len(words[r])+2*l.At+m)/2 + dx*(wide-len(words[r+1])+2*l.At+n)/2) / 2
		for i := range words[r] {
			switch {
			case i < l.At:
				line(x(r, i), top, x(r+1, i), bottom)
			case i < l.At+m:
				line(x(r, i), top, centre, mid)
			default:
				line(x(r, i), top, x(r+1, i-m+n), bottom)
			}
		}
		for i := range n {
			line(centre, mid, x(r+1, l.At+i), bottom)
		}
		s += fmt.Sprintf("<rect x=\"%d\" y=\"%d\" width=\"20\" height=\"16\" fill=\"white\" stroke=\"black\"/>\n", centre-10, mid-8)
		s += fmt.Sprintf("<text x=\"%d\" y=\"%d\" text-anchor=\"middle\" font-size=\"12\">%s</text>\n", centre, mid+4, l.Box.Name)
	}
	return s + "</svg>\n"
}

// Package mapping_class computes with Dehn twists: on words in free groups and on homology.
package mapping_class

// region twist

// The images of the letters under the twists. A capital letter is the inverse of the small one.
var (
	TwistA = map[byte]string{'a': "a", 'A': "A", 'b': "ba", 'B': "AB"}
	TwistB = map[byte]string{'b': "b", 'B': "B", 'a': "aB", 'A': "bA"}
)

// Apply replaces each letter of the cyclic word w by its image and cancels.
func Apply(image map[byte]string, w string) string {
	out := Substitute(image, w)
	for len(out) > 1 && out[0] == out[len(out)-1]^32 {
		out = out[1 : len(out)-1]
	}
	return out
}

// Substitute does the same for a word that is not cyclic.
func Substitute(image map[byte]string, w string) string {
	var out []byte
	for i := range len(w) {
		for _, c := range []byte(image[w[i]]) {
			if n := len(out); n > 0 && out[n-1] == c^32 {
				out = out[:n-1]
			} else {
				out = append(out, c)
			}
		}
	}
	return string(out)
}

// endregion

// Inverse returns the inverse word.
func Inverse(w string) string {
	out := make([]byte, len(w))
	for i := range len(w) {
		out[len(w)-1-i] = w[i] ^ 32
	}
	return string(out)
}

// Rule returns the images of all letters in the string letters. The map change gives those of the small letters that
// do not stay fixed.
func Rule(letters string, change map[byte]string) map[byte]string {
	image := map[byte]string{}
	for _, c := range []byte(letters) {
		v, ok := change[c]
		if !ok {
			v = string(c)
		}
		image[c], image[c^32] = v, Inverse(v)
	}
	return image
}

// Compose returns the images under the product of the maps. The last one acts first.
func Compose(maps ...map[byte]string) map[byte]string {
	out := map[byte]string{}
	for c := range maps[0] {
		w := string(c)
		for i := len(maps) - 1; i >= 0; i-- {
			w = Substitute(maps[i], w)
		}
		out[c] = w
	}
	return out
}

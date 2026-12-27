---
title: "Tính toán"
source: content/F13-proof-theory/06-indp-unprovable/09-indp-computing.md
source_hash: "0d7357d4"
translator: agent
reviewed_by: ""
---

Các quá trình của chương này thì dễ lập trình, nhưng không có hy vọng chạy chúng đến cùng. Các chương trình cho thấy các bước đầu tiên, mọi bước của vài trường hợp ngắn, và các số thứ tự, là những thứ vẫn nhỏ khi các số không còn nhỏ. Mỗi hàm có giới hạn cho số bước và cho độ lớn của các số, và nó trả lời “quá lớn” khi chạm đến một trong các giới hạn này. Có ba gói: `examples/F13/goodstein`, `examples/F13/hydra` và `examples/F13/largesets`. Các gói này dùng các mã của @sec:onot-computing. Mọi con số trong chương này mà lời văn không tính ra đều đến từ các phép kiểm thử của chúng.

## Các dãy Goodstein

Hàm `Ordinal` tính mã $o_b(m)$ từ các chữ số của $m$ trong cơ số $b$, và nó gọi chính nó cho các số mũ. Hàm `Value` tính $v_b(\alpha)$ của @eq:indp-value. Một bước của dãy dùng cả hai hàm.

```go file=examples/F13/goodstein/goodstein.go region=sequence
// Sequence returns the terms of the sequence that starts with m in base b. It stops after the term 0. If more than
// steps steps are needed, or a number has more than bits binary digits, it returns the terms so far and ErrTooLarge.
func Sequence(b int, m *big.Int, steps, bits int) ([]Term, error) {
    out := []Term{{b, m, Ordinal(b, m)}}
    for i := 0; ; i++ {
        t := out[i]
        if t.Value.Sign() == 0 {
            return out, nil
        }
        if i == steps {
            return out, ErrTooLarge
        }
        v, err := Value(t.Base+1, t.Code, bits) // the base b becomes b + 1
        if err != nil {
            return out, err
        }
        v.Sub(v, big.NewInt(1))
        out = append(out, Term{t.Base + 1, v, Ordinal(t.Base+1, v)})
    }
}
```

Với các số thì ta không đi được xa. Nhưng hàm thứ hai, `Next`, chỉ nhận mã của một số hạng và cơ số của nó. Hàm này làm các bước giới hạn và bước kế tiếp của @lem:indp-step. Phép kiểm thử so sánh `Next` với các số, cho mọi $m$ từ 1 đến 299 và các cơ số 2, 3 và 4. Nó cũng kiểm tra rằng mã giảm trong bước ấy và mọi hệ số đều nhỏ hơn cơ số. Đối với @thm:indp-cichon, phép kiểm thử so sánh cơ số cuối với hàm `Hardy` của Chương 5. Nó lấy các số bắt đầu $m < 60$ trong các cơ số từ 2 đến 6. Trong 300 dãy này, có 90 dãy kết thúc trong vòng 300 bước với các số có nhiều nhất 64 bit, và trong cả 90 trường hợp, hai giá trị trùng nhau.

Chương trình tìm cơ số cuối của dãy bắt đầu từ 4 như thế nào? Nó không đi từng bước. Dưới $\omega^2$ có một công thức: một số hạng $\omega$ được dùng hết khi cơ số đi từ $x$ đến $2x + 1$. Vậy $k$ số hạng $\omega$ đưa cơ số $x$ đến $2^k (x + 1) - 1$. Nhờ đó, phép kiểm thử đi từ cơ số 23 đến cơ số 402 653 183 có mã $\omega^2$. Nó không viết ra cơ số cuối. Nó kiểm tra hai đẳng thức giữa các số cho ta @eq:indp-last-base-four.

## Các trận đấu

::: algorithm alg:indp-hydra (Trận đấu với đầu bên phải) {lean="none: chương trình trong examples/F13/hydra kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: một con hydra $h$, một giai đoạn đầu tiên $s$ và một giới hạn số bước $L$.

1. Đặt $n = s$.
2. Nếu $h$ chỉ là một gốc thì dừng với giá trị $n$.
3. Nếu $n - s = L$ thì dừng với câu trả lời “quá lớn”.
4. Từ gốc, đi đến con cuối cùng, rồi lại đến con cuối cùng, và cứ thế cho đến một đầu $x$. Gọi $p$ là cha của $x$. Bỏ $x$ đi.
5. Nếu $p$ không phải là gốc thì gọi $q$ là cha của $p$. Đặt $n$ bản sao của nhánh tại $p$ bên cạnh nhánh ấy, tại $q$.
6. Cộng 1 vào $n$ rồi quay về bước 2.
:::

Số bước là giá trị trừ đi $s$. Theo @thm:indp-hydra-ends, vòng lặp cũng kết thúc khi không có bước 3. Trong chương trình, một con hydra là danh sách các nhánh của nó, và mỗi nhánh lại là một con hydra. Một đầu được cho bằng đường đi dẫn đến đầu ấy.

```go file=examples/F13/hydra/hydra.go region=cut
// Cut returns the hydra after the head at the given path is cut and n copies grow (def:indp-hydra).
func (h Hydra) Cut(path []int, n int) Hydra {
    i := path[0]
    out := append(Hydra{}, h[:i]...)
    switch {
    case len(path) == 1: // the head goes, and the caller makes the copies
    case len(path) == 2: // h is the grandparent: the damaged branch and n copies of it
        damaged := h[i].Cut(path[1:], n)
        for range n + 1 {
            out = append(out, damaged)
        }
    default:
        out = append(out, h[i].Cut(path[1:], n))
    }
    return append(out, h[i+1:]...)
}

// Right returns the path to the head on the right: always the last branch.
func (h Hydra) Right() []int {
    if len(h) == 0 {
        return nil
    }
    return append([]int{len(h) - 1}, h[len(h)-1].Right()...)
}

// Battle cuts the head on the right in each step, from the given stage on, until only the root is left. It returns the
// stage at that moment. The battle may take at most limit steps.
func Battle(h Hydra, stage, limit int) (end int, err error) {
    for ; len(h) > 0; stage++ {
        if limit == 0 {
            return 0, ErrTooLarge
        }
        h = h.Cut(h.Right(), stage)
        limit--
    }
    return stage, nil
}
```

Các bản sao dùng chung bộ nhớ của bản đầu tiên, vì một nhát chặt không bao giờ sửa một nhánh mà dựng một nhánh mới. Vậy một con hydra có một triệu nút có thể chỉ chiếm ít bộ nhớ.

Các phép kiểm thử kiểm tra @eq:indp-right-cut cho các mã có chuẩn nhiều nhất bằng 5, các giai đoạn đầu tiên từ 1 đến 4 và 12 bước đầu của mỗi trận đấu. Chúng so sánh giai đoạn cuối với hàm Hardy cho 55 trận đấu trong số đó, là những trận kết thúc trong vòng 200 bước. Chúng cũng xem mọi mã có chuẩn nhiều nhất bằng 6. Ở đó mỗi nhát chặt với 0 đến 4 bản sao làm cho số thứ tự nhỏ đi, và một con hydra với một thứ tự khác của các nhánh có cùng số thứ tự. Với bảng các trận đấu ngắn nhất và dài nhất, một chương trình xem hết mọi lựa chọn của Hercules.

## Các tập lớn tương đối

Để tìm mọi phép tô màu không có tập thuần nhất lớn tương đối nào, ta thêm từng số một. Khi đến số $y$, ta tô màu các cặp của $y$ với mọi số nhỏ hơn theo mọi cách. Khi đó chỉ các tập có phần tử lớn nhất $y$ là mới. Nếu một trong các tập này thuần nhất, có ít nhất $m$ phần tử và lớn tương đối thì ta bỏ nhánh này.

```go file=examples/F13/largesets/largesets.go region=search
// Pairs is a colouring of pairs of numbers below 64 with red and blue: the bit x of Pairs[y] says that {x, y} with
// x < y is red.
type Pairs []uint64

// Avoiding visits the colourings of the pairs of the numbers from n to top that have no relatively large set of one
// colour with at least m members. It stops when visit answers false.
func Avoiding(n, top, m int, visit func(Pairs) bool) {
    red, blue := make(Pairs, top+1), make(Pairs, top+1)
    var row func(y int) bool
    row = func(y int) bool { // colour the pairs whose larger member is y, then the later ones
        if y > top {
            return visit(red)
        }
        all := uint64(1)<<y - uint64(1)<<n
        for mask := all; ; mask = (mask - 1) & all {
            red[y], blue[y] = mask, all&^mask
            if !red.large(y, m) && !blue.large(y, m) && !row(y+1) {
                return false
            }
            if mask == 0 {
                return true
            }
        }
    }
    row(n)
}

// large says if some relatively large set with at least m members and the largest member y has all its pairs in c.
func (c Pairs) large(y, m int) bool {
    var grow func(left uint64, least, size int) bool
    grow = func(left uint64, least, size int) bool { // left has the numbers that fit to all members so far
        if size >= max(m, least) {
            return true
        }
        for rest := left; rest != 0; rest &= rest - 1 {
            x := bits.TrailingZeros64(rest) // the next member, below all members so far
            if grow(left&c[x], x, size+1) {
                return true
            }
        }
        return false
    }
    return grow(c[y], y, 1)
}
```

Chương trình này cho ta các con số của @ex:indp-small-intervals: 12 cho khoảng từ 1 đến 5, 24 cho khoảng từ 2 đến 7, 0 cho khoảng từ 2 đến 8, và 7230 cho khoảng từ 3 đến 9. Với các khoảng từ 1 đến 5 và từ 2 đến 6, một chương trình thứ hai thử tất cả $2^{10}$ phép tô màu mà không dùng mẹo nào, và nó tìm được cùng những con số ấy. Cây của @thm:indp-paris-harrington-true nằm sau chương trình này. Một nhánh trong phép tìm kiếm của nó là một nhánh của cây các phép tô màu xấu.

Với phép tô màu của @sec:indp-paris-harrington, có các hàm `Difference` và `Colour`. Các phép kiểm thử kiểm tra các bộ ba của @ex:indp-colours và cận của @lem:indp-colouring. Với $d = 1$ và $n = 2, 3$, chúng xem mọi tập thuần nhất trong 24 cơ số liên tiếp, với phần tử nhỏ nhất là một trong 8 cơ số đầu tiên sau $n$. Với $d = 2$, chúng làm như vậy với 14 cơ số liên tiếp và 4 cơ số đầu tiên. Trong các trường hợp này, cận là đúng. Đây là một phép kiểm tra chương trình và các dấu của ta. Các cơ số có ý nghĩa đối với @thm:indp-paris-harrington thì nằm ngoài tầm với.

::: check chk:indp-computing

1. Hàm `Next` không bao giờ thấy các số của dãy. Ngoài mã ra, nó cần biết gì?
2. Trong bước 5 của @alg:indp-hydra, điều gì xảy ra nếu các bản sao được đặt ở đầu bên trái của các nhánh tại $q$? Số thứ tự có bị ảnh hưởng không? Còn @eq:indp-right-cut thì sao?
3. Phép tìm kiếm cho khoảng từ 3 đến 9 tìm được 7230 phép tô màu. Có tất cả bao nhiêu phép tô màu các cặp của 7 số?
:::

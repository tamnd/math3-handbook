---
title: "Tính toán với các mở rộng"
source: content/T5-local-fields/06-unramified-ramified/09-lunr-computing.md
source_hash: "ee2bb6aa"
translator: agent
reviewed_by: ""
---

@cor:lunr-structure cho một kiểu dữ liệu để biểu diễn các phần tử của một mở rộng hữu hạn $L$ của $\mathbb{Q}_p$. Ta lưu bước không phân nhánh bằng một đa thức $A(z)$ bậc $f$, có hệ số cao nhất 1 và bất khả quy modulo $p$. Ta lưu bước thứ hai bằng một đa thức Eisenstein $g(x)$ bậc $e$ trên $K_f$. Khi đó một phần tử của $\mathcal{O}_L$ có dạng
$$ x = \sum_{j = 0}^{e - 1} \sum_{i = 0}^{f - 1} c_{ij}z^i\Pi^j , \qquad c_{ij} \in \mathbb{Z}_p . $$ {#eq:lunr-digits}
Ta giữ các $c_{ij}$ modulo $p^N$. Do đó ta biết $x$ modulo $\Pi^{eN}$.

::: algorithm alg:lunr-arithmetic (Các phép tính trong một mở rộng gồm hai bước)
Đầu vào: $p$, $N$, các đa thức $A(z)$ và $g(x)$, và các phần tử $x, y \in \mathcal{O}_L$ như trong @eq:lunr-digits.

1. *Tổng.* Cộng các số $c_{ij}$ modulo $p^N$.
2. *Tích.* Nhân như các đa thức theo $\Pi$, với các hệ số trong $\mathbb{Z}[z]/(A)$. Sau đó thay $\Pi^d$ với $d = 2e - 2, \dots, e$ bằng $\Pi^{d - e} \cdot (\Pi^e - g(\Pi))$.
3. *Định giá.* $v_L(x) = \min_{i, j} \bigl( e\,v_p(c_{ij}) + j \bigr)$.
4. *Nghịch đảo của một phần tử khả nghịch.* Bắt đầu với $y_0 = x^{q - 2}$, trong đó $q = p^f$. Lặp lại $y \leftarrow y(2 - xy)$ cho đến khi $xy = 1$ modulo $p^N$.
:::

Vì sao định giá này đúng? Các lớp của $1, z, \dots, z^{f - 1}$ là một cơ sở của $\ell$. Do đó hàng $\sum_i c_{ij}z^i$ có định giá $\min_i v_p(c_{ij})$ đối với $p$. Sau khi nhân với $\Pi^j$, các hàng có các định giá đôi một khác nhau modulo $e$. Do đó định giá nhỏ nhất là định giá của tổng. Trong bước 4, ta có $x^{q - 1} \equiv 1 \pmod \Pi$, và $1 - xy(2 - xy) = (1 - xy)^2$. Do đó số chữ số đúng tăng gấp đôi sau mỗi bước. Một phần tử không khả nghịch có dạng $\Pi^mu$ với $u$ là một phần tử khả nghịch, và ta tìm nghịch đảo của $u$.

```go file=examples/T5/extensions/extensions.go region=mul
// Mul multiplies two elements: first as polynomials in Pi, then it replaces
// each power Pi^d with d >= E from the top down by the Eisenstein polynomial.
func (k *Field) Mul(x, y Elem) Elem {
    r := make(Elem, 2*k.E-1)
    for d := range r {
        r[d] = make([]int, k.F)
    }
    add := func(d, sign int, row []int) {
        for i, c := range row {
            r[d][i] = k.mod(r[d][i] + sign*c)
        }
    }
    for i := range x {
        for j := range y {
            add(i+j, 1, k.mulLow(x[i], y[j]))
        }
    }
    for d := 2*k.E - 2; d >= k.E; d-- {
        for j, g := range k.G {
            add(d-k.E+j, -1, k.mulLow(r[d], g))
        }
    }
    return r[:k.E]
}

// Val is the valuation v_L(x), at most E*N.
func (k *Field) Val(x Elem) int {
    v := k.E * k.N
    for j, row := range x {
        if low := k.low(row); low < k.N {
            v = min(v, k.E*low+j)
        }
    }
    return v
}
```

::: example ex:lunr-arithmetic (Ba phép tính nhỏ)
Đặt $L = \mathbb{Q}_2(z, \Pi)$ với $z^2 + z + 1 = 0$ và $\Pi^3 = 2$. Khi đó $e = 3$, $f = 2$ và $q = 4$.

Phần tử $x = 2z + \Pi^2$ có $c_{10} = 2$ và $c_{02} = 1$. Do đó $v_L(x) = \min(3, 2) = 2$.

Phần tử $1 + z + \Pi$ là một phần tử khả nghịch, vì lớp của $1 + z$ trong $\mathbb{F}_4$ khác $0$. Phần tử $1 + z + z^2 + \Pi$ bằng $\Pi$.

Để tìm nghịch đảo của $1 + \Pi$, ta dùng $(1 + \Pi)(1 - \Pi + \Pi^2) = 1 + \Pi^3 = 3$. Do đó nghịch đảo là $\frac13(1 - \Pi + \Pi^2)$, và $\frac13 = \dots 10101011_2$ trong $\mathbb{Z}_2$. Chương trình tìm ra đúng các chữ số này.
:::

## Một danh sách các trường

Khi nào hai đa thức Eisenstein $g(x)$ và $h(x)$ cùng bậc cho các trường đẳng cấu? Điều đó xảy ra khi và chỉ khi $h(x)$ có một nghiệm trong trường $L$ sinh bởi một nghiệm của $g(x)$. Số các nghiệm này còn cho biết nhiều hơn: khi $h = g$, đó là số tự đẳng cấu của $L$. Do đó ta cần một phương pháp để đếm các nghiệm trong $\mathcal{O}_L$.

::: algorithm alg:lunr-roots (Các nghiệm trong vành các số nguyên)
Đầu vào: một đa thức tách được $h(x)$ trên $\mathbb{Z}_p$ có hệ số cao nhất 1, và $L$. Đầu ra: số các nghiệm của $h(x)$ trong $\mathcal{O}_L$. Bắt đầu với $m = 1$ và $q$ lớp $t$ modulo $\Pi$.

1. Nếu $v_L(h(t)) < m$ thì lớp không có nghiệm.
2. Nếu $v_L(h(t)) > 2v_L(h'(t))$ và $m > v_L(h'(t))$ thì ta kết luận bằng phương pháp Newton. Lớp của $t$ modulo $\Pi^m$ chứa đúng một nghiệm nếu $v_L(h(t)) - v_L(h'(t)) \geq m$, và không chứa nghiệm nào trong trường hợp còn lại.
3. Trong các trường hợp khác, thay lớp này bằng $q$ lớp con của nó modulo $\Pi^{m + 1}$.
:::

Bước 1 đúng vì $h(\xi) \equiv h(t) \pmod{\Pi^m}$ với mỗi $\xi$ trong lớp. Trong bước 2, @prop:lhen-newton cho đúng một nghiệm $\xi$ với $v_L(\xi - t) > v_L(h'(t))$, và $v_L(\xi - t) = v_L(h(t)) - v_L(h'(t))$. Mọi điểm của lớp đều thỏa mãn bất đẳng thức này, vì $m > v_L(h'(t))$. Thuật toán kết thúc, vì $h(x)$ tách được: gần một nghiệm thì $v_L(h'(t))$ không đổi, và xa mọi nghiệm thì $v_L(h(t))$ bị chặn.

::: example ex:lunr-roots-trace (Chạy thuật toán bằng tay)
Lấy $L = \mathbb{Q}_2$. Khi đó $\Pi = 2$ và $q = 2$.

*Đa thức $h(x) = x^2 - 17$.* Lớp $t = 0$ modulo $2$ có $v(h(0)) = 0 < 1$, nên nó không có nghiệm. Với $t = 1$, ta có $h(1) = -16$ và $h'(1) = 2$, với các định giá $4$ và $1$. Ở đây $4 > 2 \cdot 1$, nhưng $m = 1$ không lớn hơn $1$. Do đó ta chuyển sang $m = 2$ với các lớp $1$ và $3$ modulo $4$. Với $t = 1$, hiệu là $4 - 1 = 3 \geq 2$, nên lớp này có một nghiệm. Với $t = 3$, ta có $h(3) = -8$ và $h'(3) = 6$, với hiệu $3 - 1 = 2 \geq 2$. Do đó lớp này cũng có một nghiệm, và đầu ra là $2$.

*Đa thức $h(x) = x^2 - 5$.* Khi $m = 1$, ta lại chỉ còn $t = 1$. Khi $m = 2$, ta có $h(1) = -4$ và $h(3) = 4$. Cả hai định giá đều là $2$, và $2 > 2 \cdot 1$ là sai. Do đó ta chuyển sang $m = 3$ với các lớp $1, 5, 3, 7$ modulo $8$. Các giá trị $-4, 20, 4, 44$ đều có định giá $2 < 3$. Do đó đầu ra là $0$, và $5$ không phải là một bình phương trong $\mathbb{Q}_2$.

Nếu không có điều kiện $m > v_L(h'(t))$, lớp $t = 1$ modulo $2$ của đa thức thứ nhất sẽ cho câu trả lời là một nghiệm, và điều này sai.
:::

Để liệt kê các mở rộng phân nhánh hoàn toàn của $\mathbb{Q}_p$ có bậc $n$, ta duyệt các đa thức Eisenstein với các hệ số modulo $p^m$. Ta giữ lại một đa thức nếu nó không có nghiệm trong bất kỳ trường nào mà ta đã có. Làm thế nào để biết rằng $m$ đủ lớn và danh sách đầy đủ? Công thức khối lượng trả lời câu hỏi này. Nếu tổng lấy theo danh sách bằng $n$ thì không thiếu trường nào.

```go file=examples/T5/extensions/extensions.go region=list
// Class is a class of isomorphic totally ramified extensions of Q_p.
type Class struct {
    G      []int // an Eisenstein polynomial, lowest degree first, without the 1
    D      int   // the number d(L)
    Aut    int   // the number of automorphisms
    Number int   // how many polynomials of the search give this class
}

// List goes through the Eisenstein polynomials of degree n with coefficients
// modulo p^m and puts each into a class: g belongs to the class of L exactly
// if g has a root in L.
func List(p, n, m, prec int) ([]Class, error) {
    var classes []Class
    var fields []*Field
    for _, g := range eisenstein(p, n, m) {
        d, found := D(p, g), false
        for i := range classes {
            if classes[i].D != d {
                continue
            }
            r, err := fields[i].Roots(g)
            if err != nil {
                return nil, err
            }
            if r > 0 {
                classes[i].Number++
                found = true
                break
            }
        }
        if found {
            continue
        }
        rows := make([][]int, n)
        for j, c := range g {
            rows[j] = []int{c}
        }
        k, err := New(p, prec, []int{0}, rows)
        if err != nil {
            return nil, err
        }
        aut, err := k.Roots(g)
        if err != nil {
            return nil, err
        }
        classes, fields = append(classes, Class{g, d, aut, 1}), append(fields, k)
    }
    return classes, nil
}
```

::: example ex:lunr-cubic-three (Các mở rộng bậc ba của $\mathbb{Q}_3$)
Có một mở rộng bậc ba không phân nhánh. Với các mở rộng phân nhánh hoàn toàn, ta lấy $n = 3$ và các hệ số modulo $27$. Có $6$ giá trị cho $a_0$, và có $9$ giá trị cho mỗi hệ số $a_1$ và $a_2$, nên có $486$ đa thức. Chương trình tìm ra chín lớp.

| đa thức | $d(L)$ | số tự đẳng cấu | số trường con | tổng các hạng tử | mô tả |
| --- | --- | --- | --- | --- | --- |
| $x^3 + 3x + 3$ | $3$ | $1$ | $3$ | $1$ | $\mathbb{Q}_3(\sqrt[3]2)$ |
| $x^3 + 6x + 3$ | $3$ | $1$ | $3$ | $1$ | bao đóng Galois chứa $\sqrt3$ |
| $x^3 + 3x^2 + 3$ | $4$ | $1$ | $3$ | $\frac13$ | bao đóng Galois chứa $\sqrt{-1}$ |
| $x^3 - 3x^2 + 3$ | $4$ | $3$ | $1$ | $\frac19$ | cyclic, nằm trong $\mathbb{Q}_3(\zeta_9)$ |
| $x^3 - 3x^2 + 12$ | $4$ | $3$ | $1$ | $\frac19$ | cyclic |
| $x^3 - 3x^2 + 21$ | $4$ | $3$ | $1$ | $\frac19$ | cyclic |
| $x^3 - 3$ | $5$ | $1$ | $3$ | $\frac19$ | $\mathbb{Q}_3(\sqrt[3]3)$ |
| $x^3 - 6$ | $5$ | $1$ | $3$ | $\frac19$ | $\mathbb{Q}_3(\sqrt[3]6)$ |
| $x^3 - 12$ | $5$ | $1$ | $3$ | $\frac19$ | $\mathbb{Q}_3(\sqrt[3]{12})$ |

Tổng các hạng tử là $1 + 1 + \frac13 + 3 \cdot \frac19 + 3 \cdot \frac19 = 3$. Do đó danh sách đầy đủ. Cùng với trường không phân nhánh, có mười lớp và $22$ trường con của $\bar{\mathbb{Q}}_3$.

Cột thứ tư và cột thứ năm được suy ra từ $d(L)$ và số tự đẳng cấu. Cột cuối cùng có được từ biệt thức của đa thức. Nếu $L$ không có tự đẳng cấu nào ngoài ánh xạ đồng nhất thì bao đóng Galois có nhóm $S_3$ và chứa căn bậc hai của biệt thức. Chẳng hạn, $x^3 + 3x^2 + 3$ có biệt thức $-567 = -7 \cdot 81$, và $-7 \equiv -1 \pmod 3$. Do đó bao đóng Galois chứa $\sqrt{-1}$, và phần tử này sinh ra mở rộng bậc hai không phân nhánh.

Còn một phép kiểm tra nữa. Trong T6, ta chứng tỏ rằng các mở rộng cyclic bậc $3$ ứng với các nhóm con có chỉ số $3$ trong $\mathbb{Q}_3^\times$. Nhóm $\mathbb{Q}_3^\times/\mathbb{Q}_3^{\times3}$ có $9$ phần tử, nên có $4$ nhóm con như vậy. Ta đã tìm thấy $3$ trường cyclic phân nhánh và một trường không phân nhánh.
:::

::: example ex:lunr-quartic-two (Các mở rộng bậc bốn phân nhánh hoàn toàn của $\mathbb{Q}_2$)
Có bao nhiêu mở rộng như vậy? Ta có thể trả lời mà không cần danh sách. Ta cố định một số $d$ và cộng các tỉ lệ @eq:lunr-share của mọi trường có $d(L) = d$. Nếu $N_d$ là số các trường con như vậy của $\bar{\mathbb{Q}}_2$ thì các đa thức có số $d$ này chiếm tỉ lệ $\frac{N_d}4 \cdot 2^{-(d - 3)}$. Do đó $N_d$ bằng $2^{d - 1}$ lần tỉ lệ này.

Đặt $g(x) = x^4 + a_3x^3 + a_2x^2 + a_1x + a_0$ và $v = v_2$. Theo @eq:lunr-d-formula, $d$ là số nhỏ nhất trong các số $4v(a_1)$, $4v(a_2) + 5$, $4v(a_3) + 2$ và $11$.

| $d$ | điều kiện | tỉ lệ | số trường con $N_d$ |
| --- | --- | --- | --- |
| $4$ | $v(a_1) = 1$ | $\frac12$ | $4$ |
| $6$ | $v(a_1) \geq 2$ và $v(a_3) = 1$ | $\frac14$ | $8$ |
| $8$ | $v(a_1) = 2$ và $v(a_3) \geq 2$ | $\frac18$ | $16$ |
| $9$ | $v(a_1) \geq 3$, $v(a_3) \geq 2$ và $v(a_2) = 1$ | $\frac1{16}$ | $16$ |
| $10$ | $v(a_1) \geq 3$, $v(a_2) \geq 2$ và $v(a_3) = 2$ | $\frac1{32}$ | $16$ |
| $11$ | $v(a_1) \geq 3$, $v(a_2) \geq 2$ và $v(a_3) \geq 3$ | $\frac1{32}$ | $32$ |

Vậy có $92$ trường con. Một chương trình liệt kê các trường phải tìm ra cùng số này với mỗi $d$, chứ không chỉ cùng một tổng. Với bậc $3$ trên $\mathbb{Q}_3$, cũng lập luận này cho $6$, $6$ và $9$ trường con, lần lượt ứng với $d(L) = 3, 4, 5$, như trong bảng của ví dụ trước.
:::

::: check chk:lunr-computing
1. Lấy $L$ như trong @ex:lunr-arithmetic. Hãy tính $v_L(4 + 2\Pi + 2z\Pi^2)$, và viết $\Pi^2 \cdot \Pi^2$ theo cơ sở.
2. Hãy đếm các nghiệm của $x^2 + x + 1$ trong $\mathbb{Q}_2(\sqrt[3]2)$ và trong $\mathbb{Q}_7$ bằng @alg:lunr-roots.
3. Khi tìm modulo $9$ các mở rộng bậc ba của $\mathbb{Q}_3$, ta chỉ thấy bảy lớp, với tổng $\frac{25}9$. Trong số các lớp còn thiếu, có đúng một lớp có $d(L) = 5$. Với các lớp còn thiếu khác, $d(L)$ bằng bao nhiêu, và có bao nhiêu lớp như vậy?
:::

---
title: "Tính với các ký hiệu số thứ tự"
source: content/F13-proof-theory/12-beyond-predicativity/09-impd-computing.md
source_hash: "7c7c5f29"
translator: agent
reviewed_by: ""
---

Những cái tên có $\Omega$ đã được tạo ra nhờ một số thứ tự không đếm được. Một chương trình chỉ thấy các ký hiệu. Nó tìm ra cái tên nhỏ hơn trong hai cái tên như thế nào?

::: algorithm alg:impd-compare (Ký hiệu số thứ tự nào nhỏ hơn?) {lean="none: dự kiến làm trong math3-lean trên các ký hiệu số thứ tự viết dưới dạng kiểu quy nạp"}
Đầu vào: các ký hiệu số thứ tự $a$ và $b$. Đầu ra: nhỏ hơn, bằng nhau hoặc lớn hơn.

1. Đi qua các số hạng của $a$ và $b$ từ bên trái cho đến khi gặp hai số hạng $s$ và $t$ khác nhau.
2. Nếu một tổng kết thúc trước đó thì nó là tổng nhỏ hơn. Nếu cả hai kết thúc thì chúng bằng nhau.
3. Nếu $s$ và $t$ bắt đầu bằng cùng một ký hiệu, hãy so sánh các đối số của chúng.
4. Nếu $s = \omega^c$ và $t$ là $\Omega$ hoặc $\psi(d)$, hãy so sánh $c$ với $t$. Trường hợp kia là ảnh đối xứng gương của trường hợp này.
5. Nếu một trong hai số hạng là $\psi(d)$ và số hạng kia là $\Omega$ thì $\psi(d)$ nhỏ hơn.
:::

Đây là các quy tắc của @def:impd-notation. Nhờ chúng, ta cũng quyết định được $\psi(a)$ có phải là một ký hiệu số thứ tự không: hãy so sánh $a$ với mỗi $b$ sao cho $\psi(b)$ thuộc $K(a)$.

```go file=examples/F13/collapse/collapse.go region=compare
// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:impd-compare).
func Compare(a, b Notation) int {
    for i := 0; i < len(a.terms) && i < len(b.terms); i++ {
        if c := compareTerms(a.terms[i], b.terms[i]); c != 0 {
            return c // the first terms that differ decide
        }
    }
    return cmp.Compare(len(a.terms), len(b.terms))
}

// compareTerms compares two terms. Omega and each psi(b) are fixed points of the power of w.
func compareTerms(s, t Term) int {
    switch {
    case s.kind == t.kind:
        return Compare(s.arg, t.arg)
    case s.kind == power:
        return Compare(s.arg, single(t)) // w^a against t = w^t
    case t.kind == power:
        return Compare(single(s), t.arg)
    default:
        return cmp.Compare(s.kind, t.kind) // psi(b) < Omega
    }
}

// Normal tells if psi(a) is a notation: each psi(b) that occurs in a outside of any other psi has b < a.
func Normal(a Notation) bool {
    for _, b := range outer(a) {
        if Compare(b, a) >= 0 {
            return false
        }
    }
    return true
}

// outer returns the arguments b of all psi(b) that occur in a outside of any other psi.
func outer(a Notation) []Notation {
    var list []Notation
    for _, t := range a.terms {
        switch t.kind {
        case psi:
            list = append(list, t.arg)
        case power:
            list = append(list, outer(t.arg)...)
        }
    }
    return list
}
```

Vậy một chương trình đếm được các ký hiệu số thứ tự của mỗi kích thước.

| kích thước | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số ký hiệu số thứ tự | 1 | 3 | 10 | 38 | 159 | 693 | 3148 | 14654 |

Theo đúng thứ tự của chúng, 14 ký hiệu số thứ tự có kích thước không quá 2 là
$$ \begin{gathered} 0, \; 1, \; 2, \; \omega, \; \psi(0), \; \psi(0) + 1, \; \psi(0) \cdot 2, \; \psi(1), \; \psi(\psi(0)), \; \psi(\Omega), \\ \Omega, \; \Omega + 1, \; \Omega + \psi(0), \; \Omega \cdot 2 . \end{gathered} $$
Các kiểm thử sắp thứ tự tất cả 904 ký hiệu số thứ tự có kích thước không quá 5 rồi so sánh lại từng cặp. Đối với những cái tên dưới $\Gamma_0$ có một kiểm thử thứ hai. Theo @thm:impd-psi-values, mỗi ký hiệu số thứ tự dưới $\psi(\Omega^\Omega)$ có một mã của @sec:pdic-codes. Có 10985 ký hiệu như vậy với kích thước không quá 7, và cả hai chương trình xếp chúng theo cùng một thứ tự.

Gói `inductive` tính các giai đoạn (@def:impd-inductive-definition). Đầu vào của nó là một danh sách hữu hạn các quy tắc. Trong mỗi vòng, nó thêm những kết luận mà mọi tiền đề đều đã có trong tập, cho đến khi không có gì mới được đưa vào. Đối với tin đồn trong số những người từ 1 đến 30, nó tìm thấy 12 số, và số lớn nhất, 28, được đưa vào ở vòng 4.

::: check chk:impd-computing

1. Ba ký hiệu số thứ tự nào có kích thước 1?
2. Hãy theo @alg:impd-compare cho $\psi(\Omega)$ và $\omega^{\psi(1) + 1}$.
3. Vì sao hai ký hiệu số thứ tự khác nhau không bao giờ nhận câu trả lời “bằng nhau”?
:::

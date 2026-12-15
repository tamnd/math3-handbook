---
title: Đại số
source: content/F4-formal-mathematics/07-automation/03-auto-algebra.md
source_hash: "9b339ff2"
translator: agent
reviewed_by: ""
---

Để khai triển $(a + b)^2$ bằng tay, bạn dùng luật phân phối, tính giao hoán và việc gom các số hạng đồng dạng. Tactic `ring` làm việc này cho mọi biểu thức trong một vành giao hoán. Mục này giải thích nó hoạt động thế nào, và đưa ra các tactic cho trường, cho tổ hợp tuyến tính của các giả thiết và cho nhóm.

## ring

```lean
example (a b : ℝ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring
example (a b : ℝ) : (a + b) * (a - b) = a ^ 2 - b ^ 2 := by ring
example (a b : ℕ) : (a + b) ^ 3 = a ^ 3 + 3 * a ^ 2 * b + 3 * a * b ^ 2 + b ^ 3 := by ring
example {R : Type*} [CommRing R] (a b : R) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring
```

`ring` làm việc trong mọi vành giao hoán, và trong mọi nửa vành giao hoán như `ℕ`, nơi không có phép trừ. Khi phương trình sai, `ring` thất bại và cho thấy dạng chuẩn tắc của hai vế:

```text
example (a b : ℝ) : (a + b) ^ 2 = a ^ 2 + b ^ 2 := by ring
Try this:
  [apply] ring_nf

  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.

  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
error: unsolved goals
a b : ℝ
⊢ a * b * 2 + a ^ 2 + b ^ 2 = a ^ 2 + b ^ 2
```

Từ vế trái, bạn đọc ra số hạng $2ab$ mà vế phải thiếu. Tactic `ring_nf` đưa mục tiêu, hoặc một giả thiết với `ring_nf at h`, về dạng chuẩn tắc này và để nguyên ở đó.

## Dạng chuẩn tắc của một đa thức

Mọi biểu thức được dựng từ các biến, các số nguyên, `+`, `-`, `*` và lũy thừa với số mũ hằng đều bằng một tổng các đơn thức. Một đơn thức là một hệ số nhân với một tích các biến. Hãy nhân phân phối mỗi tích bằng luật phân phối, sắp xếp các biến của mỗi đơn thức theo một thứ tự cố định, và cộng hệ số của các đơn thức bằng nhau. Bỏ các đơn thức có hệ số $0$, và cũng sắp xếp các đơn thức theo một thứ tự cố định. Kết quả là dạng chuẩn tắc, và @fig:auto-ring-normal cho thấy nó với hai biểu thức.

::: figure fig:auto-ring-normal {fig=f4-auto-ring-normal width=1.0}
Hai biểu thức có cùng dạng chuẩn tắc. Mỗi vế được nhân phân phối thành các đơn thức, các đơn thức được sắp xếp, và các đơn thức bằng nhau được cộng lại. Cả hai vế cho $a^2 + 2ab + b^2$, nên chúng bằng nhau trong mọi vành giao hoán.
:::

::: proposition prop:auto-ring-normal-form (Đẳng thức qua dạng chuẩn tắc) {lean="none: a statement about all commutative rings at once, proved with the polynomial ring"}
Cho $e_1$ và $e_2$ là các biểu thức được dựng từ các biến $x_1, \dots, x_n$, các số nguyên, phép cộng, phép trừ, phép nhân và lũy thừa với số mũ hằng. Khi đó $e_1 = e_2$ đúng với mọi giá trị của các biến trong mọi vành giao hoán khi và chỉ khi $e_1$ và $e_2$ có cùng dạng chuẩn tắc.
:::

::: proof
Mỗi bước tính dạng chuẩn tắc dùng một tiên đề của vành giao hoán: luật phân phối, tính kết hợp, tính giao hoán, hoặc các quy tắc cho $0$ và $1$. Vậy trong mọi vành giao hoán, mỗi biểu thức bằng dạng chuẩn tắc của nó, với mọi giá trị của các biến. Nếu dạng chuẩn tắc của $e_1$ và $e_2$ giống nhau, thì $e_1 = e_2$ trong mọi vành giao hoán.

Với chiều ngược lại, hãy lấy vành $\mathbb{Z}[x_1, \dots, x_n]$ các đa thức hệ số nguyên, và cho mỗi biến giá trị là chính $x_i$. Một đa thức là một tổng hữu hạn các đơn thức với hệ số nguyên, và hai đa thức bằng nhau khi và chỉ khi chúng có cùng hệ số tại mỗi đơn thức. Một dạng chuẩn tắc là một tổng như vậy, được viết theo một thứ tự cố định. Vậy nếu dạng chuẩn tắc của $e_1$ và $e_2$ khác nhau, thì $e_1$ và $e_2$ là hai đa thức khác nhau, và $e_1 = e_2$ không đúng trong vành này.
:::

Vậy `ring` là một thủ tục quyết định cho các phương trình của vành giao hoán (@def:auto-decision-procedure). Nó tính hai dạng chuẩn tắc và, khi chúng khớp nhau, nó dựng một chứng minh rằng mỗi vế bằng dạng chung đó. Rồi nhân kiểm tra chứng minh này. Dạng chuẩn tắc cũng giải thích những gì `ring` không chứng minh được:

- Trong `ZMod 3`, phương trình $a^3 = a$ đúng với mọi $a$, nhưng nó không đúng trong mọi vành giao hoán, nên `ring` thất bại trên nó.
- Trong một vành không giao hoán, $(a + b)^2 = a^2 + ab + ba + b^2$, và `ring` thất bại trên dạng giao hoán. Tactic `noncomm_ring` xử lý những vành như vậy.
- Trong một trường, `ring` xem $x^{-1}$ gần như một biến mới. Nó thất bại trên $x \cdot x^{-1} = 1$, đẳng thức cần $x \ne 0$.

## Một chương trình

Chương trình `examples/F4/ringnf` tính các dạng chuẩn tắc trên các số nguyên. Một đơn thức là danh sách đã sắp xếp các biến của nó, có lặp lại, như `a*a*b` cho $a^2 b$. Một đa thức là một ánh xạ từ các đơn thức tới các hệ số khác không.

::: algorithm alg:auto-ring-normal-form (Dạng chuẩn tắc của một biểu thức đa thức)
1. cho một biểu thức $e$
2. nếu $e$ là một số nguyên $c$, trả về đa thức $\{1 \mapsto c\}$, hoặc ánh xạ rỗng nếu $c = 0$
3. nếu $e$ là một biến $x$, trả về $\{x \mapsto 1\}$
4. nếu $e = e_1 + e_2$, cộng các hệ số của dạng của $e_1$ và $e_2$ tại mỗi đơn thức, và xóa các số không
5. nếu $e = e_1 \cdot e_2$, thì với mỗi số hạng $c_1 m_1$ của dạng của $e_1$ và $c_2 m_2$ của dạng của $e_2$
6. | cho $m$ là danh sách đã sắp xếp các biến của $m_1$ và $m_2$
7. | cộng $c_1 c_2$ vào hệ số tại $m$, và xóa nó nếu nó trở thành số không
8. nếu $e = e_1^k$, nhân $k$ bản sao của dạng của $e_1$
9. nếu $e = -e_1$ hoặc $e = e_1 - e_2$, đổi dấu các hệ số ở chỗ cần và cộng
:::

Dòng 6 là chỗ duy nhất dùng tính giao hoán: các biến của một tích được sắp xếp. Trong Go:

```go file=examples/F4/ringnf/ringnf.go region=mul
// Mul returns p * q. The product of two monomials joins their lists of
// variables and sorts the result; this is where commutativity is used.
func Mul(p, q Poly) Poly {
    r := Poly{}
    for k1, c1 := range p {
        for k2, c2 := range q {
            var vs []string
            if k1 != "" {
                vs = append(vs, strings.Split(k1, "*")...)
            }
            if k2 != "" {
                vs = append(vs, strings.Split(k2, "*")...)
            }
            sort.Strings(vs)
            r.addTerm(Mono(vs).key(), new(big.Int).Mul(c1, c2))
        }
    }
    return r
}
```

Phương thức `String` viết các đơn thức theo thứ tự bậc, nên các dạng dễ so sánh. Các phép kiểm thử kiểm tra rằng $(a + b)(a - b) + b^2$ cho `a^2`, rằng $(a + b + c)^4$ và $(c + b + a)^4$ cho cùng một dạng, và rằng $(a - b)^2$ và $(b - a)^2 + 1$ cho hai dạng khác nhau. Dạng của $(a + b + c)^6$ có 28 đơn thức, và hệ số của $a^2 b^2 c^2$ là 90, số cách chọn hai trong sáu thừa số cho $a$ và hai trong các thừa số còn lại cho $b$.

`ring` của Mathlib hoạt động theo cùng cách. Dạng chuẩn tắc của nó là một tổng các tích lũy thừa của các nguyên tử, với các chữ số làm hệ số, trong đó một nguyên tử là một hạng thức con không được dựng bằng các phép toán vành. Nó tạo ra chứng minh của mỗi bước cùng lúc. Một dạng có kích thước $s$ tốn thời gian tăng theo $s$, và Mục 7.6 đo thời gian đó.

## Trường

Trong một trường, một giả thiết $x \ne 0$ cho phép bạn khử một mẫu số. Tactic `field_simp` nhân hết các mẫu số mà nó chứng minh được là khác không, và để lại một phương trình không có phép chia:

```lean
example (x : ℝ) (hx : x ≠ 0) : (x ^ 2 + x) / x = x + 1 := by field_simp
example (a b c d : ℝ) (hb : b ≠ 0) (hd : d ≠ 0) :
    a / b + c / d = (a * d + b * c) / (b * d) := by field_simp
```

Ở đây `field_simp` tự đóng các mục tiêu. Khi nó để lại một phương trình không có phép chia, hãy viết `ring` sau nó. Không có `hx`, `field_simp` không khử được $x$, và nó để lại mục tiêu `x * (x + 1) / x = x + 1`.

## Tổ hợp tuyến tính của các giả thiết

Từ $x + y = 3$ và $x - y = 1$, bạn được $x = 2$: cộng hai phương trình rồi chia cho 2. Tactic `linear_combination` nhận tổ hợp này và kiểm tra phần còn lại bằng `ring`:

```lean
example (x y : ℝ) (h1 : x + y = 3) (h2 : x - y = 1) : x = 2 := by
  linear_combination (h1 + h2) / 2
```

Chính xác là, `linear_combination e` chứng minh mục tiêu $l = r$ khi $e$ là một chứng minh của $a = b$ và $l - r - (a - b) = 0$ đúng theo `ring`. Các hệ số có thể là biểu thức bất kỳ, không chỉ là số. Từ $xy = 1$ và $x = 2$, bạn được $y = 1/2$, với hệ số $y$ trên phương trình thứ hai:

```lean
example (x y : ℝ) (h : x * y = 1) (hx : x = 2) : y = 1 / 2 := by
  linear_combination (h - y * hx) / 2
```

Ở đây $(xy - 1) - y(x - 2) = 2y - 1$, và một nửa của nó là $y - 1/2$. Với một tổ hợp sai, `linear_combination` cho thấy cái mà `ring` không đóng được:

```text
example (x y : ℝ) (h1 : x + y = 3) (h2 : x - y = 1) : x = 2 := by
  linear_combination h1 + h2
error: ring failed, ring expressions not equal
x y : ℝ
h1 : x + y = 3
h2 : x - y = 1
⊢ 2 - x = 0
```

Phần còn lại là $x - 2 - (2x - 4) = 2 - x$, không phải $0$: hệ số phải là $1/2$. Bạn tìm các hệ số bằng tay, như trong phép khử ở A1, Chương 2, và `ring` kiểm tra chúng.

## Nhóm

Tactic `abel` chứng minh các phương trình trong nhóm cộng giao hoán, còn `group` chứng minh các phương trình suy ra từ các tiên đề của nhóm:

```lean
example {G : Type*} [AddCommGroup G] (a b c : G) : a + b - (c + a) = b - c := by abel
example {G : Type*} [Group G] (a b : G) : a * b * b⁻¹ * a⁻¹ = 1 := by group
```

Trong một nhóm không giao hoán, $a b a^{-1} b^{-1} = 1$ nói chung là sai, và `group` để lại mục tiêu `a * b * a ^ (-1) * b ^ (-1) = 1`. Điều này đúng: mục tiêu là hoán tử của A3, hoán tử này bằng $1$ chỉ khi $a$ và $b$ giao hoán với nhau.

::: check chk:auto-algebra
1. `ring` có chứng minh được $(a + b)^2 = a^2 + 2ab + b^2$ trong `ZMod 2` không? Nó có chứng minh được $(a + b)^2 = a^2 + b^2$ ở đó không, đẳng thức này đúng?
2. Tìm các hệ số cho `linear_combination` để chứng minh $x = 1$ từ $2x + y = 3$ và $x + y = 2$.
3. Vì sao `field_simp` cần giả thiết $x \ne 0$, và vì sao nó không tự tìm được giả thiết này trong mục tiêu?
:::

---
title: "Trường các số p-adic"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/03-padl-field.md
source_hash: "9711bb79"
translator: agent
reviewed_by: ""
---

## Bổ sung đầy đủ của một trường

N3 bổ sung $\mathbb{Q}$ như một không gian mêtric và gọi kết quả là $\mathbb{Q}_p$. Ta cần biết rằng nó lại là một trường, và cần điều tương tự cho các trường số.

::: lemma lem:padl-completion (Bổ sung đầy đủ của một trường)
Cho $F$ là một trường với một giá trị tuyệt đối, và cho $\hat F$ là bổ sung đầy đủ của nó như một không gian mêtric. Tổng, tích và giá trị tuyệt đối của $F$ mở rộng tới $\hat F$ bằng giới hạn, và chúng làm cho $\hat F$ thành một trường với một giá trị tuyệt đối. Nếu giá trị tuyệt đối của $F$ là phi Archimedes thì giá trị tuyệt đối của $\hat F$ cũng vậy.
:::

::: proof
Cho $x_n \to x$ và $y_n \to y$ với $x_n, y_n \in F$. Các dãy hội tụ bị chặn, chẳng hạn bởi $M$. Từ $\lvert x_ny_n - x_my_m \rvert \leq M\lvert x_n - x_m \rvert + M\lvert y_n - y_m \rvert$, ta thấy $(x_ny_n)$ là một dãy Cauchy. Cùng ước lượng đó cho thấy giới hạn của nó chỉ phụ thuộc vào $x$ và $y$. Với tổng thì điều này dễ hơn. Nếu $x \neq 0$ thì có $c > 0$ với $\lvert x_n \rvert \geq c$ từ một $n$ nào đó trở đi, và $\lvert 1/x_n - 1/x_m \rvert \leq c^{-2}\lvert x_n - x_m \rvert$. Vậy $(1/x_n)$ hội tụ tới một nghịch đảo của $x$. Các luật của một trường và các quy tắc của một giá trị tuyệt đối đúng với các số hạng, nên chúng đúng với các giới hạn.
:::

::: lean lem:padl-completion
:::

Vậy $\mathbb{Q}_p$ là một trường chứa $\mathbb{Q}$ như một trường con trù mật, và $\lvert x \rvert_p$ là một giá trị tuyệt đối phi Archimedes trên nó (N3, @exr:cmpl-qp-field). Nó đầy đủ. Cho $x_n \to x \neq 0$ với $x_n \in \mathbb{Q}$. Theo @eq:padl-isosceles, ta có $\lvert x_n \rvert_p = \lvert x \rvert_p$ ngay khi $\lvert x_n - x \rvert_p < \lvert x \rvert_p$. Vậy $\lvert x \rvert_p$ vẫn là một lũy thừa của $p$, và $\lvert x \rvert_p = p^{-v_p(x)}$ định nghĩa $v_p(x) \in \mathbb{Z}$ với mọi $x \in \mathbb{Q}_p$ khác không.

## Vành các số nguyên p-adic

Theo quy tắc 2 và bất đẳng thức tam giác mạnh, hình cầu đơn vị đóng là kín đối với tổng và tích.

::: definition def:padl-integers (Các số nguyên p-adic như một vành)
Ta gọi **vành các số nguyên p-adic** là $\mathbb{Z}_p = \{x \in \mathbb{Q}_p : \lvert x \rvert_p \leq 1\}$.
:::

::: lean def:padl-integers
:::

::: proposition prop:padl-ring (Vành $\mathbb{Z}_p$)
1. $\mathbb{Z}_p$ là một vành định giá rời rạc với phần tử đơn trị hóa $p$ và trường các thương $\mathbb{Q}_p$. Các phần tử khả nghịch của nó là các $x$ với $\lvert x \rvert_p = 1$, và các iđêan khác không của nó là $p^k\mathbb{Z}_p$ với $k \geq 0$.
2. Với $k \geq 0$, phép bao hàm $\mathbb{Z} \to \mathbb{Z}_p$ cho một đẳng cấu $\mathbb{Z}/p^k\mathbb{Z} \cong \mathbb{Z}_p/p^k\mathbb{Z}_p$. Nói riêng, $\mathbb{Z}$ trù mật trong $\mathbb{Z}_p$, và trường thặng dư là $\mathbb{F}_p$.
:::

::: proof
1. Ánh xạ $v_p$ là một [[discrete-valuation|định giá rời rạc]] trên $\mathbb{Q}_p$ với $v_p(p) = 1$, và $\mathbb{Z}_p$ là vành của nó (A7, @def:dede-dvr, @def:dede-uniformizer). Một phần tử với $v_p(x) = k$ là $p^k$ nhân một phần tử khả nghịch. Vậy một iđêan được sinh bởi bất kỳ phần tử nào của nó có $v_p$ nhỏ nhất.
2. Một số nguyên nằm trong $p^k\mathbb{Z}_p$ khi và chỉ khi $p^k$ chia hết nó, nên ánh xạ là đơn ánh. Cho $x \in \mathbb{Z}_p$. Có một phân số tối giản $\frac ab$ với $\lvert x - \frac ab \rvert_p \leq p^{-k}$. Khi đó $\lvert \frac ab \rvert_p \leq 1$, nên $p$ không chia hết $b$. Cho $c$ là một số nguyên với $bc \equiv 1 \pmod{p^k}$. Khi đó $\frac ab - ac = \frac ab(1 - bc)$ nằm trong $p^k\mathbb{Z}_p$, và $x - ac$ cũng vậy. Vậy ánh xạ là toàn ánh.
:::

::: lean prop:padl-ring
:::

Ta viết $x \equiv y \pmod{p^k}$ với $x, y \in \mathbb{Z}_p$ nếu $x - y \in p^k\mathbb{Z}_p$. Theo phần 2, đây là đồng dư thông thường đối với các số nguyên. Lớp của $a$ modulo $p^k$ là hình cầu đóng bán kính $p^{-k}$ quanh $a$. Vậy $\mathbb{Z}_p$ là hợp của $p$ hình cầu bán kính $1/p$, mỗi hình cầu đó là hợp của $p$ hình cầu bán kính $1/p^2$, và cứ thế tiếp tục. Các hình cầu tạo thành một cây, như @fig:padl-tree cho thấy với $p = 3$.

::: figure fig:padl-tree {fig=t2-padl-tree width=0.95}
Các hình cầu bán kính $1$, $\frac13$ và $\frac19$ trong $\mathbb{Z}_3$. Mỗi hình cầu có ba phần, mỗi phần cho một giá trị của chữ số tiếp theo. Một phần tử của $\mathbb{Z}_3$ là một đường đi xuống qua mọi tầng.
:::

::: proposition prop:padl-compact (Tính compact)
Không gian $\mathbb{Z}_p$ là compact. Vậy mọi hình cầu đóng của $\mathbb{Q}_p$ là compact, và mọi dãy bị chặn trong $\mathbb{Q}_p$ có một dãy con hội tụ.
:::

::: proof
Không gian $\mathbb{Q}_p$ đầy đủ và $\mathbb{Z}_p$ đóng trong nó. Với mỗi $k$, nó là hợp của $p^k$ hình cầu $a + p^k\mathbb{Z}_p$ với $0 \leq a < p^k$, nên nó hoàn toàn bị chặn. Theo N3, @cor:cpt-closed-totally-bounded, nó compact. Một hình cầu đóng của $\mathbb{Q}_p$ có nhiều hơn một điểm là $c + p^k\mathbb{Z}_p$ với $c \in \mathbb{Q}_p$ và $k \in \mathbb{Z}$ nào đó, và $x \mapsto c + p^kx$ liên tục.
:::

::: lean prop:padl-compact
:::

## Các chữ số

::: theorem thm:padl-expansion (Khai triển p-adic) {lean="none: Mathlib không có song ánh giữa các dãy chữ số và các số nguyên p-adic, và song ánh này cần một cách dựng bằng giới hạn"}
Mỗi dãy chữ số $a_0, a_1, a_2, \dots$ trong $\{0, 1, \dots, p - 1\}$ cho một phần tử
$$ x = a_0 + a_1p + a_2p^2 + \cdots $$ {#eq:padl-expansion}
của $\mathbb{Z}_p$. Mỗi phần tử của $\mathbb{Z}_p$ có đúng một khai triển như vậy. Hai phần tử $x, y \in \mathbb{Z}_p$ thỏa mãn $\lvert x - y \rvert_p \leq p^{-k}$ khi và chỉ khi $k$ chữ số đầu của chúng trùng nhau.
:::

::: proof
Cho $s_k = a_0 + a_1p + \dots + a_{k - 1}p^{k - 1}$. Khi đó $s_{k + 1} \equiv s_k \pmod{p^k}$, nên $(s_k)$ là một dãy Cauchy các số nguyên. Giới hạn $x$ của nó nằm trong $\mathbb{Z}_p$ và thỏa mãn $x \equiv s_k \pmod{p^k}$.

Các số nguyên $s_k$ chạy qua $0, 1, \dots, p^k - 1$ mỗi số một lần khi các chữ số thay đổi, vì đây là cách viết trong cơ số $p$. Theo @prop:padl-ring, phần 2, mỗi $x \in \mathbb{Z}_p$ đồng dư modulo $p^k$ với đúng một trong số đó. Với các $k$ khác nhau, các số nguyên này khớp với nhau, vì $s_{k + 1}$ xác định $s_k$ qua $k$ chữ số đầu của nó. Vậy $x$ có một khai triển và không nhiều hơn. Cuối cùng, $x \equiv y \pmod{p^k}$ đúng khi và chỉ khi hai số nguyên $s_k$ trùng nhau.
:::

Chuỗi @eq:padl-expansion là **khai triển p-adic** của $x$. Một $x \in \mathbb{Q}_p$ khác không là $p^{v}u$ với $v = v_p(x)$ và một phần tử khả nghịch $u$. Vậy nó có một khai triển bắt đầu bằng số hạng $a_vp^v$, $a_v \neq 0$, và $v$ có thể âm.

Để tìm các chữ số của $x \in \mathbb{Z}_p$, lấy $a_0 \equiv x \pmod p$, thay $x$ bởi $(x - a_0)/p$, rồi lặp lại.

::: example ex:padl-digits (Các chữ số của số hữu tỉ)
- Trong $\mathbb{Q}_5$, ta có $-1 = 4 + 5 \cdot (-1)$. Vậy mọi chữ số của $-1$ là $4$.
- Với $x = \frac13$ trong $\mathbb{Q}_5$: vì $3 \cdot 2 \equiv 1 \pmod 5$, chữ số đầu là $2$, và $(\frac13 - 2)/5 = -\frac13$. Khi đó $-\frac13 \equiv 3$, và $(-\frac13 - 3)/5 = -\frac23$. Khi đó $-\frac23 \equiv 1$, và $(-\frac23 - 1)/5 = -\frac13$. Ta đã trở lại $-\frac13$. Vậy các chữ số là $2, 3, 1, 3, 1, \dots$ với chu kỳ $3, 1$.
- Giới hạn $\xi$ của @sec:padl-opening nằm trong $\mathbb{Q}_7$ và có các chữ số $3, 1, 2, 6, 1, 2, \dots$ từ hàng thấp nhất trở đi.
:::

::: proposition prop:padl-periodic (Số hữu tỉ) {lean="none: mệnh đề được phát biểu qua các chữ số p-adic, và Mathlib không có khai triển p-adic"}
Một phần tử của $\mathbb{Z}_p$ là một số hữu tỉ khi và chỉ khi dãy các chữ số của nó tuần hoàn từ một hàng nào đó trở đi.
:::

Chứng minh là @exr:padl-periodic. Nó giống như với các số thập phân, với một khác biệt. Các số âm không cần dấu.

Tổng và tích được tính như ở trường, từ hàng thấp nhất trở đi, có nhớ. @fig:padl-digits cho mỗi loại một ví dụ. Không có số nhớ nào đến từ đầu bên phải, nên $k$ chữ số đầu của kết quả chỉ cần $k$ chữ số đầu của các số.

::: figure fig:padl-digits {fig=t2-padl-digits width=0.95}
Tổng và tích của $\frac13$ và $\frac72$ trong $\mathbb{Q}_5$, với sáu chữ số. Chữ số thấp nhất đứng ở bên phải, và các số nhỏ là các số nhớ.
:::

Máy tính giữ hữu hạn chữ số. Trong @alg:padl-arithmetic, một số $x$ được lưu dưới dạng $p^v u$ với $u$ được biết modulo $p^n$. Nếu $u$ khả nghịch thì $n$ là số chữ số đúng. Một tổng có thể mất chữ số: nếu các phần tử khả nghịch $x$ và $y$ được biết với sáu chữ số và $x + y$ có định giá $4$ thì $x + y$ có hai chữ số đã biết.

::: algorithm alg:padl-arithmetic (Số học với độ chính xác được nêu rõ) {lean="none: thư viện này chưa phát biểu số các chữ số chắc chắn đúng"}
Đầu vào: hai số $p$-adic $p^v(u + O(p^n))$ ở dạng của kiểu `Num`. Đầu ra: tổng và tích của chúng với các chữ số chắc chắn.

```go file=examples/T2/padic/padic.go region=arithmetic
// Add returns x + y with the digits that are certain.
func (x Num) Add(y Num) Num {
    v := min(x.V, y.V)
    n := min(x.V+x.N, y.V+y.N) - v
    s := new(big.Int).Mul(x.U, pow(x.P, x.V-v))
    t := new(big.Int).Mul(y.U, pow(y.P, y.V-v))
    return reduce(x.P, v, n, s.Add(s, t))
}

// Mul returns xy with the digits that are certain.
func (x Num) Mul(y Num) Num {
    u := new(big.Int).Mul(x.U, y.U)
    return reduce(x.P, x.V+y.V, min(x.N, y.N), u)
}
```
:::

::: check chk:padl-field
1. Tìm các chữ số của $-\frac12$ và của $\frac12$ trong $\mathbb{Q}_3$.
2. Những số nào trong các số $\frac{10}{3}$, $\frac{3}{10}$ và $\frac{7}{9}$ nằm trong $\mathbb{Z}_5$? Những số nào khả nghịch?
3. Chứng tỏ rằng một hình cầu $a + p^k\mathbb{Z}_p$ vừa mở vừa đóng. Nó có phải là hợp của hữu hạn hình cầu nhỏ hơn không?
:::

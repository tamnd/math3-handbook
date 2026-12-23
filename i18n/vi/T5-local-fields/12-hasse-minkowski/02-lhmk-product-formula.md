---
title: "Công thức tích"
source: content/T5-local-fields/12-hasse-minkowski/02-lhmk-product-formula.md
source_hash: "59679871"
translator: agent
reviewed_by: ""
---

Với $a, b \in \mathbb{Q}^\times$, ta có một dấu $(a, b)_v$ cho mỗi chỗ $v$. Bảng trong @fig:lhmk-product có các dấu của tám cặp số. Trong mỗi hàng, số các dấu $-1$ là $0$, $2$ hoặc $4$.

::: figure fig:lhmk-product {fig=t5-lhmk-product width=0.9}
Các ký hiệu $(a, b)_v$ của tám cặp số. Một ô được tô là giá trị $-1$. Không có chỗ nào khác cho giá trị $-1$ với các cặp này. Số ô được tô trong mỗi hàng là số chẵn.
:::

::: theorem thm:lhmk-product-formula (Công thức tích) {lean="none: chứng minh cần các công thức cho ký hiệu Hilbert cùng với luật thuận nghịch bậc hai, mà thư viện này chưa phát biểu"}
Cho $a, b \in \mathbb{Q}^\times$. Khi đó $(a, b)_v = 1$ với mọi chỗ $v$, trừ hữu hạn chỗ, và
$$ \prod_v (a, b)_v = 1 . $$ {#eq:lhmk-product-formula}
Tích lấy trên mọi số nguyên tố và $v = \infty$.
:::

Đây là **công thức tích cho ký hiệu Hilbert**. Hilbert đã nhận ra rằng đây là dạng tốt nhất của luật thuận nghịch. Công thức $\prod_v \lvert x \rvert_v = 1$ của @prop:padl-product có cùng hình thức. Cả hai công thức đều nói rằng các chỗ của $\mathbb{Q}$ không độc lập với nhau.

::: proof
*Tính hữu hạn.* Nếu $p$ lẻ và không là ước của tử số và mẫu số của $a$ và $b$ thì cả hai số là phần tử khả nghịch của $\mathbb{Z}_p$, và @eq:lqfm-odd cho $(a, b)_p = 1$.

*Rút gọn bài toán.* Tại mỗi chỗ, ký hiệu có tính nhân theo $a$ và theo $b$ (@thm:lqfm-symbol; trên $\mathbb{R}$, điều này thấy rõ từ các dấu). Vậy cả hai vế của @eq:lhmk-product-formula có tính nhân, và chỉ cần lấy $a$ và $b$ từ hệ sinh $-1, 2, 3, 5, 7, \dots$ của $\mathbb{Q}^\times$. Theo @eq:lqfm-rules, ta có $(p, p)_v = (p, -1)_v$. Vậy ta có thể giả sử $a \neq b$, trừ khi $a = b = -1$. Trong các trường hợp sau, ta liệt kê các chỗ mà tại đó giá trị có thể là $-1$. Ta dùng @thm:lqfm-formulas với $e(u) = \frac{u - 1}2$ và $o(u) = \frac{u^2 - 1}8$. Cho $p$ và $\ell$ là hai số nguyên tố lẻ khác nhau.

1. Ký hiệu $(-1, -1)_v$ là $-1$ với $v = \infty$ và với $v = 2$, vì $e(-1)$ lẻ. Nó bằng $1$ tại mọi chỗ khác.
2. Ta có $(-1, 2)_v = 1$ tại mỗi chỗ, vì $z^2 = -x^2 + 2y^2$ có nghiệm $(1, 1, 1)$.
3. Ta có $(-1, p)_p = \left(\frac{-1}p\right)$ và $(-1, p)_2 = (-1)^{e(p)} = (-1)^{(p - 1)/2}$. Hai dấu này bằng nhau theo luật bổ sung thứ nhất của @thm:qres-supplements. Mọi dấu khác bằng $1$.
4. Ta có $(2, p)_p = \left(\frac2p\right)$ và $(2, p)_2 = (-1)^{o(p)} = (-1)^{(p^2 - 1)/8}$. Hai dấu này bằng nhau theo luật bổ sung thứ hai.
5. Ta có $(p, \ell)_p = \left(\frac\ell p\right)$, $(p, \ell)_\ell = \left(\frac p\ell\right)$ và $(p, \ell)_2 = (-1)^{e(p)e(\ell)}$. Tích của chúng bằng $1$ theo @thm:rcp-reciprocity.

Trong mỗi trường hợp, tích trên mọi chỗ bằng $1$.
:::

Ta có thể đọc chứng minh này theo chiều ngược lại. Nếu ta biết @eq:lhmk-product-formula từ một nguồn khác thì trường hợp 3 và trường hợp 4 là hai luật bổ sung, và trường hợp 5 là luật thuận nghịch. Vậy công thức tích chứa cả ba định luật của Gauss, và nó không cần chia trường hợp modulo $4$ hay $8$. @fig:lhmk-reciprocity cho thấy điều này với hai cặp số nguyên tố. Trong một chứng minh của lý thuyết trường các lớp, người ta đi theo hướng này: T6 chứng minh công thức tích cho mỗi trường số, và từ đó suy ra các luật thuận nghịch.

::: figure fig:lhmk-reciprocity {fig=t5-lhmk-reciprocity width=0.95}
Các ký hiệu của hai số nguyên tố $p$ và $\ell$. Các chỗ $p$ và $\ell$ cho hai ký hiệu Legendre, và chỗ $2$ cho biết cả hai số nguyên tố có đồng dư với $3$ modulo $4$ hay không. Bên trái là $3$ và $7$, bên phải là $5$ và $7$. Số ô được tô là số chẵn.
:::

::: example ex:lhmk-product (Hai tích)
1. Cặp $(6, 35)$. Tại $2$, ta có $6 = 2 \cdot 3$ và $35 \equiv 3 \pmod 8$. Vậy $e(3)e(35) + o(35) = 1 + 1$ là số chẵn, và dấu là $1$. Tại $3$, dấu là $\left(\frac{35}3\right) = \left(\frac23\right) = -1$. Tại $5$, dấu là $\left(\frac65\right) = 1$, và tại $7$, dấu là $\left(\frac67\right) = \left(\frac{-1}7\right) = -1$. Tích bằng $1$.
2. Cặp $(-1, -21)$. Bốn dấu tại $\infty$, $2$, $3$ và $7$ là $-1$. Vậy $x^2 + z^2 = -21y^2$ không có nghiệm tại bốn chỗ.
:::

::: corollary cor:lhmk-one-place (Một chỗ được miễn kiểm tra) {lean="none: chứng minh cần công thức tích cho ký hiệu Hilbert, mà thư viện này chưa phát biểu"}
Cho $Q$ là một dạng hạng $3$ trên $\mathbb{Q}$. Số các chỗ $v$ sao cho $Q$ không có nghiệm trong $\mathbb{Q}_v$ là hữu hạn và chẵn. Nếu $Q$ có nghiệm trong $\mathbb{Q}_v$ với mọi chỗ $v$, có thể trừ một chỗ, thì nó cũng có nghiệm tại chỗ đó.
:::

::: proof
Theo @thm:form-orthogonal-basis, ta có thể lấy $Q = \langle a, b, c \rangle$. Theo @eq:lqfm-ternary, $Q$ không có nghiệm trong $\mathbb{Q}_v$ khi và chỉ khi $(-ac, -bc)_v = -1$. Theo định lý, số các chỗ này là hữu hạn và chẵn. Một số chẵn không vượt quá $1$ thì bằng $0$.
:::

Vậy trong @sec:lhmk-opening, chỗ $2$ được miễn kiểm tra. Ta cũng có thể bỏ qua một chỗ khác. Với $\langle 5, 7, -13 \rangle$, cách dễ nhất là kiểm tra $\infty$, $2$, $5$ và $7$, và không xét đến $13$.

::: pitfall pit:lhmk-real-place (Đừng quên chỗ thực)
Tích chỉ lấy trên các số nguyên tố không phải lúc nào cũng bằng $1$. Với $(-1, -1)$, số nguyên tố duy nhất có dấu $-1$ là $2$. Nếu bạn đếm các số nguyên tố xấu của một đường cônic và được một số lẻ thì hoặc bạn đã tính sai, hoặc đường cônic không có điểm thực. Cái bẫy thứ hai là số nguyên tố $2$. Dấu tại đó không phải là một ký hiệu Legendre, và nó có thể là $-1$ ngay cả khi $a$ và $b$ lẻ, như với $(3, 7)_2$.
:::

::: check chk:lhmk-product-formula
1. Tính mọi dấu của $(10, 21)$ và kiểm tra công thức tích.
2. Tìm $\left(\frac{5}{103}\right)$ nhờ cặp $(5, 103)$.
3. Một đường cônic có điểm trong $\mathbb{R}$ và trong $\mathbb{Q}_p$ với mọi $p \neq 2, 3$. Bạn nói được gì về các chỗ $2$ và $3$?
:::

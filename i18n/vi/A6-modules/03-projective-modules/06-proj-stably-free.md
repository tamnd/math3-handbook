---
title: Môđun tự do ổn định
source: content/A6-modules/03-projective-modules/06-proj-stably-free.md
source_hash: "b8573e00"
translator: agent
reviewed_by: ""
---

## Tự do sau khi cộng thêm một môđun tự do

::: definition def:proj-stably-free (Môđun tự do ổn định)
Một $R$-môđun trái $P$ là một **môđun tự do ổn định** khi $P \oplus R^m \cong R^n$ với $m$ và $n$ nào đó.
:::

::: lean def:proj-stably-free
:::

Một môđun tự do hạng hữu hạn là tự do ổn định, với $m = 0$, và một môđun tự do ổn định là xạ ảnh, vì nó là một hạng tử trực tiếp của $R^n$. Iđêan $I$ của @sec:proj-ideal là xạ ảnh nhưng không tự do ổn định. Theo phần 3 của @thm:proj-steinitz, áp dụng cho $I \oplus R^m = R^{(m + 1) - 1} \oplus I$ và $R^n = R^{n - 1} \oplus R$, một đẳng cấu $I \oplus R^m \cong R^n$ sẽ đòi hỏi $n = m + 1$ và $I = \lambda R$, mà $I$ không phải iđêan chính. Vậy ba lớp này khác nhau:
$$ \text{tự do hạng hữu hạn} \subsetneq \text{tự do ổn định} \subsetneq \text{xạ ảnh hữu hạn sinh} , $$
và mục này chỉ ra rằng bao hàm thức thứ nhất là thực sự.

Trên một vành giao hoán $R$, một hàng $a = (a_1, \dots, a_n)$ là unimodular khi $a_1b_1 + \cdots + a_nb_n = 1$ với $b_1, \dots, b_n \in R$ nào đó. Khi đó ánh xạ $a: R^n \to R$, $v \mapsto a_1v_1 + \cdots + a_nv_n$, là toàn ánh, và $r \mapsto rb$, với $b$ là cột gồm các $b_i$, là một lát cắt của nó, vì $a(rb) = r$. Theo bổ đề chẻ ra,
$$ \ker a \oplus R \cong R^n . $$ {#eq:proj-unimodular}
Vậy hạt nhân của một hàng unimodular là tự do ổn định. Với $n = 2$ nó là tự do, với cơ sở $(-a_2, a_1)$ (@exr:proj-length-two). Với $n = 3$ thì không nhất thiết.

## Các vectơ tiếp xúc trên mặt cầu

Cho $R = \mathbb{R}[x, y, z]/(x^2 + y^2 + z^2 - 1)$. Mỗi phần tử của $R$ là một hàm đa thức trên mặt cầu $S^2 = \{p \in \mathbb{R}^3 : |p| = 1\}$, vì đa thức $x^2 + y^2 + z^2 - 1$ bằng $0$ trên $S^2$. Hàng $w = (x, y, z)$ là unimodular, với $b = w$, vì $x^2 + y^2 + z^2 = 1$ trong $R$. Cho $K$ là hạt nhân của $w: R^3 \to R$. Một phần tử $u = (u_1, u_2, u_3)$ của $K$ thỏa mãn $xu_1 + yu_2 + zu_3 = 0$, nên tại mỗi điểm $p$ của mặt cầu, vectơ $u(p)$ trực giao với $p$. Vậy $K$ là một môđun gồm các trường vectơ tiếp xúc trên mặt cầu, với tọa độ là các đa thức.

::: proposition prop:proj-sphere (Môđun tiếp xúc của mặt cầu) {lean="none: chứng minh cần định lý quả cầu lông, mà Mathlib không có"}
Cho $R$, $w$ và $K$ như trên. Khi đó $R^3 = K \oplus Rw$, nên $K \oplus R \cong R^3$ và $K$ là tự do ổn định. Môđun $K$ không tự do.
:::

::: proof
Phần đầu là @eq:proj-unimodular với $b = w$: mỗi $v \in R^3$ bằng $(v - (w \cdot v)w) + (w \cdot v)w$, với số hạng thứ nhất nằm trong $K$.

Giả sử $K$ là tự do. Nó hữu hạn sinh, vì là một thương của $R^3$, nên một cơ sở của $K$ là hữu hạn, chẳng hạn gồm $m$ phần tử. Khi đó $R^{m + 1} \cong R^3$, và $m = 2$ vì các vành giao hoán có số cơ sở bất biến (@cor:lmod-ibn-commutative). Cho $u$, $v$ là một cơ sở của $K$. Mỗi vectơ hằng $c \in \mathbb{R}^3$ là một phần tử của $R^3 = K \oplus Rw$, nên $c = \alpha u + \beta v + \gamma w$ với $\alpha, \beta, \gamma \in R$. Tại một điểm $p$ của mặt cầu, đẳng thức này trở thành $c = \alpha(p)u(p) + \beta(p)v(p) + \gamma(p)p$. Vậy ba vectơ $u(p)$, $v(p)$ và $p$ sinh ra $\mathbb{R}^3$, và nói riêng $u(p) \neq 0$. Khi đó $p \mapsto u(p)$ là một trường vectơ tiếp xúc trên $S^2$ khác $0$ tại mọi điểm, và các tọa độ của nó là đa thức, nên nó trơn. Định lý quả cầu lông nói rằng không có trường như vậy. Vậy $K$ không tự do.
:::

Định lý quả cầu lông là một kết quả của tôpô, mà G3 chứng minh từ định lý Poincaré-Hopf; ở đây ta dùng nó mà không chứng minh. @fig:proj-sphere minh họa môđun này.

::: figure fig:proj-sphere {fig=a6-proj-sphere width=0.9}
Cho $R = \mathbb{R}[x, y, z]/(x^2 + y^2 + z^2 - 1)$. Hạt nhân $K$ của $(x\ y\ z): R^3 \to R$ là môđun các trường vectơ tiếp xúc đa thức trên mặt cầu. Ánh xạ $r \mapsto r(x, y, z)$ làm dãy chẻ ra, nên $K \oplus R \cong R^3$ và $K$ là tự do ổn định. Định lý quả cầu lông chỉ ra rằng $K$ không tự do.
:::

Cũng môđun này cho các phần tử lũy đẳng đã hứa trong @sec:proj-idempotents. Ta cũng dùng $w$ để chỉ cột $(x, y, z)^{\mathsf{T}}$, và đặt $e = ww^{\mathsf{T}} \in M_3(R)$. Khi đó $e^2 = w(w^{\mathsf{T}}w)w^{\mathsf{T}} = e$, ảnh $eR^3 = Rw$ đẳng cấu với $R$, và hạt nhân là $K$. Phần tử lũy đẳng $f = \operatorname{diag}(1, 0, 0)$ cũng có ảnh là $R$, và hạt nhân là $R^2$. Vì $K \not\cong R^2$, các phần tử lũy đẳng $e$ và $f$ không liên hợp trong $M_3(R)$.

## Định lý Quillen-Suslin

Trên chính vành đa thức $\mathbb{R}[x, y, z]$ thì không có ví dụ nào như vậy. Năm 1955, Serre đặt câu hỏi liệu mọi môđun xạ ảnh hữu hạn sinh trên một vành đa thức $k[x_1, \dots, x_n]$ trên một trường có phải là tự do không [@serre1955]. Quillen và Suslin trả lời câu hỏi này năm 1976, độc lập với nhau và bằng những phương pháp khác nhau [@quillen1976; @suslin1976].

::: theorem thm:proj-quillen-suslin (Quillen-Suslin) {lean="none: định lý Quillen-Suslin không có trong Mathlib"}
Cho $k$ là một trường. Mọi môđun xạ ảnh hữu hạn sinh trên $k[x_1, \dots, x_n]$ đều tự do.
:::

Ta phát biểu định lý mà không chứng minh. Với $n = 1$ nó là @thm:proj-pid-free. Với $n$ lớn hơn, nó nói rằng hiện tượng của mặt cầu cần đến hệ thức $x^2 + y^2 + z^2 = 1$. Trong vành đa thức, một hàng unimodular là hàng đầu tiên của một ma trận khả nghịch, và hạt nhân của nó là tự do (@exr:proj-unimodular-completion).

::: check chk:proj-stably-free
1. Trên $R = \mathbb{Z}$, hàng $(2, 3)$ có unimodular không? Tìm một cơ sở của hạt nhân của nó.
2. Chứng tỏ rằng $R \oplus R \oplus K \cong R^4$ với môđun $K$ của @prop:proj-sphere.
3. Trên $R = \mathbb{Z}/6$, môđun xạ ảnh $3R$ có tự do ổn định không?
:::

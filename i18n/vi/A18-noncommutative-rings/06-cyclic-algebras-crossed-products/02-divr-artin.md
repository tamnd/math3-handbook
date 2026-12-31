---
title: "Nhóm hữu hạn các tự đẳng cấu"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/02-divr-artin.md
source_hash: "37a442bc"
translator: agent
reviewed_by: ""
---

Một nhóm hữu hạn $G$ các tự đẳng cấu của một trường $K$ giữ cố định một trường con $F$. Ta chứng minh rằng $[K : F] = \lvert G \rvert$, và ta định nghĩa chuẩn từ $K$ xuống $F$.

## Trường cố định

Cho $K$ là một trường và $G$ là một nhóm hữu hạn các tự đẳng cấu của $K$, với $n = \lvert G \rvert$. *Trường cố định* của $G$ là
$$ F = K^G = \{ a \in K : \sigma(a) = a \text{ với mọi } \sigma \in G \} . $$
Đây là một trường con: nếu $\sigma(a) = a$ và $\sigma(b) = b$, thì $\sigma(a - b) = a - b$, $\sigma(ab) = ab$, và $\sigma(a^{-1}) = a^{-1}$ với $a \neq 0$. Vậy $K$ là một không gian vectơ trên $F$, và mỗi $\sigma \in G$ là một ánh xạ $F$-tuyến tính của $K$, vì $\sigma(fa) = f\sigma(a)$ với $f \in F$. Trong chương này, ta chỉ dùng những điều này về $K$ và $F$. Ta không cần kết quả nào của lý thuyết Galois.

::: proposition prop:divr-independence (Bổ đề Dedekind) {lean="none: Mathlib states this lemma as linearIndependent_monoidHom for monoid homomorphisms into a field; the chapter has no Lean file"}
Cho $\sigma_1, \dots, \sigma_m$ là các tự đẳng cấu đôi một khác nhau của một trường $K$, và cho $c_1, \dots, c_m \in K$. Nếu $c_1 \sigma_1(x) + \dots + c_m \sigma_m(x) = 0$ với mọi $x \in K$, thì $c_1 = \dots = c_m = 0$.
:::

::: proof
Giả sử có một hệ thức mà trong đó không phải mọi $c_i$ đều bằng $0$, và ta lấy một hệ thức như vậy có ít hệ số khác không nhất. Ta đánh số các $\sigma_i$ sao cho các hệ số khác không là đúng $c_1, \dots, c_r$. Nếu $r = 1$, thì $x = 1$ cho $c_1 = 0$, điều này sai. Vậy $r \geq 2$. Vì $\sigma_1 \neq \sigma_r$, có $y \in K$ với $\sigma_1(y) \neq \sigma_r(y)$. Ta thay $x$ bằng $yx$ trong hệ thức. Vì $\sigma_i(yx) = \sigma_i(y)\sigma_i(x)$, ta được
$$ \sum_{i=1}^{r} c_i \, \sigma_i(y) \, \sigma_i(x) = 0 \quad \text{với mọi } x . $$
Ta trừ đi hệ thức thứ nhất nhân với $\sigma_r(y)$:
$$ \sum_{i=1}^{r-1} c_i \bigl( \sigma_i(y) - \sigma_r(y) \bigr) \sigma_i(x) = 0 \quad \text{với mọi } x . $$
Hệ số đầu tiên $c_1 (\sigma_1(y) - \sigma_r(y))$ của hệ thức mới này khác $0$, và hệ thức mới có ít hệ số khác không hơn hệ thức thứ nhất. Điều này mâu thuẫn với cách chọn hệ thức thứ nhất.
:::

## Định lý Artin

::: theorem thm:divr-artin (Định lý Artin về trường cố định) {lean="none: Mathlib has FixedPoints.finrank_eq_card, which is this statement; the chapter has no Lean file"}
Cho $G$ là một nhóm hữu hạn các tự đẳng cấu của một trường $K$, và cho $F = K^G$. Khi đó $[K : F] = \lvert G \rvert$.
:::

::: proof
Cho $G = \{\sigma_1, \dots, \sigma_n\}$. Ta chứng minh $[K : F] \geq n$, rồi chứng minh $[K : F] \leq n$.

*Ít nhất là $n$.* Nếu $K$ có số chiều vô hạn trên $F$, thì không có gì phải chứng minh. Nếu không, cho $a_1, \dots, a_m$ sinh ra $K$ trên $F$, và giả sử $m < n$. Hệ
$$ \sum_{i=1}^{n} c_i \, \sigma_i(a_j) = 0 , \qquad j = 1, \dots, m , $$
có $m$ phương trình và $n$ ẩn $c_i \in K$. Vậy hệ này có một nghiệm mà trong đó không phải mọi $c_i$ đều bằng $0$ (A1, @cor:more-unknowns). Mỗi $x \in K$ có dạng $x = \sum_j f_j a_j$ với $f_j \in F$, và $\sigma_i(f_j) = f_j$. Vậy
$$ \sum_{i} c_i \, \sigma_i(x) = \sum_j f_j \sum_i c_i \, \sigma_i(a_j) = 0 $$
với mọi $x$. Điều này mâu thuẫn với @prop:divr-independence. Vậy $m \geq n$, và $[K : F] \geq n$.

*Nhiều nhất là $n$.* Cho $a_1, \dots, a_{n+1} \in K$. Ta chỉ ra rằng chúng phụ thuộc tuyến tính trên $F$. Hệ
$$ \sum_{j=1}^{n+1} \sigma(a_j) \, y_j = 0 \qquad \text{với mọi } \sigma \in G $$ {#eq:divr-artin-system}
có $n$ phương trình và $n + 1$ ẩn $y_j \in K$, nên hệ này có nghiệm khác không. Ta lấy một nghiệm khác không $y$ có ít thành phần khác không nhất. Ta đánh số các $a_j$ sao cho $y_1 \neq 0$, và chia $y$ cho $y_1$, để $y_1 = 1$. Cho $\tau \in G$. Ta áp dụng $\tau$ vào phương trình ứng với $\sigma$:
$$ \sum_j (\tau\sigma)(a_j) \, \tau(y_j) = 0 . $$
Khi $\sigma$ chạy khắp $G$, thì $\tau\sigma$ cũng chạy khắp $G$. Vậy $\tau(y) = (\tau(y_1), \dots, \tau(y_{n+1}))$ cũng là một nghiệm, và $\tau(y) - y$ cũng vậy. Thành phần đầu tiên của $\tau(y) - y$ là $\tau(1) - 1 = 0$, và $\tau(y) - y$ bằng $0$ tại mọi chỗ mà $y$ bằng $0$. Vậy $\tau(y) - y$ có ít thành phần khác không hơn $y$, và theo cách chọn $y$, ta có $\tau(y) - y = 0$. Do đó $\tau(y_j) = y_j$ với mọi $\tau$ và mọi $j$, tức là $y_j \in F$. Phương trình ứng với $\sigma = 1$ là $\sum_j a_j y_j = 0$, một hệ thức trên $F$ với $y_1 = 1$. Vậy $n + 1$ phần tử bất kỳ của $K$ đều phụ thuộc trên $F$, và $[K : F] \leq n$.
:::

Nửa đầu của chứng minh chỉ ra rằng ma trận $(\sigma_i(a_j))$ khả nghịch khi $a_1, \dots, a_n$ là một cơ sở của $K$ trên $F$. @fig:divr-artin cho thấy ma trận này.

::: figure fig:divr-artin {fig=a18-divr-artin width=0.8}
Ma trận $(\sigma_i(a_j))$ với $K = \mathbb{Q}(\theta)$, $G = \{1, \sigma, \sigma^2\}$ và cơ sở $1, \theta, \theta^2$. Hàng $i$ chứa ảnh của cơ sở qua $\sigma_i$. Theo @prop:divr-independence, các hàng của ma trận này độc lập trên $K$, nên định thức của nó khác $0$.
:::

::: example ex:divr-artin-inverse (Một trường cố định của các hàm hữu tỉ)
Cho $K = \mathbb{Q}(x)$ là trường các hàm hữu tỉ, và cho $\sigma(g)(x) = g(1/x)$. Khi đó $\sigma^2 = 1$, nên $G = \{1, \sigma\}$ là một nhóm cấp $2$, và $[K : K^G] = 2$ theo @thm:divr-artin. Phần tử $s = x + 1/x$ nằm trong $F = K^G$, nên $\mathbb{Q}(s) \subseteq F$. Vì $x$ là một nghiệm của $X^2 - sX + 1$, trường $K$ được sinh bởi $1, x$ trên $\mathbb{Q}(s)$, và $[K : \mathbb{Q}(s)] \leq 2$. Theo công thức tháp (A2, @thm:fld-tower), $2 \geq [K : \mathbb{Q}(s)] = [K : F] \, [F : \mathbb{Q}(s)] = 2 \, [F : \mathbb{Q}(s)]$. Vậy $F = \mathbb{Q}(s)$, và ta không phải tính toán gì bên trong $F$.
:::

## Chuẩn và vết

Với $a \in K$, ta định nghĩa *chuẩn* và *vết*
$$ N(a) = \prod_{\sigma \in G} \sigma(a) , \qquad \operatorname{Tr}(a) = \sum_{\sigma \in G} \sigma(a) . $$ {#eq:divr-norm}
Với $\tau \in G$, ta có $\tau(N(a)) = \prod_\sigma (\tau\sigma)(a) = N(a)$, vì $\tau\sigma$ chạy khắp $G$. Vậy $N(a) \in F$, và theo cùng cách đó, $\operatorname{Tr}(a) \in F$. Chuẩn có tính nhân, $N(ab) = N(a)N(b)$, vì $K$ giao hoán. Với $f \in F$, ta có $N(f) = f^n$. Nếu $a \neq 0$, thì $N(a) \neq 0$, và $N(a^{-1}) = N(a)^{-1}$. Vết là $F$-tuyến tính. Nếu $G$ là nhóm cyclic với phần tử sinh $\sigma$, thì
$$ N(a) = a \, \sigma(a) \, \sigma^2(a) \cdots \sigma^{n-1}(a) . $$

Với $K = \mathbb{Q}(i)$ và $G = \{1, \sigma\}$, trong đó $\sigma(i) = -i$, trường cố định là $\mathbb{Q}$, và $N(x + yi) = x^2 + y^2$, $\operatorname{Tr}(x + yi) = 2x$. Các chuẩn là các tổng của hai bình phương hữu tỉ. Với trường $K = \mathbb{Q}(\theta)$ của @sec:divr-opening, $N(\theta)$ là tích $1$ của các nghiệm của @eq:divr-cubic, và $\operatorname{Tr}(\theta) = -1$.

::: check chk:divr-artin

1. Cho $K = \mathbb{Q}(\sqrt 2)$ và $\sigma(x + y\sqrt 2) = x - y\sqrt 2$. Tính $N(3 + \sqrt 2)$ và $\operatorname{Tr}(3 + \sqrt 2)$.
2. Cho $G = \{1\}$. @thm:divr-artin nói gì, và $N$ là gì?
3. Tìm $c_1, c_2$, không đồng thời bằng $0$, sao cho $c_1 x + c_2 x = 0$ với mọi $x$. Vì sao điều này không mâu thuẫn với @prop:divr-independence?
:::

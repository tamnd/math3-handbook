---
title: "Hệ nhân tử và ma trận"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/04-divr-factor-sets.md
source_hash: "41fc4fb8"
translator: agent
reviewed_by: ""
---

Nhiều hệ nhân tử cho cùng một đại số. Một phép đổi cơ sở $u_\sigma$ nhân hệ nhân tử với một đối bờ, và hệ nhân tử $1$ cho đại số ma trận $M_n(F)$.

## Đổi cơ sở

Như trước, $G$ là một nhóm hữu hạn các tự đẳng cấu của $K$, $n = \lvert G \rvert$ và $F = K^G$. Cho $c$ là một hệ nhân tử và $A = (K, G, c)$. Cho $d : G \to K^\times$ là một hàm bất kỳ, và đặt $u'_\sigma = d(\sigma) u_\sigma$. Các phần tử này tạo thành một cơ sở mới của $A$ trên $K$, và theo @eq:divr-crossed-rules,
$$ u'_\sigma u'_\tau = d(\sigma) \, \sigma\bigl(d(\tau)\bigr) \, c(\sigma, \tau) \, u_{\sigma\tau} = c'(\sigma, \tau) \, u'_{\sigma\tau} , \qquad c'(\sigma, \tau) = \frac{d(\sigma) \, \sigma(d(\tau))}{d(\sigma\tau)} \, c(\sigma, \tau) . $$ {#eq:divr-coboundary}
Trong cơ sở $u'_\sigma$, phép nhân của $A$ tuân theo đúng @eq:divr-crossed-rule, với $c'$ thay cho $c$. Vì $A$ có tính kết hợp, chứng minh của @lem:divr-associative chỉ ra rằng $c'$ là một hệ nhân tử. Ánh xạ $\sum_\sigma a_\sigma u'_\sigma \mapsto \sum_\sigma a_\sigma d(\sigma) u_\sigma$ là một đẳng cấu $F$-đại số từ $(K, G, c')$ lên $(K, G, c)$.

Hàm $d(\sigma)\sigma(d(\tau))d(\sigma\tau)^{-1}$ là một *đối bờ*. Hai hệ nhân tử sai khác nhau một nhân tử đối bờ được gọi là *đối đồng điều với nhau*, và chúng cho các tích chéo đẳng cấu với nhau. Chẳng hạn, hàm hằng $d = c(1, 1)^{-1}$ cho $c'(1, 1) = d \, c(1, 1) = 1$. Vậy mọi hệ nhân tử đều đối đồng điều với một hệ nhân tử chuẩn hóa.

## Hệ nhân tử tầm thường

::: proposition prop:divr-split (Hệ nhân tử tầm thường) {lean="none: Mathlib has no crossed product algebras"}
Cho $c(\sigma, \tau) = 1$ với mọi $\sigma, \tau$. Ánh xạ $\Phi : (K, G, 1) \to \operatorname{End}_F(K)$ với
$$ \Phi\Bigl( \sum_\sigma a_\sigma u_\sigma \Bigr)(x) = \sum_\sigma a_\sigma \, \sigma(x) \qquad (x \in K) $$
là một đẳng cấu $F$-đại số. Vậy $(K, G, 1) \cong M_n(F)$, và $(K, G, c) \cong M_n(F)$ mỗi khi $c$ là một đối bờ.
:::

::: proof
Mỗi $\sigma$ là $F$-tuyến tính, nên $\Phi(y)$ nằm trong $\operatorname{End}_F(K)$, và $\Phi$ là $F$-tuyến tính. Trên các phần tử cơ sở,
$$ \Phi(a u_\sigma) \bigl( \Phi(b u_\tau)(x) \bigr) = a \, \sigma\bigl( b \, \tau(x) \bigr) = a \, \sigma(b) \, (\sigma\tau)(x) = \Phi\bigl( a \sigma(b) u_{\sigma\tau} \bigr)(x) , $$
và $a \sigma(b) u_{\sigma\tau} = (a u_\sigma)(b u_\tau)$ theo @eq:divr-crossed-rule với $c = 1$. Vậy $\Phi$ có tính nhân. Hệ nhân tử $1$ là chuẩn hóa, nên $u_1 = 1$, và $\Phi(1)$ là ánh xạ đồng nhất. Nếu $\Phi(y) = 0$, thì $\sum_\sigma a_\sigma \sigma(x) = 0$ với mọi $x$, và mọi $a_\sigma = 0$ theo @prop:divr-independence. Vậy $\Phi$ là đơn ánh. Cả hai đại số đều có số chiều $n^2$ trên $F$: đại số thứ nhất theo @thm:divr-crossed-product, đại số thứ hai vì $[K : F] = n$. Vậy $\Phi$ là song ánh. Một cơ sở của $K$ trên $F$ đồng nhất $\operatorname{End}_F(K)$ với $M_n(F)$. Nếu $c$ là một đối bờ, thì $c$ đối đồng điều với $1$, và $(K, G, c) \cong (K, G, 1)$ theo @eq:divr-coboundary.
:::

Với $K = \mathbb{C}$ và $G = \{1, \sigma\}$, trong đó $\sigma$ là phép liên hợp phức, ta lấy cơ sở $1, i$ của $\mathbb{C}$ trên $\mathbb{R}$. Khi đó $\Phi(u_\sigma)$ là phép liên hợp, có ma trận $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, và $\Phi(i)$ là phép nhân với $i$, có ma trận $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.

## Tích và nhóm Brauer tương đối

Nếu $c$ và $c'$ là các hệ nhân tử, thì tích $cc'$ cũng là một hệ nhân tử, vì $K^\times$ giao hoán và mỗi $\sigma$ có tính nhân. Vậy các hệ nhân tử tạo thành một nhóm với phép nhân, các đối bờ tạo thành một nhóm con, và nhóm thương là nhóm đối đồng điều $H^2(G, K^\times)$.

Theo @thm:divr-crossed-product, $K$ là một trường con của $(K, G, c)$ với $[K : F] = n$, nên $K$ phân rã $(K, G, c)$ (A6, @prop:csa-subfield-splits). **Nhóm Brauer tương đối** $\operatorname{Br}(K/F)$ là tập các lớp $[A]$ trong nhóm Brauer $\operatorname{Br}(F)$ của các đại số đơn tâm $A$ mà $K$ [[algebra-splitting-field|phân rã]]. Việc $K$ phân rã $A$ chỉ phụ thuộc vào lớp của $A$. Thật vậy, $M_m(A) \otimes_F K \cong M_m(A \otimes_F K)$, và đại số $A \otimes_F K$ là đại số đơn theo A6, @thm:csa-tensor. Theo tính duy nhất trong định lý Wedderburn (A6, @thm:artw-wedderburn), đại số thứ nhất là một đại số ma trận trên $K$ khi và chỉ khi $A \otimes_F K$ là một đại số ma trận trên $K$. Ta phát biểu các sự kiện chính mà không chứng minh [@gilleszamuely2017]. Ánh xạ $[c] \mapsto [(K, G, c)]$ là một song ánh từ $H^2(G, K^\times)$ lên $\operatorname{Br}(K/F)$, và $(K, G, c) \otimes_F (K, G, c')$ tương đương Brauer với $(K, G, cc')$, nên song ánh này là một đẳng cấu nhóm. Tập A10 chứng minh các sự kiện này bằng đối đồng điều nhóm. @exr:divr-tensor chứng minh sự kiện thứ hai cho các đại số cyclic.

## Hệ nhân tử của một nhóm cyclic

Cho $G = \{1, \sigma, \dots, \sigma^{n-1}\}$ là nhóm cyclic cấp $n$, và cho $b \in F^\times$. Với $0 \leq i, j < n$, ta đặt
$$ c_b(\sigma^i, \sigma^j) = \begin{cases} 1 & \text{nếu } i + j < n , \\ b & \text{nếu } i + j \geq n . \end{cases} $$ {#eq:divr-cyclic-factor-set}
Đây là một hệ nhân tử. Các giá trị của nó nằm trong $F$, nên $\sigma$ giữ cố định chúng, và @eq:divr-cocycle với $\sigma^i, \sigma^j, \sigma^k$ đòi hỏi $c_b(\sigma^i, \sigma^j) \, c_b(\sigma^{i+j}, \sigma^k) = c_b(\sigma^j, \sigma^k) \, c_b(\sigma^i, \sigma^{j+k})$. Ta viết $i + j = n q + r$ với $0 \leq r < n$, để $c_b(\sigma^i, \sigma^j) = b^q$ và $\sigma^{i+j} = \sigma^r$. Khi đó $c_b(\sigma^r, \sigma^k) = b^{q'}$ với $r + k = n q' + r'$, và vế trái là $b^{q + q'}$. Ở đây $q + q'$ là phần nguyên của $(i + j + k)/n$. Theo cùng cách đó, vế phải là $b$ mũ phần nguyên của $(i + j + k)/n$.

Cho $n \geq 2$. Trong $(K, G, c_b)$, ta đặt $u = u_\sigma$. Khi đó $u_1 = 1$, vì $c_b(1, 1) = 1$. Với $i + 1 < n$, ta có $u_{\sigma^i} u_\sigma = u_{\sigma^{i+1}}$, nên $u^i = u_{\sigma^i}$ với $0 \leq i < n$, và $u^n = u_{\sigma^{n-1}} u_\sigma = b \, u_1 = b$. Vậy $1, u, \dots, u^{n-1}$ là một cơ sở trên $K$, với $u a = \sigma(a) u$ và $u^n = b$. Đại số này là đề tài của @sec:divr-cyclic. Gói `examples/A18/cyclic` kiểm tra @eq:divr-cocycle cho $c_b$ với $n = 1, 2, 3$ và một vài giá trị $b$, và gói này kiểm tra @eq:divr-coboundary với các hàm $d$ ngẫu nhiên.

::: check chk:divr-factor-sets

1. Cho $n = 2$ và $d(1) = 1$, $d(\sigma) = a \in K^\times$. Tính $c'(\sigma, \sigma)$ từ @eq:divr-coboundary với $c = c_b$.
2. Với $c = 1$, tìm $\Phi(u_\sigma)$ cho $K = \mathbb{Q}(\sqrt 2)$ trong cơ sở $1, \sqrt 2$.
3. Vì sao $c_b$ với $b = 0$ không phải là một hệ nhân tử?
:::

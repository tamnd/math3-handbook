---
title: "Các nón đối xứng"
source: content/C17-convex-analysis/08-conic-programs/08-cprg-symmetric.md
source_hash: "b6fe2cda"
translator: agent
reviewed_by: ""
---

Lấy hai điểm trong $(a, b)$ và $(c, d)$ của $\mathbb{R}^2_+$, tức là $a, b, c, d > 0$. Ánh xạ đường chéo $g = \operatorname{diag}(c/a, d/b)$ biến $(a, b)$ thành $(c, d)$, và nó biến $\mathbb{R}^2_+$ lên chính nó. Vậy nhìn từ bên trong nón, mọi điểm trong đều như nhau. Điều này cũng đúng với $\mathbb{S}^n_+$: với $X \succ 0$, ánh xạ $Y \mapsto X^{1/2} Y X^{1/2}$ biến $I$ thành $X$ và biến $\mathbb{S}^n_+$ lên chính nó. Ba nón $\mathbb{R}^n_+$, $\mathbb{L}^{n+1}$ và $\mathbb{S}^n_+$ của các phương pháp điểm trong trong C4 có tính chất này, và cả ba đều tự đối ngẫu. Mục này chỉ ra lý do: mỗi nón là nón các bình phương của một đại số.

## Nón thuần nhất và nón đối xứng

::: definition def:cprg-symmetric-cone (Nón đối xứng) {lean="none: Mathlib không có các nón thuần nhất"}
Cho $K \subseteq E$ là một nón chính thường. Nhóm tự đẳng cấu $\operatorname{Aut}(K)$ của nó là tập các song ánh tuyến tính $g \colon E \to E$ với $g K = K$. Nón $K$ là *thuần nhất* khi với mọi $x, y \in \operatorname{int} K$ có một $g \in \operatorname{Aut}(K)$ với $g x = y$. Nó là một **nón đối xứng** khi nó thuần nhất và tự đối ngẫu, $K^* = K$.
:::

Mỗi $g \in \operatorname{Aut}(K)$ là một phép đồng phôi, nên nó biến $\operatorname{int} K$ lên $\operatorname{int} K$. Tính thuần nhất không dùng tích trong, còn tính tự đối ngẫu thì có dùng.

Không phải nón chính thường nào cũng thuần nhất. Một tia $R \subseteq K$ là *tia cực biên* khi từ $v, w \in K$ và $v + w \in R$ suy ra $v, w \in R$. Một tự đẳng cấu biến các tia cực biên thành các tia cực biên, và @exr:cprg-polyhedral-symmetric dùng điều này để chứng minh rằng một nón chính thường đa diện là thuần nhất chỉ khi nó có đúng $n$ tia cực biên trong $\mathbb{R}^n$. Vậy nón trên một hình vuông, $\{ (u, t) \in \mathbb{R}^2 \times \mathbb{R} : \lvert u_1 \rvert \le t, \ \lvert u_2 \rvert \le t \}$, với bốn tia cực biên của nó, không thuần nhất, và không có tích trong nào làm cho nó đối xứng.

## Các đại số Jordan Euclid

::: definition def:cprg-jordan-algebra (Đại số Jordan Euclid) {lean="none: Mathlib có các vành Jordan giao hoán (IsCommJordan), nhưng không có tích trong trên chúng và không có định lý phổ"}
Một **đại số Jordan Euclid** là một không gian vectơ thực $J \ne \{0\}$ hữu hạn chiều, có một tích trong và một phép nhân song tuyến tính $x \circ y$ với đơn vị $e$ ($e \circ x = x$), sao cho với mọi $x, y, z \in J$:

1. $x \circ y = y \circ x$;
2. $x^2 \circ (x \circ y) = x \circ (x^2 \circ y)$, trong đó $x^2 = x \circ x$;
3. $\langle x \circ y, z \rangle = \langle y, x \circ z \rangle$.

*Nón các bình phương* của nó là $K = \{ x^2 : x \in J \}$.
:::

Viết $L(x)$ cho ánh xạ tuyến tính $y \mapsto x \circ y$. Quy tắc 3 nói rằng $L(x)$ tự liên hợp, và quy tắc 2 nói rằng $L(x)$ và $L(x^2)$ giao hoán. Các lũy thừa là $x^0 = e$ và $x^{k+1} = x \circ x^k$, nên $x^k = L(x)^k e$. Với một đa thức thực $p$, đặt $p(x) = p(L(x)) e$. Phép nhân không nhất thiết kết hợp; xem ví dụ thứ ba dưới đây.

- $J = \mathbb{R}^n$ với $(x \circ y)_i = x_i y_i$, đơn vị $(1, \dots, 1)$ và tích trong thông thường. Cả ba quy tắc đều đúng theo từng thành phần, và $K = \mathbb{R}^n_+$.
- $J = \mathbb{R}^n \times \mathbb{R}$ với $(u, s) \circ (v, t) = (t u + s v, \langle u, v \rangle + s t)$, đơn vị $(0, 1)$ và tích trong thông thường. Cả hai vế của quy tắc 3 đều bằng $t \langle u, w \rangle + s \langle v, w \rangle + r \langle u, v \rangle + s t r$ với $z = (w, r)$. Với quy tắc 2, $x = (u, s)$ có $x^2 = (2 s u, \lVert u \rVert^2 + s^2) = 2 s x - (s^2 - \lVert u \rVert^2) e$. Vậy $L(x^2) = 2 s L(x) - (s^2 - \lVert u \rVert^2) I$ giao hoán với $L(x)$. Đại số này là *nhân tử spin*.
- $J = \mathbb{S}^n$ với $X \circ Y = \frac12 (X Y + Y X)$, đơn vị $I$ và tích vết. Ở đây $X^2$ là bình phương ma trận. Quy tắc 3 suy ra từ $\operatorname{tr}(X Y Z) = \operatorname{tr}(Y Z X)$. Với quy tắc 2, viết $L(X) = \frac12 (\ell_X + r_X)$ với $\ell_X Y = X Y$ và $r_X Y = Y X$. Hai ánh xạ này giao hoán, và $L(X^2) = \frac12 (\ell_X^2 + r_X^2)$, nên $L(X)$ và $L(X^2)$ giao hoán. Nón các bình phương là $\mathbb{S}^n_+$ theo @thm:spec-square-root. Với $S = E_{12} + E_{21}$ ta được $(E_{11} \circ E_{11}) \circ S = \frac12 S$ nhưng $E_{11} \circ (E_{11} \circ S) = \frac14 S$.

::: lemma lem:cprg-powers (Các lũy thừa) {lean="none: Mathlib không có các đại số Jordan Euclid"}
Cho $J$ là một đại số Jordan Euclid và $x \in J$. Khi đó các ánh xạ $L(x^k)$, $k \ge 0$, giao hoán với nhau, $x^p \circ x^q = x^{p+q}$ với mọi $p, q \ge 0$, và $p(x) \circ q(x) = (p q)(x)$ với mọi đa thức thực $p, q$.
:::

::: proof
Quy tắc 2 cho $x + \tau z$ là một đồng nhất thức giữa các đa thức theo $\tau$, nên các hệ số của $\tau$ bằng nhau. Vì $(x + \tau z)^2 = x^2 + 2 \tau \, x \circ z + \tau^2 z^2$, điều này cho ta, với mọi $z, w$:
$$ x^2 \circ (z \circ w) + 2 (x \circ z) \circ (x \circ w) = z \circ (x^2 \circ w) + 2 x \circ ((x \circ z) \circ w) . $$
Xem mỗi số hạng là một ánh xạ tuyến tính theo $z$, với $w$ cố định. Khi đó
$$ L(x^2 \circ w) = L(x^2) L(w) + 2 \bigl( L(x \circ w) - L(x) L(w) \bigr) L(x) . $$ {#eq:cprg-linearized}
Cho $\mathcal A$ là tập các đa thức theo hai ánh xạ giao hoán $L(x)$ và $L(x^2)$. Mọi phần tử của $\mathcal A$ giao hoán với nhau. Ta chứng minh $L(x^k) \in \mathcal A$ bằng quy nạp theo $k$. Điều này đúng với $k = 0, 1, 2$. Giả sử nó đúng đến $n \ge 2$. Vì $L(x^2)$ giao hoán với $L(x)$,
$$ x^2 \circ x^{n-1} = L(x^2) L(x)^{n-1} e = L(x)^{n-1} L(x^2) e = L(x)^{n-1} x^2 = x^{n+1} . $$
Vậy @eq:cprg-linearized với $w = x^{n-1}$ cho $L(x^{n+1}) = L(x^2) L(x^{n-1}) + 2 (L(x^n) - L(x) L(x^{n-1})) L(x)$, và ánh xạ này nằm trong $\mathcal A$.

Vậy $L(x^p)$ giao hoán với $L(x)$, và $x^p \circ x^q = L(x^p) L(x)^q e = L(x)^q L(x^p) e = L(x)^q x^p = x^{p+q}$. Tương tự, $L(p(x)) = \sum_k a_k L(x^k)$ giao hoán với $L(x)$ khi $p = \sum_k a_k t^k$, nên $p(x) \circ q(x) = q(L(x)) p(L(x)) e = (p q)(x)$.
:::

## Định lý phổ

Một $c \in J$ khác không với $c^2 = c$ là một *phần tử lũy đẳng*. Các phần tử lũy đẳng $c_1, \dots, c_k$ là *trực giao* khi $c_i \circ c_j = 0$ với $i \ne j$, và chúng lập thành một *hệ đầy đủ* khi ngoài ra $c_1 + \dots + c_k = e$. Các phần tử lũy đẳng trực giao là các vectơ trực giao, vì quy tắc 3 cho $\langle c_i, c_j \rangle = \langle c_i \circ c_i, c_j \rangle = \langle c_i, c_i \circ c_j \rangle = 0$. Vậy chúng độc lập tuyến tính, và $k \le \dim J$.

::: theorem thm:cprg-jordan-spectral (Định lý phổ cho các đại số Jordan Euclid) {lean="none: Mathlib không có các đại số Jordan Euclid"}
Cho $J$ là một đại số Jordan Euclid và $x \in J$. Có duy nhất các số thực $\lambda_1 < \dots < \lambda_k$ và duy nhất một hệ đầy đủ các phần tử lũy đẳng trực giao $c_1, \dots, c_k$ với
$$ x = \lambda_1 c_1 + \dots + \lambda_k c_k . $$ {#eq:cprg-jordan-spectral}
Các $\lambda_j$ là các nghiệm của đa thức monic $\mu_x$ có bậc nhỏ nhất với $\mu_x(x) = 0$. Ta gọi chúng là các trị riêng của $x$.
:::

::: proof
Theo quy tắc 3, ánh xạ $L(x)$ tự liên hợp. Trong một cơ sở trực chuẩn của $J$, ma trận của nó đối xứng, nên theo @thm:spectral-real nó bằng $Q \Lambda Q^{\mathsf T}$ với $\Lambda$ thực. Cho $m$ là tích các thừa số $t - \alpha$ lấy trên các trị riêng phân biệt $\alpha$ của $L(x)$. Khi đó $m(L(x)) = 0$, nên $m(x) = 0$.

Các đa thức $p$ với $p(x) = 0$ lập thành một iđêan, vì $(q p)(x) = q(L(x)) p(L(x)) e$. Vậy $\mu_x$ chia hết $m$, và $\mu_x$ có các nghiệm thực phân biệt $\lambda_1 < \dots < \lambda_k$. Ở đây $k \ge 1$, vì đa thức $1$ cho $e \ne 0$. Cho $\ell_j(t) = \prod_{i \ne j} (t - \lambda_i)/(\lambda_j - \lambda_i)$ là các đa thức Lagrange, và đặt $c_j = \ell_j(x)$.

- $\ell_i \ell_j - \delta_{ij} \ell_j$ triệt tiêu tại mọi $\lambda_l$, nên $\mu_x$ chia hết nó. Theo @lem:cprg-powers, $c_i \circ c_j = (\ell_i \ell_j)(x) = \delta_{ij} c_j$.
- $\sum_j \ell_j - 1$ và $\sum_j \lambda_j \ell_j - t$ triệt tiêu tại mọi $\lambda_l$, nên $\mu_x$ chia hết chúng. Vậy $\sum_j c_j = e$ và $\sum_j \lambda_j c_j = x$.
- $c_j \ne 0$, vì $\ell_j \ne 0$ có bậc $k - 1 < \deg \mu_x$.

Về tính duy nhất, cho $x = \sum_{j=1}^l \nu_j d_j$ với các $\nu_j$ phân biệt và một hệ đầy đủ $d_1, \dots, d_l$. Bằng quy nạp, $x^n = \sum_j \nu_j^n d_j$, nên $p(x) = \sum_j p(\nu_j) d_j$ với mọi đa thức $p$. Các $d_j$ độc lập tuyến tính, nên $p(x) = 0$ khi và chỉ khi $p(\nu_j) = 0$ với mọi $j$. Do đó $\mu_x = \prod_j (t - \nu_j)$, các $\nu_j$ chính là các $\lambda_j$, và $d_j = \ell_j(x) = c_j$.
:::

Để so sánh các bình phương với nón đối ngẫu, ta cần hiểu rõ hơn các phần tử lũy đẳng. Ta gọi một ánh xạ tự liên hợp $P$ là nửa xác định dương khi $\langle y, P y \rangle \ge 0$ với mọi $y$. Trong một cơ sở trực chuẩn gồm các vectơ riêng $q_i$ với các trị riêng $\pi_i \ge 0$, ta có $\langle y, P y \rangle = \sum_i \pi_i \langle q_i, y \rangle^2$. Vậy $\langle y, P y \rangle = 0$ buộc $P y = 0$.

::: lemma lem:cprg-squares (Bình phương và phần tử lũy đẳng) {lean="none: Mathlib không có các đại số Jordan Euclid"}
Cho $J$ là một đại số Jordan Euclid với nón các bình phương $K$.

1. Với một phần tử lũy đẳng $c$, các trị riêng của $L(c)$ nằm trong $\{ 0, \frac12, 1 \}$.
2. Với $y \in K$, $L(y)$ nửa xác định dương, và $K \subseteq K^*$.
3. Nếu $c$ là một phần tử lũy đẳng, $y \in K$ và $\langle c, y \rangle = 0$, thì $c \circ y = 0$.
:::

::: proof
1. Đặt $x = w = c$ trong @eq:cprg-linearized. Ta được $L(c) = L(c)^2 + 2 (L(c) - L(c)^2) L(c)$, tức là $L(c) (2 L(c) - I)(L(c) - I) = 0$. Mỗi trị riêng của ánh xạ tự liên hợp $L(c)$ là một nghiệm của $t (2t - 1)(t - 1)$.
2. Cho $y = z^2$ và $z = \sum_j \nu_j d_j$ theo @thm:cprg-jordan-spectral. Khi đó $y = \sum_j \nu_j^2 d_j$ theo @lem:cprg-powers, nên $L(y) = \sum_j \nu_j^2 L(d_j)$, và ánh xạ này nửa xác định dương theo phần 1. Với $u \in J$, quy tắc 3 cho $\langle y, u^2 \rangle = \langle y \circ u, u \rangle = \langle u, L(y) u \rangle \ge 0$.
3. Theo quy tắc 3, $\langle c, y \rangle = \langle c \circ c, y \rangle = \langle c, L(y) c \rangle$. Số này bằng $0$, và $L(y)$ nửa xác định dương, nên $L(y) c = c \circ y = 0$.
:::

Với ba ví dụ trên, phân tích này tường minh. Viết $x = \sum_{i=1}^m \alpha_i d_i$ với các phần tử lũy đẳng trực giao $d_i$ có tổng bằng $e$: các vectơ đơn vị $e_i$ trong $\mathbb{R}^n$, hai phần tử $c_\pm$ trong nhân tử spin, và các ma trận $q_i q_i^{\mathsf T}$ của các vectơ riêng trực chuẩn $q_i$ trong $\mathbb{S}^n$. Cộng các $d_i$ có cùng $\alpha_i$, ta được @eq:cprg-jordan-spectral, nên các $\alpha_i$ là các trị riêng.

Trong nhân tử spin, cho $\bar u = u / \lVert u \rVert$, hoặc một vectơ đơn vị bất kỳ khi $u = 0$, và $c_\pm = (\pm \frac12 \bar u, \frac12)$. Khi đó $c_\pm^2 = (\pm \frac12 \bar u, \frac14 + \frac14) = c_\pm$, $c_+ \circ c_- = (0, -\frac14 + \frac14) = 0$, $c_+ + c_- = e$ và $(s + \lVert u \rVert) c_+ + (s - \lVert u \rVert) c_- = (u, s)$. Theo @thm:cprg-cone-of-squares dưới đây, nón các bình phương là tập các điểm với $s - \lVert u \rVert \ge 0$, tức là $\mathbb{L}^{n+1}$.

Định thức trong bảng là $\alpha_1 \cdots \alpha_m$; ta chỉ định nghĩa nó cho ba đại số này.

| Đại số | Tích | Trị riêng | Định thức | Bình phương |
|---|---|---|---|---|
| $\mathbb{R}^n$ | $(x_i y_i)_i$ | $x_1, \dots, x_n$ | $x_1 \cdots x_n$ | $\mathbb{R}^n_+$ |
| $\mathbb{R}^n \times \mathbb{R}$ | $(t u + s v, \langle u, v \rangle + s t)$ | $s \pm \lVert u \rVert$ | $s^2 - \lVert u \rVert^2$ | $\mathbb{L}^{n+1}$ |
| $\mathbb{S}^n$ | $\frac12 (X Y + Y X)$ | $\lambda_i(X)$ | $\det X$ | $\mathbb{S}^n_+$ |

Lấy $x = (3, 4, 6)$ trong nhân tử spin trên $\mathbb{R}^2 \times \mathbb{R}$, tức là $u = (3, 4)$ và $s = 6$. Khi đó $\lVert u \rVert = 5$, các trị riêng là $11$ và $1$, và $c_\pm = (\pm 0.3, \pm 0.4, 0.5)$. Thật vậy, $11 c_+ + c_- = (3, 4, 6)$, và định thức bằng $36 - 25 = 11 = 11 \cdot 1$. Đa thức tối tiểu là $t^2 - 12 t + 11$: $x^2 = (36, 48, 61)$ và $x^2 - 12 x = (0, 0, -11) = -11 e$. Cả hai trị riêng đều dương, nên $x$ là một bình phương: $y = \sqrt{11} \, c_+ + c_-$ có $y^2 = 11 c_+ + c_- = x$.

## Nón các bình phương là nón đối xứng

Chứng minh rằng $K$ thuần nhất dựng các tự đẳng cấu dưới dạng các hàm mũ $e^{L(a)}$. Với một ánh xạ tuyến tính $T$ của $E$, ta lấy $e^{T}$ là hàm mũ ma trận (@def:matrix-exponential) trong một cơ sở trực chuẩn, và $\lVert T \rVert$ là chuẩn toán tử của nó.

::: lemma lem:cprg-cross-positive (Các hàm mũ giữ một nón) {lean="none: Mathlib không có các ánh xạ dương chéo"}
Cho $K \subseteq E$ là một nón lồi đóng và $T \colon E \to E$ tuyến tính. Giả sử $\langle T x, y \rangle \ge 0$ với mọi $x \in K$ và $y \in K^*$ thỏa mãn $\langle x, y \rangle = 0$. Khi đó $e^{t T} K \subseteq K$ với mọi $t \ge 0$.
:::

::: proof
Trước hết cho $s > \lVert T \rVert$. Nếu $(s I - T) x = 0$, thì $s \lVert x \rVert = \lVert T x \rVert \le \lVert T \rVert \lVert x \rVert$, nên $x = 0$, và $s I - T$ khả nghịch. Ta chứng minh $(s I - T)^{-1} K \subseteq K$. Cho $(s I - T) x = v \in K$, và giả sử $x \notin K$. Cho $p$ là hình chiếu của $x$ lên $K$ (@thm:cvxs-projection), và $w = p - x \ne 0$. Theo @lem:cvxs-cone-projection, $\langle w, p \rangle = 0$ và $\langle w, z \rangle \ge 0$ với mọi $z \in K$, nên $w \in K^*$. Giả thiết cho $\langle T p, w \rangle \ge 0$. Với $x = p - w$,
$$ 0 \le \langle v, w \rangle = s \langle p, w \rangle - s \lVert w \rVert^2 - \langle T p, w \rangle + \langle T w, w \rangle \le - (s - \lVert T \rVert) \lVert w \rVert^2 < 0 , $$
mâu thuẫn. Vậy $x \in K$.

Bây giờ cố định $t > 0$, đặt $A = t T$ và $\alpha = \lVert A \rVert$, và cho $n > 2 \alpha$. Đặt $B = A/n$, $P = (I - B)^{-1}$ và $Q = e^{B}$. Vì $P = \frac{n}{t} (\frac{n}{t} I - T)^{-1}$ và $\frac{n}{t} > \lVert T \rVert$, bước thứ nhất cho $P K \subseteq K$, nên $P^n K \subseteq K$. Ta chứng minh $P^n \to e^A$.

- Từ $\lVert (I - B) z \rVert \ge (1 - \lVert B \rVert) \lVert z \rVert$ ta được $\lVert P \rVert \le 1/(1 - \alpha/n) \le 2$. Chuỗi lũy thừa cho $\lVert Q \rVert \le e^{\alpha/n}$.
- Chuỗi lũy thừa cho $I - (I - B) Q = \sum_{k \ge 2} \frac{k - 1}{k!} B^k$. Vì $\frac{k - 1}{k!} \le \frac{1}{2 (k - 2)!}$, chuẩn của nó không vượt quá $\frac12 (\alpha/n)^2 e^{1/2} \le (\alpha/n)^2$. Vậy $\lVert P - Q \rVert = \lVert P (I - (I - B) Q) \rVert \le 2 \alpha^2/n^2$.
- $1 - r \ge e^{-2 r}$ với $0 \le r \le \frac12$, vì $\log(1 - r)$ lõm và bất đẳng thức đúng tại cả hai đầu mút. Vậy $\lVert P \rVert^{n-1}$ và $\lVert Q \rVert^{n-1}$ đều không vượt quá $e^{2 \alpha}$.

Từ $P^n - Q^n = \sum_{k=0}^{n-1} P^k (P - Q) Q^{n-1-k}$ ta được $\lVert P^n - Q^n \rVert \le n e^{2 \alpha} \cdot 2 \alpha^2/n^2 \to 0$. Vì $B$ giao hoán với chính nó, $Q^n = e^{n B} = e^{A}$ (@pit:dyn-exp-sum). Do đó $P^n z \to e^{A} z$ với $z \in K$, và $e^{A} z \in K$ vì $K$ đóng.
:::

::: theorem thm:cprg-cone-of-squares (Nón các bình phương) {lean="none: Mathlib không có các đại số Jordan Euclid"}
Cho $J$ là một đại số Jordan Euclid với nón các bình phương $K$.

1. $K$ là tập các $x$ có mọi trị riêng đều $\ge 0$, và $K^* = K$. Vậy $K$ là một nón lồi đóng.
2. $K$ là nón chính thường, và $\operatorname{int} K$ là tập các $x$ có mọi trị riêng đều $> 0$.
3. Mỗi $e^{L(a)}$, $a \in J$, thuộc $\operatorname{Aut}(K)$, và $\operatorname{Aut}(K)$ tác động bắc cầu trên $\operatorname{int} K$.

Vậy $K$ là một nón đối xứng.
:::

::: proof
1. Nếu $x = \sum_j \lambda_j c_j$ với mọi $\lambda_j \ge 0$, thì $x = (\sum_j \sqrt{\lambda_j} c_j)^2$, vì $c_i \circ c_j = \delta_{ij} c_j$. Ngược lại, cho $x = z^2$ với $z = \sum_j \nu_j d_j$. Khi đó $x = \sum_j \nu_j^2 d_j$. Cộng các $d_j$ có cùng $\nu_j^2$; các tổng này lại lập thành một hệ đầy đủ. Theo tính duy nhất trong @thm:cprg-jordan-spectral, các trị riêng của $x$ nằm trong số các $\nu_j^2 \ge 0$. @lem:cprg-squares cho $K \subseteq K^*$. Nếu $y = \sum_j \lambda_j c_j \in K^*$, thì $0 \le \langle y, c_j \rangle = \lambda_j \lVert c_j \rVert^2$, vì $c_j = c_j^2 \in K$. Vậy $y \in K$. Một nón đối ngẫu thì đóng và lồi.
2. Nếu $x$ và $-x$ đều thuộc $K = K^*$, thì $\langle x, -x \rangle \ge 0$, nên $x = 0$. Cho $h = \sum_j \lambda_j c_j$. Khi đó $L(h) c_j = \lambda_j c_j$, nên $\lvert \lambda_j \rvert \le \lVert L(h) \rVert$. Nếu $\lVert L(h) \rVert < 1$, thì $e + h = \sum_j (1 + \lambda_j) c_j$ có các trị riêng dương. Vậy $e \in \operatorname{int} K$, và $K$ là nón chính thường. Cho $x = \sum_j \lambda_j c_j \in K$ có $\lambda_j = 0$. Với $\varepsilon > 0$, các hệ số của $x - \varepsilon c_j = \sum_{i \ne j} \lambda_i c_i - \varepsilon c_j$ phân biệt. Vậy $x - \varepsilon c_j$ có trị riêng $-\varepsilon$, nó nằm ngoài $K$, và $x \notin \operatorname{int} K$. Chiều ngược lại suy ra từ phần 3.
3. Cho $x, y \in K$ với $\langle x, y \rangle = 0$, và $y = \sum_j \lambda_j c_j$ với $\lambda_j \ge 0$. Các số hạng của $0 = \sum_j \lambda_j \langle x, c_j \rangle$ đều $\ge 0$. Vậy $\langle x, c_j \rangle = 0$ khi $\lambda_j > 0$, và khi đó $x \circ c_j = 0$ theo @lem:cprg-squares. Do đó $x \circ y = 0$. Với $a \in J$, điều này cho $\langle a \circ x, y \rangle = \langle a, x \circ y \rangle = 0$. Vậy $T = L(a)$ thỏa mãn giả thiết của @lem:cprg-cross-positive, và $e^{L(a)} K \subseteq K$. Điều tương tự đúng với $-a$, và $e^{L(-a)}$ là nghịch đảo của $e^{L(a)}$ (@pit:dyn-exp-sum). Vậy $e^{L(a)} \in \operatorname{Aut}(K)$.

Với $a = \sum_j \nu_j c_j$, ta có $L(a)^n e = a^n = \sum_j \nu_j^n c_j$, nên $e^{L(a)} e = \sum_j e^{\nu_j} c_j$. Cho $x = \sum_j \lambda_j c_j$ với mọi $\lambda_j > 0$, và đặt $\log x = \sum_j (\log \lambda_j) c_j$. Khi đó $g_x = e^{L(\log x)}$ biến $e$ thành $x$. Vì $e \in \operatorname{int} K$, ta cũng có $x \in \operatorname{int} K$, và điều này hoàn tất phần 2. Với $x, y \in \operatorname{int} K$, ánh xạ $g_y g_x^{-1} \in \operatorname{Aut}(K)$ biến $x$ thành $y$.
:::

Với $x = (3, 4, 6)$ trong nhân tử spin, ánh xạ $e^{L(a)}$ với $a = (\log 11) c_+$ biến $e = (0, 0, 1)$ thành $11 c_+ + c_- = x$.

## Phân loại

Tích của các nón đối xứng là nón đối xứng, với tổng của các tích trong. Các đại số khác nhau có thể cho cùng một nón, sai khác một song ánh tuyến tính. Chẳng hạn, $\begin{pmatrix} a & b \\ b & c \end{pmatrix} \mapsto (\frac{a - c}{2}, b, \frac{a + c}{2})$ biến $\mathbb{S}^2_+$ lên $\mathbb{L}^3$. Thật vậy, $X \succeq 0$ nghĩa là $a + c \ge 0$ và $a c - b^2 \ge 0$, và $a c = (\frac{a + c}{2})^2 - (\frac{a - c}{2})^2$. Một nón lồi là *bất khả quy* khi nó không phải là tổng trực tiếp của hai nón lồi không tầm thường. Xét hai nón đối xứng là nón các bình phương của hai đại số Jordan Euclid. Chúng là *đẳng cấu Jordan* khi có một ánh xạ tuyến tính khả nghịch giữ nguyên phép nhân Jordan biến đại số này, và do đó nón này, lên đại số kia.

::: theorem thm:cprg-classification (Phân loại các nón đối xứng) {lean="none: Mathlib không có các nón đối xứng"}
Mọi nón đối xứng đều là tổng trực tiếp trực giao duy nhất (sai khác thứ tự) của các nón đối xứng bất khả quy không tầm thường. Mọi nón đối xứng bất khả quy không tầm thường đều đẳng cấu Jordan với một thành viên của một trong năm họ:

1. các nón Lorentz $\mathbb{L}^m$ với $m = 1$ và $m \ge 3$;
2. các nón các ma trận đối xứng thực cỡ $n \times n$ nửa xác định dương, $n \ge 3$;
3. các nón các ma trận Hermite phức cỡ $n \times n$ nửa xác định dương, $n \ge 3$;
4. các nón các ma trận Hermite quaternion cỡ $n \times n$ nửa xác định dương, $n \ge 3$;
5. nón các bình phương của đại số Albert gồm các ma trận Hermite octonion cỡ $3 \times 3$.
:::

Định lý này được phát biểu theo [@orlitzkybarbarino2025, Theorem 1], tài liệu này phát biểu lại Chương V và Mệnh đề III.4.5 của [@farautkoranyi1994], và không được chứng minh ở đây. Trường hợp $\mathbb{L}^2$ bị loại ra vì sau một phép quay $\mathbb{L}^2$ là $\mathbb{R}^2_+$, một tích. Với $n = 1$, mỗi nón ma trận là $\mathbb{R}_+ = \mathbb{L}^1$, và $\mathbb{S}^2_+$ là $\mathbb{L}^3$, như đã chỉ ra ở trên. Cùng tài liệu đó phát biểu rằng mọi nón đối xứng đều là nón các bình phương của một đại số Jordan Euclid, nên @thm:cprg-cone-of-squares có một chiều đảo.

::: check chk:cprg-symmetric
(a) Trong nhân tử spin trên $\mathbb{R}^2 \times \mathbb{R}$, tìm các trị riêng và các phần tử lũy đẳng $c_\pm$ của $x = (0, 5, 3)$. Điểm $x$ có thuộc $\mathbb{L}^3$ không? (b) Trong $\mathbb{S}^2$, tìm phân tích phổ @eq:cprg-jordan-spectral của $X = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. (c) Cho $a_1, a_2, a_3 \in \mathbb{R}^3$ độc lập tuyến tính. Vì sao nón trên một tam giác, $\{ s_1 a_1 + s_2 a_2 + s_3 a_3 : s_1, s_2, s_3 \ge 0 \}$, là thuần nhất?
:::

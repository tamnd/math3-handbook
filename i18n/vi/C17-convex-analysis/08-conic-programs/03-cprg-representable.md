---
title: "Những tập nào viết được"
source: content/C17-convex-analysis/08-conic-programs/03-cprg-representable.md
source_hash: "de2b4c3b"
translator: agent
reviewed_by: ""
---

Một quy hoạch nón có hàm mục tiêu tuyến tính và một nón. Thoạt nhìn, nhiều bài toán lồi không có thứ nào trong hai thứ đó, nhưng các biến phụ có thể đưa chúng về dạng này. Chẳng hạn, $x^2 \le t$ khi và chỉ khi $\lVert (2 x, t - 1) \rVert \le t + 1$ (@exr:cprg-abs-square), vì $(t + 1)^2 - (t - 1)^2 = 4 t$. Vậy trên đồ thị của $x^2$ là nghịch ảnh của $\mathbb{L}^3$ qua một ánh xạ afin.

## Các tập biểu diễn được

Một *họ* $\mathfrak{F}$ là một tập các nón lồi đóng chứa $\mathbb{R}_+$ và đóng với phép lấy tích hữu hạn. Các tích của những bản sao của $\mathbb{R}_+$ lập thành họ của các quy hoạch tuyến tính. Các tích của những bản sao của $\mathbb{R}_+$ và của các nón Lorentz $\mathbb{L}^{m}$ lập thành họ của các quy hoạch nón bậc hai. Các tích của những bản sao của $\mathbb{S}^m_+$ lập thành họ nửa xác định, vì $\mathbb{R}_+ = \mathbb{S}^1_+$. Ở đây một cơ sở trực chuẩn đối với tích vết đồng nhất $\mathbb{S}^m$ với $\mathbb{R}^{m (m + 1)/2}$, nên các nón đối ngẫu tương ứng với nhau. Thêm $K_{\exp}$ hoặc các nón $K_\alpha$ ta được những họ khác.

::: definition def:cprg-representable (Tập biểu diễn được) {lean="none: Mathlib không có các quy hoạch nón"}
Cho $\mathfrak{F}$ là một họ. Một tập $S \subseteq \mathbb{R}^n$ là *$\mathfrak{F}$-biểu diễn được* khi có một nón $K \in \mathfrak{F}$ trong một không gian $\mathbb{R}^N$ nào đó, các ma trận $A$ và $B$, và $c \in \mathbb{R}^N$ sao cho
$$ S = \{ x \in \mathbb{R}^n : A x + B u + c \in K \text{ với một } u \in \mathbb{R}^p \} . $$ {#eq:cprg-representation}
Bộ dữ liệu $(K, A, B, c)$ là một **biểu diễn nón** của $S$. Một hàm $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ là $\mathfrak{F}$-biểu diễn được khi [[epigraph|trên đồ thị]] của nó $\mathfrak{F}$-biểu diễn được.
:::

Để cực tiểu hóa $\langle q, x \rangle$ trên $S$, ta cực tiểu hóa trên các cặp $(x, u)$ với $A x + B u + c \in K$. Vì $K = (K^*)^*$, đây là quy hoạch thứ hai của @eq:cprg-pair với $K$ ở chỗ của $K^*$, sai khác dấu của hàm mục tiêu. Để cực tiểu hóa một hàm biểu diễn được $f$ trên $S$, ta cực tiểu hóa $t$ trên các cặp $(x, t)$ với $x \in S$ và $(x, t)$ thuộc trên đồ thị.

Một tập biểu diễn được không nhất thiết đóng, kể cả khi $K$ đóng. Cho $S$ là tập các $x \in \mathbb{R}$ sao cho $\lVert (2, x - u) \rVert \le x + u$ với một $u$ nào đó. Như với $x^2 \le t$, điều kiện này nói rằng $4 \le 4 x u$ và $x + u \ge 0$, nên $x > 0$ và $u \ge 1/x$. Do đó $S = (0, \infty)$. Vậy một hàm biểu diễn được không nhất thiết nửa liên tục dưới. Ở đây $S$ là bóng của một tập đóng, tức là ảnh của tập đó qua một phép chiếu, và infimum của một hàm mục tiêu tuyến tính có thể không đạt được: $\inf_S x = 0$.

::: proposition prop:cprg-calculus (Các quy tắc cho tập biểu diễn được) {lean="none: Mathlib không có các quy hoạch nón"}
Cho $\mathfrak{F}$ là một họ, và cho $S, T$ là các tập $\mathfrak{F}$-biểu diễn được.

1. $S \cap T$, $S \times T$ và $S + T$ là $\mathfrak{F}$-biểu diễn được.
2. Với một ma trận $M$ và một vectơ $a$, ảnh $\{ M x + a : x \in S \}$ và nghịch ảnh $\{ z : M z + a \in S \}$ là $\mathfrak{F}$-biểu diễn được.
3. Giả sử với mỗi nón $K$, họ $\mathfrak{F}$ chứa một nón $L K^*$ với $L$ là một song ánh tuyến tính. Giả sử $S$ có biểu diễn @eq:cprg-representation với một điểm $(\bar x, \bar u)$ sao cho $A \bar x + B \bar u + c \in \operatorname{int} K$. Khi đó tập cực của $S$ (@def:csep-polar) là
$$ S^\circ = \{ y : A^{\mathsf T} \lambda = -y , \ B^{\mathsf T} \lambda = 0 , \ \langle c, \lambda \rangle \le 1 \text{ với một } \lambda \in K^* \} , $$ {#eq:cprg-polar}
và nó $\mathfrak{F}$-biểu diễn được.
:::

::: proof
Một phương trình $v = 0$ là điều kiện $(v, -v) \in \mathbb{R}_+^{2m}$, và $\mathbb{R}_+^{2m} \in \mathfrak{F}$. Cho $S$ có dữ liệu $(K, A, B, c)$ với biến $u$, và $T$ có dữ liệu $(K', A', B', c')$ với biến $u'$.

Phần 1. $x \in S \cap T$ nghĩa là $(A x + B u + c, A' x + B' u' + c') \in K \times K'$ với một $(u, u')$ nào đó. Một điểm $(x, x')$ nằm trong $S \times T$ khi $(A x + B u + c, A' x' + B' u' + c') \in K \times K'$. Một điểm $z$ nằm trong $S + T$ khi có $x, x', u, u'$ với $z - x - x' = 0$, $A x + B u + c \in K$ và $A' x' + B' u' + c' \in K'$; ở đây $(x, x', u, u')$ là biến phụ mới.

Phần 2. $z$ nằm trong ảnh khi $z - M x - a = 0$ và $A x + B u + c \in K$ với một $(x, u)$ nào đó. Nghịch ảnh có dữ liệu $(K, A M, B, A a + c)$.

Phần 3. Cho $\lambda \in K^*$ thỏa mãn ba điều kiện với $y$, và cho $x \in S$ với biến phụ $u$. Khi đó
$$ \langle x, y \rangle = -\langle A x, \lambda \rangle = \langle c, \lambda \rangle - \langle A x + B u + c, \lambda \rangle \le \langle c, \lambda \rangle \le 1 , $$
vì $\langle B u, \lambda \rangle = \langle u, B^{\mathsf T} \lambda \rangle = 0$. Vậy $y \in S^\circ$.

Ngược lại, cho $y \in S^\circ$. Tập afin $C_1 = \{ (A x + B u + c, \langle x, y \rangle) \}$ của $\mathbb{R}^N \times \mathbb{R}$ và tập lồi $C_2 = \operatorname{int} K \times (1, \infty)$ rời nhau: nếu $A x + B u + c \in K$, thì $x \in S$ và $\langle x, y \rangle \le 1$. Theo @prop:cvxs-disjoint-separation, có $(\mu, \sigma) \ne 0$ với
$$ \langle \mu, A x + B u + c \rangle + \sigma \langle x, y \rangle \le \langle \mu, k \rangle + \sigma r \quad \text{với mọi } x, u , \ k \in \operatorname{int} K , \ r > 1 . $$
Vế trái là hàm afin theo $(x, u)$ và bị chặn trên, nên phần tuyến tính của nó bằng $0$: $A^{\mathsf T} \mu + \sigma y = 0$ và $B^{\mathsf T} \mu = 0$. Vế phải bị chặn dưới khi $k$ chạy trong nón $\operatorname{int} K$ và khi $r \to \infty$, nên $\mu \in K^*$, vì $\operatorname{int} K$ trù mật trong $K$, và $\sigma \ge 0$. Cho $k \to 0$ và $r \to 1$: khi đó $\langle \mu, c \rangle \le \sigma$.

Giả sử $\sigma = 0$. Khi đó $\mu \ne 0$, và điểm ngặt $\bar k = A \bar x + B \bar u + c$ cho $\langle \mu, \bar k \rangle = \langle \mu, c \rangle \le 0$. Nhưng $\bar k - \delta \mu \in K$ với một $\delta > 0$ nhỏ, nên $\langle \mu, \bar k \rangle \ge \delta \lVert \mu \rVert^2 > 0$. Điều này không thể xảy ra. Vậy $\sigma > 0$, và $\lambda = \mu / \sigma$ thỏa mãn các điều kiện của @eq:cprg-polar.

Cuối cùng, $\lambda \in K^*$ nghĩa là $L^{-1} \lambda' \in K^*$ với $\lambda' = L \lambda \in L K^*$. Vậy @eq:cprg-polar là một biểu diễn với nón $L K^* \times \mathbb{R}_+^{2(n + p) + 1}$, biến $\lambda'$ và các phương trình tuyến tính.
:::

## Các nón Lorentz cho ta những gì

Trường hợp đầu tiên mở rộng được. Với $z \in \mathbb{R}^n$ và $u, v \in \mathbb{R}$,
$$ \lVert z \rVert^2 \le u v , \ u \ge 0 , \ v \ge 0 \iff \lVert (2 z, u - v) \rVert \le u + v , $$ {#eq:cprg-hyperbolic}
vì $(u + v)^2 - (u - v)^2 = 4 u v$, và $u v \ge 0$ cùng với $u + v \ge 0$ buộc $u, v \ge 0$. Cho $F$ là một ma trận cỡ $m \times n$. Với $z = F x$, $u = t - q^{\mathsf T} x$ và $v = 1$, tập các $(x, t)$ với $x^{\mathsf T} F^{\mathsf T} F x + q^{\mathsf T} x \le t$ là một nghịch ảnh của $\mathbb{L}^{m+2}$. Mỗi $Q \succeq 0$ có dạng $F^{\mathsf T} F$, nên mọi bất đẳng thức bậc hai lồi đều biểu diễn được bằng nón bậc hai.

Tích của hai biến cho ta trung bình nhân. Với $x \in \mathbb{R}^4_+$ và $t \in \mathbb{R}$,
$$ t \le (x_1 x_2 x_3 x_4)^{1/4} \iff \text{có } w_1, w_2, s \ge 0 \text{ với } w_1^2 \le x_1 x_2 , \ w_2^2 \le x_3 x_4 , \ s^2 \le w_1 w_2 , \ t \le s . $$
Nếu vế phải đúng, thì $s \le (w_1 w_2)^{1/2} \le (x_1 x_2 x_3 x_4)^{1/4}$. Ngược lại, lấy $w_1 = (x_1 x_2)^{1/2}$, $w_2 = (x_3 x_4)^{1/2}$ và $s = (w_1 w_2)^{1/2}$. Theo @eq:cprg-hyperbolic, mỗi tích trong ba tích là một nón $\mathbb{L}^3$. Với $x = (1, 4, 2, 8)$ ta được $w_1 = 2$, $w_2 = 4$ và $s = 2 \sqrt2 = 64^{1/4}$.

Khi $n$ không là lũy thừa của $2$, hãy điền $s$ vào các chỗ còn thiếu. Với $n = 3$ và $s > 0$, điều kiện $s \le (x_1 x_2 x_3 s)^{1/4}$ nghĩa là $s^4 \le x_1 x_2 x_3 s$, tức là $s^3 \le x_1 x_2 x_3$. Với $s = 0$ cả hai điều kiện đều đúng. Vậy $t \le (x_1 x_2 x_3)^{1/3}$ khi và chỉ khi $t \le s$ với một $s \ge 0$ nào đó thỏa mãn $s \le (x_1 x_2 x_3 s)^{1/4}$, và cách viết này dùng ba nón. Tổng quát, với $2^k \ge n$, đặt $2^k - n$ bản sao của $s$ vào các chỗ trống. Khi đó cây các tích có $2^k - 1$ nón $\mathbb{L}^3$.

Từ đó suy ra các lũy thừa hữu tỉ. Với các số nguyên $0 < p < q$, điều kiện $\lvert z \rvert \le x^{p/q} y^{1 - p/q}$ nói rằng $\lvert z \rvert$ không vượt quá trung bình nhân của $p$ bản sao của $x$ và $q - p$ bản sao của $y$. Vậy $K_{p/q}$ biểu diễn được bằng nón bậc hai. Với $r = q/p > 1$ ta có $\lvert x \rvert^r \le t$ khi và chỉ khi $t \ge 0$ và $\lvert x \rvert \le t^{p/q}$, tức là $(t, 1, x) \in K_{p/q}$.

## Các nón nửa xác định cho ta những gì

Viết $\lambda_1(X) \ge \dots \ge \lambda_n(X)$ cho các [[eigenvalue|trị riêng]] của $X \in \mathbb{S}^n$, và $s_k(X) = \lambda_1(X) + \dots + \lambda_k(X)$. Ta dùng phần bù Schur: với $C \succ 0$,
$$ \begin{pmatrix} P & B \\ B^{\mathsf T} & C \end{pmatrix} \succeq 0 \iff P - B C^{-1} B^{\mathsf T} \succeq 0 . $$ {#eq:cprg-schur}
Để thấy điều này, nhân bên trái ma trận khối với $\begin{pmatrix} I & -B C^{-1} \\ 0 & I \end{pmatrix}$ và nhân bên phải với ma trận chuyển vị của nó. Tích là $\operatorname{diag}(P - B C^{-1} B^{\mathsf T}, C)$, và phép biến đổi tương đẳng bởi một ma trận khả nghịch giữ nguyên tính $\succeq 0$. Ta cũng dùng điều sau: nếu $M \succeq 0$ và $M_{ii} = 0$, thì hàng $i$ của $M$ bằng $0$, vì $M_{ii} M_{jj} \ge M_{ij}^2$.

::: proposition prop:cprg-eigenvalue-sums (Các hàm phổ từ nón nửa xác định) {lean="none: Mathlib không có các biểu diễn nón"}
Cho $X \in \mathbb{S}^n$ và $t \in \mathbb{R}$.

1. $\lambda_1(X) \le t$ khi và chỉ khi $t I - X \succeq 0$.
2. Với $1 \le k \le n$,
$$ s_k(X) = \min \{ k s + \operatorname{tr} Z : s \in \mathbb{R} , \ Z \in \mathbb{S}^n , \ Z \succeq 0 , \ Z - X + s I \succeq 0 \} . $$ {#eq:cprg-sk}
3. Với một ma trận thực $Y$ cỡ $m \times n$, giá trị kỳ dị lớn nhất thỏa mãn $\sigma_1(Y) \le t$ khi và chỉ khi $\begin{pmatrix} t I_m & Y \\ Y^{\mathsf T} & t I_n \end{pmatrix} \succeq 0$.
4. Cho $X \succeq 0$. Khi đó $t \le (\det X)^{1/n}$ khi và chỉ khi có một ma trận tam giác dưới $\Delta$ với
$$ \begin{pmatrix} X & \Delta \\ \Delta^{\mathsf T} & \operatorname{Diag} \Delta \end{pmatrix} \succeq 0 \quad \text{và} \quad t \le (\Delta_{11} \Delta_{22} \cdots \Delta_{nn})^{1/n} , $$ {#eq:cprg-det}
trong đó $\operatorname{Diag} \Delta$ là ma trận đường chéo có cùng đường chéo với $\Delta$.
:::

::: proof
Phần 1. Các trị riêng của $t I - X$ là $t - \lambda_i(X)$.

Phần 2. Cho $Z \succeq 0$ và $Z - X + s I \succeq 0$. Cho $v_1, \dots, v_k$ là các vectơ riêng trực chuẩn ứng với $\lambda_1(X), \dots, \lambda_k(X)$, và $V = (v_1, \dots, v_k)$. Khi đó $\operatorname{tr}(V^{\mathsf T} X V) = s_k(X)$, và
$$ s_k(X) \le \operatorname{tr}(V^{\mathsf T} (Z + s I) V) = k s + \operatorname{tr}(Z V V^{\mathsf T}) \le k s + \operatorname{tr} Z . $$
Bước cuối đúng vì $\Pi = I - V V^{\mathsf T}$ là một phép chiếu trực giao, nên $\operatorname{tr}(Z \Pi) = \operatorname{tr}(\Pi Z \Pi) \ge 0$. Để có dấu bằng, viết $X = \sum_i \lambda_i v_i v_i^{\mathsf T}$ với một cơ sở trực chuẩn gồm các vectơ riêng (@thm:spectral-real), trong đó $\lambda_i = \lambda_i(X)$. Đặt $s = \lambda_k$ và $Z = \sum_i (\lambda_i - \lambda_k)_+ v_i v_i^{\mathsf T} \succeq 0$. Ma trận $Z - X + s I$ có các trị riêng $(\lambda_i - \lambda_k)_+ - (\lambda_i - \lambda_k) \ge 0$, và $k s + \operatorname{tr} Z = k \lambda_k + \sum_{i \le k} (\lambda_i - \lambda_k) = s_k(X)$.

Phần 3. Gọi ma trận khối là $M$. Nếu $t > 0$, thì theo @eq:cprg-schur, $M \succeq 0$ khi và chỉ khi $t I_m - Y Y^{\mathsf T} / t \succeq 0$, tức là $\lambda_1(Y Y^{\mathsf T}) \le t^2$, và $\lambda_1(Y Y^{\mathsf T}) = \sigma_1(Y)^2$. Nếu $t = 0$, thì $M \succeq 0$ buộc $Y = 0$ vì đường chéo bằng không. Nếu $t < 0$, thì $M \not\succeq 0$.

Phần 4. Cho $\Delta$ thỏa mãn @eq:cprg-det. Khối $\operatorname{Diag} \Delta$ là $\succeq 0$, nên $\Delta_{ii} \ge 0$. Nếu có một $\Delta_{ii} = 0$, thì $t \le 0 \le (\det X)^{1/n}$. Trong trường hợp còn lại $D = \operatorname{Diag} \Delta \succ 0$, và @eq:cprg-schur cho $X \succeq Q = \Delta D^{-1} \Delta^{\mathsf T}$. Ở đây $Q \succ 0$ và $\det Q = (\prod_i \Delta_{ii})^2 / \prod_i \Delta_{ii} = \prod_i \Delta_{ii}$. Với căn bậc hai của @thm:spec-square-root, ma trận $Q^{-1/2} X Q^{-1/2} \succeq I$ có mọi trị riêng $\ge 1$, nên $\det X \ge \det Q$. Do đó $(\det X)^{1/n} \ge (\prod_i \Delta_{ii})^{1/n} \ge t$.

Ngược lại, cho $t \le (\det X)^{1/n}$. Nếu $X$ suy biến, thì $t \le 0$, và $\Delta = 0$ thỏa mãn. Nếu $X \succ 0$, lấy [[cholesky-factorization|phân tích Cholesky]] $X = L L^{\mathsf T}$ với $L$ tam giác dưới và $L_{ii} > 0$ (@thm:cholesky). Đặt $\Delta = L \operatorname{Diag} L$. Nó là ma trận tam giác dưới với $\Delta_{ii} = L_{ii}^2$, nên $D = (\operatorname{Diag} L)^2$ và $\Delta D^{-1} \Delta^{\mathsf T} = L L^{\mathsf T} = X$. Theo @eq:cprg-schur, ma trận khối là $\succeq 0$, và $\prod_i \Delta_{ii} = (\det L)^2 = \det X$.
:::

Vậy trên đồ thị của $\lambda_1$, $s_k$ và $\sigma_1$ biểu diễn được bằng nón nửa xác định, với $Z$ và $s$ là các biến phụ cho $s_k$. Phần 3 với $m = 1$ cho $\lVert y \rVert \le t$, nên mỗi $\mathbb{L}^{n+1}$ biểu diễn được bằng nón nửa xác định, và dưới đồ thị của mỗi trung bình nhân cũng vậy. Với phần 4, dưới đồ thị của $\det^{1/n}$ trên $\mathbb{S}^n_+$ biểu diễn được bằng nón nửa xác định, với $\Delta$ và các biến của trung bình nhân là các biến phụ.

Phần 4 cần dạng tam giác. Lấy ma trận đầy $\Delta = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, nên $\operatorname{Diag} \Delta = I$, và $X = \Delta \Delta^{\mathsf T} = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}$. Theo @eq:cprg-schur, ma trận khối là $\succeq 0$, và $\Delta_{11} \Delta_{22} = 1$, nhưng $\det X = 0$.

## Nón mũ cho ta những gì

Định nghĩa của $K_{\exp}$ làm cho các biểu diễn sau trở nên ngắn gọn. Với $x \ge 0$ và $t \in \mathbb{R}$, điều kiện $(t, x, 1) \in K_{\exp}$ nghĩa là $x e^{t/x} \le 1$, tức là $t \le -x \log x$, nếu $x > 0$, và nghĩa là $t \le 0$ nếu $x = 0$. Vậy hàm entropy $-x \log x$, với quy ước $0 \log 0 = 0$, có dưới đồ thị biểu diễn được. Với $x \in \mathbb{R}^n$,
$$ \log \sum_{i=1}^n e^{x_i} \le t \iff \text{có } u \in \mathbb{R}^n \text{ với } \sum_i u_i \le 1 \text{ và } (x_i - t, 1, u_i) \in K_{\exp} \text{ với mỗi } i , $$
vì $(x_i - t, 1, u_i) \in K_{\exp}$ nghĩa là $e^{x_i - t} \le u_i$. Với $X \succ 0$, chứng minh của phần 4 cho thấy $\log \det X$ là giá trị lớn nhất của $\sum_i \log \Delta_{ii}$ trên các ma trận tam giác dưới $\Delta$ thỏa mãn bất đẳng thức ma trận của @eq:cprg-det. Vậy $t \le \log \det X$ khi và chỉ khi có một $\Delta$ như vậy và các số $t_1, \dots, t_n$ với $t \le \sum_i t_i$ và $(t_i, 1, \Delta_{ii}) \in K_{\exp}$. Cách viết này dùng họ các tích của những nón nửa xác định và những bản sao của $K_{\exp}$.

::: check chk:cprg-representable
(a) Viết tập các $(x, t) \in \mathbb{R}^2$ với $x \ge 0$ và $t \le \sqrt x$ bằng một nón $\mathbb{L}^3$, một bất đẳng thức tuyến tính và một biến phụ. (b) Cho $S = \{ x \in \mathbb{R} : (x, 1) \in \mathbb{L}^2 \}$. Tính $S^\circ$ bằng @eq:cprg-polar, và so sánh với $S$. (c) Tìm $s$ và $Z$ cho giá trị nhỏ nhất trong @eq:cprg-sk với $k = 1$.
:::

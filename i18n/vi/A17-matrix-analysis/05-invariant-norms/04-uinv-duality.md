---
title: Vết và tính đối ngẫu
source: content/A17-matrix-analysis/05-invariant-norms/04-uinv-duality.md
source_hash: "18d5a425"
translator: agent
reviewed_by: ""
---

Trong mục này ta chặn $|\operatorname{tr} AB|$ bằng các giá trị kỳ dị và tìm chuẩn đối ngẫu của mỗi chuẩn bất biến unita. Vết của một tích ghép cặp hai ma trận, như tích trong ghép cặp hai vectơ. Công cụ thứ nhất là một phép lấy tổng từng phần.

::: lemma lem:uinv-abel (Phép lấy tổng từng phần) {lean="none: Mathlib có phép lấy tổng từng phần cho các tổng hữu hạn, nhưng không có bất đẳng thức này"}
Cho $a_1 \ge a_2 \ge \dots \ge a_n \ge 0$, và cho $u, v \in \mathbb{R}^n$ với $\sum_{i \le k} u_i \le \sum_{i \le k} v_i$ với $k = 1, \dots, n$. Khi đó $\sum_{i = 1}^n a_iu_i \le \sum_{i = 1}^n a_iv_i$.
:::

::: proof
Đặt $U_k = u_1 + \dots + u_k$ với $U_0 = 0$, và đặt $a_{n + 1} = 0$. Khi đó
$$ \sum_{i = 1}^n a_iu_i = \sum_{i = 1}^n a_i(U_i - U_{i - 1}) = \sum_{k = 1}^n (a_k - a_{k + 1})U_k . $$
Mỗi $a_k - a_{k + 1}$ là $\ge 0$. Vậy tổng không nhỏ đi khi ta thay mỗi $U_k$ bằng $V_k = v_1 + \dots + v_k$, một số không nhỏ hơn nó, và cùng đồng nhất thức đó cho $v$ cho khẳng định.
:::

::: theorem thm:uinv-trace (Bất đẳng thức vết von Neumann) {lean="none: Mathlib không có phân tích giá trị kỳ dị của một ma trận phức"}
Cho $A, B \in M_n$. Khi đó
$$ |\operatorname{tr} AB| \le \sum_{i = 1}^n \sigma_i(A)\sigma_i(B) . $$ {#eq:uinv-trace}
Vế phải là giá trị lớn nhất của $|\operatorname{tr} UAVB|$ trên mọi ma trận unita $U, V \in M_n$, và giá trị lớn nhất này đạt được.
:::

::: proof
Theo @cor:spec-svd, ta có thể viết $A = U_1\Sigma_AV_1^*$ và $B = U_2\Sigma_BV_2^*$ với $U_1, V_1, U_2, V_2$ unita và $\Sigma_A = \operatorname{diag}(\sigma(A))$, $\Sigma_B = \operatorname{diag}(\sigma(B))$. Vì $\operatorname{tr} XY = \operatorname{tr} YX$,
$$ \operatorname{tr} AB = \operatorname{tr}(\Sigma_A V_1^*BU_1) = \sum_{i = 1}^n \sigma_i(A) c_{ii} , \qquad C = V_1^*BU_1 . $$
Vậy $|\operatorname{tr} AB| \le \sum_i \sigma_i(A)|c_{ii}|$. Ma trận $C$ có cùng các giá trị kỳ dị như $B$. Theo @prop:shor-singular-diagonal và @eq:majz-max-form,
$$ \sum_{i \le k} |c_{ii}| \le S_k(|c_{11}|, \dots, |c_{nn}|) \le \sum_{i \le k} \sigma_i(B) \qquad (k = 1, \dots, n) . $$
Bây giờ @lem:uinv-abel với $a = \sigma(A)$, $u_i = |c_{ii}|$ và $v = \sigma(B)$ cho @eq:uinv-trace.

Với $U$ và $V$ unita ta có $\sigma(UAV) = \sigma(A)$, nên @eq:uinv-trace cho $|\operatorname{tr} UAVB| \le \sum_i \sigma_i(A)\sigma_i(B)$. Lấy $U = V_2U_1^*$ và $V = V_1U_2^*$. Khi đó
$$ UAVB = V_2U_1^*U_1\Sigma_AV_1^*V_1U_2^*U_2\Sigma_BV_2^* = V_2\Sigma_A\Sigma_BV_2^* , $$
và vết của ma trận này là $\sum_i \sigma_i(A)\sigma_i(B)$.
:::

Ta gọi @eq:uinv-trace là **bất đẳng thức vết von Neumann**. Với $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $B = A$, vế trái là $0$ và vế phải là $1$, nên bất đẳng thức có thể là chặt.

Bây giờ đến tính đối ngẫu. Với một chuẩn $N$ trên $M_n$, chuẩn đối ngẫu của nó là $N'(B) = \max\{|\operatorname{tr} A^*B| : N(A) \le 1\}$. Đó là chuẩn đối ngẫu đối với tích trong $\operatorname{tr} A^*B$, tích này tuyến tính theo $B$. Giá trị lớn nhất tồn tại, vì hình cầu đơn vị của $N$ đóng và bị chặn. Với các danh sách, ta dựng theo cùng cách đó.

::: definition def:uinv-dual-gauge (Hàm cỡ đối ngẫu) {lean="none: Mathlib có các chuẩn đối ngẫu, nhưng không có lớp chuẩn này"}
Cho $\Phi$ là một hàm cỡ đối xứng trên $\mathbb{R}^n$. Khi đó **hàm cỡ đối ngẫu** của nó là
$$ \Phi'(y) = \max\Big\{ \sum_{i = 1}^n x_iy_i : x \in \mathbb{R}^n, \ \Phi(x) \le 1 \Big\} \qquad (y \in \mathbb{R}^n) . $$
:::

Giá trị lớn nhất tồn tại. Tập $\{\Phi \le 1\}$ đóng, vì $\Phi$ liên tục, và nó bị chặn theo @eq:uinv-gauge-bounds. Hàm $\Phi'$ lại là một hàm cỡ đối xứng. Thật vậy, $x = 0$ cho $\Phi'(y) \ge 0$, và với $y \ne 0$, điểm $x = y/\Phi(y)$ cho $\Phi'(y) \ge \sum_i y_i^2/\Phi(y) > 0$. Với một số thực $c$, thay $x$ bằng $(\operatorname{sgn} c)x$, điểm này có cùng giá trị của $\Phi$; điều này cho $\Phi'(cy) = |c|\Phi'(y)$. Giá trị lớn nhất của một tổng nhiều nhất bằng tổng các giá trị lớn nhất, nên $\Phi'(y + z) \le \Phi'(y) + \Phi'(z)$. Với một ma trận hoán vị $P$ ta có $\sum_i x_i(Py)_i = \sum_i (P^Tx)_iy_i$ và $\Phi(P^Tx) = \Phi(x)$, nên $\Phi'(Py) = \Phi'(y)$. Với các dấu, lập luận cũng như vậy. Cuối cùng, co giãn $x$ cho
$$ \sum_{i = 1}^n x_iy_i \le \Phi(x)\Phi'(y) \qquad (x, y \in \mathbb{R}^n) . $$ {#eq:uinv-dual-pair}
Theo @lem:uinv-holder-lists với $p$ và $q$ đổi chỗ cho nhau, $\Phi_p' = \Phi_q$ với các số mũ liên hợp $p$ và $q$.

::: theorem thm:uinv-duality (Các chuẩn đối ngẫu) {lean="none: Mathlib không có chuẩn bất biến unita"}
Cho $\Phi$ là một hàm cỡ đối xứng trên $\mathbb{R}^n$. Chuẩn đối ngẫu của $\lVert \cdot \rVert_\Phi$ là $\lVert \cdot \rVert_{\Phi'}$:
$$ \max\{ |\operatorname{tr} A^*B| : \lVert A \rVert_\Phi \le 1 \} = \lVert B \rVert_{\Phi'} \qquad (B \in M_n) . $$
Nói riêng $|\operatorname{tr} A^*B| \le \lVert A \rVert_\Phi \lVert B \rVert_{\Phi'}$ với mọi $A, B \in M_n$.
:::

::: proof
Cho $\lVert A \rVert_\Phi \le 1$. Theo @lem:wmin-jordan-wielandt, $\sigma(A^*) = \sigma(A)$. Vậy @eq:uinv-trace và @eq:uinv-dual-pair cho
$$ |\operatorname{tr} A^*B| \le \sum_i \sigma_i(A)\sigma_i(B) \le \Phi(\sigma(A))\Phi'(\sigma(B)) \le \lVert B \rVert_{\Phi'} . $$

Với chiều ngược lại, chọn $x$ với $\Phi(x) \le 1$ và $\sum_i x_i\sigma_i(B) = \Phi'(\sigma(B))$. Đặt $\tilde x = |x|^\downarrow$, nên $\Phi(\tilde x) = \Phi(x) \le 1$. Các tổng riêng của $|x|$ nhiều nhất bằng các tổng riêng của $\tilde x$, theo @eq:majz-max-form. Vậy @lem:uinv-abel với $a = \sigma(B)$ cho
$$ \sum_i x_i\sigma_i(B) \le \sum_i |x_i|\sigma_i(B) \le \sum_i \tilde x_i\sigma_i(B) \le \Phi'(\sigma(B)) . $$
Do đó $\sum_i \tilde x_i\sigma_i(B) = \Phi'(\sigma(B))$. Viết $B = U\operatorname{diag}(\sigma(B))V^*$ với $U$ và $V$ unita, và đặt $A = U\operatorname{diag}(\tilde x)V^*$. Danh sách $\tilde x$ giảm và có các phần tử $\ge 0$, nên $\sigma(A) = \tilde x$ và $\lVert A \rVert_\Phi \le 1$. Ngoài ra $A^*B = V\operatorname{diag}(\tilde x)\operatorname{diag}(\sigma(B))V^*$, và vết của ma trận này là $\sum_i \tilde x_i\sigma_i(B) = \lVert B \rVert_{\Phi'}$.
:::

Với các chuẩn Schatten, định lý cho bất đẳng thức Hölder.

::: corollary cor:uinv-holder (Bất đẳng thức Hölder cho các chuẩn Schatten) {lean="none: Mathlib không có chuẩn Schatten"}
Cho $1 \le p \le \infty$ với số mũ liên hợp $q$. Với $A, B \in M_n$,
$$ |\operatorname{tr} A^*B| \le \lVert A \rVert_p \lVert B \rVert_q \quad \text{và} \quad |\operatorname{tr} AB| \le \lVert A \rVert_p \lVert B \rVert_q . $$
Chuẩn đối ngẫu của $\lVert \cdot \rVert_p$ là $\lVert \cdot \rVert_q$.
:::

::: proof
Ta đã thấy rằng $\Phi_p' = \Phi_q$, nên @thm:uinv-duality cho bất đẳng thức thứ nhất và chuẩn đối ngẫu. Với bất đẳng thức thứ hai, áp dụng bất đẳng thức thứ nhất cho $A^*$ thay cho $A$, vì $\lVert A^* \rVert_p = \lVert A \rVert_p$ theo @lem:wmin-jordan-wielandt.
:::

Với $p = q = 2$, đây là bất đẳng thức của Cauchy và Schwarz cho tích trong $\operatorname{tr} A^*B$. Với $p = 1$, nó nói rằng $|\operatorname{tr} A^*B| \le \lVert A \rVert_1 \lVert B \rVert$, và chuẩn đối ngẫu của chuẩn vết là chuẩn toán tử.

::: example ex:uinv-ky-fan-dual (Đối ngẫu của một chuẩn Ky Fan)
Cho $1 \le k \le n$. Ta chỉ ra rằng $\Phi_{(k)}'(y) = \max(\Phi_\infty(y), \Phi_1(y)/k)$. Vậy chuẩn đối ngẫu của $\lVert \cdot \rVert_{(k)}$ là $\max(\lVert B \rVert, \lVert B \rVert_1/k)$. Gọi vế phải là $m$. Điểm $x = (\operatorname{sgn} y_j)e_j$ với $|y_j| = \Phi_\infty(y)$, và điểm $x$ với $x_i = (\operatorname{sgn} y_i)/k$, đều có $\Phi_{(k)}(x) = 1$. Chúng cho $\Phi_{(k)}'(y) \ge m$. Ngược lại, cho $\Phi_{(k)}(x) \le 1$. Đặt $a = |x|^\downarrow$ và $b = |y|^\downarrow$. Đánh số lại các chỉ số sao cho $|y|$ giảm. Khi đó các tổng riêng của $|x|$ nhiều nhất bằng các tổng riêng của $a$, và @lem:uinv-abel cho $\sum_i x_iy_i \le \sum_i a_ib_i$. Với $i < k$, viết $a_i = a_k + (a_i - a_k)$, và với $i \ge k$, dùng $a_i \le a_k$. Khi đó
$$ \sum_i a_ib_i \le a_k\sum_i b_i + \sum_{i < k} (a_i - a_k)b_1 \le a_k km + (S_k(a) - ka_k)m = S_k(a)m \le m . $$
:::

Kết quả cuối của mục này chặn chuẩn của một tích. Chương 6 dùng nó.

::: proposition prop:uinv-ideal (Tích với một nhân tử cố định) {lean="none: Mathlib không có chuẩn bất biến unita"}
Cho $\Phi$ là một hàm cỡ đối xứng. Với $A, X, B \in M_n$,
$$ \lVert AXB \rVert_\Phi \le \lVert A \rVert \, \lVert X \rVert_\Phi \, \lVert B \rVert . $$
Điều tương tự đúng cho các ma trận chữ nhật với dạng của Mục 5.2, khi tích được xác định.
:::

::: proof
Phần 2 của @thm:wmin-singular với $i = 1$ cho $\sigma_j(AY) \le \sigma_1(A)\sigma_j(Y)$, và với $j = 1$ nó cho $\sigma_j(XB) \le \sigma_j(X)\sigma_1(B)$. Với $Y = XB$ ta được $\sigma_j(AXB) \le \sigma_1(A)\sigma_1(B)\sigma_j(X)$ với mỗi $j$. Phần 1 của @lem:uinv-gauge-monotone cho $\Phi(\sigma(AXB)) \le \Phi(\sigma_1(A)\sigma_1(B)\sigma(X)) = \lVert A \rVert \lVert B \rVert \lVert X \rVert_\Phi$. Phần 2 của @thm:wmin-singular đúng cho các ma trận chữ nhật, nên cùng chứng minh đó dùng được cho chúng.
:::

Ví dụ, nếu các cột của $P$ và của $Q$ là trực chuẩn, thì $\lVert P \rVert = \lVert Q \rVert = 1$, và $\lVert Q^*HP \rVert_\Phi \le \lVert H \rVert_\Phi$ với mỗi $H$ có cỡ phù hợp.

::: check chk:uinv-duality
1. Kiểm tra @eq:uinv-trace với $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$.
2. Chuẩn đối ngẫu của chuẩn toán tử $\lVert \cdot \rVert_\infty$ là gì?
3. Tìm $\Phi_{(2)}'(y)$ trên $\mathbb{R}^3$ với $y = (3, 1, 1)$ và với $y = (1, 1, 1)$.
:::

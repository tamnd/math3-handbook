---
title: Vết của các hàm lồi
source: content/A17-matrix-analysis/04-schur-horn/05-shor-trace-functions.md
source_hash: "252f0815"
translator: agent
reviewed_by: ""
---

Cho $A \in H_n$. Vết của $A^2 = AA^*$ là $\sum_{i, j} |a_{ij}|^2$, và tổng này ít nhất bằng $\sum_i a_{ii}^2$. Vậy với $f(t) = t^2$, ta được $\sum_i f(a_{ii}) \le \operatorname{tr} f(A)$, và đẳng thức xảy ra chỉ khi $A$ là ma trận chéo. Mục này chứng minh cùng bất đẳng thức đó cho mỗi hàm lồi $f$, và chỉ ra rằng $A \mapsto \operatorname{tr} f(A)$ là lồi.

## Hàm của một ma trận Hermite

Trong A2, sau định lý phổ (@thm:spec-complex), một hàm $f$ trên các trị riêng của $A$ cho ma trận $f(A) = \sum_\mu f(\mu)P_\mu$. Ở đây $\mu$ chạy qua các trị riêng phân biệt, và $P_\mu$ là phép chiếu trực giao lên không gian riêng của $\mu$. Cho $A = U\operatorname{diag}(\lambda_1, \dots, \lambda_n)U^*$ với $U$ unita có các cột $u_1, \dots, u_n$. Các cột $u_i$ với $\lambda_i = \mu$ là một cơ sở trực chuẩn của không gian riêng của $\mu$. Vậy $P_\mu$ là tổng của các ma trận $u_iu_i^*$ với các $i$ này. Do đó
$$ f(A) = \sum_{i = 1}^n f(\lambda_i)u_iu_i^* = U \operatorname{diag}(f(\lambda_1), \dots, f(\lambda_n)) U^* $$
với mỗi $U$ như vậy. Ma trận $f(A)$ là ma trận Hermite khi $f$ nhận giá trị thực, các trị riêng của nó là các số $f(\lambda_i)$, và
$$ \operatorname{tr} f(A) = \sum_{i = 1}^n f(\lambda_i(A)) . $$
Với một ma trận unita $V$, ta có $f(VAV^*) = Vf(A)V^*$, vì $VAV^* = (VU)\operatorname{diag}(\lambda)(VU)^*$. Với $f(t) = t^2$, ma trận $f(A)$ mới là ma trận $A^2$ cũ. Với $f(t) = e^t$, nó là hàm mũ $e^A$ của @def:matrix-exponential, vì $(UDU^*)^m = UD^mU^*$ trong mỗi số hạng của chuỗi.

Cho $I \subseteq \mathbb{R}$ là một khoảng. Nó có thể mở, đóng hoặc nửa mở, và nó có thể không bị chặn. Viết $H_n(I)$ cho tập các ma trận $A \in H_n$ có mọi trị riêng nằm trong $I$. Với $I = [0, \infty)$, đây là tập các ma trận nửa xác định dương.

::: theorem thm:shor-trace-convex (Vết của các hàm lồi) {lean="none: Mathlib có vết dưới dạng tổng các trị riêng, nhưng không có bất đẳng thức này"}
Cho $I$ là một khoảng và cho $f : I \to \mathbb{R}$ là hàm lồi.

1. Với $A \in H_n(I)$, các phần tử chéo nằm trong $I$, và $\sum_{i = 1}^n f(a_{ii}) \le \operatorname{tr} f(A)$.
2. Tập $H_n(I)$ là lồi, và với $A, B \in H_n(I)$ và $0 \le t \le 1$
$$ \operatorname{tr} f(tA + (1 - t)B) \le t\operatorname{tr} f(A) + (1 - t)\operatorname{tr} f(B) . $$
3. Nếu $f$ cũng tăng, và $A, B \in H_n(I)$ với $A \preceq B$, thì $\operatorname{tr} f(A) \le \operatorname{tr} f(B)$.
:::

::: proof
Phần 1. Mỗi $a_{ii} = e_i^*Ae_i$ nằm giữa $\lambda_n(A)$ và $\lambda_1(A)$ theo @lem:wmin-rayleigh, và hai số này nằm trong $I$. Vậy $a_{ii} \in I$. Theo @thm:shor-schur, đường chéo $d$ của $A$ thỏa mãn $d \prec \lambda(A)$. Cả hai danh sách đều nằm trong $I^n$, nên @cor:majz-convex-interval cho $\sum_i f(d_i) \le \sum_i f(\lambda_i(A)) = \operatorname{tr} f(A)$.

Phần 2. Đặt $C = tA + (1 - t)B$. Phần 2 của @cor:wmin-fan-sum với $k = 1$ cho $\lambda_1(C) \le t\lambda_1(A) + (1 - t)\lambda_1(B)$, và cùng hệ quả đó cho $-A$ và $-B$ cho $\lambda_n(C) \ge t\lambda_n(A) + (1 - t)\lambda_n(B)$. Hai cận này là các trung bình có trọng số của các số trong $I$, nên chúng nằm trong $I$. Do đó mọi trị riêng của $C$ nằm trong $I$, và $C \in H_n(I)$.

Chọn một ma trận unita $U$ với $U^*CU = \operatorname{diag}(\lambda(C))$. Các ma trận $A' = U^*AU$ và $B' = U^*BU$ nằm trong $H_n(I)$, và $tA' + (1 - t)B' = U^*CU$. So sánh các đường chéo: $\lambda_i(C) = ta'_{ii} + (1 - t)b'_{ii}$, trong đó $a'_{ii}, b'_{ii} \in I$ theo phần 1. Tính lồi của $f$ và sau đó phần 1 cho $A'$ và $B'$ cho
$$ \begin{aligned} \operatorname{tr} f(C) = \sum_i f(ta'_{ii} + (1 - t)b'_{ii}) &\le t\sum_i f(a'_{ii}) + (1 - t)\sum_i f(b'_{ii}) \\ &\le t\operatorname{tr} f(A') + (1 - t)\operatorname{tr} f(B') . \end{aligned} $$
Cuối cùng, $A'$ có các trị riêng của $A$, nên $\operatorname{tr} f(A') = \operatorname{tr} f(A)$, và điều tương tự đúng với $B'$.

Phần 3. Theo @prop:wmin-monotone, $\lambda_k(A) \le \lambda_k(B)$ với mỗi $k$. Vì $f$ tăng, $f(\lambda_k(A)) \le f(\lambda_k(B))$. Cộng theo $k$.
:::

Phần 3 chỉ so sánh các vết. Các ma trận $f(A)$ và $f(B)$ không nhất thiết thỏa mãn $f(A) \preceq f(B)$. Lấy $f(t) = t^2$ trên $[0, \infty)$ và
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} , \qquad B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} . $$
Khi đó $B - A = \operatorname{diag}(1, 0) \succeq 0$, và $A$ và $B$ là nửa xác định dương. Nhưng $B^2 - A^2 = \begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix}$ có định thức $-1$, nên nó có một trị riêng âm. Các hàm với $f(A) \preceq f(B)$ cho mọi $A \preceq B$ là chủ đề của Chương 8.

## Entropy

Đặt $\eta(t) = t\log t$ với $t > 0$ và $\eta(0) = 0$. Trong @sec:majz-schur-convex, ta đã thấy rằng $\eta$ lồi trên $[0, \infty)$, kể cả với giá trị $0$ tại $0$.

Entropy của một ma trận nửa xác định dương $A$ là $S(A) = -\operatorname{tr}\eta(A) = -\sum_i \eta(\lambda_i(A))$. Nếu $\operatorname{tr} A = 1$, thì $\lambda(A)$ là một vectơ xác suất, và $S(A)$ là entropy $H(\lambda(A))$ của @sec:majz-schur-convex. Áp dụng định lý cho hàm lồi $\eta$ trên $I = [0, \infty)$.

::: corollary cor:shor-entropy (Entropy của một ma trận) {lean="none: Mathlib không có entropy của một ma trận"}
Entropy $S$ là lõm trên các ma trận nửa xác định dương cỡ $n \times n$. Với mỗi ma trận nửa xác định dương $A$
$$ S(A) \le -\sum_{i = 1}^n \eta(a_{ii}) . $$
:::

::: proof
Phần 2 của định lý chỉ ra rằng $\operatorname{tr}\eta$ là lồi, nên $S = -\operatorname{tr}\eta$ là lõm. Phần 1 cho $\sum_i \eta(a_{ii}) \le \operatorname{tr}\eta(A)$.
:::

Với $\operatorname{tr} A = 1$, đường chéo là một vectơ xác suất, và hệ quả nói rằng $H(\lambda(A)) \le H(a_{11}, \dots, a_{nn})$. Với $A = \frac12 \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, các trị riêng là $1$ và $0$, nên $S(A) = 0$, và đường chéo $(1/2, 1/2)$ có entropy $\log 2$. Trong cơ học lượng tử, một ma trận nửa xác định dương có vết $1$ mô tả một trạng thái, và $S(A)$ là entropy của trạng thái đó.

::: check chk:shor-trace
1. Tìm $f(A)$ với $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ và $f(t) = t^3$, và kiểm tra phần 1 của định lý.
2. Vì sao tập $H_n((0, \infty))$ của các ma trận xác định dương là lồi?
3. Tính $S(A)$ với $A = \frac14 \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix}$ chính xác tới hai chữ số, và so sánh nó với cận của hệ quả.
:::

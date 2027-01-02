---
title: "Một tổng, hai phổ"
source: content/A17-matrix-analysis/02-weyl-inequalities/01-wmin-opening.md
source_hash: "ef5b567a"
translator: agent
reviewed_by: ""
---

Trước hết ta cố định ký hiệu. $H_n$ là tập các ma trận Hermite $n \times n$. Nó là một không gian vectơ thực, nhưng không phải là một không gian vectơ phức, vì $iA$ không phải là ma trận Hermite khi $A \ne 0$. Một ma trận $A$ trong $H_n$ có các trị riêng thực theo @thm:cip-self-adjoint-real, và ta liệt kê chúng, tính cả bội, theo thứ tự giảm dần:
$$ \lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_n(A) . $$
Theo @thm:spec-complex, có một cơ sở trực chuẩn $u_1, \dots, u_n$ của $\mathbb{C}^n$ với $Au_i = \lambda_i(A)u_i$. Ta gọi nó là một cơ sở riêng của $A$.

## Ví dụ

Cho $A = \operatorname{diag}(2, 0)$. Với một góc $\theta$, cho $u = (\cos\theta, \sin\theta)$ và $B = uu^*$, phép chiếu trực giao lên đường thẳng đi qua $u$. Mỗi $B$ như vậy có các trị riêng $1$ và $0$. Viết $c = \cos\theta$ và $s = \sin\theta$. Khi đó
$$ A + B = \begin{pmatrix} 2 + c^2 & cs \\ cs & s^2 \end{pmatrix}, \qquad \operatorname{tr}(A + B) = 3, \qquad \det(A + B) = (2 + c^2)s^2 - c^2s^2 = 2s^2 . $$
Các trị riêng là các nghiệm của $x^2 - 3x + 2s^2$. Vì $9 - 8s^2 = 5 + 4\cos 2\theta$,
$$ \lambda_{1,2}(A + B) = \frac{3 \pm \sqrt{5 + 4\cos 2\theta}}{2} . $$ {#eq:wmin-opening}
Tại $\theta = 0$ các trị riêng là $3$ và $0$, và tại $\theta = \pi/2$ chúng là $2$ và $1$. Giữa hai góc này, $\cos 2\theta$ chạy khắp $[-1, 1]$, nên $\lambda_1(A + B)$ nhận mỗi giá trị trong $[2, 3]$ đúng một lần. @fig:wmin-opening vẽ hai đường cong.

Còn những ma trận $B$ khác không? Theo định lý phổ, một ma trận Hermite $2 \times 2$ có các trị riêng $1$ và $0$ là $B = ww^*$ với một vectơ đơn vị $w = (a, b)$ trong $\mathbb{C}^2$. Khi đó $\operatorname{tr}(A + B) = 3$ và $\det(A + B) = (2 + |a|^2)|b|^2 - |a|^2|b|^2 = 2|b|^2$. Vậy các trị riêng chỉ phụ thuộc vào $|b|^2$, và các ma trận phức cho cùng các cặp số như các ma trận thực. Câu trả lời cho ví dụ này là đầy đủ:
$$ \{(\lambda_1(A + B), \lambda_2(A + B))\} = \{(t, 3 - t) : 2 \le t \le 3\} . $$

Hai đầu mút của đoạn thẳng là hai cận $\lambda_1(A) + \lambda_2(B) \le \lambda_1(A + B) \le \lambda_1(A) + \lambda_1(B)$ của @cor:man-weyl, và ở đây cả hai đầu mút đều xảy ra.

Với $n \ge 3$ câu hỏi khó hơn. Mục 2.3 đưa ra các bất đẳng thức dùng mọi trị riêng của $B$, và Chương 10 chỉ ra rằng một danh sách bất đẳng thức dài hơn, danh sách của A. Horn, mô tả đầy đủ các phổ có thể có của $A + B$.

## Các công cụ

Thương Rayleigh của A2 là $R_A(x) = \langle x, Ax \rangle / \langle x, x \rangle$ với $x \ne 0$. Với một vectơ đơn vị $x$, nó bằng $x^*Ax$, và ta dùng dạng này. Công cụ chính của chương là định lý Courant và Fischer, @thm:man-courant-fischer:
$$ \lambda_k(A) = \max_{\dim S = k} \; \min_{x \in S, \, \lVert x \rVert = 1} x^*Ax = \min_{\dim S = n - k + 1} \; \max_{x \in S, \, \lVert x \rVert = 1} x^*Ax . $$ {#eq:wmin-courant-fischer}
Hai sự kiện nhỏ trở lại trong mỗi chứng minh. Sự kiện thứ nhất đếm số chiều.

::: lemma lem:wmin-meet (Các không gian con gặp nhau) {lean="none: Mathlib có số chiều của tổng và của giao các môđun con, nhưng chương này phát biểu phép đếm theo dạng riêng của nó"}
Cho $S_1, \dots, S_r$ là các không gian con của $\mathbb{C}^n$. Khi đó
$$ \dim(S_1 \cap \dots \cap S_r) \ge \dim S_1 + \dots + \dim S_r - (r - 1)n . $$
Nói riêng, nếu $\dim S_1 + \dim S_2 > n$, thì $S_1$ và $S_2$ có một vectơ đơn vị chung.
:::

::: proof
Với $r = 2$, @thm:dimension-of-sum cho $\dim(S_1 \cap S_2) = \dim S_1 + \dim S_2 - \dim(S_1 + S_2)$, và $\dim(S_1 + S_2) \le n$. Với $r > 2$, áp dụng trường hợp $r = 2$ cho $S_1 \cap \dots \cap S_{r - 1}$ và $S_r$, và dùng quy nạp theo $r$.
:::

Sự kiện thứ hai nói dạng toàn phương đạt một trị riêng ở đâu. Nhắc lại @eq:man-rayleigh-average: nếu $x = \sum_i c_iu_i$ trong một cơ sở riêng của $A$, thì $x^*Ax = \sum_i \lambda_i(A)|c_i|^2$.

::: lemma lem:wmin-rayleigh (Đẳng thức trong một cận Rayleigh) {lean="none: Mathlib chỉ có các cận bằng thương Rayleigh cho các trị riêng ở hai đầu"}
Cho $A \in H_n$ với một cơ sở riêng $u_1, \dots, u_n$, và cho $x$ là một vectơ đơn vị.

1. Nếu $x$ nằm trong bao tuyến tính của $u_k, \dots, u_n$, thì $x^*Ax \le \lambda_k(A)$.
2. Nếu $x$ nằm trong bao tuyến tính của $u_1, \dots, u_k$, thì $x^*Ax \ge \lambda_k(A)$.

Trong cả hai trường hợp, đẳng thức xảy ra khi và chỉ khi $Ax = \lambda_k(A)x$.
:::

::: proof
Trong trường hợp thứ nhất, viết $x = \sum_{i \ge k} c_iu_i$ với $\sum_{i \ge k} |c_i|^2 = 1$. Khi đó
$$ \lambda_k(A) - x^*Ax = \sum_{i \ge k} (\lambda_k(A) - \lambda_i(A))|c_i|^2 , $$
và mỗi số hạng đều không nhỏ hơn $0$. Tổng bằng $0$ khi và chỉ khi $c_i = 0$ với mỗi $i$ mà $\lambda_i(A) < \lambda_k(A)$. Điều này xảy ra khi và chỉ khi $x$ là một tổ hợp của các $u_i$ với $\lambda_i(A) = \lambda_k(A)$. Vì $(A - \lambda_k(A)I)x = \sum_i (\lambda_i(A) - \lambda_k(A))c_iu_i$, điều này xảy ra khi và chỉ khi $Ax = \lambda_k(A)x$. Trường hợp thứ hai giống như vậy, với $i \le k$ và các dấu đảo ngược.
:::

Mỗi chứng minh của chương có dạng này: một phép đếm số chiều tìm ra một vectơ, và một cận Rayleigh tính giá trị của dạng tại vectơ đó.

::: check chk:wmin-opening
1. Hãy tìm các trị riêng của $A + B$ trong ví dụ với $\theta = \pi/4$. Có góc nào cho $\lambda_1(A + B) = 5/2$ không?
2. Cho $A = \operatorname{diag}(5, 1)$, và cho $B$ chạy trên các ma trận Hermite $2 \times 2$ có các trị riêng $2$ và $0$. $\lambda_1(A + B)$ nhận những giá trị nào?
3. Cho $S$ và $T$ là các không gian con của $\mathbb{C}^5$ có số chiều $3$ và $4$. Số chiều nhỏ nhất có thể có của $S \cap T$ là bao nhiêu?
:::

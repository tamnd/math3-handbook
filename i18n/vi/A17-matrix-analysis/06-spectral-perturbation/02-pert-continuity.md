---
title: Các trị riêng là liên tục
source: content/A17-matrix-analysis/06-spectral-perturbation/02-pert-continuity.md
source_hash: "bdf258af"
translator: agent
reviewed_by: ""
---

Các trị riêng của một ma trận không có một thứ tự tự nhiên. Một thay đổi nhỏ của ma trận có thể làm hai trị riêng gặp nhau rồi vượt qua nhau, nên trị riêng “thứ nhất” không nhất thiết là một hàm liên tục. Vì vậy ta so sánh hai danh sách trị riêng như những danh sách không có thứ tự. Để làm điều này, ta ghép cặp các phần tử của một danh sách với các phần tử của danh sách kia theo cách tốt nhất.

::: definition def:pert-matching (Khoảng cách ghép cặp) {lean="none: Mathlib có đa tập và hoán vị, nhưng không có tên cho khoảng cách này"}
Cho $\alpha = (\alpha_1, \dots, \alpha_n)$ và $\beta = (\beta_1, \dots, \beta_n)$ là các danh sách số phức. **Khoảng cách ghép cặp** của chúng là
$$ d(\alpha, \beta) = \min_{\pi} \max_{1 \le i \le n} |\alpha_i - \beta_{\pi(i)}| , $$ {#eq:pert-matching}
trong đó $\pi$ chạy qua các hoán vị của $\{1, \dots, n\}$.
:::

Giá trị nhỏ nhất tồn tại, vì chỉ có $n!$ hoán vị. Một hoán vị $\pi$ là một cách ghép mỗi $\alpha_i$ với một $\beta_{\pi(i)}$, và $d(\alpha, \beta)$ là độ dài nhỏ nhất có thể của cặp dài nhất. Với $n = 1$ nó bằng $|\alpha_1 - \beta_1|$. Với $\alpha = (0, 1)$ và $\beta = (1.1, 0.2)$, hoán vị đồng nhất cho các cặp $(0, 1.1)$ và $(1, 0.2)$ với độ dài lớn nhất $1.1$. Hoán vị kia cho các cặp $(0, 0.2)$ và $(1, 1.1)$, nên $d(\alpha, \beta) = 0.2$.

::: lemma lem:pert-matching-metric (Khoảng cách ghép cặp là một khoảng cách trên các danh sách) {lean="none: Mathlib không có khoảng cách ghép cặp"}
Cho $\alpha$, $\beta$ và $\gamma$ là các danh sách gồm $n$ số phức.

1. $d(\alpha, \beta)$ không thay đổi khi ta sắp xếp lại $\alpha$ hoặc $\beta$.
2. $d(\alpha, \beta) = d(\beta, \alpha)$.
3. $d(\alpha, \gamma) \le d(\alpha, \beta) + d(\beta, \gamma)$.
4. $d(\alpha, \beta) = 0$ khi và chỉ khi $\beta$ là một cách sắp xếp lại của $\alpha$.
:::

::: proof
1. Sắp xếp lại $\beta$ thành $\beta'$ với $\beta'_j = \beta_{\tau(j)}$ cho một hoán vị $\tau$. Cách ghép cặp $\pi$ cho $\beta'$ là cách ghép cặp $\tau \circ \pi$ cho $\beta$, và $\pi \mapsto \tau \circ \pi$ là một song ánh của tập các hoán vị. Vậy cả hai giá trị nhỏ nhất chạy qua cùng các tập cặp. Lập luận tương tự đúng cho $\alpha$.

2. Một cách ghép cặp $\pi$ của $\alpha$ với $\beta$ có cùng các cặp như cách ghép cặp $\pi^{-1}$ của $\beta$ với $\alpha$, vì $|\alpha_i - \beta_{\pi(i)}| = |\beta_j - \alpha_{\pi^{-1}(j)}|$ với $j = \pi(i)$.

3. Chọn $\pi$ với $\max_i |\alpha_i - \beta_{\pi(i)}| = d(\alpha, \beta)$ và $\tau$ với $\max_j |\beta_j - \gamma_{\tau(j)}| = d(\beta, \gamma)$. Với mỗi $i$,
$$ |\alpha_i - \gamma_{\tau(\pi(i))}| \le |\alpha_i - \beta_{\pi(i)}| + |\beta_{\pi(i)} - \gamma_{\tau(\pi(i))}| \le d(\alpha, \beta) + d(\beta, \gamma) . $$
Vậy cách ghép cặp $\tau \circ \pi$ có mọi cặp của nó dài nhiều nhất là chừng này.

4. $d(\alpha, \beta) = 0$ nghĩa là $\beta_{\pi(i)} = \alpha_i$ với mọi $i$ và một $\pi$ nào đó, tức là $\beta$ là một cách sắp xếp lại của $\alpha$.
:::

Vậy $d$ là một khoảng cách trên tập các danh sách gồm $n$ số phức khi ta không phân biệt các cách sắp xếp lại của một danh sách. Theo nghĩa này $\Lambda(A)$ là một điểm, mặc dù thứ tự của nó không cố định. Với hai ma trận Hermite, cách ghép cặp theo thứ tự giảm dần và @cor:man-weyl cho
$$ d(\Lambda(A), \Lambda(B)) \le \max_k |\lambda_k(A) - \lambda_k(B)| \le \lVert A - B \rVert . $$ {#eq:pert-hermitian-matching}

## Nghiệm của đa thức

Các trị riêng của $A$ là các nghiệm của đa thức đặc trưng của nó, và các hệ số của đa thức này là các đa thức theo các phần tử của $A$. Vì vậy trước hết ta chỉ ra rằng các nghiệm của một đa thức monic dịch chuyển liên tục theo các hệ số của nó. Theo định lý cơ bản của đại số (@sec:complex-eigenvalues), mỗi đa thức monic $p$ bậc $n \ge 1$ trên $\mathbb{C}$ phân tích được thành $p(z) = (z - \alpha_1) \cdots (z - \alpha_n)$. Ta gọi $(\alpha_1, \dots, \alpha_n)$ là danh sách nghiệm của $p$.

Hai sự kiện chuẩn bị cho chứng minh. Thứ nhất, phân tích này là duy nhất, sai khác thứ tự. Giả sử $(z - \alpha_1) \cdots (z - \alpha_n) = (z - \beta_1) \cdots (z - \beta_n)$. Đặt $z = \alpha_1$: vế trái bằng $0$, nên một thừa số $\alpha_1 - \beta_j$ nào đó bằng $0$. Sắp xếp lại các $\beta$ sao cho $\beta_1 = \alpha_1$. Các đa thức trên $\mathbb{C}$ không có ước của không, nên ta có thể giản ước thừa số $z - \alpha_1$. Quy nạp theo $n$ cho thấy $(\beta_1, \dots, \beta_n)$ là một cách sắp xếp lại của $(\alpha_1, \dots, \alpha_n)$.

Thứ hai, các nghiệm bị chặn bởi các hệ số. Cho $p(z) = z^n + a_{n-1}z^{n-1} + \dots + a_0$ và $R = \max(1, |a_0| + \dots + |a_{n-1}|)$. Nếu $|z| > R$, thì $|z| > 1$, nên $|z|^j \le |z|^{n-1}$ với $j \le n - 1$, và
$$ |a_{n-1}z^{n-1} + \dots + a_0| \le (|a_0| + \dots + |a_{n-1}|)|z|^{n-1} \le R|z|^{n-1} < |z|^n . $$
Vậy $p(z) \ne 0$. Mỗi nghiệm của $p$ thỏa mãn $|z| \le R$.

::: theorem thm:pert-roots (Các nghiệm phụ thuộc liên tục vào các hệ số) {lean="none: Mathlib có các nghiệm của một đa thức dưới dạng một đa tập, nhưng không có tính liên tục của chúng theo các hệ số"}
Cho $n \ge 1$, và cho $p_k(z) = z^n + a^{(k)}_{n-1}z^{n-1} + \dots + a^{(k)}_0$ với $k = 1, 2, \dots$ và $p(z) = z^n + a_{n-1}z^{n-1} + \dots + a_0$ là các đa thức monic với $a^{(k)}_j \to a_j$ khi $k \to \infty$ với mỗi $j$. Gọi $\alpha^{(k)}$ là danh sách nghiệm của $p_k$ và $\alpha$ là danh sách nghiệm của $p$. Khi đó $d(\alpha^{(k)}, \alpha) \to 0$.
:::

::: proof
Giả sử khẳng định sai. Khi đó có một $\varepsilon > 0$ và vô số chỉ số $k$ với $d(\alpha^{(k)}, \alpha) \ge \varepsilon$. Ta chỉ giữ lại các $k$ này, và ta được một dãy con của các $p_k$. Ta tìm một dãy con nữa mà dọc theo nó $d(\alpha^{(k)}, \alpha) \to 0$, và đây là một mâu thuẫn.

Các dãy hội tụ thì bị chặn. Vậy có một số $R_0$ với $\max(1, \sum_j |a^{(k)}_j|) \le R_0$ với mọi $k$. Theo cận trước định lý, mọi nghiệm của mọi $p_k$ thỏa mãn $|z| \le R_0$. Viết $\alpha^{(k)} = (z^{(k)}_1, \dots, z^{(k)}_n)$ theo một thứ tự bất kỳ. Các phần thực và các phần ảo của các số $z^{(k)}_i$ cho $2n$ dãy số thực bị chặn. Theo định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass), dãy thứ nhất trong số đó có một dãy con hội tụ. Dọc theo dãy con này, dãy thứ hai có một dãy con hội tụ, và cứ thế. Sau $2n$ bước ta có một dãy con $k_1 < k_2 < \cdots$ sao cho $z^{(k_m)}_i \to w_i$ khi $m \to \infty$, với mỗi $i$.

Khai triển tích. Hệ số của $z^j$ trong $p_k(z) = \prod_i (z - z^{(k)}_i)$ là một tổng các tích của các nghiệm. Nó bằng $(-1)^{n-j}$ nhân với tổng của mọi tích của $n - j$ số trong các số $z^{(k)}_i$ với các chỉ số khác nhau. Theo các quy tắc về giới hạn của tổng và tích, các hệ số này hội tụ dọc theo dãy con đến các hệ số của $q(z) = \prod_i (z - w_i)$. Chúng cũng hội tụ đến các hệ số của $p$. Vậy $p = q$. Theo tính duy nhất của phân tích, $(w_1, \dots, w_n)$ là một cách sắp xếp lại của $\alpha$, và theo phần 1 của @lem:pert-matching-metric ta có thể tính với $w$ thay cho $\alpha$. Hoán vị đồng nhất cho
$$ d(\alpha^{(k_m)}, \alpha) = d(\alpha^{(k_m)}, w) \le \max_i |z^{(k_m)}_i - w_i| \to 0 \qquad (m \to \infty) . $$
Điều này mâu thuẫn với $d(\alpha^{(k_m)}, \alpha) \ge \varepsilon$ với mọi $m$.
:::

## Các trị riêng

::: corollary cor:pert-continuity (Các trị riêng là liên tục) {lean="none: Mathlib không có khoảng cách ghép cặp trên các trị riêng của một ma trận"}
Cho $A \in M_n$.

1. Nếu $A_k \to A$ theo từng phần tử, thì $d(\Lambda(A_k), \Lambda(A)) \to 0$.
2. Với mỗi $\varepsilon > 0$ có một $\rho > 0$ sao cho $d(\Lambda(B), \Lambda(A)) < \varepsilon$ với mọi $B \in M_n$ thỏa mãn $\lVert B - A \rVert < \rho$.
3. Cho $t \mapsto A(t)$ là một ánh xạ liên tục từ một khoảng $J$ vào $M_n$. Với mỗi $t_0 \in J$ và $\varepsilon > 0$ có một $\rho > 0$ với $d(\Lambda(A(t)), \Lambda(A(t_0))) < \varepsilon$ với mọi $t \in J$ thỏa mãn $|t - t_0| < \rho$.
:::

::: proof
1. [[characteristic-polynomial|Đa thức đặc trưng]] $\det(zI - A)$ là đa thức monic bậc $n$, và các nghiệm của nó, tính cả bội, tạo thành danh sách $\Lambda(A)$. Theo khai triển định thức thành một tổng theo các hoán vị, mỗi hệ số của nó là một đa thức theo các phần tử của $A$. Vậy các hệ số ứng với $A_k$ hội tụ đến các hệ số ứng với $A$, và @thm:pert-roots cho khẳng định.

2. Giả sử khẳng định sai với một $\varepsilon > 0$ nào đó. Khi đó với mỗi $k$ có một $B_k$ với $\lVert B_k - A \rVert < 1/k$ và $d(\Lambda(B_k), \Lambda(A)) \ge \varepsilon$. Mỗi phần tử của một ma trận có giá trị tuyệt đối nhiều nhất bằng chuẩn của ma trận, vì $|b_{ij}| = |e_i^*Be_j|$. Vậy $B_k \to A$ theo từng phần tử, và phần 1 cho một mâu thuẫn.

3. Ánh xạ là liên tục, nên $\lVert A(t) - A(t_0) \rVert < \rho_0$ với $t$ gần $t_0$, trong đó $\rho_0$ là số của phần 2 ứng với $A(t_0)$ và $\varepsilon$.
:::

Tính liên tục đúng cho cả danh sách, và nói chung không đúng cho từng trị riêng. Đặt $A(z) = \begin{pmatrix} 0 & z \\ 1 & 0 \end{pmatrix}$ với $z \in \mathbb{C}$. Các trị riêng của nó là hai căn bậc hai của $z$, và @exr:pert-no-continuous-choice chỉ ra rằng không có hàm liên tục $\mu(z)$ nào trên đĩa $|z| \le 1$ thỏa mãn $\mu(z)^2 = z$. Vậy danh sách $\Lambda(A(z))$ liên tục theo $z$, nhưng không có trị riêng riêng lẻ nào có thể được chọn một cách liên tục trên đĩa.

Chứng minh của @thm:pert-roots không cho một tốc độ nào. Ví dụ mở đầu cho thấy nói chung không thể có tốc độ nào tốt hơn $\lVert B - A \rVert^{1/n}$. Mục 6.5 chứng minh một cận với tốc độ này.

::: check chk:pert-continuity
1. Tìm $d(\alpha, \beta)$ với $\alpha = (0, 0, 3)$ và $\beta = (2.9, 0.1, -0.1)$.
2. Chặn các nghiệm của $z^3 - 2z + 5$ bằng cận trước @thm:pert-roots.
3. Cho $A = \operatorname{diag}(1, 2)$ và $B = \operatorname{diag}(2, 1)$. Tìm $\lVert A - B \rVert$ và $d(\Lambda(A), \Lambda(B))$.
:::

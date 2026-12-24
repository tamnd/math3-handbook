---
title: "Quá trình có gia số dưới Gauss"
source: content/P8-high-dimensional-probability/10-chaining/02-chn-increments.md
source_hash: "064232c3"
translator: agent
reviewed_by: ""
---

Trong @eq:chn-dyadic, phân phối Gauss chỉ được dùng cho các đuôi của các gia số. Vì vậy, ta chỉ đòi hỏi các đuôi này và không đòi hỏi gì thêm.

::: definition def:chn-process (Quá trình có gia số dưới Gauss) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $T$ là một tập khác rỗng có một khoảng cách $d$, và cho $K > 0$. Một họ $(X_t)_{t \in T}$ các biến ngẫu nhiên là một **quá trình có gia số dưới Gauss** đối với $d$ với hằng số $K$ nếu
$$ \lVert X_s - X_t \rVert_{\psi_2} \le K \, d(s, t) \qquad (s, t \in T) . $$ {#eq:chn-increments}
Quá trình được gọi là *quy tâm* nếu mỗi $X_t$ khả tích và $\mathbb{E} X_t = 0$.
:::

Nếu $d(s, t) = 0$ thì $X_s = X_t$ hầu chắc chắn.

Giả sử quá trình quy tâm, và xét $M$ cặp $(s_i, t_i)$ có khoảng cách không vượt quá $r$. Ta gọi các cặp này là các *mắt xích* có độ dài không vượt quá $r$. Theo @thm:sgv-equivalence, $\mathbb{E} e^{\lambda(X_{s_i} - X_{t_i})} \le e^{K^2 r^2 \lambda^2}$ với mọi $\lambda$, và @prop:sgv-maximum với $\sigma = \sqrt2 \, K r$ cho
$$ \mathbb{E} \max_{i \le M} ( X_{s_i} - X_{t_i} ) \le 2 K r \sqrt{\log M} . $$ {#eq:chn-links}
Nhiều quá trình thỏa mãn một cận chặt hơn, với hằng số tốt nhất cho một biến Gauss:
$$ \mathbb{E} e^{\lambda (X_s - X_t)} \le e^{\lambda^2 d(s, t)^2/2} \qquad (\lambda \in \mathbb{R}) . $$ {#eq:chn-exponential}
Khi đó @eq:chn-increments đúng với $K = \sqrt{8/3}$ (@thm:sgv-equivalence với $d/\sqrt2$ thay cho $K$), và vế phải của @eq:chn-links trở thành $\sqrt2 \, r \sqrt{\log M}$. Vậy trong mọi cận dưới đây được suy ra từ @eq:chn-links, ta có thể thay nhân tử $2K$ bằng $\sqrt2$.

## Bốn ví dụ

::: example ex:chn-processes (Các quá trình này đến từ đâu)
*Quá trình Gauss.* Với một quá trình Gauss quy tâm và mêtric chính tắc $d$ của quá trình, biến $X_s - X_t$ có phân phối Gauss với phương sai $d(s, t)^2$, và @eq:chn-exponential là một đẳng thức. Với chuyển động Brown trên $[0, 1]$, ta có $d(s, t) = \sqrt{\lvert s - t \rvert}$.

*Tổng có dấu ngẫu nhiên.* Cho $T \subset \mathbb{R}^n$ và $X_t = \sum_{i=1}^n \varepsilon_i t_i$ với các dấu ngẫu nhiên độc lập. Vì $\cosh u \le e^{u^2/2}$, ta có
$$ \mathbb{E} e^{\lambda(X_s - X_t)} = \prod_{i=1}^n \cosh(\lambda (s_i - t_i)) \le e^{\lambda^2 \lvert s - t \rvert^2/2} . $$
Vậy @eq:chn-exponential đúng với khoảng cách Euclid, giống như với quá trình $\langle g, t \rangle$.

*Quá trình thực nghiệm.* Cho $\mathcal{F}$ là một lớp các hàm đo được và bị chặn, và cho $P_N$ là độ đo thực nghiệm của một mẫu $\xi_1, \ldots, \xi_N$ có phân phối $P$. Đặt $X_f = \sqrt N ( P_N f - Pf )$. Biến $f(\xi_i) - h(\xi_i)$ có các giá trị trong một đoạn có độ dài $2 \lVert f - h \rVert_\infty$. Theo bổ đề Hoeffding (@lem:lln-hoeffding-lemma)
$$ \mathbb{E} e^{\lambda(X_f - X_h)} \le \exp\Big( N \cdot \frac{\lambda^2}{N} \cdot \frac{4 \lVert f - h \rVert_\infty^2}{8} \Big) = e^{\lambda^2 \lVert f - h \rVert_\infty^2/2} . $$
Vậy @eq:chn-exponential đúng với $d(f, h) = \lVert f - h \rVert_\infty$.

*Ma trận ngẫu nhiên.* Cho $A$ là một ma trận $m \times n$ có các phần tử độc lập, có kỳ vọng $0$ và $\lVert A_{ij} \rVert_{\psi_2} \le K$. Với $x \in S^{n-1}$ và $y \in S^{m-1}$, đặt $X_{x,y} = \langle Ax, y \rangle = \sum_{i,j} A_{ij} y_i x_j$. Cận trên đúng của quá trình này là chuẩn toán tử $\lVert A \rVert$. Theo @prop:sgv-sum
$$ \lVert X_{x,y} - X_{x',y'} \rVert_{\psi_2} \le \frac{4K}{\sqrt3} \Big( \sum_{i,j} (y_i x_j - y_i' x_j')^2 \Big)^{1/2} \le \frac{4K}{\sqrt3} \big( \lvert x - x' \rvert + \lvert y - y' \rvert \big) , $$
vì $y_i x_j - y_i' x_j' = y_i (x_j - x_j') + (y_i - y_i') x_j'$ và các vectơ có độ dài $1$.
:::

## Cận trên đúng của một họ không đếm được các biến

Với $T$ vô hạn, ta dùng quy tắc của Mục 8.1: với một quá trình quy tâm
$$ \mathbb{E} \sup_{t \in T} X_t = \sup \big\{ \mathbb{E} \max_{t \in F} X_t : F \subseteq T \text{ hữu hạn và khác rỗng} \big\} \in [0, \infty] . $$ {#eq:chn-sup-finite}
Số này có phải là kỳ vọng của cận trên đúng của các quỹ đạo không? Không phải lúc nào cũng vậy.

::: example ex:chn-bad-version (Một quá trình nhảy tại một thời điểm ngẫu nhiên)
Cho $U$ có phân phối đều trên $[0, 1]$. Với $t \in [0, 1]$, cho $X_t = 0$, và cho $Y_t = 1$ nếu $U = t$ và $Y_t = 0$ trong trường hợp còn lại. Với mỗi $t$ cố định, ta có $Y_t = X_t$ hầu chắc chắn. Vậy cả hai quá trình thỏa mãn @eq:chn-increments với mọi $K$, và số @eq:chn-sup-finite bằng $0$ với cả hai. Nhưng $\sup_t Y_t = 1$ với mọi $\omega$.
:::

Một *bản sửa đổi* của $(X_t)$ là một quá trình $(\tilde X_t)$ trên cùng không gian xác suất, sao cho với mỗi $t$ ta có $\tilde X_t = X_t$ hầu chắc chắn. Ta cần một bản sửa đổi có các quỹ đạo được xác định bởi một tập đếm được các điểm. Cho $D$ là một tập con đếm được và trù mật của $T$. Quá trình $(\tilde X_t)$ là một **quá trình khả li** với tập tách $D$ nếu với mọi $\omega$ và mọi $t \in T$, có các điểm $s_k \in D$ với $s_k \to t$ và $\tilde X_{s_k}(\omega) \to \tilde X_t(\omega)$. Khi đó với mọi $\omega$
$$ \sup_{t \in T} \tilde X_t = \sup_{t \in D} \tilde X_t , $$ {#eq:chn-separable-sup}
và vế phải là một biến ngẫu nhiên. Quá trình $(Y_t)$ trong ví dụ không khả li, vì $Y_t = 0$ trên $D$ với mọi $\omega$ thỏa mãn $U \notin D$.

::: proposition prop:chn-separable (Bản sửa đổi khả li) {lean="none: Mathlib không có bản sửa đổi khả li của một quá trình"}
Cho $T$ có một tập con đếm được và trù mật $D$, và cho $(X_t)_{t \in T}$ liên tục theo xác suất: $X_{s_k} \to X_t$ theo xác suất nếu $s_k \to t$. Khi đó có một bản sửa đổi $(\tilde X_t)$, có các giá trị trong $[-\infty, \infty]$, khả li với tập tách $D$. Nếu quá trình là quy tâm và có gia số dưới Gauss thì $\mathbb{E} \sup_{t \in T} \tilde X_t$ là số trong @eq:chn-sup-finite.
:::

Mọi quá trình có gia số dưới Gauss đều liên tục theo xác suất, vì $\mathbb{P}(\lvert X_s - X_t \rvert \ge u) \le 2 e^{-u^2/(K d(s,t))^2}$. Ý tưởng của chứng minh: hầu chắc chắn $X_t$ là giới hạn của các giá trị $X_{s_k}$ với $s_k \in D$. Với những $\omega$ mà điều này không đúng, ta thay $X_t$ bằng một giới hạn như vậy, và giới hạn này có thể vô hạn (@exr:chn-separable).

Từ đây về sau, $\sup_{t \in T} X_t$ là cận trên đúng của một bản sửa đổi khả li, hoặc cận trên đúng trên $D$, và hai số này bằng nhau. Với $\langle g, t \rangle$ và với các tổng có dấu ngẫu nhiên, khi $T \subset \mathbb{R}^n$, đây là cận trên đúng thông thường, vì các quỹ đạo này liên tục.

::: check chk:chn-increments
1. Cho $X_t = t g$ với $t \in \mathbb{R}$, trong đó $g$ là một biến Gauss chuẩn tắc. Với khoảng cách nào trên $\mathbb{R}$ thì @eq:chn-exponential là một đẳng thức?
2. Lớp $\mathcal{F}$ chứa $f$ và $f + 1$. Với quá trình thực nghiệm, $X_{f+1} - X_f$ bằng bao nhiêu? Điều này cho biết gì về khoảng cách $\lVert f - h \rVert_\infty$?
3. Trong @ex:chn-bad-version, hãy tìm $\mathbb{E} \sup_{t \in D} Y_t$ với một tập đếm được và trù mật $D$.
:::

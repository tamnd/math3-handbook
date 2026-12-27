---
title: "Các tiêu chuẩn cho xấp xỉ tốt nhất"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/03-chba-alternation.md
source_hash: "777a07aa"
translator: agent
reviewed_by: ""
---

## Tiêu chuẩn Kolmogorov

Khi nào $p \in V$ là xấp xỉ tốt nhất của $f$? Chỉ những điểm mà tại đó sai số đạt cực trị mới quyết định điều này. Nếu một hàm $q \in V$ có cùng dấu với sai số tại mọi điểm ấy, thì $p + tq$ tốt hơn với $t > 0$ nhỏ. Nếu không có hàm $q$ nào như vậy, thì $p$ là tốt nhất. Điều này đúng với mỗi không gian tuyến tính, dù có hay không có điều kiện Haar.

::: theorem thm:chba-kolmogorov (Tiêu chuẩn Kolmogorov) {lean="none: Mathlib không có tiêu chuẩn nào cho xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V \subseteq C(K)$ là một không gian tuyến tính, $f \in C(K)$ và $p \in V$. Đặt $E = \{ x \in K : |f(x) - p(x)| = \lVert f - p \rVert \}$. Khi đó $p$ là một xấp xỉ tốt nhất của $f$ trong $V$ khi và chỉ khi
$$ \min_{x \in E} \, (f(x) - p(x)) \, q(x) \le 0 \qquad \text{với mỗi } q \in V . $$ {#eq:chba-kolmogorov}
Đây là **tiêu chuẩn Kolmogorov**.
:::

::: proof
Đặt $e = f - p$ và $d = \lVert e \rVert$. Tập $E$ compact và khác rỗng, nên giá trị nhỏ nhất tồn tại. Nếu $d = 0$, thì $p$ là tốt nhất, và giá trị nhỏ nhất bằng 0 với mỗi $q$. Xét $d > 0$.

Giả sử @eq:chba-kolmogorov đúng, và cho $u \in V$. Với $q = u - p$ có một $x \in E$ sao cho $e(x) q(x) \le 0$. Tại điểm này
$$ (f(x) - u(x))^2 = (e(x) - q(x))^2 = e(x)^2 - 2 e(x) q(x) + q(x)^2 \ge d^2 . $$
Vậy $\lVert f - u \rVert \ge d$, và $p$ là tốt nhất.

Bây giờ giả sử @eq:chba-kolmogorov không đúng với một $q \in V$ nào đó. Khi đó $e q > 0$ trên $E$, và theo @lem:chba-descent ta có $\lVert f - (p + tq) \rVert < d$ với $t > 0$ nhỏ. Vậy $p$ không phải là tốt nhất.
:::

@fig:chba-kolmogorov minh họa tiêu chuẩn này cho các đường thẳng.

::: figure fig:chba-kolmogorov {fig=n23-chba-kolmogorov width=1}
Tiêu chuẩn Kolmogorov cho $f = e^x$ và các đường thẳng. (a) Sai số của dây cung $p(x) = \cosh 1 + x \sinh 1$ chỉ đạt cực trị tại một điểm, là $0.1614$, với giá trị $-0.5576$. Hàm $q = -1$ có cùng dấu với sai số tại điểm đó, nên $p$ không phải là tốt nhất. (b) Sai số của đường thẳng tốt nhất đạt cực trị tại ba điểm với các dấu $+$, $-$, $+$. Không đường thẳng nào có ba dấu này. Đường thẳng nét đứt có dấu đúng tại hai trong ba điểm và có dấu sai tại điểm 1.
:::

Tiêu chuẩn nói về mọi $q \in V$. Đối với một không gian hữu hạn chiều, tiêu chuẩn này có một dạng hữu hạn. Ta cần một bổ đề về các tổ hợp lồi, tức là các tổng $\sum \lambda_i s_i$ với $\lambda_i \ge 0$ và $\sum \lambda_i = 1$.

::: lemma lem:chba-hull (Một dạng tuyến tính hoặc một tổ hợp) {lean="none: Mathlib có định lý Carathéodory dưới tên convexHull_eq_union và định lý tách dưới tên geometric_hahn_banach_point_closed; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $S \subset \mathbb{R}^n$ compact và khác rỗng. Khi đó có đúng một trong hai điều sau xảy ra.

1. Có một $y \in \mathbb{R}^n$ sao cho $y \cdot s > 0$ với mọi $s \in S$.
2. Có $k \le n + 1$ điểm khác nhau $s_1, \dots, s_k \in S$ và các số $\lambda_i > 0$ với $\sum_{i=1}^k \lambda_i = 1$ và $\sum_{i=1}^k \lambda_i s_i = 0$.
:::

::: proof
Cả hai điều không thể cùng xảy ra, vì khi đó $\sum \lambda_i \, y \cdot s_i$ sẽ vừa dương vừa bằng 0.

*Nhiều nhất $n + 1$ điểm.* Cho $z = \sum_{i=1}^k \lambda_i s_i$ là một tổ hợp lồi của các điểm của $S$ với $k$ nhỏ nhất có thể. Khi đó mọi $\lambda_i > 0$, và các $s_i$ khác nhau. Giả sử $k \ge n + 2$. Có $k - 1 > n$ vectơ $s_i - s_k$ với $i < k$, nên chúng phụ thuộc tuyến tính. Vậy có các số $\mu_1, \dots, \mu_k$, không phải tất cả bằng 0, với $\sum \mu_i s_i = 0$ và $\sum \mu_i = 0$. Có một $\mu_i$ nào đó dương. Gọi $t$ là số nhỏ nhất trong các thương $\lambda_i / \mu_i$ với $\mu_i > 0$. Khi đó $z = \sum (\lambda_i - t\mu_i) s_i$ là một tổ hợp lồi có ít nhất một hệ số bằng 0. Điều này mâu thuẫn với cách chọn $k$. Vậy $k \le n + 1$.

*Bao lồi là compact.* Gọi $H$ là tập mọi tổ hợp lồi của các điểm của $S$. Theo bước thứ nhất, $H$ là ảnh qua một ánh xạ liên tục của tập compact gồm mọi $(\lambda, s_1, \dots, s_{n+1})$ với $\lambda_i \ge 0$, $\sum \lambda_i = 1$ và $s_i \in S$. Vậy $H$ compact (@thm:mcont-compact-image).

Nếu $0 \in H$ thì điều 2 xảy ra. Nếu $0 \notin H$, gọi $y$ là một điểm của $H$ có chuẩn nhỏ nhất. Với $s \in S$ và $0 < t \le 1$, điểm $y + t(s - y)$ thuộc $H$, nên $|y|^2 \le |y + t(s - y)|^2 = |y|^2 + 2t \, y \cdot (s - y) + t^2 |s - y|^2$. Ta chia cho $t$ rồi cho $t \to 0$. Ta được $y \cdot s \ge |y|^2 > 0$, đó là điều 1.
:::

::: proposition prop:chba-certificate (Một chứng nhận hữu hạn) {lean="none: Mathlib không có tiêu chuẩn nào cho xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V \subseteq C(K)$ là một không gian tuyến tính có số chiều $n \ge 1$, cho $f \in C(K)$ với $f \notin V$, và cho $p \in V$. Đặt $e = f - p$ và $d = \lVert e \rVert$. Khi đó $p$ là một xấp xỉ tốt nhất khi và chỉ khi có $k \le n + 1$ điểm khác nhau $x_1, \dots, x_k$ với $|e(x_i)| = d$ và các số $\lambda_i > 0$ với $\sum_{i=1}^k \lambda_i = 1$ và
$$ \sum_{i=1}^k \lambda_i \, \operatorname{sgn} e(x_i) \, v(x_i) = 0 \qquad \text{với mọi } v \in V . $$ {#eq:chba-certificate}
Nếu $V$ là một không gian Haar thì $k = n + 1$.
:::

::: proof
Giả sử có những điểm như vậy. Với $u \in V$, ta dùng @eq:chba-certificate cho $v = p - u$ và được
$$ d = \sum_{i=1}^k \lambda_i \operatorname{sgn} e(x_i) \, e(x_i) = \sum_{i=1}^k \lambda_i \operatorname{sgn} e(x_i) \, (f - u)(x_i) \le \lVert f - u \rVert . $$
Vậy $p$ là tốt nhất. Để chứng minh chiều ngược lại, cho $v_1, \dots, v_n$ là một cơ sở của $V$, và gọi $S$ là tập các vectơ $e(x) \, (v_1(x), \dots, v_n(x))$ với $x \in E$, trong đó $E = \{ |e| = d \}$. Là ảnh của một tập compact, $S$ compact. Nếu @lem:chba-hull cho một $y$ với $y \cdot s > 0$ trên $S$, thì $q = \sum_j y_j v_j$ sẽ có $eq > 0$ trên $E$, trái với @thm:chba-kolmogorov. Vậy 0 là một tổ hợp lồi của $k \le n + 1$ điểm của $S$, với $\lambda_i > 0$. Đây là @eq:chba-certificate, đã nhân với $d > 0$.

Cho $V$ là một không gian Haar, và giả sử $k \le n$. Theo @lem:chba-interpolation có một $v \in V$ sao cho $v(x_i) = \operatorname{sgn} e(x_i)$ với mọi $i$. Khi đó tổng trong @eq:chba-certificate là $\sum \lambda_i = 1$, một mâu thuẫn.
:::

Các điểm và các số này là một chứng nhận. Ai có chúng thì có thể kiểm tra bằng một phép tính hữu hạn rằng $p$ là tốt nhất.

## Các trọng số có dấu xen kẽ

Bây giờ cho $K = [a, b]$, hoặc cho $K$ là một đường tròn. Ta viết đường tròn là $[0, 2\pi)$ và nói rằng các điểm $0 \le x_0 < x_1 < \dots < x_n < 2\pi$ được xếp theo thứ tự. Trên đường tròn, cung đi tiếp từ $x_n$ đến $x_0$ không chứa $x_i$ nào khác.

::: lemma lem:chba-weights (Các trọng số) {lean="none: Mathlib có các trọng số của phép nội suy Lagrange cho các đa thức dưới tên Lagrange.nodalWeight, nhưng không có cho các không gian Haar"}
Cho $V$ là một không gian Haar có số chiều $n$ trên $K$, và cho $x_0, \dots, x_n$ là các điểm khác nhau. Các số thực $c_0, \dots, c_n$ với
$$ \sum_{i=0}^n c_i \, v(x_i) = 0 \qquad \text{với mọi } v \in V $$ {#eq:chba-weights}
lập thành một không gian có số chiều 1, và nếu chúng không phải tất cả bằng 0 thì không số nào trong chúng bằng 0. Nếu $K$ là một đoạn hoặc một đường tròn và các điểm được xếp theo thứ tự, thì $c_i c_{i+1} < 0$ với $0 \le i < n$.
:::

::: proof
Có $n + 1$ ánh xạ tuyến tính $v \mapsto v(x_i)$ trên không gian $V$ có số chiều $n$, nên chúng phụ thuộc tuyến tính, và do đó có một nghiệm $c$ khác 0. Nếu $c_j = 0$, lấy $v \in V$ với $v(x_i) = c_i$ cho $n$ chỉ số $i \ne j$. Khi đó @eq:chba-weights là $\sum c_i^2 = 0$, nên $c = 0$. Nếu $c$ và $c'$ là hai nghiệm khác 0, thì $c_0' c - c_0 c'$ là một nghiệm có thành phần đầu tiên bằng 0. Vậy nghiệm này bằng 0, và số chiều là 1.

Bây giờ giả sử các điểm được xếp theo thứ tự và $0 \le i < n$. Theo @lem:chba-interpolation có một $v \in V$ với $v(x_i) = 1$ và $v(x_j) = 0$ cho $n - 1$ chỉ số $j$ khác $i$ và $i + 1$. Đó là tất cả các không điểm của $v$. Vậy $v$ không có không điểm nào giữa $x_i$ và $x_{i+1}$, và $v(x_{i+1}) > 0$ theo định lý giá trị trung gian (@thm:intermediate-value). Từ $c_i v(x_i) + c_{i+1} v(x_{i+1}) = 0$ ta được $c_i c_{i+1} < 0$.
:::

Đối với các đa thức bậc nhiều nhất là $n - 1$, các trọng số là $c_i = \prod_{j \ne i} (x_i - x_j)^{-1}$. Thật vậy, $\sum c_i v(x_i)$ là hệ số của $x^n$ trong đa thức nội suy của $v$ tại $n + 1$ điểm (@prop:dual-lagrange), và đa thức này chính là $v$. Các dấu xen kẽ, đúng như bổ đề nói.

Trên một đường tròn, với $n \ge 2$, bổ đề cũng đúng cho cặp $x_n$, $x_0$, với cùng chứng minh. Vậy các dấu xen kẽ quanh cả đường tròn, và số điểm $n + 1$ là số chẵn. Một không gian Haar trên một đường tròn có số chiều lẻ.

::: proposition prop:chba-lower-bound (Cận dưới) {lean="none: Mathlib không có cận dưới của de la Vallée Poussin; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V$ là một không gian Haar có số chiều $n$ trên $[a, b]$ hoặc trên một đường tròn, cho $f \in C(K)$ và $q \in V$. Giả sử $f - q$ khác 0 tại các điểm $x_0 < \dots < x_n$ và có dấu xen kẽ tại các điểm này. Với các trọng số $c_i$ của @eq:chba-weights,
$$ \min_i |f(x_i) - q(x_i)| \le \frac{\sum_i |c_i| \, |f(x_i) - q(x_i)|}{\sum_i |c_i|} = \frac{\big| \sum_i c_i f(x_i) \big|}{\sum_i |c_i|} \le \operatorname{dist}(f, V) . $$ {#eq:chba-lower-bound}
Bất đẳng thức cuối cùng đúng với mọi bộ điểm, kể cả khi không có $q$.
:::

::: proof
Biểu thức thứ nhất không vượt quá biểu thức thứ hai, vì biểu thức thứ hai là một trung bình có trọng số. Theo @lem:chba-weights, các số $c_i (f - q)(x_i)$ đều cùng dấu, nên $\sum |c_i| |(f - q)(x_i)| = |\sum c_i (f - q)(x_i)|$, và số này là $|\sum c_i f(x_i)|$ theo @eq:chba-weights. Tương tự, với mỗi $u \in V$,
$$ \Big| \sum_i c_i f(x_i) \Big| = \Big| \sum_i c_i (f - u)(x_i) \Big| \le \lVert f - u \rVert \sum_i |c_i| . $$
:::

::: example ex:chba-rounded (Một đa thức đã làm tròn)
Cho $q(x) = 0.99 + 1.13 x + 0.554 x^2$. Tại các điểm $-1$, $-0.44$, $0.56$, $1$, sai số $e^x - q(x)$ là $-0.046121$, $0.043982$, $-0.045862$, $0.044282$. Các dấu xen kẽ, nên $E_2(e^x) \ge 0.04398$. Các trọng số $|c_i|$, chia cho tổng của chúng, là $0.141026$, $0.305556$, $0.358974$, $0.194444$, và trung bình có trọng số là $0.0450167$. Sai số lớn nhất của $q$ trên $[-1, 1]$ là $0.0461206$, tại $-1$. Vậy bốn giá trị của hàm mũ chỉ ra rằng
$$ 0.0450167 \le E_2(e^x) \le 0.0461206 . $$
Giá trị đúng là $0.0450174$. Trung bình có trọng số gần giá trị này hơn nhiều so với giá trị nhỏ nhất $0.04398$.
:::

## Định lý luân phiên

::: theorem thm:chba-alternation (Sự luân phiên) {lean="none: Mathlib không có định lý luân phiên; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V$ là một không gian Haar có số chiều $n$ trên $K$, trong đó $K$ là $[a, b]$ hoặc một đường tròn. Cho $f \in C(K)$ với $f \notin V$, và cho $p \in V$. Khi đó $p$ là xấp xỉ tốt nhất của $f$ khi và chỉ khi có các điểm $x_0 < x_1 < \dots < x_n$ trong $K$ và một dấu $\sigma \in \{1, -1\}$ với
$$ f(x_i) - p(x_i) = \sigma \, (-1)^i \, \lVert f - p \rVert \qquad (0 \le i \le n) . $$ {#eq:chba-alternation}
:::

::: proof
Nếu có các điểm ấy, thì @prop:chba-lower-bound với $q = p$ cho $\lVert f - p \rVert \le \operatorname{dist}(f, V)$. Vậy $p$ là tốt nhất. Bây giờ giả sử $p$ là tốt nhất. Theo @prop:chba-certificate có $n + 1$ điểm với $|e(x_i)| = \lVert e \rVert$, trong đó $e = f - p$, và các số $\lambda_i > 0$, sao cho $c_i = \lambda_i \operatorname{sgn} e(x_i)$ là nghiệm của @eq:chba-weights. Ta đánh số các điểm theo thứ tự. Theo @lem:chba-weights, dấu của các $c_i$ xen kẽ, nên dấu của các $e(x_i)$ cũng vậy.
:::

Đây là **định lý luân phiên cho không gian Haar**. Với $V = \mathcal{P}_n$, định lý nói về $n + 2$ điểm và chính là định lý của N3. Các điểm như trong @eq:chba-alternation được gọi là một *bộ điểm luân phiên* của $p$. Đối với các đa thức lượng giác bậc nhiều nhất là $m$, một bộ điểm luân phiên có $2m + 2$ điểm. @fig:chba-alternation cho thấy một bộ điểm luân phiên với $V = \mathcal{P}_5$.

::: figure fig:chba-alternation {fig=n23-chba-alternation width=0.9}
Sai số của đa thức tốt nhất bậc 5 cho $e^x$ trên $[-1, 1]$. Sai số nhận các giá trị $\pm 4.5206 \cdot 10^{-5}$ với dấu xen kẽ tại bảy điểm: $-1$, $-0.8602$, $-0.4824$, $0.0237$, $0.5179$, $0.8720$ và $1$.
:::

Đối với các đa thức, có một cách nhìn trực tiếp về định lý. Giả sử các giá trị cực trị của sai số chỉ đổi dấu $m \le n$ lần, với các chỗ đổi dấu tại $z_1 < \dots < z_m$. Khi đó $q(x) = \pm (z_1 - x) \cdots (z_m - x)$ thuộc $\mathcal{P}_n$ và có cùng dấu với sai số tại mọi điểm cực trị. Vậy sai số chưa phải là nhỏ nhất. Chỉ khi có $n + 1$ lần đổi dấu thì bậc của $q$ mới quá lớn.

::: example ex:chba-exponential-space (Một xấp xỉ tốt nhất không phải là đa thức)
Cho $V$ là không gian sinh bởi $1$ và $e^x$ trên $[0, 1]$, một không gian Haar có số chiều 2, và cho $f(x) = x$. Sai số $g(x) = x - \alpha - \beta e^x$ với $\beta > 0$ là hàm lõm. Ta tìm ba điểm $0$, $t$, $1$ với các dấu $-$, $+$, $-$. Từ $g(0) = g(1)$ ta được $\beta = \frac{1}{e - 1}$, và $g'(t) = 0$ cho $t = \ln(e - 1) = 0.541325$. Khi đó điều kiện $g(t) = -g(0)$ cho $\alpha = \frac12 (t - 1 - \beta) = -0.520326$ và
$$ \operatorname{dist}(x, V) = \tfrac12 \Big( \ln (e - 1) - 1 + \frac{1}{e - 1} \Big) = 0.0616508 . $$
Theo @thm:chba-alternation, đây là xấp xỉ tốt nhất, và theo @thm:chba-haar, đây là xấp xỉ tốt nhất duy nhất.
:::

::: check chk:chba-alternation
1. Sai số của một đa thức bậc 3 có giá trị tuyệt đối lớn nhất là $0.1$, đạt tại năm điểm với các dấu $+$, $-$, $-$, $+$, $-$. Đa thức này có phải là đa thức tốt nhất bậc 3 không?
2. Cho $f(\theta) = \cos 3\theta$ trên đường tròn. Xấp xỉ tốt nhất của hàm này bằng các đa thức lượng giác bậc nhiều nhất là 2 là gì, và bộ điểm luân phiên là gì?
3. Những điểm nào và những số $\lambda_i$ nào chứng nhận rằng $\lambda x$ với $0 < \lambda < 2$ là một xấp xỉ tốt nhất của 1 trên $[0, 1]$?
:::

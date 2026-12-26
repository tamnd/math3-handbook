---
title: "Tính bất biến đồng luân"
source: content/G5-algebraic-topology/06-singular-homology/05-shom-invariance.md
source_hash: "87a0e499"
translator: agent
reviewed_by: ""
---

Nhóm cơ bản không thay đổi qua đồng luân (@thm:fgrp-homotopy-invariance). Đồng điều có cùng tính chất đó, và đây là công cụ chính để tính đồng điều kỳ dị mà không cần liệt kê các đơn hình kỳ dị. Chứng minh cắt một lăng trụ thành các đơn hình và biến một phép đồng luân thành một đồng luân xích.

## Lăng trụ

Cho $F \colon X \times I \to Y$ là một phép đồng luân từ $f$ tới $g$, sao cho $F(x, 0) = f(x)$ và $F(x, 1) = g(x)$. Một đơn hình kỳ dị $\sigma \colon \Delta^n \to X$ cho ánh xạ $F \circ (\sigma \times \mathrm{id}) \colon \Delta^n \times I \to Y$. Đáy của nó là $f \circ \sigma$ và đỉnh trên của nó là $g \circ \sigma$. Lăng trụ $\Delta^n \times I$ không phải là một đơn hình, nhưng nó là hợp của $n + 1$ đơn hình $n + 1$ chiều (@fig:shom-prism).

Đặt $v_i = (e_i, 0)$ và $w_i = (e_i, 1)$ trong $\mathbb{R}^{n+1} \times \mathbb{R}$, là các đỉnh của đáy và của mặt trên. Với $0 \le i \le n$, ánh xạ afin $[v_0, \ldots, v_i, w_i, \ldots, w_n] \colon \Delta^{n+1} \to \Delta^n \times I$ leo từ đáy lên mặt trên dọc theo cạnh thẳng đứng phía trên $e_i$. Ảnh của nó nằm trong lăng trụ, vì lăng trụ lồi.

::: figure fig:shom-prism {fig=g5-shom-prism width=0.9}
Các lăng trụ $\Delta^1 \times I$ và $\Delta^2 \times I$ được cắt thành các đơn hình. Bên trái là hai tam giác $[v_0, w_0, w_1]$ và $[v_0, v_1, w_1]$. Bên phải là ba tứ diện $[v_0, w_0, w_1, w_2]$, $[v_0, v_1, w_1, w_2]$ và $[v_0, v_1, v_2, w_2]$, mỗi tứ diện được tô bóng trong một bản sao riêng của lăng trụ.
:::

::: proposition prop:shom-prism (Toán tử lăng trụ) {lean="none: Mathlib có đồng luân xích của một đồng luân, nhưng không có công thức của nó qua toán tử lăng trụ"}
Cho $F \colon X \times I \to Y$ là một phép đồng luân từ $f$ tới $g$. Với một đơn hình kỳ dị $\sigma \colon \Delta^n \to X$, đặt
$$ P \sigma = \sum_{i=0}^{n} (-1)^i \, F \circ (\sigma \times \mathrm{id}) \circ [v_0, \ldots, v_i, w_i, \ldots, w_n] , $$ {#eq:shom-prism}
và mở rộng $P$ lên các xích theo tính tuyến tính. Khi đó $P \colon C_n(X) \to C_{n+1}(Y)$ thỏa mãn
$$ \partial P + P \partial = g_\sharp - f_\sharp . $$
Vậy $P$ là một đồng luân xích từ $f_\sharp$ tới $g_\sharp$.
:::

::: proof
Cố định $\sigma$, và viết $[u_0, \ldots, u_k]$ cho đơn hình kỳ dị $F \circ (\sigma \times \mathrm{id}) \circ [u_0, \ldots, u_k]$. Đơn hình $[v_0, \ldots, v_i, w_i, \ldots, w_n]$ có $n + 2$ đỉnh. Bỏ $v_j$ với $j \le i$ đi cho mặt số $j$, và bỏ $w_j$ với $j \ge i$ đi cho mặt số $j + 1$. Vậy
$$ \partial P \sigma = \sum_{j \le i} (-1)^{i+j} [v_0, \ldots, \hat{v}_j, \ldots, v_i, w_i, \ldots, w_n] + \sum_{j \ge i} (-1)^{i+j+1} [v_0, \ldots, v_i, w_i, \ldots, \hat{w}_j, \ldots, w_n] . $$
Trước hết xét các số hạng với $j = i$. Tổng thứ nhất cho $[v_0, \ldots, v_{i-1}, w_i, \ldots, w_n]$ với dấu $+1$, và tổng thứ hai cho $[v_0, \ldots, v_i, w_{i+1}, \ldots, w_n]$ với dấu $-1$. Số hạng của tổng thứ nhất với chỉ số $i \ge 1$ triệt tiêu số hạng của tổng thứ hai với chỉ số $i - 1$. Còn lại hai số hạng: $[w_0, \ldots, w_n] = g \circ \sigma$ ứng với $i = 0$, và $-[v_0, \ldots, v_n] = -f \circ \sigma$ ứng với $i = n$.

Bây giờ tính $P \partial \sigma = \sum_j (-1)^j P(\sigma \circ \delta_j)$. Ánh xạ $\delta_j \times \mathrm{id}$ gửi các đỉnh của $\Delta^{n-1} \times I$ tới các đỉnh của $\Delta^n \times I$ khác $v_j$ và $w_j$. Vậy $P(\sigma \circ \delta_j)$ là tổng theo $k$ của $(-1)^k$ nhân với $[v_0, \ldots, v_k, w_k, \ldots, \hat{w}_j, \ldots, w_n]$ khi $k < j$, và với $[v_0, \ldots, \hat{v}_j, \ldots, v_{k+1}, w_{k+1}, \ldots, w_n]$ khi $k \ge j$. Với $i = k$ trong trường hợp thứ nhất và $i = k + 1$ trong trường hợp thứ hai,
$$ P \partial \sigma = \sum_{i < j} (-1)^{i+j} [v_0, \ldots, v_i, w_i, \ldots, \hat{w}_j, \ldots, w_n] + \sum_{j < i} (-1)^{i+j-1} [v_0, \ldots, \hat{v}_j, \ldots, v_i, w_i, \ldots, w_n] . $$
Đây là các số hạng của $\partial P \sigma$ với $j \ne i$, mỗi số hạng mang dấu ngược lại. Vậy $\partial P \sigma = g \circ \sigma - f \circ \sigma - P \partial \sigma$.
:::

Ở các bậc thấp, công thức hiện ra rõ ràng. Với một điểm $x$, tức là một đơn hình kỳ dị $0$ chiều, $P x$ là đường đi $t \mapsto F(x, t)$ từ $f(x)$ tới $g(x)$, và $\partial P x = g(x) - f(x)$. Với một đường đi $\sigma$, $P \sigma$ là hình vuông $F \circ (\sigma \times \mathrm{id})$ được cắt thành các tam giác $[v_0, w_0, w_1]$ và $[v_0, v_1, w_1]$, với các dấu $+1$ và $-1$. Biên của nó là cạnh trên $g \circ \sigma$, trừ cạnh đáy $f \circ \sigma$, cộng cạnh trái $[v_0, w_0]$, trừ cạnh phải $[v_1, w_1]$. Các đường chéo triệt tiêu nhau. Hai cạnh thẳng đứng cho $[v_0, w_0] - [v_1, w_1] = -P(\partial \sigma)$.

## Các ánh xạ đồng luân

::: theorem thm:shom-homotopy-invariance (Tính bất biến đồng luân)
Nếu $f, g \colon X \to Y$ đồng luân thì $f_* = g_* \colon H_n(X) \to H_n(Y)$ với mọi $n$, và điều tương tự đúng với đồng điều rút gọn. Nếu $f \colon X \to Y$ là một tương đương đồng luân thì $f_* \colon H_n(X) \to H_n(Y)$ là một đẳng cấu với mọi $n$, và $f_* \colon \tilde{H}_n(X) \to \tilde{H}_n(Y)$ cũng vậy.
:::

::: proof
Theo @prop:shom-prism, các ánh xạ xích $f_\sharp$ và $g_\sharp$ đồng luân xích với nhau, nên $f_* = g_*$ theo @prop:shom-chain-homotopy. Với đồng điều rút gọn, dùng $P$ ở các bậc $n \ge 0$ và ánh xạ không $\tilde{C}_{-1}(X) \to C_0(Y)$ ở bậc $-1$. Ở bậc $-1$, cả $f_\sharp$ lẫn $g_\sharp$ đều là ánh xạ đồng nhất của $\mathbb{Z}$, và cả hai vế của đồng nhất thức đều bằng $0$. Ở bậc $0$, đồng nhất thức có dạng $\partial P x = g(x) - f(x)$, và đẳng thức này đúng.

Cho $g \colon Y \to X$ là một nghịch đảo đồng luân của $f$ (@def:htpy-equivalence). Khi đó $g \circ f \simeq \mathrm{id}_X$ và $f \circ g \simeq \mathrm{id}_Y$. Theo phần thứ nhất và @lem:shom-functor, $g_* f_* = (g \circ f)_* = \mathrm{id}$ và $f_* g_* = \mathrm{id}$. Vậy $f_*$ là một đẳng cấu với nghịch đảo $g_*$. Các ánh xạ trên đồng điều rút gọn cũng có tính hàm tử, vì $(g \circ f)_\sharp = g_\sharp f_\sharp$ trên các phức tăng cường. Vậy cùng lập luận đó, cùng với phần thứ nhất cho đồng điều rút gọn, cho đẳng cấu trên $\tilde{H}_n$.
:::

::: lean thm:shom-homotopy-invariance
:::

::: corollary cor:shom-contractible (Không gian co rút được)
Nếu $X$ co rút được thì $\tilde{H}_n(X) = 0$ với mọi $n$. Vậy $H_0(X) \cong \mathbb{Z}$ và $H_n(X) = 0$ khi $n \ge 1$.
:::

::: proof
Một không gian co rút được thì tương đương đồng luân với một điểm $P$ (@def:htpy-contractible). Theo @thm:shom-homotopy-invariance, đồng điều rút gọn của nó là đồng điều rút gọn của $P$, và đồng điều này bằng $0$ theo @thm:shom-point.
:::

::: lean cor:shom-contractible
:::

## Các ví dụ

Mỗi tập con lồi khác rỗng của $\mathbb{R}^n$ là co rút được theo @prop:htpy-convex. Vậy $\mathbb{R}^n$, đĩa $D^n$ và đơn hình $\Delta^n$ có đồng điều của một điểm. Mỗi nón $C X$ (@prop:htpy-cone-contractible) cũng vậy, và mặt cầu vô hạn chiều $S^\infty$ (@prop:cw-s-infinity) cũng vậy, dù nó chứa mọi mặt cầu $S^n$.

Một phép co rút biến dạng là một tương đương đồng luân (@lem:htpy-deformation-equivalence). Không gian bị thủng $\mathbb{R}^n \setminus \{ 0 \}$ co rút biến dạng lên $S^{n-1}$ (@prop:htpy-punctured-space), nên $H_k(\mathbb{R}^n \setminus \{ 0 \}) \cong H_k(S^{n-1})$ với mọi $k$. Dải Möbius co rút biến dạng lên đường tròn giữa của nó (@ex:htpy-mobius), nên nó có đồng điều của $S^1$. Đồ thị theta và hình số tám có cùng kiểu đồng luân (@prop:htpy-theta), nên chúng có cùng đồng điều, và @sec:shom-examples đã tìm ra đồng điều đó cho đồ thị theta. Trụ ánh xạ của một ánh xạ $f \colon X \to Y$ co rút biến dạng lên $Y$ (@thm:htpy-mapping-cylinder), nên nó có đồng điều của $Y$.

Định lý cho một phép thử về kiểu đồng luân. Hai không gian có các nhóm đồng điều khác nhau thì có các kiểu đồng luân khác nhau, và đặc biệt chúng không đồng phôi. Ta chưa biết đồng điều kỳ dị của $S^1$ hay $S^2$. Mục 6.6 suy ra $H_1(S^1) \cong \mathbb{Z}$ từ $\pi_1$. Chương 7 tính $H_n(S^k)$ với mọi $n$ và $k$ bằng phép cắt bỏ, và thấy rằng $\tilde{H}_n(S^k)$ bằng $\mathbb{Z}$ khi $n = k$ và bằng $0$ trong các trường hợp khác. Khi đó không có hai mặt cầu nào có cùng kiểu đồng luân, và không mặt cầu nào co rút được.

::: check chk:shom-invariance
1. Với một điểm $x$ và một phép đồng luân $F$, $P x$ là gì, và $\partial P x$ là gì?
2. Hãy viết $P \sigma$ với một đơn hình kỳ dị $1$ chiều $\sigma$ thành một tổng có dấu của hai đơn hình kỳ dị $2$ chiều.
3. Hãy dùng @cor:shom-contractible để tìm đồng điều của nón trên đường tròn.
:::

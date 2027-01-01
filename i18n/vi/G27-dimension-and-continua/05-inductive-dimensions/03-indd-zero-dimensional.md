---
title: "Các không gian 0 chiều"
source: content/G27-dimension-and-continua/05-inductive-dimensions/03-indd-zero-dimensional.md
source_hash: "51ae9fa3"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, mọi không gian đều là không gian mêtric khả li. Mục này chỉ ra rằng các không gian 0 chiều chính là các không gian con của tập Cantor, và rằng tính hoàn toàn không liên thông là một tính chất yếu hơn.

## Tập Cantor là phổ dụng

Ta dùng khối lập phương Cantor $\{ 0, 1 \}^{\mathbb{N}}$ gồm các dãy $a = (a_0, a_1, \dots)$ với tôpô tích. Ánh xạ $h(a) = \sum_{k \ge 0} 2 a_k 3^{-(k+1)}$ là một phép đồng phôi lên tập Cantor $C$ (@thm:tych-cantor-cube). Với một từ hữu hạn $w = w_0 \cdots w_{L-1}$ gồm các chữ số 0 và 1, tập trụ $[w]$ là tập các $a$ với $a_k = w_k$ khi $k < L$. Nó vừa mở vừa đóng, vì phần bù của nó là một hợp hữu hạn các tập trụ. Các tập trụ tạo thành một cơ sở, nên $\operatorname{ind} C = 0$.

::: theorem thm:indd-universal-zero (Tập Cantor là phổ dụng) {lean="none: Mathlib has ZeroDimensionalSpace and zeroDimensionalSpace_iff_isTopologicalBasis_isClopen; the embedding in the Cantor set is not yet tied"}
Một không gian mêtric khả li $X$ với $\operatorname{ind} X \le 0$ đồng phôi với một không gian con của tập Cantor $C$. Ngược lại, mỗi không gian con của $C$ có $\operatorname{ind} \le 0$.
:::

::: proof
Chiều ngược lại suy ra từ $\operatorname{ind} C = 0$ và @lem:indd-subspace.

Cho $X \ne \varnothing$. Theo @prop:indd-zero, phần 1, $X$ có một cơ sở đếm được gồm các tập vừa mở vừa đóng. Liệt kê nó thành $U_0, U_1, U_2, \dots$, có lặp lại nếu cơ sở hữu hạn. Định nghĩa $g \colon X \to \{ 0, 1 \}^{\mathbb{N}}$ bởi $g(x)_i = 1$ nếu $x \in U_i$ và $g(x)_i = 0$ nếu $x \notin U_i$.

Mỗi tọa độ $x \mapsto g(x)_i$ liên tục, vì $U_i$ và $X \setminus U_i$ đều mở. Vậy $g$ liên tục. Cho $x \ne y$. Tập $X \setminus \{ y \}$ mở và chứa $x$, nên có một $U_i$ với $x \in U_i$ và $y \notin U_i$. Khi đó $g(x)_i \ne g(y)_i$, và $g$ là đơn ánh.

Với mỗi $i$, $g(U_i) = g(X) \cap \{ a : a_i = 1 \}$, và tập này mở trong $g(X)$. Mỗi tập mở $V \subseteq X$ là một hợp của các tập $U_i$, và $g$ là đơn ánh, nên $g(V)$ là hợp của các tập $g(U_i)$ và mở trong $g(X)$. Vậy $g$ là một phép đồng phôi lên $g(X)$, và $h \circ g$ nhúng $X$ vào $C$.
:::

::: example ex:indd-cantor-square (Bình phương của tập Cantor)
Ánh xạ $\alpha(a) = ((a_0, a_2, a_4, \dots), (a_1, a_3, a_5, \dots))$ là một song ánh từ $\{ 0, 1 \}^{\mathbb{N}}$ lên $\{ 0, 1 \}^{\mathbb{N}} \times \{ 0, 1 \}^{\mathbb{N}}$. Mỗi tọa độ của $\alpha(a)$ là một tọa độ của $a$, và mỗi tọa độ của $a$ là một tọa độ của $\alpha(a)$. Vậy $\alpha$ và $\alpha^{-1}$ liên tục, và $C \times C$ đồng phôi với $C$. Ánh xạ $\alpha$ mang tập trụ của một từ có độ dài $2m$ lên một tích của hai tập trụ của các từ có độ dài $m$ (@fig:indd-cantor-tree). Gói `examples/G27/cantor` tính $\alpha$, ánh xạ ngược của nó và các phủ vừa mở vừa đóng bởi các tập trụ.
:::

::: figure fig:indd-cantor-tree {fig=g27-indd-cantor-tree width=0.95}
Bên trái là bốn tầng đầu của cây nhị phân. Mỗi nút là một từ $w$, và các lá bên dưới nó cho tập trụ $[w]$; hàng dưới cùng là các đoạn tương ứng của tập Cantor. Bên phải, ánh xạ chữ số xen kẽ gửi tập trụ $[0110]$ thành tích của các tập trụ $[01]$ và $[10]$, một hình vuông nhỏ trong $C \times C$.
:::

## Định lý Brouwer

Tập Cantor là compact, 0 chiều, và không có điểm cô lập (@thm:cpt-cantor-set). Brouwer đã chứng minh rằng ba tính chất này xác định nó [@brouwer1910]. Chứng minh dựng những phân hoạch ngày càng mịn của một không gian thành các mảnh vừa mở vừa đóng, được đánh nhãn bằng các từ như các tập trụ.

::: proposition prop:indd-cantor-unique (Định lý Brouwer) {lean="none: Mathlib has ZeroDimensionalSpace and TotallyDisconnectedSpace; Brouwer's characterization of the Cantor set is not yet tied"}
Cho $X$ là một không gian mêtric compact khác rỗng với $\operatorname{ind} X \le 0$ và không có điểm cô lập. Khi đó $X$ đồng phôi với tập Cantor.
:::

::: proof
Bước 1. Cho $K \subseteq X$ là một tập vừa mở vừa đóng khác rỗng và $\varepsilon > 0$. Khi đó $K$ là hợp của hữu hạn tập vừa mở vừa đóng khác rỗng, rời nhau, có đường kính nhỏ hơn $\varepsilon$. Với mỗi $x \in K$, chọn một tập vừa mở vừa đóng $U_x$ với $x \in U_x \subseteq K \cap B(x, \varepsilon/3)$; đường kính của nó nhỏ hơn $\varepsilon$. Tập $K$ đóng trong không gian compact $X$, nên nó compact, và có hữu hạn tập trong số đó, $U_1, \dots, U_r$, phủ nó. Các tập $U_i \setminus (U_1 \cup \dots \cup U_{i-1})$ vừa mở vừa đóng và rời nhau, và các tập khác rỗng trong số đó cho điều cần có.

Bước 2. Cho $K \subseteq X$ là một tập vừa mở vừa đóng khác rỗng và $N \ge 1$. Khi đó $K$ là hợp của $N$ tập vừa mở vừa đóng khác rỗng, rời nhau. Ta dùng quy nạp theo $N$, và trường hợp $N = 1$ là rõ. Giả sử đã có $N$ mảnh như vậy; lấy một mảnh trong số đó, $P$. Nó mở trong $X$, nên nó không phải là một điểm duy nhất, vì $X$ không có điểm cô lập. Lấy $p \ne q$ trong $P$, và một tập vừa mở vừa đóng $U$ với $p \in U \subseteq P \setminus \{ q \}$. Khi đó $U$ và $P \setminus U$ khác rỗng và vừa mở vừa đóng, và chúng thay thế cho $P$.

Bước 3. Cho $K_1, \dots, K_s$ là các tập vừa mở vừa đóng khác rỗng và $\varepsilon > 0$. Khi đó có một $m \ge 1$ sao cho mỗi $K_j$ là hợp của đúng $2^m$ tập vừa mở vừa đóng khác rỗng, rời nhau, có đường kính nhỏ hơn $\varepsilon$. Theo Bước 1, $K_j$ là hợp của $r_j$ tập như vậy. Chọn $m \ge 1$ với $2^m \ge r_j$ với mỗi $j$. Chia một trong $r_j$ mảnh của $K_j$ thành $2^m - r_j + 1$ mảnh theo Bước 2. Các mảnh mới nằm trong mảnh cũ, nên đường kính của chúng nhỏ hơn $\varepsilon$, và bây giờ $K_j$ có $2^m$ mảnh.

Bước 4. Ta dựng các số nguyên $0 = L_0 < L_1 < L_2 < \dots$ và, với mỗi từ $w$ có độ dài $L_k$, một tập vừa mở vừa đóng khác rỗng $P_w$. Các tập $P_w$ với $w$ có độ dài $L_k$ rời nhau và phủ $X$, chúng có đường kính nhỏ hơn $2^{-k}$ khi $k \ge 1$, và $P_{wv} \subseteq P_w$. Bắt đầu với $P_{\varnothing} = X$ cho từ rỗng. Khi đã có tầng $k$, áp dụng Bước 3 cho các tập $P_w$ với $\varepsilon = 2^{-(k+1)}$. Bước ấy cho một $m \ge 1$, và ta đánh nhãn $2^m$ mảnh của $P_w$ là $P_{wv}$ với $v$ có độ dài $m$. Đặt $L_{k+1} = L_k + m$.

Bước 5. Với $a \in \{ 0, 1 \}^{\mathbb{N}}$, viết $a | L$ cho từ $a_0 \cdots a_{L-1}$. Các tập $P_{a | L_k}$ đóng, khác rỗng và lồng nhau, nên giao của chúng khác rỗng (@thm:tcpt-fip). Đường kính của chúng dần tới $0$, nên giao ấy là một điểm duy nhất, mà ta gọi là $f(a)$. Nếu $a$ và $b$ trùng nhau ở $L_k$ tọa độ đầu, thì $f(a)$ và $f(b)$ cùng nằm trong $P_{a | L_k}$, nên $d(f(a), f(b)) < 2^{-k}$. Vậy $f$ liên tục.

Nếu $a \ne b$, chúng khác nhau ở một tọa độ nào đó nhỏ hơn một $L_k$ nào đó. Khi đó $P_{a | L_k}$ và $P_{b | L_k}$ rời nhau, nên $f(a) \ne f(b)$. Cho $x \in X$. Ở mỗi tầng, có đúng một mảnh chứa $x$. Mảnh ở tầng $k + 1$ nằm trong một mảnh $P_w$ nào đó ở tầng $k$, và mảnh ấy chứa $x$. Vậy các mảnh này là $P_{a | L_k}$ với một dãy $a$ duy nhất, và $f(a) = x$. Vậy $f$ là một song ánh liên tục từ không gian compact $\{ 0, 1 \}^{\mathbb{N}}$ lên không gian Hausdorff $X$, nên nó là một phép đồng phôi. Cùng với @thm:tych-cantor-cube, $X$ đồng phôi với $C$.
:::

Với các không gian mêtric compact, $\operatorname{ind} X \le 0$ tương đương với tính [[totally-disconnected|hoàn toàn không liên thông]] (@def:mcon-totally-disconnected), theo @exr:indd-compact-zero. Vậy định lý Brouwer cũng đặc trưng $C$ là không gian mêtric compact khác rỗng hoàn toàn không liên thông và không có điểm cô lập. Khi không có tính compact, hai tính chất ấy khác nhau, như ví dụ sau cho thấy.

## Không gian Erdős

Cho $\ell^2$ là không gian Hilbert gồm các dãy số thực $x = (x_1, x_2, \dots)$ với $\lVert x \rVert^2 = \sum_i x_i^2 < \infty$ (@def:ms-sequence-spaces). Ta viết $e_k$ cho dãy có $1$ ở vị trí $k$ và $0$ ở mọi vị trí khác, và $\langle x, y \rangle = \sum_i x_i y_i$.

::: definition def:indd-erdos-space (Không gian Erdős) {lean="none: Mathlib has lp for the space of square-summable sequences; Erdős space is not yet tied"}
**Không gian Erdős** là không gian con $E$ của $\ell^2$ gồm các dãy có mọi tọa độ đều hữu tỉ.
:::

Erdős đã chứng minh rằng $E$ không phải là 0 chiều [@erdos1940]. Hurewicz và Wallman trình bày chứng minh dưới đây [@hurewicz1941, Chapter II, Example II 11; Chapter III, Example III 5]. Với mỗi $x \in E$, phép tịnh tiến $y \mapsto y + x$ ánh xạ $E$ lên $E$ và là một phép đẳng cự. Vậy mọi điểm của $E$ đều trông giống nhau.

::: proposition prop:indd-erdos (Không gian Erdős) {lean="none: Mathlib has TotallyDisconnectedSpace and lp; Erdős space is not yet tied"}
Không gian Erdős $E$ hoàn toàn không liên thông, và $\operatorname{ind} E = 1$.
:::

::: proof
Mỗi ánh xạ tọa độ $x \mapsto x_i$ liên tục trên $\ell^2$, vì $\lvert x_i - y_i \rvert \le \lVert x - y \rVert$.

Hoàn toàn không liên thông. Cho $x \ne y$ trong $E$. Chúng khác nhau ở một vị trí $i$ nào đó, chẳng hạn $x_i < y_i$. Chọn một số vô tỉ $t$ với $x_i < t < y_i$. Tập $\{ z \in E : z_i < t \}$ mở trong $E$, và nó bằng $\{ z \in E : z_i \le t \}$, là một tập đóng, vì không điểm nào của $E$ có $z_i = t$. Nó chứa $x$ và không chứa $y$. Vậy không có tập con liên thông nào của $E$ chứa cả $x$ lẫn $y$, và mỗi thành phần liên thông của $E$ là một điểm.

$\operatorname{ind} E \le 1$. Cho $x \in E$ và $\varepsilon > 0$. Hình cầu mở $B(x, r) \cap E$ với $0 < r < \varepsilon$ có biên trong $E$ nằm trong mặt cầu $\{ z \in E : \lVert z - x \rVert = r \}$. Phép tịnh tiến theo $-x$ ánh xạ tập này lên $S = \{ z \in E : \lVert z \rVert = r \}$. Vậy chỉ cần chỉ ra rằng $\operatorname{ind} S \le 0$.

Cho $y \in S$ và $\rho > 0$. Chọn $\eta > 0$ với $2(\eta^2 + r \eta) < \rho^2$, rồi chọn $N$ với $\sum_{i > N} y_i^2 < \eta^2$, rồi chọn $\delta > 0$ với $2(\eta^2 + r \eta + r \delta \sqrt{N}) < \rho^2$. Cho $z \in S$ với $\lvert z_i - y_i \rvert < \delta$ khi $i \le N$. Theo bất đẳng thức Cauchy-Schwarz, $\sum_{i \le N} \lvert y_i \rvert \le \sqrt{N} r$ và $\lvert \sum_{i > N} z_i y_i \rvert \le r \eta$. Vậy
$$ \begin{aligned} \langle z, y \rangle &= \sum_{i \le N} y_i^2 + \sum_{i \le N} (z_i - y_i) y_i + \sum_{i > N} z_i y_i \\ &\ge r^2 - \eta^2 - \delta \sqrt{N} r - r \eta , \end{aligned} $$
và $\lVert z - y \rVert^2 = 2 r^2 - 2 \langle z, y \rangle \le 2(\eta^2 + r \eta + r \delta \sqrt{N}) < \rho^2$. Bây giờ chọn các số vô tỉ $t_i, s_i$ với $y_i - \delta < t_i < y_i < s_i < y_i + \delta$ khi $i \le N$, và đặt $Q = \{ z \in S : t_i < z_i < s_i \text{ với } i \le N \}$. Khi đó $y \in Q \subseteq B(y, \rho)$, và $Q$ mở trong $S$. Bao đóng của nó trong $S$ nằm trong $\{ z \in S : t_i \le z_i \le s_i \text{ với } i \le N \}$, và tập này bằng $Q$, vì các tọa độ của $z$ đều hữu tỉ. Vậy $Q$ vừa mở vừa đóng trong $S$, và $\operatorname{ind} S \le 0$.

$\operatorname{ind} E \ge 1$. Ta chỉ ra rằng không có tập vừa mở vừa đóng $U$ nào của $E$ với $0 \in U \subseteq \{ z : \lVert z \rVert < 1 \}$. Giả sử $U$ là một tập như vậy. Ta dựng các số hữu tỉ $a_1, a_2, \dots$ sao cho các điểm $p^k = (a_1, \dots, a_k, 0, 0, \dots)$ nằm trong $U$ và $p^k + \frac1k e_k \notin U$; đặt $p^0 = 0$. Khi đã có $p^{k-1} \in U$, xét $q_j = p^{k-1} + \frac{j}{k} e_k$ với $j = 0, 1, \dots, k$. Khi đó $q_0 \in U$, và $\lVert q_k \rVert \ge 1$, nên $q_k \notin U$. Cho $j$ là chỉ số nhỏ nhất với $q_{j+1} \notin U$, và đặt $a_k = j/k$. Khi đó $p^k = q_j \in U$ và $p^k + \frac1k e_k = q_{j+1} \notin U$.

Mỗi $p^k$ nằm trong $U$, nên $\sum_{i \le k} a_i^2 = \lVert p^k \rVert^2 < 1$ với mỗi $k$. Vậy $a = (a_1, a_2, \dots)$ nằm trong $\ell^2$, và nằm trong $E$. Vì $\lVert a - p^k \rVert^2 = \sum_{i > k} a_i^2 \to 0$, ta có $p^k \to a$, và $a \in U$ vì $U$ đóng trong $E$. Nhưng cũng có $p^k + \frac1k e_k \to a$, và các điểm này nằm trong $E \setminus U$, là một tập đóng trong $E$. Vậy $a \notin U$. Điều này sai. Vậy $\operatorname{ind} E \ne 0$, và $E \ne \varnothing$, nên $\operatorname{ind} E = 1$.
:::

Chứng minh cho thấy nhiều hơn thế: nhờ các phép tịnh tiến và các phép co giãn với hệ số hữu tỉ, mỗi tập vừa mở vừa đóng khác rỗng của $E$ đều không bị chặn (@exr:indd-erdos-clopen). Không gian $E$ cũng đồng phôi với $E \times E$ (@exr:indd-erdos-square).

::: check chk:indd-zero-dimensional
1. Viết ra các tập trụ của $\{ 0, 1 \}^{\mathbb{N}}$ có độ dài $2$, và các đoạn của $C$ mà $h$ cho ứng với chúng.
2. Vì sao định lý Brouwer không đúng với không gian $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$?
3. Trong chứng minh rằng $\operatorname{ind} E \ge 1$, vì sao có một $j < k$ với $q_{j+1} \notin U$?
:::

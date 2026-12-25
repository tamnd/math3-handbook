---
title: "Đồng điều tế bào"
source: content/G5-algebraic-topology/08-cellular-homology/03-cell-cellular.md
source_hash: "bf6d1e1f"
translator: agent
reviewed_by: ""
---

Cho $X$ là một phức CW với các khung $X^0 \subseteq X^1 \subseteq \cdots$, và đặt $X^{-1} = \varnothing$. Gọi $J_k$ là tập các ô $k$ chiều của nó, và với $\alpha \in J_k$ gọi $\Phi_\alpha \colon D^k \to X$ và $\varphi_\alpha \colon S^{k-1} \to X^{k-1}$ là ánh xạ đặc trưng và ánh xạ dán của @def:cw-characteristic-map. Chứng minh của @thm:shom-simplicial-singular ở Chương 7 đã dùng các cặp $(X^k, X^{k-1})$ gồm các khung của một phức Delta. Cũng các cặp đó dùng được cho mọi phức CW, và chúng cho các xích tế bào.

Cố định một lần cho tất cả một phần tử sinh $\iota_k$ của $H_k(D^k, S^{k-1})$ với mỗi $k \ge 1$. Nhóm này là cyclic vô hạn, vì dãy của cặp cho $H_k(D^k, S^{k-1}) \cong \tilde{H}_{k-1}(S^{k-1})$, do $D^k$ co rút được. Với $k = 0$, cho $\iota_0$ là lớp của điểm $D^0$.

::: lemma lem:cell-skeleta (Đồng điều của các khung) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $X$ là một phức CW.

1. Nhóm $H_k(X^k, X^{k-1})$ là nhóm abel tự do với cơ sở $e_\alpha = \Phi_{\alpha *}(\iota_k)$ với $\alpha \in J_k$, và $H_n(X^k, X^{k-1}) = 0$ với $n \neq k$.
2. $H_n(X^k) = 0$ với $n > k$.
3. Với $n < k$, phép nhúng $X^k \to X$ cảm sinh một đẳng cấu $H_n(X^k) \to H_n(X)$.
:::

::: proof
Với phần 1, cho $k \ge 1$, vì $X^0$ là một tập rời rạc và trường hợp $k = 0$ là @thm:shom-h0. Gọi $V$ là hợp của $X^{k-1}$ và các ảnh $\Phi_\alpha(\{ x : |x| \ge \frac{1}{2} \})$. Phép chiếu xuyên tâm trong mỗi ô co rút biến dạng $V$ lên $X^{k-1}$, và nó liên tục theo @cor:htpy-quotient-homotopy. Tập $V$ đóng, và phần trong của nó chứa $X^{k-1}$, nên $(X^k, X^{k-1})$ là một cặp tốt (@def:exc-good-pair). Hợp rời của các cặp $(D^k_\alpha, S^{k-1}_\alpha)$ với $\alpha \in J_k$ cũng vậy.

Các ánh xạ $\Phi_\alpha$ cho một ánh xạ cặp $\Phi$ từ hợp rời này vào $(X^k, X^{k-1})$. Không gian $X^k$ mang tôpô thương từ $X^{k-1} \sqcup \bigsqcup_\alpha D^k_\alpha$, theo @def:cw-complex. Vậy $X^k / X^{k-1}$ là thương của $\bigsqcup_\alpha D^k_\alpha$ trong đó mọi mặt cầu biên được co về một điểm, và $\Phi$ cảm sinh một phép đồng phôi giữa hai thương. Theo @prop:exc-good-pair-quotient, $\Phi_*$ là một đẳng cấu trên mọi $H_n$. Một đơn hình kỳ dị có ảnh liên thông đường, nên các xích của một hợp rời là tổng trực tiếp của các xích của các mảnh. Vậy $H_n(X^k, X^{k-1})$ là tổng trực tiếp của các bản sao của $H_n(D^k, S^{k-1})$, nhóm này bằng $\mathbb{Z} \iota_k$ khi $n = k$ và bằng $0$ khi $n \neq k$ theo @thm:exc-spheres.

Với phần 2, xét dãy của cặp
$$ H_n(X^{k-1}) \to H_n(X^k) \to H_n(X^k, X^{k-1}) . $$
Với $n > k$, nhóm bên phải bằng $0$ theo phần 1, nên ánh xạ bên trái là toàn ánh. Bằng quy nạp, $H_n(X^k)$ là ảnh của $H_n(X^0)$, nhóm này bằng $0$ với $n > 0$.

Với phần 3, dãy của cặp $(X^{m+1}, X^m)$ cho
$$ H_{n+1}(X^{m+1}, X^m) \to H_n(X^m) \to H_n(X^{m+1}) \to H_n(X^{m+1}, X^m) . $$
Với $m \ge k > n$, cả hai nhóm ở hai đầu đều bằng $0$ theo phần 1. Vậy $H_n(X^k) \to H_n(X^m)$ là một đẳng cấu với mọi $m \ge k$. Nếu $X$ có số chiều hữu hạn $N$, hãy lấy $m = N$, và $X^N = X$. Trong trường hợp tổng quát, một xích kỳ dị của $X$ là một tổng hữu hạn các đơn hình có ảnh compact. Theo @thm:cw-compact-finite, mỗi tập compact gặp hữu hạn ô, nên xích nằm trong một khung $X^m$ nào đó. Vậy mỗi chu trình của $X$ nằm trong một $X^m$ nào đó, và một chu trình của $X^k$ là biên trong $X$ thì là biên trong một $X^m$ nào đó. Do đó $H_n(X^k) \to H_n(X)$ là toàn ánh và đơn ánh.
:::

## Phức xích tế bào

Các dãy của các cặp $(X^k, X^{k-1})$ khớp với nhau trong biểu đồ của @fig:cell-cellular-diagram. Gọi $\partial_k \colon H_k(X^k, X^{k-1}) \to H_{k-1}(X^{k-1})$ là ánh xạ biên của cặp $(X^k, X^{k-1})$, và gọi $j_k \colon H_k(X^k) \to H_k(X^k, X^{k-1})$ là ánh xạ của phép nhúng. Đặt
$$ d_k = j_{k-1} \circ \partial_k \colon H_k(X^k, X^{k-1}) \to H_{k-1}(X^{k-1}, X^{k-2}) . $$ {#eq:cell-dk}
Khi đó $d_{k-1} d_k = j_{k-2} \, (\partial_{k-1} \, j_{k-1}) \, \partial_k = 0$, vì $\partial_{k-1} \, j_{k-1}$ là hợp của hai ánh xạ liên tiếp trong dãy của cặp $(X^{k-1}, X^{k-2})$.

::: figure fig:cell-cellular-diagram {fig=g5-cell-cellular-diagram width=0.95}
Biểu đồ định nghĩa biên tế bào. Hàng ngang là phức xích tế bào, với $d_{n+1} = j_n \partial_{n+1}$ và $d_n = j_{n-1} \partial_n$. Các mảnh chéo là các phần của dãy của các cặp $(X^{n+1}, X^n)$, $(X^n, X^{n-1})$ và $(X^{n-1}, X^{n-2})$. Các nhóm $H_n(X^{n-1})$ và $H_{n-1}(X^{n-2})$ bằng $0$, và $H_n(X^{n+1}) \cong H_n(X)$.
:::

::: definition def:cell-cellular-complex (Phức xích tế bào) {lean="none: định nghĩa dùng đồng điều tương đối, mà Mathlib không có"}
Cho $X$ là một phức CW. Ta gọi **phức xích tế bào** của $X$ là phức xích với các nhóm $C^{\mathrm{CW}}_k(X) = H_k(X^k, X^{k-1})$ và các ánh xạ biên $d_k$ của @eq:cell-dk, với $d_0 = 0$. Đồng điều $H^{\mathrm{CW}}_k(X)$ của nó là **đồng điều tế bào** của $X$.
:::

Theo @lem:cell-skeleta, $C^{\mathrm{CW}}_k(X)$ là nhóm abel tự do sinh bởi các ô $k$ chiều. Với một phức hữu hạn, nó là $\mathbb{Z}^{c_k}$, với $c_k$ là số ô $k$ chiều. Vậy đồng điều tế bào được tính từ các ma trận nguyên, như ở Chương 6, nhưng với một hàng và một cột cho mỗi ô chứ không phải cho mỗi đơn hình.

::: theorem thm:cell-cellular-singular (Đồng điều tế bào và đồng điều kỳ dị trùng nhau) {lean="none: phát biểu dùng phức xích tế bào, mà thư viện này chưa định nghĩa"}
Với mỗi phức CW $X$ và mỗi $n \ge 0$, $H^{\mathrm{CW}}_n(X) \cong H_n(X)$.
:::

::: proof
Ta đọc biểu đồ của @fig:cell-cellular-diagram. Theo phần 2 của @lem:cell-skeleta, $H_n(X^{n-1}) = 0$, nên dãy của cặp $(X^n, X^{n-1})$ cho thấy $j_n$ là đơn ánh. Tương tự, $j_{n-1}$ là đơn ánh, vì $H_{n-1}(X^{n-2}) = 0$.

Thứ nhất, $\ker d_n = \ker (j_{n-1} \partial_n) = \ker \partial_n$, vì $j_{n-1}$ là đơn ánh. Theo tính khớp tại $H_n(X^n, X^{n-1})$, $\ker \partial_n = \operatorname{im} j_n$. Vì $j_n$ là đơn ánh, nó ánh xạ $H_n(X^n)$ đẳng cấu lên $\ker d_n$.

Thứ hai, $\operatorname{im} d_{n+1} = j_n(\operatorname{im} \partial_{n+1})$. Vậy $j_n$ cảm sinh một đẳng cấu
$$ H_n(X^n) / \operatorname{im} \partial_{n+1} \to \ker d_n / \operatorname{im} d_{n+1} = H^{\mathrm{CW}}_n(X) . $$
Thứ ba, dãy của cặp $(X^{n+1}, X^n)$ là
$$ H_{n+1}(X^{n+1}, X^n) \xrightarrow{\partial_{n+1}} H_n(X^n) \to H_n(X^{n+1}) \to H_n(X^{n+1}, X^n) = 0 . $$
Vậy $H_n(X^{n+1}) \cong H_n(X^n) / \operatorname{im} \partial_{n+1}$. Cuối cùng, $H_n(X^{n+1}) \cong H_n(X)$ theo phần 3 của @lem:cell-skeleta. Ghép bốn đẳng cấu lại cho $H^{\mathrm{CW}}_n(X) \cong H_n(X)$.
:::

Hai sự kiện suy ra ngay. Nếu $X$ có số chiều $N$ thì $H_n(X) = 0$ với $n > N$, vì $C^{\mathrm{CW}}_n(X) = 0$. Và nếu $X$ có $c_n$ ô $n$ chiều thì $H_n(X)$ sinh bởi nhiều nhất $c_n$ phần tử, vì nó là thương của một nhóm con của $\mathbb{Z}^{c_n}$. Một phức không có hai ô nào ở hai số chiều kề nhau thì mọi biên tế bào của nó đều bằng $0$. Vậy nếu mọi ô có số chiều chẵn thì $H_n(X)$ là nhóm tự do sinh bởi các ô $n$ chiều.

## Biên qua các bậc

Định nghĩa của $d_k$ dùng đồng điều, và để tính toán ta cần một công thức theo các ánh xạ dán. Với $\beta \in J_{k-1}$, đặt $S^{k-1}_\beta = D^{k-1} / S^{k-2}$, với phần tử sinh của $H_{k-1}$ cho bởi $\iota_{k-1}$ qua @prop:exc-good-pair-quotient. Cho
$$ q_\beta \colon X^{k-1} \to X^{k-1} / (X^{k-1} \setminus e_\beta) \cong S^{k-1}_\beta $$
co mọi thứ bên ngoài ô mở $e_\beta$ về một điểm. Phép đồng phôi đến từ $\Phi_\beta$, như trong chứng minh của @lem:cell-skeleta. Cho $S^{k-1} = \partial D^k$ phần tử sinh $\partial \iota_k$ của $\tilde{H}_{k-1}(S^{k-1})$.

::: theorem thm:cell-boundary-formula (Công thức biên tế bào) {lean="none: phát biểu dùng phức xích tế bào, mà thư viện này chưa định nghĩa"}
Cho $X$ là một phức CW, và cho $\alpha \in J_k$.

1. Với $k \ge 2$, $d_k(e_\alpha) = \sum_{\beta \in J_{k-1}} d_{\alpha \beta} \, e_\beta$, trong đó $d_{\alpha \beta}$ là bậc của ánh xạ $q_\beta \circ \varphi_\alpha \colon S^{k-1} \to S^{k-1}_\beta$. Chỉ hữu hạn trong các $d_{\alpha \beta}$ khác không.
2. Với $k = 1$, chọn $\iota_1$ với $\partial \iota_1 = [1] - [-1]$ trong $\tilde{H}_0(S^0)$. Khi đó $d_1(e_\alpha) = \varphi_\alpha(1) - \varphi_\alpha(-1)$, tức là điểm cuối trừ điểm đầu.
:::

::: proof
Với phần 1, xét biểu đồ
$$ \begin{array}{ccccc} H_k(D^k, S^{k-1}) & \xrightarrow{\Phi_{\alpha *}} & H_k(X^k, X^{k-1}) & & \\ \downarrow \partial & & \downarrow \partial_k & & \\ \tilde{H}_{k-1}(S^{k-1}) & \xrightarrow{\varphi_{\alpha *}} & \tilde{H}_{k-1}(X^{k-1}) & \xrightarrow{q_*} & \tilde{H}_{k-1}(X^{k-1} / X^{k-2}) \end{array} $$
với $q$ là ánh xạ thương. Hình vuông giao hoán, vì $\Phi_\alpha$ là một ánh xạ cặp có hạn chế là $\varphi_\alpha$ trên $S^{k-1}$. Ánh xạ bên trái là một đẳng cấu, vì $D^k$ co rút được. Theo @prop:exc-good-pair-quotient, $q_*$ là $j_{k-1}$ theo sau bởi đẳng cấu $H_{k-1}(X^{k-1}, X^{k-2}) \cong \tilde{H}_{k-1}(X^{k-1} / X^{k-2})$. Vậy $d_k(e_\alpha)$ tương ứng với $q_* \varphi_{\alpha *}(\partial \iota_k)$.

Ánh xạ $q_\beta$ phân tích qua $X^{k-1} / X^{k-2}$, vì $X^{k-2}$ nằm ngoài $e_\beta$. Gọi $\bar{q}_\beta \colon X^{k-1} / X^{k-2} \to S^{k-1}_\beta$ là ánh xạ cảm sinh. Hợp $\bar{q}_\beta \circ q \circ \Phi_\gamma$ trên $(D^{k-1}, S^{k-2})$ là hằng khi $\gamma \neq \beta$, và là ánh xạ thương lên $S^{k-1}_\beta$ khi $\gamma = \beta$. Vậy $\bar{q}_{\beta *}$ gửi lớp của $e_\gamma$ tới $0$ khi $\gamma \neq \beta$ và tới phần tử sinh khi $\gamma = \beta$. Nó đọc ra hệ số của $e_\beta$. Áp dụng cho $q_* \varphi_{\alpha *}(\partial \iota_k)$, nó cho $(q_\beta \circ \varphi_\alpha)_*(\partial \iota_k) = d_{\alpha \beta}$ nhân với phần tử sinh. Ảnh $\varphi_\alpha(S^{k-1})$ là compact, nên nó chỉ gặp hữu hạn ô (@thm:cw-compact-finite). Với các $\beta$ khác, $q_\beta \circ \varphi_\alpha$ là hằng, và $d_{\alpha \beta} = 0$.

Với phần 2, $\partial_1(e_\alpha) = \varphi_{\alpha *}([1] - [-1]) = [\varphi_\alpha(1)] - [\varphi_\alpha(-1)]$ trong $H_0(X^0)$, và $j_0$ là ánh xạ đồng nhất của $H_0(X^0)$.
:::

Số nguyên $d_{\alpha \beta}$ thường được tìm nhờ @lem:cell-local-sum. Chọn một điểm $y$ trong ô mở $e_\beta$ có nghịch ảnh qua $\varphi_\alpha$ là hữu hạn. Giả sử $q_\beta \circ \varphi_\alpha$ ánh xạ một lân cận $U$ của mỗi nghịch ảnh $x$ đồng phôi lên một lân cận $V$ của $y$. Khi đó nó ánh xạ nhóm địa phương $H_{k-1}(U, U \setminus x)$ đẳng cấu lên $H_{k-1}(V, V \setminus y)$, nên mỗi nghịch ảnh đóng góp $+1$ hoặc $-1$. Với một ô $2$ chiều được dán dọc theo một từ, các nghịch ảnh của một điểm bên trong cạnh $x$ là những chỗ mà từ đọc là $x$ hoặc $x^{-1}$. Mỗi $x$ đóng góp $+1$ và mỗi $x^{-1}$ đóng góp $-1$, và đây là phép đếm của @sec:cell-examples.

::: check chk:cell-cellular
1. Hãy chứng tỏ rằng một phức CW có mọi ô đều có số chiều lẻ không nhỏ hơn $3$, cùng với một ô $0$ chiều, có mọi biên tế bào bằng $0$.
2. Một đồ thị hữu hạn là một phức CW số chiều $1$. Hãy dùng phần 2 của @thm:cell-boundary-formula để chứng tỏ rằng phức tế bào của nó là phức đơn hình của Chương 6 khi đồ thị là một phức đơn hình.
3. Một phức CW $X$ có $c_0 = 1$, $c_1 = 3$, $c_2 = 3$ và không có ô nào khác. Hạng lớn nhất có thể của $H_1(X)$ và $H_2(X)$ là bao nhiêu?
:::

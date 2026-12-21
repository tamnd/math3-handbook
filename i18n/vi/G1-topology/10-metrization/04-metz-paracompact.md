---
title: Không gian paracompact
source: content/G1-topology/10-metrization/04-metz-paracompact.md
source_hash: "ab863050"
translator: agent
reviewed_by: ""
---

Một không gian mêtric không nhất thiết có cơ sở đếm được, nên định lý Urysohn bỏ sót nhiều không gian mêtric. Để đi xa hơn ta cần một dạng hữu hạn yếu hơn tính compact. Tính compact đòi hỏi mỗi phủ mở có một phủ con hữu hạn. Tính paracompact chỉ đòi hỏi mỗi điểm chỉ thấy hữu hạn tập của một phủ mịn hơn.

## Họ hữu hạn địa phương

::: definition def:metz-locally-finite (Họ hữu hạn địa phương)
Một họ $(A_i)_{i \in I}$ các tập con của một không gian $X$ là **hữu hạn địa phương** khi mỗi điểm của $X$ có một lân cận chỉ giao $A_i$ với hữu hạn $i$.
:::

::: lean def:metz-locally-finite
:::

Một họ hữu hạn là hữu hạn địa phương. Trong $\mathbb{R}$ các khoảng $[n, n + 2]$ với $n \in \mathbb{Z}$ tạo thành một họ hữu hạn địa phương: lân cận $(x - 1, x + 1)$ của $x$ giao nhiều nhất bốn khoảng trong số đó. Các khoảng $[1/(n+1), 1/n]$ với $n \ge 1$ tạo thành một họ hữu hạn địa phương trong $(0, 1]$ nhưng không trong $[0, 1]$, vì mỗi lân cận của $0$ giao vô hạn khoảng trong số đó (@fig:metz-locally-finite).

::: figure fig:metz-locally-finite {fig=g1-metz-locally-finite width=1.0}
(a) Các khoảng $[n, n + 2]$ trong $\mathbb{R}$ tạo thành một họ hữu hạn địa phương: lân cận của $x$ chỉ giao một vài khoảng trong số đó. (b) Các khoảng $[1/(n+1), 1/n]$ không hữu hạn địa phương trong $[0, 1]$: mỗi lân cận của $0$ giao vô hạn khoảng trong số đó.
:::

Hợp của hữu hạn tập đóng là đóng. Tính hữu hạn địa phương cho điều tương tự với các họ vô hạn, và đây là công dụng chính của nó.

::: lemma lem:metz-closure-union (Bao đóng của một họ hữu hạn địa phương)
Cho $(A_i)_{i \in I}$ hữu hạn địa phương. Khi đó $(\overline{A_i})_{i \in I}$ hữu hạn địa phương, và
$$ \overline{\bigcup_i A_i} = \bigcup_i \overline{A_i} . $$
Nói riêng, hợp của một họ hữu hạn địa phương các tập đóng là đóng.
:::

::: proof
Một tập mở không giao $A_i$ thì không giao $\overline{A_i}$. Mỗi điểm có một lân cận mở chỉ giao hữu hạn tập $A_i$, nên lân cận đó chỉ giao hữu hạn tập $\overline{A_i}$. Bao hàm $\supseteq$ đúng vì mỗi $\overline{A_i}$ nằm trong tập đóng $\overline{\bigcup_i A_i}$. Cho $x \notin \bigcup_i \overline{A_i}$. Lấy một tập mở $W \ni x$ chỉ giao $A_{i_1}, \dots, A_{i_k}$. Khi đó $W \setminus (\overline{A_{i_1}} \cup \dots \cup \overline{A_{i_k}})$ là một tập mở chứa $x$ và không giao $A_i$ nào. Vậy $x \notin \overline{\bigcup_i A_i}$.
:::

::: lean lem:metz-closure-union
:::

Trong $[0, 1]$ các điểm $1/n$ tạo thành một họ các tập đóng không hữu hạn địa phương, và hợp của chúng không đóng. Vậy định lý cần điều kiện này.

## Phủ mịn hơn và tính paracompact

::: definition def:metz-refinement (Phủ mịn hơn)
Cho $\mathcal{U}$ và $\mathcal{V}$ là các phủ của $X$. Khi đó $\mathcal{V}$ là một *phủ mịn hơn* của $\mathcal{U}$ khi mỗi tập của $\mathcal{V}$ nằm trong một tập nào đó của $\mathcal{U}$. Nó là một phủ mịn hơn mở khi các tập của nó là mở.
:::

::: lean def:metz-refinement
:::

::: definition def:metz-paracompact (Không gian paracompact)
Một không gian $X$ là **paracompact** khi mỗi phủ mở của $X$ có một phủ mịn hơn mở hữu hạn địa phương.
:::

::: lean def:metz-paracompact
:::

Một số sách, trong đó có sách của Engelking, đưa tính Hausdorff vào định nghĩa. Ta để nó ra ngoài, như Mathlib làm, và thêm nó vào các định lý cần đến nó. Một phủ con là một phủ mịn hơn, nên một không gian compact là paracompact. Một không gian rời rạc là paracompact: phủ bởi các điểm của nó mịn hơn mọi phủ và hữu hạn địa phương.

::: example ex:metz-real-line (Đường thẳng thực là paracompact)
Cho $\mathcal{U}$ là một phủ mở của $\mathbb{R}$. Với mỗi $n \in \mathbb{Z}$ có hữu hạn tập của $\mathcal{U}$ phủ tập compact $[n, n + 1]$. Lấy giao của mỗi tập đó với $(n - 1, n + 2)$. Tất cả các tập này với mọi $n$ tạo thành một phủ mịn hơn mở của $\mathcal{U}$. Một điểm $x$ có lân cận $(x - 1, x + 1)$, giao $(n - 1, n + 2)$ với nhiều nhất năm giá trị của $n$, nên phủ mịn hơn này hữu hạn địa phương. @fig:metz-refinement cho thấy một trường hợp đơn giản hơn.
:::

::: figure fig:metz-refinement {fig=g1-metz-refinement width=0.9}
(a) Phủ mở của $\mathbb{R}$ bởi các khoảng $(-n, n)$ không hữu hạn địa phương: mỗi điểm nằm trong mọi khoảng trừ hữu hạn khoảng. (b) Các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$ tạo thành một phủ mịn hơn hữu hạn địa phương.
:::

## Không gian Hausdorff paracompact là chuẩn tắc

::: theorem thm:metz-paracompact-normal (Định lý Dieudonné)
Một không gian Hausdorff paracompact là chuẩn tắc.
:::

::: proof
Trước hết ta chỉ ra rằng $X$ chính quy. Cho $C$ đóng và $x \notin C$. Với mỗi $y \in C$ tính Hausdorff cho các tập mở rời nhau quanh $x$ và $y$; gọi tập quanh $y$ là $U_y$. Khi đó $x \notin \overline{U_y}$. Các tập $U_y$ và $X \setminus C$ tạo thành một phủ mở của $X$. Cho $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương, và cho $\mathcal{V}_C$ là họ các tập của nó giao $C$. Một tập $V \in \mathcal{V}_C$ không nằm trong $X \setminus C$, nên nó nằm trong một $U_y$ nào đó, và $x \notin \overline{V}$. Tập $W = \bigcup \mathcal{V}_C$ mở và chứa $C$. Theo @lem:metz-closure-union, $\overline{W}$ là hợp của các tập $\overline{V}$ với $V \in \mathcal{V}_C$, nên $x \notin \overline{W}$. Khi đó $W$ và $X \setminus \overline{W}$ là các tập mở rời nhau quanh $C$ và $x$. Một không gian Hausdorff là một không gian $T_1$, nên $X$ chính quy.

Với tính chuẩn tắc, lặp lại lập luận với một tập đóng $D$ rời $C$ thay cho $x$. Với mỗi $y \in C$, @prop:sax-regular-nbhd cho một tập mở $U_y \ni y$ với $\overline{U_y} \cap D = \emptyset$. Các bước như trên cho một tập mở $W \supseteq C$ với $\overline{W} \cap D = \emptyset$.
:::

::: lean thm:metz-paracompact-normal
:::

Chương 7 đã dựng các phân hoạch đơn vị cho các phủ mở hữu hạn của một không gian chuẩn tắc. Tính paracompact cho ta chúng với mọi phủ mở. Một họ $(\varphi_i)_{i \in I}$ các hàm liên tục $X \to [0, 1]$ là một phân hoạch đơn vị khi các giá $\operatorname{supp} \varphi_i$ tạo thành một họ hữu hạn địa phương và $\sum_i \varphi_i(x) = 1$ với mỗi $x$. Gần mỗi điểm chỉ có hữu hạn số hạng của tổng khác không, nên tổng là một hàm liên tục. Họ này phụ thuộc một phủ mở $(U_i)_{i \in I}$ khi $\operatorname{supp} \varphi_i \subseteq U_i$ với mỗi $i$.

::: theorem thm:metz-partition (Phân hoạch đơn vị trên không gian paracompact)
Cho $X$ là một không gian Hausdorff paracompact, và cho $(U_i)_{i \in I}$ là một phủ mở. Khi đó có một phân hoạch đơn vị $(\varphi_i)_{i \in I}$ phụ thuộc $(U_i)$.
:::

::: lean thm:metz-partition
:::

Chứng minh đi theo chứng minh của @thm:ury-partition, với một bổ đề co phủ cho các phủ hữu hạn địa phương thay cho bổ đề với phủ hữu hạn; @exr:metz-partition yêu cầu chứng minh nó. Ở dạng này, phân hoạch đơn vị dán các đối tượng địa phương trên một đa tạp, như các mêtric trên các không gian tiếp xúc hay các nghiệm địa phương của một phương trình, thành các đối tượng toàn cục.

## Không gian mêtric là paracompact

::: theorem thm:metz-stone (Định lý Stone)
Mọi không gian khả mêtric là paracompact.
:::

A. H. Stone đã chứng minh điều này năm 1948. Chứng minh ngắn dưới đây là chứng minh của M. E. Rudin năm 1969.

::: proof
Cố định một mêtric tương thích $d$ và một phủ mở $\mathcal{U}$. Theo định lý sắp thứ tự tốt (@thm:cho-well-ordering) ta có thể đánh chỉ số phủ thành $(U_\alpha)_{\alpha < \kappa}$ bằng các số thứ tự nhỏ hơn một số thứ tự $\kappa$ nào đó. Với $n \ge 1$ và $\alpha < \kappa$, gọi một điểm $c$ là một tâm hạng $n$ của $\alpha$ khi

1. $\alpha$ là chỉ số nhỏ nhất với $c \in U_\alpha$,
2. $c$ không nằm trong tập $V_{\beta, j}$ nào với $j < n$, và
3. $B(c, 3 \cdot 2^{-n}) \subseteq U_\alpha$,

và cho $V_{\alpha, n}$ là hợp của các quả cầu $B(c, 2^{-n})$ trên các tâm này. Điều này định nghĩa $V_{\alpha, n}$ bằng quy nạp theo $n$. Mỗi $V_{\alpha, n}$ mở, và $V_{\alpha, n} \subseteq U_\alpha$ theo điều kiện 3.

Các tập $V_{\alpha, n}$ phủ $X$. Cho $x \in X$, cho $\alpha$ là chỉ số nhỏ nhất với $x \in U_\alpha$, và chọn $n$ với $B(x, 3 \cdot 2^{-n}) \subseteq U_\alpha$. Hoặc $x$ nằm trong một $V_{\beta, j}$ nào đó với $j < n$, hoặc $x$ là một tâm hạng $n$ của $\alpha$, và khi đó $x \in V_{\alpha, n}$.

Họ này hữu hạn địa phương. Cho $x \in X$. Chọn $\alpha$ và $n$ với $x \in V_{\alpha, n}$, và $j \ge 1$ với $B(x, 2^{-j}) \subseteq V_{\alpha, n}$. Đặt $\varepsilon = 2^{-n-j}$. Ta chỉ ra rằng $B(x, \varepsilon)$ giao nhiều nhất $n + j - 1$ tập.

(a) Cho $i \ge n + j$. Một tâm $c$ hạng $i$ không nằm trong $V_{\alpha, n}$, theo điều kiện 2, vì $n < i$. Vậy $d(x, c) \ge 2^{-j}$. Nếu $B(c, 2^{-i})$ giao $B(x, \varepsilon)$ thì $d(x, c) < 2^{-i} + \varepsilon \le 2 \varepsilon \le 2^{-j}$, điều này sai. Vậy $B(x, \varepsilon)$ không giao $V_{\beta, i}$ nào.

(b) Cho $i < n + j$, và cho $\beta < \gamma$ (@fig:metz-rudin). Cho $c$ và $c'$ là các tâm hạng $i$ của $\beta$ và $\gamma$. Theo điều kiện 1, $c' \notin U_\beta$, và theo điều kiện 3, $B(c, 3 \cdot 2^{-i}) \subseteq U_\beta$. Vậy $d(c, c') \ge 3 \cdot 2^{-i}$, và mỗi điểm của $B(c, 2^{-i})$ cách mỗi điểm của $B(c', 2^{-i})$ một khoảng lớn hơn $2^{-i}$. Khi đó mỗi điểm của $V_{\beta, i}$ cách mỗi điểm của $V_{\gamma, i}$ một khoảng lớn hơn $2^{-i}$. Hai điểm của $B(x, \varepsilon)$ cách nhau nhỏ hơn $2 \varepsilon \le 2^{-i}$. Vậy $B(x, \varepsilon)$ giao $V_{\beta, i}$ với nhiều nhất một $\beta$.

Theo (a) và (b), $B(x, \varepsilon)$ giao nhiều nhất một tập với mỗi $i$ từ $1$ đến $n + j - 1$, và không giao tập nào khác.
:::

::: lean thm:metz-stone
:::

::: figure fig:metz-rudin {fig=g1-metz-rudin width=0.85}
Phần (b) của chứng minh của Rudin. Một tâm $c$ của $\beta$ có quả cầu lớn $B(c, 3 \cdot 2^{-i})$ nằm trong $U_\beta$, còn một tâm $c'$ của một chỉ số sau $\gamma$ nằm ngoài $U_\beta$. Vậy các quả cầu nhỏ bán kính $2^{-i}$ quanh $c$ và $c'$ cách nhau hơn $2^{-i}$.
:::

Chứng minh cho nhiều hơn tính hữu hạn địa phương. Với một $n$ cố định, các tập $V_{\alpha, n}$ cách nhau hơn $2^{-n}$. Mục 5 dùng điều này.

::: check chk:metz-paracompact
1. Họ tất cả các khoảng $(-1/n, 1/n)$ có hữu hạn địa phương trong $\mathbb{R}$ không? Trong $\mathbb{R} \setminus \{ 0 \}$ thì sao?
2. Phủ của $\mathbb{R}^2$ bởi các đĩa mở bán kính $1$ quanh các điểm của $\mathbb{Z}^2$ có hữu hạn địa phương không?
3. Trong chứng minh của Rudin, tại sao cần sắp thứ tự phủ?
:::

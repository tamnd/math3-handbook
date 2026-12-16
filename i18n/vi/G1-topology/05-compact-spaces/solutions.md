---
title: Lời giải
source: content/G1-topology/05-compact-spaces/solutions.md
source_hash: "5a0838c5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tcpt-covers
1. Cả hai đều compact. Không gian Sierpiński là hữu hạn. Trong tôpô đối hữu hạn, mỗi tập con là compact, như đã chứng minh trong bài.
2. Các tập $(n - 1/2, n + 1/2)$ với $n \in \mathbb{Z}$ là mở và phủ $\mathbb{Z}$, và mỗi tập chứa đúng một số nguyên. Không phần hữu hạn nào của chúng phủ $\mathbb{Z}$.
3. Mỗi phần hữu hạn của họ có giao là $F_n$ với $n$ là chỉ số lớn nhất của nó, và $F_n$ khác rỗng. Vậy họ có tính chất giao hữu hạn, và @thm:tcpt-fip cho một điểm chung.
:::

::: answer chk:tcpt-hausdorff
1. Không gian $\mathbb{Q}$ là một không gian mêtric, nên nó là một không gian Hausdorff. Không gian Sierpiński thì không: tập mở duy nhất chứa $0$ là toàn không gian. Trong tôpô đối đếm được trên $\mathbb{R}$, hai tập mở khác rỗng có phần bù đếm được, nên chúng giao nhau, và không gian không phải là không gian Hausdorff.
2. Ánh xạ $t \mapsto q(t, 1)$ liên tục trên $[-1, 1]$, nên $K$ compact theo @thm:tcpt-image. Mỗi lân cận của $0_2$ chứa $q(t, 2) = q(t, 1)$ với $t \ne 0$ nhỏ, nên giao với $K$. Nhưng $0_2 \notin K$.
3. Ánh xạ $t \mapsto (\cos 2\pi t, \sin 2\pi t)$. Không gian $[0, 1)$ không compact, và ánh xạ ngược không liên tục tại $(1, 0)$.
:::

::: answer chk:tcpt-products
1. Đường tròn $S^1$ đóng và bị chặn trong $\mathbb{R}^2$, nên nó compact, và $[0, 1]$ cũng vậy. Áp dụng @thm:tcpt-finite-product.
2. Tập $[0, 1] \times \mathbb{R}$ không compact, vì nó không bị chặn. Tập thứ hai đóng, và nằm trong hình vuông $[-1, 1]^2$, nên nó compact.
3. Cho $C \subseteq X \times Y$ đóng, và cho $y \notin \pi(C)$, với $\pi$ là phép chiếu lên $Y$. Khi đó tập mở $(X \times Y) \setminus C$ chứa $X \times \{ y \}$. Bổ đề ống, với vai trò của hai nhân tử đổi cho nhau, cho một tập mở $W \ni y$ với $X \times W$ rời $C$. Vậy $W$ không giao $\pi(C)$, và $\pi(C)$ đóng.
:::

::: answer chk:tcpt-variants
1. Cho $F$ đóng trong một không gian compact đếm được $X$, và cho $U_1, U_2, \dots$ là các tập mở của $X$ phủ $F$. Thêm $X \setminus F$, và lấy một phủ con hữu hạn của $X$.
2. Với tôpô rời rạc thì không: tập $\mathbb{N}$ không có điểm giới hạn nào. Với tôpô đối hữu hạn thì có: mỗi điểm là một điểm giới hạn của mỗi tập vô hạn, vì một tập mở chứa điểm đó chỉ bỏ sót hữu hạn điểm.
3. Mỗi tập mở chứa $\omega_1$ chứa một khoảng $(\alpha, \omega_1]$, khoảng này chứa các số thứ tự đếm được, nên $\omega_1$ là một điểm giới hạn. Một dãy $(\alpha_n)$ các số thứ tự đếm được có cận trên đúng $\gamma$ đếm được, như trong chứng minh của @prop:tcpt-omega-one. Khi đó $(\gamma, \omega_1]$ là một tập mở chứa $\omega_1$ không chứa số hạng nào.
:::

::: answer chk:tcpt-local
1. Có. Một điểm $x \in [0, 1)$ có tập mở $[0, (x + 1)/2)$ của không gian con nằm trong tập compact $[0, (x + 1)/2]$, và điểm $2$ là cô lập.
2. Nó đồng phôi với $[0, 1]$, với $\infty \mapsto 1$, theo phần 3 của @thm:tcpt-one-point. @exr:tcpt-interval-circle yêu cầu viết chi tiết.
3. Hai số $m$ và $n$ có các tập mở $\{ m \}$ và $\{ n \}$. Một số $n$ và điểm $\infty$ có các tập mở $\{ n \}$ và $\mathbb{N}^* \setminus \{ n \}$; tập thứ hai mở, vì $\{ n \}$ đóng và compact.
:::

::: answer chk:tcpt-proper
1. Ánh xạ thứ nhất là riêng: nghịch ảnh của một tập compact $K \subseteq [0, R]$ là một tập con đóng của hình tròn bán kính $\sqrt{R}$. Ánh xạ thứ hai không riêng: nghịch ảnh của $\{ 0 \}$ là một đường thẳng.
2. Nếu $f \colon X \to Y$ và $g \colon Y \to Z$ là riêng và $K \subseteq Z$ compact thì $(g \circ f)^{-1}(K) = f^{-1}(g^{-1}(K))$, và $g^{-1}(K)$ là compact.
3. Nghịch ảnh của $K$ qua một phép đồng phôi $h$ là ảnh của $K$ qua ánh xạ liên tục $h^{-1}$, nên nó compact theo @thm:tcpt-image.
:::

## Bài tập

::: solution exr:tcpt-which
1. Compact, vì một không gian hữu hạn có hữu hạn tập mở.
2. Không compact: nó không đóng trong $\mathbb{R}^2$, mà một tập con compact của một không gian Hausdorff là đóng.
3. Compact: nó đóng và bị chặn trong $\mathbb{R}^3$.
4. Không compact. Nếu tập là đếm được thì tôpô là rời rạc. Nếu tập không đếm được, lấy các điểm phân biệt $a_1, a_2, \dots$ và cho $U_n$ là phần bù của tập mọi $a_m$ với $m \ne n$. Các tập này mở và phủ không gian, và $a_n$ chỉ nằm trong $U_n$.
5. Không compact, như đã chứng minh trong @sec:tcpt-covers.
6. Compact. Một tập mở chứa $0$ trong đường thẳng Sorgenfrey chứa một khoảng $[0, \varepsilon)$, nên nó chứa mọi điểm $1/n$ trừ hữu hạn điểm; thêm hữu hạn tập mở nữa là chứa được các điểm còn lại.
7. Compact, vì mỗi tập con của một không gian đối hữu hạn là compact.
:::

::: solution exr:tcpt-no-subcover
Với $\mathbb{R}$, các khoảng $(-n, n)$. Với hình tròn mở, các hình tròn bán kính $1 - 1/n$ tâm $0$. Với $\mathbb{Q} \cap [0, 1]$, các tập gồm các điểm $q$ với $|q - 1/\sqrt{2}| > 1/n$: hợp của chúng là toàn bộ tập, vì $1/\sqrt{2}$ là số vô tỉ, và mỗi hợp hữu hạn bỏ sót các số hữu tỉ gần $1/\sqrt{2}$. Với $[0, \omega_1)$, các tập $[0, \alpha)$ với $\alpha < \omega_1$.
:::

::: solution exr:tcpt-interval-circle
Không gian $(0, 1)$ là compact địa phương và Hausdorff. Ánh xạ $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ là một phép đồng phôi từ $(0, 1)$ lên $S^1 \setminus \{ (1, 0) \}$: nó là một song ánh liên tục, và ánh xạ ngược của nó liên tục, vì nó được cho bởi một hàm acgumen nhận giá trị trong $(0, 1)$. Đường tròn là compact và Hausdorff, nên phần 3 của @thm:tcpt-one-point cho $(0, 1)^* \cong S^1$. Tương tự, ánh xạ đồng nhất của $[0, 1)$ là một phép đồng phôi lên $[0, 1] \setminus \{ 1 \}$, nên $[0, 1)^* \cong [0, 1]$.
:::

::: solution exr:tcpt-tube-proof
Các tập $V_y$ phủ $Y$, nên hữu hạn tập trong số đó, $V_{y_1}, \dots, V_{y_k}$, phủ $Y$. Cho $W = U_{y_1} \cap \dots \cap U_{y_k}$, một tập mở chứa $x$. Cho $(a, b) \in W \times Y$. Khi đó $b \in V_{y_i}$ với một $i$ nào đó, và $a \in U_{y_i}$, nên $(a, b) \in U_{y_i} \times V_{y_i} \subseteq N$. Do đó $W \times Y \subseteq N$.
:::

::: solution exr:tcpt-two-compact
Với mỗi $y \in L$, @thm:tcpt-compact-closed cho các tập mở rời nhau $U_y \supseteq K$ và $V_y \ni y$. Hữu hạn tập $V_{y_1}, \dots, V_{y_k}$ phủ $L$. Cho $V$ là hợp của chúng và $U = U_{y_1} \cap \dots \cap U_{y_k}$.
:::

::: solution exr:tcpt-intersection
1. Cả hai tập đều đóng, nên giao $C$ của chúng đóng. Nó là một tập con đóng của tập compact $K$, nên nó compact theo @thm:tcpt-closed-subset, áp dụng trong không gian con $K$.
2. Cho $K_i = q([-1, 1] \times \{ i \})$ với $i = 1, 2$. Cả hai đều compact vì là ảnh liên tục của $[-1, 1]$. Giao của chúng là $q(([-1, 0) \cup (0, 1]) \times \{ 1 \})$, tập này đồng phôi với $[-1, 0) \cup (0, 1]$ và không compact.
:::

::: solution exr:tcpt-order-max
Giả sử $f(X)$ không có phần tử lớn nhất. Khi đó mỗi $x \in X$ có một $y \in f(X)$ với $f(x) < y$, nên các tập mở $f^{-1}((-\infty, y))$ với $y \in f(X)$ phủ $X$. Hữu hạn tập trong số đó phủ $X$, ứng với $y_1, \dots, y_n$. Cho $y_j$ là số lớn nhất trong các số này. Khi đó $f(x) < y_j$ với mọi $x$, điều này sai tại một điểm $x$ với $f(x) = y_j$.
:::

::: solution exr:tcpt-product-factors
Phép chiếu $X \times Y \to X$ liên tục và toàn ánh, nên $X$ compact theo @thm:tcpt-image. Tính chất ánh xạ đóng là @chk:tcpt-products, phần 3, với hai nhân tử đổi cho nhau. Hyperbol $\{ (x, y) : x y = 1 \}$ là đóng, và hình chiếu của nó lên nhân tử thứ nhất là $\mathbb{R} \setminus \{ 0 \}$, tập này không đóng.
:::

::: solution exr:tcpt-lean
```lean
example {X : Type*} [TopologicalSpace X] [CompactSpace X] (s : Set X) (hs : IsClosed s) :
    IsCompact s :=
  hs.isCompact

example {X : Type*} [TopologicalSpace X] [T2Space X] (s : Set X) (hs : IsCompact s) :
    IsClosed s :=
  hs.isClosed
```
:::

::: solution exr:tcpt-omega-one-closed
1. Cho $B$ là tập các số thứ tự $\beta \le \omega_1$ sao cho hữu hạn tập của $\mathcal{U}$ phủ $[\beta, \omega_1]$. Có một tập của $\mathcal{U}$ chứa $\omega_1$, và nó chứa một khoảng $(\alpha, \omega_1]$, nên $\alpha + 1 \in B$. Cho $\beta$ là phần tử nhỏ nhất của $B$, và giả sử $\beta > 0$. Có một tập $U \in \mathcal{U}$ chứa $\beta$. Nếu $\beta$ là một số thứ tự giới hạn thì $U$ chứa một khoảng $(\alpha, \beta]$ với $\alpha < \beta$, và khi đó $\alpha + 1 < \beta$ thuộc $B$. Nếu $\beta = \alpha + 1$ thì có một tập của $\mathcal{U}$ chứa $\alpha$, và $\alpha \in B$. Cả hai trường hợp đều mâu thuẫn với cách chọn $\beta$, nên $\beta = 0$.
2. Không gian $[0, \omega_1]$ là compact, tôpô thứ tự của nó là Hausdorff, và $[0, \omega_1)$ là không gian con bỏ đi điểm $\omega_1$. Phần 3 của @thm:tcpt-one-point áp dụng được, vì $[0, \omega_1)$ là compact địa phương. Mỗi điểm $\alpha$ nằm trong tập mở $[0, \alpha + 1)$, tập này nằm trong tập compact $[0, \alpha]$ theo phần 1 áp dụng cho $\alpha$ thay cho $\omega_1$.
3. Một dãy trong $[0, \omega_1]$ hoặc nhận giá trị $\omega_1$ vô hạn lần, và khi đó có một dãy con hằng, hoặc có một dãy con trong $[0, \omega_1)$, dãy con này có một dãy con hội tụ theo @prop:tcpt-omega-one.
:::

::: solution exr:tcpt-q-star
Phần 1 của @thm:tcpt-one-point cho thấy $\mathbb{Q}^*$ là compact. Cho $U$ là một tập mở chứa $0$ và $\mathbb{Q}^* \setminus K$ là một tập mở chứa $\infty$, với $K$ compact. Một tập con compact của $\mathbb{Q}$ có phần trong rỗng trong $\mathbb{Q}$, theo lập luận trong @sec:tcpt-local. Vậy $U \not\subseteq K$, và hai tập mở giao nhau. Phần 2 của chứng minh không còn đúng, vì $0$ không có lân cận compact nào.
:::

::: solution exr:tcpt-closed-fibres
Tập $X \setminus U_y$ đóng, nên $f(X \setminus U_y)$ đóng, và $V_y$ mở. Nó chứa $y$, vì $f^{-1}(y) \subseteq U_y$. Ngoài ra $f^{-1}(V_y) \subseteq U_y$. Hữu hạn tập $V_{y_1}, \dots, V_{y_k}$ phủ $K$. Khi đó $f^{-1}(K)$ nằm trong $U_{y_1} \cup \dots \cup U_{y_k}$, một hợp hữu hạn các tập của $\mathcal{U}$.
:::

::: solution exr:tcpt-compact-nbhds
Lấy $U$ mở và $K$ compact với $x \in U \subseteq K$. Tập $K$ là một không gian Hausdorff compact, và điểm $x$ với tập $K \setminus (U \cap W)$ rời nhau. Tập thứ hai đóng trong $K$, nên compact. Theo @thm:tcpt-compact-closed áp dụng trong $K$, có các tập rời nhau $A \ni x$ và $B \supseteq K \setminus (U \cap W)$, mở trong $K$. Cho $V = A \cap U \cap W$, tập này mở trong $X$. Bao đóng của nó nằm trong $K$, vì $K$ đóng, và không giao $B$, vì $K \setminus B$ đóng trong $K$ và chứa $A$. Vậy $\overline{V} \subseteq K \setminus B \subseteq U \cap W \subseteq W$, và $\overline{V}$ compact vì là một tập con đóng của $K$.
:::

::: solution exr:tcpt-not-sequential
Cho $S = \{ n_2, n_4, n_6, \dots \}$. Khi đó $x_{n_k}(S) = 1$ với $k$ chẵn và $x_{n_k}(S) = 0$ với $k$ lẻ, vì các chỉ số $n_k$ phân biệt. Phép chiếu lên tọa độ $S$ là liên tục, nên nếu $x_{n_k} \to x$ thì $x_{n_k}(S) \to x(S)$ trong không gian rời rạc $\{ 0, 1 \}$. Nhưng dãy này nhận cả hai giá trị vô hạn lần, nên nó không hội tụ.
:::

::: solution exr:tcpt-bicompact
Bài báo dùng chữ song compact cho tính chất mỗi phủ mở có một phủ con hữu hạn. Một không gian song compact là compact theo điểm tụ theo @thm:tcpt-variants. Ngược lại, cho $X$ là một không gian Hausdorff có một cơ sở đếm được $\mathcal{B}$ và compact theo điểm tụ, và cho $\mathcal{U}$ là một phủ mở. Với mỗi $B \in \mathcal{B}$ nằm trong một tập nào đó của $\mathcal{U}$, chọn một tập như vậy. Các tập được chọn tạo thành một phủ con đếm được, vì mỗi điểm $x \in U \in \mathcal{U}$ có một tập cơ sở $B$ với $x \in B \subseteq U$. Theo phần 3 của @thm:tcpt-variants, $X$ là compact đếm được, nên phủ đếm được này có một phủ con hữu hạn.
:::

::: solution exr:tcpt-alexandroff
Không gian $X$ là một không gian con của không gian mêtric $X^*$, nên nó khả mêtric. Mỗi $x \in X$ có $d(x, \infty) > 0$, nên nó nằm trong một $K_n$ nào đó. Tập $K_n$ đóng trong $X^*$, vì $d(\cdot, \infty)$ liên tục, nên nó compact. Một không gian rời rạc không đếm được là compact địa phương và khả mêtric. Compact hóa một điểm của nó là compact, và có không đếm được điểm cô lập, nên không khả li; nhưng một không gian mêtric compact là khả li (@prop:cpt-separable). Vậy nó không khả mêtric.
:::

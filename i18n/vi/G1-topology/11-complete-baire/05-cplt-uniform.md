---
title: Không gian đều
source: content/G1-topology/11-complete-baire/05-cplt-uniform.md
source_hash: "57330efe"
translator: agent
reviewed_by: ""
---

Một tôpô cho biết khi nào các điểm ở gần một điểm. Nó không cho biết khi nào hai cặp điểm gần nhau như nhau, trong khi dãy Cauchy, tính liên tục đều và tính đầy đủ cần điều này. Một mêtric nói điều đó bằng các tập $\{ (x, y) : d(x, y) < \varepsilon \}$. Một không gian đều giữ lại các tập này và bỏ đi các con số.

Với các quan hệ $U, V \subseteq X \times X$, viết $U^{-1} = \{ (y, x) : (x, y) \in U \}$, $V \circ V = \{ (x, z) : (x, y), (y, z) \in V \text{ với một } y \}$, và $\Delta_X = \{ (x, x) : x \in X \}$ cho đường chéo.

::: definition def:cplt-uniform-space (Không gian đều)
Một **cấu trúc đều** trên một tập $X$ là một [[set-filter|bộ lọc]] $\mathcal{U}$ trên $X \times X$ có các tính chất sau.

1. Mỗi $U \in \mathcal{U}$ chứa $\Delta_X$.
2. Nếu $U \in \mathcal{U}$ thì $U^{-1} \in \mathcal{U}$.
3. Với mỗi $U \in \mathcal{U}$ có một $V \in \mathcal{U}$ với $V \circ V \subseteq U$.

Một tập $X$ cùng với một cấu trúc đều là một **không gian đều**.
:::

::: lean def:cplt-uniform-space
:::

::: definition def:cplt-entourage (Lân cận đều)
Các phần tử của một cấu trúc đều $\mathcal{U}$ là các **lân cận đều** của nó. Với một lân cận đều $U$ và $x \in X$, đặt $U[x] = \{ y : (x, y) \in U \}$.
:::

::: lean def:cplt-entourage
:::

Đọc $(x, y) \in U$ là “$x$ và $y$ là $U$-gần nhau”. Điều kiện 3 là bất đẳng thức tam giác: hai bước cỡ $V$ tạo thành nhiều nhất một bước cỡ $U$ (@fig:cplt-entourage). Một không gian đều có một tôpô: một tập $N$ là một lân cận của $x$ khi $U[x] \subseteq N$ với một lân cận đều $U$ nào đó. @exr:cplt-uniform-topology kiểm tra các tiên đề. Một ánh xạ $f \colon X \to Y$ giữa các không gian đều là liên tục đều khi với mỗi lân cận đều $V$ của $Y$, tập $\{ (x, x') : (f(x), f(x')) \in V \}$ là một lân cận đều của $X$.

::: figure fig:cplt-entourage {fig=g1-cplt-entourage width=0.85}
Các lân cận đều của $\mathbb{R}$ vẽ trong hình vuông $X \times X$. (a) Dải $U_\varepsilon$ gồm các cặp có khoảng cách nhỏ hơn $\varepsilon$ quanh đường chéo $\Delta_X$; lát cắt thẳng đứng qua $x$ là $U_\varepsilon[x] = (x - \varepsilon, x + \varepsilon)$. (b) Một lân cận đều $V$ với $V \circ V \subseteq U$: dải có bề rộng bằng một nửa.
:::

::: proposition prop:cplt-metric-uniform (Cấu trúc đều của một mêtric)
Cho $(X, d)$ là một không gian mêtric, và đặt $U_\varepsilon = \{ (x, y) : d(x, y) < \varepsilon \}$. Các tập chứa một $U_\varepsilon$ nào đó với $\varepsilon > 0$ tạo thành một cấu trúc đều. Tôpô của nó là tôpô mêtric, và các ánh xạ liên tục đều của nó giữa các không gian mêtric chính là các ánh xạ liên tục đều của N3.
:::

::: proof
Các tập $U_\varepsilon$ tạo thành một cơ sở lọc, vì $U_\varepsilon \cap U_\delta = U_{\min(\varepsilon, \delta)}$. Mỗi tập chứa $\Delta_X$, mỗi tập đối xứng, và $U_{\varepsilon/2} \circ U_{\varepsilon/2} \subseteq U_\varepsilon$ theo bất đẳng thức tam giác. Tập $U_\varepsilon[x]$ là hình cầu $B(x, \varepsilon)$, nên các lân cận chính là các lân cận của mêtric. Điều kiện trên $f$ nói rằng: với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $d(f(x), f(x')) < \varepsilon$ khi $d(x, x') < \delta$. Đây là [[uniformly-continuous-map|tính liên tục đều]].
:::

::: lean prop:cplt-metric-uniform
:::

Các mêtric tương đương có thể cho các cấu trúc đều khác nhau. Trên $(0, 1)$, mêtric $\rho$ của Mục 1 làm ánh xạ $h$ liên tục đều, còn mêtric thông thường thì không. Vậy cấu trúc đều mang nhiều thông tin hơn tôpô và ít hơn mêtric.

::: proposition prop:cplt-group-uniform (Cấu trúc đều của một nhóm tôpô)
Cho $G$ là một [[topological-group|nhóm tôpô]] với phần tử đơn vị $e$. Với một lân cận $V$ của $e$, đặt $U_V = \{ (x, y) : x^{-1} y \in V \}$. Các tập chứa một $U_V$ nào đó tạo thành một cấu trúc đều trên $G$, và tôpô của nó là tôpô của $G$.
:::

::: proof
Các tập $U_V$ tạo thành một cơ sở lọc, vì $U_V \cap U_W = U_{V \cap W}$. Mỗi tập chứa $\Delta_G$, vì $e \in V$. Ta có $U_V^{-1} = U_{V^{-1}}$, vì $y^{-1} x = (x^{-1} y)^{-1}$, và $V^{-1}$ là một lân cận của $e$ vì phép lấy nghịch đảo liên tục. Phép nhân liên tục tại $(e, e)$, nên có một lân cận $W$ của $e$ với $W W \subseteq V$. Nếu $x^{-1} y \in W$ và $y^{-1} z \in W$ thì $x^{-1} z = (x^{-1} y)(y^{-1} z) \in V$, nên $U_W \circ U_W \subseteq U_V$. Cuối cùng, $U_V[x] = x V$, và phép tịnh tiến trái bởi $x$ là một phép đồng phôi, nên các tập $x V$ là các lân cận của $x$.
:::

## Bộ lọc Cauchy và tính đầy đủ

Một dãy $(x_n)$ trong một không gian mêtric là một dãy Cauchy khi với mỗi $\varepsilon$ có một phần đuôi $\{ x_n : n \ge N \}$ mà mọi cặp điểm của nó đều thuộc $U_\varepsilon$. Một bộ lọc thay thế cho các phần đuôi.

::: definition def:cplt-cauchy-filter (Bộ lọc Cauchy)
Một bộ lọc $\mathcal{F}$ trên một không gian đều $X$ là một **bộ lọc Cauchy** khi với mỗi lân cận đều $U$ có một $A \in \mathcal{F}$ với $A \times A \subseteq U$. Không gian $X$ là đầy đủ khi mỗi bộ lọc Cauchy đều hội tụ.
:::

::: lean def:cplt-cauchy-filter
:::

Một bộ lọc hội tụ là một bộ lọc Cauchy. Cho $\mathcal{F} \to x$ (@def:fil-filter-limit), và cho $U$ là một lân cận đều. Lấy một lân cận đều đối xứng $V$ với $V \circ V \subseteq U$, chẳng hạn $W \cap W^{-1}$ với một $W$ thỏa $W \circ W \subseteq U$. Khi đó $A = V[x]$ là một lân cận của $x$, nên $A \in \mathcal{F}$, và hai điểm bất kỳ của $A$ là $V \circ V$-gần nhau.

::: proposition prop:cplt-metric-complete (Hai nghĩa của đầy đủ)
Một không gian mêtric là đầy đủ theo nghĩa không gian đều khi và chỉ khi mỗi dãy Cauchy đều hội tụ.
:::

::: proof
Cho không gian là đầy đủ theo nghĩa không gian đều, và cho $(x_n)$ là một dãy Cauchy. Các phần đuôi của dãy tạo thành một cơ sở lọc, và bộ lọc của nó là một bộ lọc Cauchy. Bộ lọc này hội tụ tới một $x$ nào đó, nên mỗi hình cầu quanh $x$ chứa một phần đuôi, và $x_n \to x$. Ngược lại, giả sử mỗi dãy Cauchy đều hội tụ, và cho $\mathcal{F}$ là một bộ lọc Cauchy. Chọn $A_n \in \mathcal{F}$ với $A_n \times A_n \subseteq U_{1/n}$, và $x_n \in A_1 \cap \dots \cap A_n$. Với $m \ge n$, các điểm $x_m$ và $x_n$ nằm trong $A_n$, nên $d(x_m, x_n) < 1/n$, và $x_n \to x$ với một $x$ nào đó. Mỗi điểm của $A_n$ nằm cách $x_n$ không quá $1/n$, nên $A_n \subseteq B(x, 1/n + d(x_n, x))$, và hình cầu này thuộc $\mathcal{F}$. Bán kính của nó dần tới $0$, nên mỗi hình cầu quanh $x$ thuộc $\mathcal{F}$, và $\mathcal{F} \to x$.
:::

::: lean prop:cplt-metric-complete
:::

Vậy một nhóm tôpô có các bộ lọc Cauchy riêng và tính đầy đủ riêng, không cần đến mêtric. Nhóm $\mathbb{Q}$ với phép cộng không đầy đủ, và bổ sung đầy đủ của nó là $\mathbb{R}$. Tôpô của một không gian đều có tính chất tách của @def:ury-completely-regular, và nó là một tôpô $T_1$ khi và chỉ khi giao của các lân cận đều là $\Delta_X$. Ngược lại, mỗi không gian chính quy hoàn toàn có một cấu trúc đều sinh ra tôpô của nó [@engelking1989]. @fig:cplt-classes cho thấy ba loại cấu trúc.

::: figure fig:cplt-classes {fig=g1-cplt-classes width=0.8}
Từ mêtric đến tôpô. Một mêtric cho một cấu trúc đều, và một cấu trúc đều có tôpô $T_1$ cho một tôpô chính quy hoàn toàn. Mỗi mũi tên đánh mất một điều gì đó: hai mêtric trên $(0, 1)$ có cùng tôpô có thể cho các cấu trúc đều khác nhau. Mỗi tôpô chính quy hoàn toàn đến từ một cấu trúc đều, nhưng chỉ tôpô khả mêtric mới đến từ một mêtric. Nhóm $\{ 0, 1 \}^{\mathbb{R}}$ có một cấu trúc đều và không có mêtric tương thích nào.
:::

::: check chk:cplt-uniform
1. Chứng minh rằng $\{ (x, y) \in \mathbb{R}^2 : |x - y| < 1 + |x| \}$ là một lân cận đều của cấu trúc đều mêtric của $\mathbb{R}$.
2. Trong nhóm $(\mathbb{R}, +)$, lân cận đều $U_V$ với $V = (-1, 1)$ là gì?
3. Trên một tập $X$, họ mọi tập chứa $\Delta_X$ có phải là một cấu trúc đều không? Tôpô của nó là gì?
:::

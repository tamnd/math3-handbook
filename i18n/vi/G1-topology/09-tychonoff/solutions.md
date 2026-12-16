---
title: Lời giải
source: content/G1-topology/09-tychonoff/solutions.md
source_hash: "bf9094bb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tych-statement
1. Không mở với tôpô tích: mỗi tập mở cơ sở quanh một điểm để tự do một tọa độ $n$ nào đó, nên nó chứa một điểm với $x_n = 0$, điểm này nằm ngoài $\prod_n (0, 1)$. Với tôpô hộp thì tập này mở, vì nó là một hộp.
2. Việc viết $[0, 1]^{\mathbb{N}} = [0, 1] \times Y$ cần $Y$ compact, và $Y$ lại là một tích của đếm được đoạn. Vậy bước này dùng chính khẳng định mà nó cần chứng minh.
3. Không. Một tập mở cơ sở khác rỗng chỉ cố định hữu hạn tọa độ, nên nó chứa vô hạn điểm, và không tập một điểm nào là mở.
:::

::: answer chk:tych-proof
1. Trong chiều ngược lại: tập mở cơ sở $B$ là giao của $n$ tập $p_{i_k}^{-1}(U_{i_k})$, và một bộ lọc đóng với các phép giao hữu hạn. Giao của vô hạn phần tử không nhất thiết thuộc bộ lọc.
2. Trong một không gian thô, mỗi bộ lọc hội tụ tới mọi điểm. Vậy mỗi điểm của $X_i$ là một giới hạn của $p_i(\mathcal{U})$, và chứng minh có thể chọn bất kỳ điểm $x$ nào của tích.
3. Một bộ lọc trên một không gian Hausdorff có nhiều nhất một giới hạn, theo phần 3 của @thm:fil-closure-filters. Vậy mỗi $x_i$ là duy nhất, và $x$ cũng vậy.
:::

::: answer chk:tych-choice
1. Chứng minh chọn $x_i$ trong $X_i \setminus \bigcup \mathcal{C}_i$ cho mọi $i$ cùng một lúc. Các tập này khác rỗng, nhưng không có quy tắc nào chọn ra một điểm trong mỗi tập, nên việc chọn là một hàm chọn cho một họ vô hạn.
2. Chỉ có $n$ điểm như vậy. Các quy tắc của logic chọn một phần tử từ một tập khác rỗng, và quy nạp theo $n$ cho hữu hạn lần chọn.
3. Các tập đóng là phần bù của các tập mở: phần bù của $\varnothing$ là $Y_i$, phần bù của $\{ \infty \}$ là $X_i$, và phần bù của các tập có phần bù hữu hạn là các tập hữu hạn. Mỗi tập một điểm là hữu hạn, nên nó đóng.
:::

::: answer chk:tych-uses
1. Các tập chứa $0$ và không chứa $2$, chẳng hạn $\{ 0 \}$ và $\{ 0, 1 \}$.
2. Theo giả thiết, đồ thị con trên $F$ có một cách tô bằng $k$ màu, và các giá trị tùy ý bên ngoài $F$ mở rộng nó thành một điểm của $C_F$.
3. Tập $F$ gồm ba đỉnh: hai trong số chúng nhận cùng một màu.
:::

::: answer chk:tych-stone-cech
1. Chính không gian $X$, cùng với ánh xạ đồng nhất. Nó chính quy hoàn toàn theo @thm:sax-compact-normal, và với $f \colon X \to K$, ánh xạ $\bar{f} = f$ có tính chất cần thiết. Theo phần duy nhất của @thm:tych-stone-cech, mỗi compact hóa Stone-Čech của $X$ đồng phôi với $X$.
2. Có. Một siêu lọc chứa $\{ 0 \} \cup \{ 1 \} \cup \{ 2 \}$ thì chứa một trong ba phần, nên nó là siêu lọc chính. Do đó $\hat{A} = \{ \iota(0), \iota(1), \iota(2) \}$.
3. Siêu lọc ảnh $x(\mathcal{U})$ chứa ảnh của tập các số chẵn, tức là tập $\{ 1 \}$. Vậy nó là siêu lọc chính tại $1$, và $\bar{x}(\mathcal{U}) = 1$.
:::

## Bài tập

::: solution exr:tych-basic-open
1. Mở: nó là tập mở cơ sở $p_0^{-1}([0, \tfrac12)) \cap p_3^{-1}((\tfrac13, 1])$.
2. Không mở. Nó chứa điểm $0$, và mỗi tập mở cơ sở quanh $0$ để tự do một tọa độ $n$ nào đó, nên nó chứa một điểm với $x_n = 1$.
3. Mở: nó là hợp của các tập $p_n^{-1}((0, 1])$.
:::

::: solution exr:tych-no-subcover
Đặt $U_k = p_0^{-1}((-k, k))$ với $k = 1, 2, \dots$. Các tập mở này phủ $\mathbb{R}^{\mathbb{N}}$. Một họ hữu hạn các tập đó có một $k$ lớn nhất, và nó bỏ sót điểm với $x_0 = k$ và mọi tọa độ khác bằng $0$. Sự thất bại đến từ nhân tử $\mathbb{R}$ tại tọa độ $0$, nhân tử này không compact. Mỗi nhân tử đều dùng được theo cùng cách đó.
:::

::: solution exr:tych-cantor-words
Có $2^4 = 16$ tập như vậy, mỗi tập ứng với một từ có độ dài 4. Mỗi tập đóng, vì phần bù của nó là hợp của 15 tập kia, và hợp này mở. Với từ $0110$, $h(a) = \tfrac29 + \tfrac{2}{27} + \sum_{k \ge 4} 2 a_k 3^{-(k + 1)}$. Phần đầu bằng $\tfrac{8}{27} = \tfrac{24}{81}$, và tổng lấy các giá trị của $C$ được co lại vào $[0, 3^{-4}]$. Vậy ảnh là $C \cap [\tfrac{24}{81}, \tfrac{25}{81}]$.
:::

::: solution exr:tych-factors-compact
Phép chiếu $p_i$ liên tục. Nó là toàn ánh: cho $t \in X_i$, lấy một điểm $y$ của tích và đổi tọa độ $i$ của nó thành $t$. Vậy $X_i = p_i(\prod_j X_j)$ compact theo @thm:tcpt-image. Điểm $y$ tồn tại vì tích khác rỗng. Nếu thiếu điều này, lập luận thất bại: nếu một nhân tử nào khác là tập rỗng thì tích rỗng, và do đó compact, với bất kỳ $X_i$ nào.
:::

::: solution exr:tych-cantor-set
Các chữ số trong cơ số 3 của $h(a)$ là $2 a_0, 2 a_1, \dots$, tất cả đều thuộc $\{ 0, 2 \}$. Theo phần 2 của @prop:cpt-cantor-digits, các điểm của $C$ đúng là các tổng có dạng này, với các chữ số duy nhất. Vậy $h$ là một song ánh lên $C$. Nếu $a$ và $b$ trùng nhau ở các tọa độ $0, \dots, n - 1$ thì $|h(a) - h(b)| \le \sum_{k \ge n} 2 \cdot 3^{-(k + 1)} = 3^{-n}$. Cho $\varepsilon > 0$, chọn $n$ với $3^{-n} < \varepsilon$. Tập mở cơ sở gồm các điểm trùng với $a$ ở $n$ tọa độ đầu được ánh xạ vào $(h(a) - \varepsilon, h(a) + \varepsilon)$, nên $h$ liên tục. Khối lập phương compact và $C$ là một không gian Hausdorff, nên $h$ là một phép đồng phôi theo @thm:tcpt-homeomorphism.
:::

::: solution exr:tych-decreasing
Với mỗi $n$, ánh xạ $x \mapsto x_n - x_{n + 1}$ liên tục, vì $p_n$ và $p_{n + 1}$ liên tục. Vậy $\{ x : x_n \ge x_{n + 1} \}$ đóng, vì nó là nghịch ảnh của $[0, \infty)$. Tập các dãy giảm là giao của các tập đóng này, nên nó đóng trong khối lập phương. Khối lập phương compact theo @thm:tych-tychonoff, nên tập này compact theo @thm:tcpt-closed-subset.
:::

::: solution exr:tych-pointwise
Với $x < 1$, $x^n \to 0$, và $1^n = 1$. Vậy $(f_n)$ hội tụ điểm, và do đó hội tụ trong $[0, 1]^{[0, 1]}$, tới hàm $f$ với $f(x) = 0$ khi $x < 1$ và $f(1) = 1$. Mỗi $f_n$ liên tục còn $f$ thì không. Một giới hạn của một dãy các điểm của một tập nằm trong bao đóng của tập đó (@thm:fil-closure-nets), nên tập các hàm liên tục không đóng.
:::

::: solution exr:tych-hausdorff-needed
Cho $g_1$ là hằng $1$, và cho $g_2(0) = 0$ và $g_2(x) = 1$ với $x > 0$. Nghịch ảnh của $\{ 1 \}$ qua $g_2$ là $(0, 1]$, tập này mở trong $[0, 1]$, nên $g_2$ liên tục. Hai ánh xạ trùng nhau trên tập trù mật $(0, 1]$ và khác nhau tại $0$. Chứng minh của @thm:tych-stone-cech cần tính chất Hausdorff trong nhận xét đầu tiên của nó, nhận xét làm cho tập nơi hai ánh xạ trùng nhau là đóng. Nhận xét đó cho tính duy nhất của $\bar{f}$ và tính duy nhất của $\beta X$.
:::

::: solution exr:tych-lean
```lean
import Mathlib

theorem tychonoff_univ {ι : Type*} {X : ι → Type*} [∀ i, TopologicalSpace (X i)]
    {s : ∀ i, Set (X i)} (h : ∀ i, IsCompact (s i)) : IsCompact (Set.pi Set.univ s) :=
  isCompact_univ_pi h

example {ι : Type*} {X : ι → Type*} [∀ i, TopologicalSpace (X i)] [∀ i, CompactSpace (X i)] :
    CompactSpace (∀ i, X i) := inferInstance

#print axioms tychonoff_univ
```

Dòng cuối in ra:

```text
'tychonoff_univ' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Chứng minh dùng `Classical.choice`. Theo @thm:tych-kelley, không chứng minh nào của khẳng định tổng quát tránh được tiên đề chọn.
:::

::: solution exr:tych-alexander-proof
1. Cho $\mathcal{P}$ là tập các phủ mở của $X$ không có phủ con hữu hạn, sắp thứ tự theo bao hàm. Nó khác rỗng, vì $X$ không compact. Hợp của một xích trong $\mathcal{P}$ là một phủ mở. Nếu nó có một phủ con hữu hạn thì hữu hạn phần tử đó đều nằm trong cùng một phủ của xích, mà phủ này không có phủ con hữu hạn. Vậy hợp thuộc $\mathcal{P}$, và bổ đề Zorn cho một phần tử tối đại $\mathcal{C} \in \mathcal{P}$.
2. Nếu $\mathcal{C} \cap \mathcal{S}$ phủ $X$ thì nó là một phủ bởi các phần tử của $\mathcal{S}$. Theo giả thiết, nó có một phủ con hữu hạn, và đó cũng là một phủ con hữu hạn của $\mathcal{C}$.
3. Các tập của $\mathcal{S}$ chứa $x$ không thuộc $\mathcal{C}$, nên không $S_k$ nào thuộc $\mathcal{C}$. Theo tính tối đại, $\mathcal{C} \cup \{ S_k \}$ có một phủ con hữu hạn, nên $X = S_k \cup A_k$ với $A_k$ là một hợp hữu hạn các phần tử của $\mathcal{C}$. Khi đó $X = (S_1 \cap \dots \cap S_n) \cup A_1 \cup \dots \cup A_n \subseteq U \cup A_1 \cup \dots \cup A_n$. Đây là một phủ con hữu hạn của $\mathcal{C}$, điều này sai. Vậy $X$ compact.
:::

::: solution exr:tych-beta-n-extension
Cho $\mathcal{U} \in \beta \mathbb{N}$, đặt $y = \bar{f}(\mathcal{U})$, và cho $V$ là một tập mở quanh $y$. Không gian $K$ chuẩn tắc theo @thm:sax-compact-normal, nên nó chính quy, và @prop:sax-regular-nbhd cho một lân cận đóng $W$ của $y$ với $W \subseteq V$. Vì $f(\mathcal{U}) \to y$ nên $W \in f(\mathcal{U})$, do đó $A = f^{-1}(W) \in \mathcal{U}$ và $\mathcal{U} \in \hat{A}$. Cho $\mathcal{V} \in \hat{A}$, với giới hạn $z = \bar{f}(\mathcal{V})$. Khi đó $W \in f(\mathcal{V})$. Nếu $z \notin W$ thì $K \setminus W$ là một lân cận của $z$, nên nó thuộc $f(\mathcal{V})$, và nó rời với $W$, điều này sai. Vậy $\bar{f}(\hat{A}) \subseteq W \subseteq V$, và $\bar{f}$ liên tục tại $\mathcal{U}$.
:::

::: solution exr:tych-linear-extension
Một điểm $R$ của $X = \{ 0, 1 \}^{P \times P}$ là một quan hệ trên $P$, với $p \mathrel{R} q$ khi $R(p, q) = 1$. Không gian này compact theo @thm:tych-cantor-cube. Với một tập hữu hạn $F \subseteq P$, cho $C_F$ là tập các quan hệ có thu hẹp lên $F$ là một thứ tự tuyến tính chứa $\le$ trên $F$. Điều kiện này chỉ dùng các tọa độ trong $F \times F$, nên $C_F$ đóng. Nó khác rỗng: một thứ tự bộ phận trên một tập hữu hạn có một mở rộng tuyến tính, dựng bằng cách lấy một phần tử tối tiểu hết lần này đến lần khác, và các giá trị tùy ý bên ngoài $F \times F$ hoàn thiện nó. Vì $C_{F_1 \cup \dots \cup F_n} \subseteq C_{F_1} \cap \dots \cap C_{F_n}$ nên các tập này có tính chất giao hữu hạn. Theo @thm:tcpt-fip, có một $R$ nằm trong mọi tập đó. Với mọi $p, q, r \in P$, $R \in C_{\{ p, q, r \}}$ cho các luật của một thứ tự tuyến tính trên ba điểm này, và $p \le q$ cho $p \mathrel{R} q$. Vậy $R$ là một thứ tự tuyến tính mở rộng $\le$.
:::

::: solution exr:tych-not-sequential
Cho $n_0 < n_1 < \dots$, và đặt $A = \{ n_k : k \text{ even} \}$. Khi đó $f_{n_k}(A) = 1$ với $k$ chẵn và bằng $0$ với $k$ lẻ. Phép chiếu tới tọa độ $A$ liên tục, nên nếu $(f_{n_k})$ hội tụ thì $(f_{n_k}(A))$ cũng hội tụ trong không gian rời rạc $\{ 0, 1 \}$. Điều này không xảy ra, vì dãy nhận cả hai giá trị hết lần này đến lần khác. Không gian $X$ compact theo @thm:tych-cantor-cube.
:::

::: solution exr:tych-bounded-sequences
Cho $g \colon \beta \mathbb{N} \to \mathbb{R}$ liên tục. Ảnh của nó compact theo @thm:tcpt-image, nên bị chặn, và do đó $g \circ \iota$ cũng bị chặn. Hai hàm liên tục trùng nhau trên tập trù mật $\iota(\mathbb{N})$ thì bằng nhau, theo nhận xét trong chứng minh của @thm:tych-stone-cech, nên $g \mapsto g \circ \iota$ là đơn ánh. Với một dãy bị chặn có $|x_n| \le M$, ánh xạ $n \mapsto x_n$ đi vào không gian Hausdorff compact $[-M, M]$. Phần 3 của @thm:tych-beta-n mở rộng nó thành một ánh xạ liên tục $\bar{x} \colon \beta \mathbb{N} \to [-M, M]$, nên ánh xạ là toàn ánh.
:::

::: solution exr:tych-tychonoff-papers
Hướng dẫn. Bài báo dùng chữ “bicompact” cho compact, và trang bị cho một không gian hàm một tôpô chính là tôpô tích. Bằng lời của chương này, khẳng định về các tích là @thm:tych-tychonoff. Không gian mọi hàm từ một tập $J$ tới một không gian compact $K$, với tôpô này, là tích $K^J$, nên nó compact theo định lý. Chứng minh của Tychonoff làm việc trực tiếp với các điểm của tích. Hãy so sánh nó với chứng minh của Mục 2, chứng minh dùng siêu lọc.
:::

::: solution exr:tych-kelley-note
Hướng dẫn. Viết ra các tập mở và các tập đóng của các không gian của Kelley. Chứng minh của @thm:tych-kelley dùng ba sự kiện: mỗi không gian $Y_i$ compact, tập $X_i$ đóng trong nó, và tích của các không gian $Y_i$ chứa một điểm không cần phép chọn. Kiểm tra ba sự kiện này cho mỗi tôpô trong hai tôpô. Khi đó phần còn lại của chứng minh giữ nguyên.
:::

::: solution exr:tych-cech
Hướng dẫn. Cho $x \in X$. Vì $X$ compact địa phương nên có một tập mở $U$ và một tập compact $K$ với $x \in U \subseteq K$. Tập $\iota(K)$ compact, nên nó đóng trong $\beta X$. Vì $\iota$ là một phép nhúng nên $\iota(U) = V \cap \iota(X)$ với một tập mở $V$ nào đó của $\beta X$. Vì $\iota(X)$ trù mật nên mỗi điểm của $V$ nằm trong bao đóng của $V \cap \iota(X) \subseteq \iota(K)$, do đó $V \subseteq \iota(K) \subseteq \iota(X)$. Vậy $V$ là một tập mở của $\beta X$ chứa $\iota(x)$ và nằm trong $\iota(X)$, và $\iota(X)$ mở.
:::

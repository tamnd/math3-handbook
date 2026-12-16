---
title: Lời giải
source: content/G1-topology/10-metrization/solutions.md
source_hash: "76dd473c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:metz-question
1. Có. Trong một không gian $T_1$ mỗi điểm là đóng, nên trong một không gian $T_1$ hữu hạn mỗi tập là hợp hữu hạn các điểm đóng và là đóng. Khi đó mỗi tập là mở, và không gian là rời rạc. Mêtric rời rạc, với $d(x, y) = 1$ khi $x \ne y$, là tương thích.
2. Không. Một không gian khả mêtric khả li thì thỏa tiên đề đếm được thứ hai theo @prop:metz-necessary.
3. Có. Không gian con này chính quy theo @prop:sax-products và thỏa tiên đề đếm được thứ nhất, với cơ sở $[q, q + 2^{-n}) \cap \mathbb{Q}$ tại $q$. Hợp của các cơ sở lân cận đếm được này trên đếm được điểm là một cơ sở đếm được, nên @thm:metz-urysohn áp dụng được.
:::

::: answer chk:metz-urysohn
1. Tính đơn ánh của $F$ trong @lem:metz-embedding: tập $X \setminus \{ y \}$ phải mở.
2. Các đĩa $B$ bán kính $1$ và $B'$ bán kính $2$ quanh gốc tọa độ tạo thành một cặp tốt. Hàm $g(x) = \min(1, \max(0, 2 - |x|))$ bằng $1$ trên $\overline{B}$ và bằng $0$ bên ngoài $B'$, và nó giảm tuyến tính giữa hai đường tròn.
3. Đường thẳng Sorgenfrey không thỏa tiên đề đếm được thứ hai (@prop:sax-sorgenfrey). Ngoài các không gian mêtric, một tập đếm được trù mật không cho một cơ sở đếm được.
:::

::: answer chk:metz-products
1. Hai điểm chỉ khác nhau ở tọa độ $1$, nên $D(x, y) = 2^{-1} = 1/2$.
2. Nếu không thì chuỗi có thể phân kỳ: trong $\mathbb{R}^{\mathbb{N}}$ lấy $x = 0$ và $y_n = 4^n$. Cận $1$ cũng kiểm soát phần đuôi của chuỗi trong chứng minh.
3. Có. Nó là một không gian một điểm, với mêtric duy nhất.
:::

::: answer chk:metz-paracompact
1. Không trong $\mathbb{R}$: mỗi lân cận của $0$ giao mọi khoảng. Trong $\mathbb{R} \setminus \{ 0 \}$ các tập là $(-1/n, 1/n) \setminus \{ 0 \}$, và lân cận bán kính $|x|/2$ của $x$ giao tập ứng với $n$ chỉ khi $1/n > |x|/2$. Vậy họ này hữu hạn địa phương ở đó.
2. Có. Đĩa bán kính $1$ quanh một điểm chỉ giao các đĩa có tâm cách điểm đó một khoảng nhỏ hơn $2$, và chỉ có hữu hạn tâm như vậy trong $\mathbb{Z}^2$.
3. Phần (b) cần, với hai chỉ số $\beta \ne \gamma$, rằng một tâm của một chỉ số nằm ngoài tập của chỉ số kia. Nhờ thứ tự, tâm $c'$ của chỉ số sau $\gamma$ không nằm trong $U_\beta$, vì $\gamma$ là chỉ số nhỏ nhất của nó.
:::

::: answer chk:metz-nagata-smirnov
1. Nó không rời rạc: mỗi lân cận của một điểm giao vô hạn tập một điểm. Nó cũng không σ-hữu hạn địa phương. Một họ hữu hạn địa phương các tập một điểm giao mỗi đoạn compact $[-k, k]$ tại hữu hạn điểm, nên nó đếm được. Một hợp đếm được các họ như vậy là đếm được, còn $\mathbb{R}$ thì không.
2. Họ mọi tập một điểm. Mỗi điểm có lân cận $\{ x \}$, giao đúng một tập một điểm, nên họ này rời rạc và do đó hữu hạn địa phương. Nó là một cơ sở.
3. Tính Hausdorff. Hai gốc không có các lân cận rời nhau.
:::

## Bài tập

::: solution exr:metz-which
1. Không khả mêtric: hai tập mở khác rỗng của tôpô đối hữu hạn trên $\mathbb{R}$ luôn giao nhau, nên không gian không Hausdorff.
2. Khả mêtric, với mêtric rời rạc.
3. Khả mêtric, với tư cách không gian con của $\mathbb{R}$ (@ex:metz-first).
4. Không khả mêtric: nó không thỏa tiên đề đếm được thứ nhất tại $\omega_1$ (@ex:metz-not-metrizable).
5. Khả mêtric, với mêtric $D$ của @ex:metz-products.
:::

::: solution exr:metz-intervals
1. Hữu hạn địa phương. Lân cận $(x - 1/2, x + 1/2)$ giao $[n, n + 1]$ chỉ khi $x - 3/2 < n < x + 1/2$, điều này đúng với nhiều nhất hai số nguyên $n$.
2. Không hữu hạn địa phương. Mỗi điểm $x$ nằm trong $(-n, n)$ với mọi $n > |x|$.
3. Trong $\mathbb{R}$ họ này không hữu hạn địa phương, vì mỗi lân cận của $0$ chứa vô hạn điểm $1/n$. Trong $\mathbb{R} \setminus \{ 0 \}$ thì có: lân cận bán kính $|x|/2$ của $x$ chứa $1/n$ chỉ khi $1/n > |x|/2$.
:::

::: solution exr:metz-cantor-metric
Nếu $x$ và $y$ trùng nhau ở các tọa độ $0, \dots, k + 1$ thì $D(x, y) \le \sum_{n \ge k + 2} 2^{-n} = 2^{-k-1} \le 2^{-k}$. Nếu chúng khác nhau ở một tọa độ $n \le k$ nào đó thì $D(x, y) \ge 2^{-n} \ge 2^{-k}$. Vậy $D(x, y) < 2^{-k}$ buộc chúng trùng nhau ở $0, \dots, k$. Khi đó quả cầu $B_D(x, 2^{-k})$ chứa tập mở cơ sở gồm các điểm trùng với $x$ ở $0, \dots, k + 1$, và nằm trong tập mở cơ sở gồm các điểm trùng với $x$ ở $0, \dots, k$.
:::

::: solution exr:metz-compact
Cho $X$ là Hausdorff compact. Nếu $X$ thỏa tiên đề đếm được thứ hai thì nó chuẩn tắc theo @thm:sax-compact-normal, do đó chính quy, và @thm:metz-urysohn cho thấy nó khả mêtric. Nếu $X$ khả mêtric thì nó là một không gian mêtric compact, nên nó khả li theo @prop:cpt-separable, và thỏa tiên đề đếm được thứ hai theo @prop:metz-necessary.
:::

::: solution exr:metz-manifold
Một đa tạp $X$ là Hausdorff và thỏa tiên đề đếm được thứ hai, nên theo @thm:metz-urysohn chỉ cần chỉ ra rằng nó chính quy. Một không gian Hausdorff là một không gian $T_1$. Cho $W$ mở và $x \in W$. Lấy một bản đồ $h \colon U \to h(U)$ với $x \in U$. Tập $h(U \cap W)$ mở trong $\mathbb{R}^n$, nên nó chứa một quả cầu đóng $\overline{B}$ quanh $h(x)$. Tập $K = h^{-1}(\overline{B})$ là compact, nên nó đóng trong $X$ theo @thm:tcpt-compact-closed. Tập $V = h^{-1}(B)$, với quả cầu mở $B$, mở trong $U$, do đó mở trong $X$. Khi đó $x \in V \subseteq \overline{V} \subseteq K \subseteq W$, và $X$ chính quy theo @prop:sax-regular-nbhd.
:::

::: solution exr:metz-two-origins
Cho $q$ là ánh xạ thương, và cho $L_i = q(\mathbb{R} \times \{ i \})$. Với một tập mở $O \subseteq \mathbb{R}$, nghịch ảnh của $q(O \times \{ i \})$ là $(O \times \{ i \}) \cup ((O \setminus \{ 0 \}) \times \{ 1 - i \})$, tập này mở. Vậy $q$ biến $O \times \{ i \}$ thành một tập mở. Khi đó $L_i$ mở, và thu hẹp của $q$ lên $\mathbb{R} \times \{ i \}$ là một song ánh mở liên tục lên $L_i$, do đó là một phép đồng phôi. Vậy không gian khả mêtric địa phương, và ảnh của các khoảng hữu tỉ trong cả hai bản sao tạo thành một cơ sở đếm được. Hai gốc $q(0, 0)$ và $q(0, 1)$ không có các lân cận rời nhau: các lân cận chứa các tập $q((-\varepsilon, \varepsilon) \times \{ 0 \})$ và $q((-\varepsilon', \varepsilon') \times \{ 1 \})$, và cả hai đều chứa $q(\delta, 0)$ với $\delta > 0$ nhỏ. Vậy không gian không Hausdorff và không khả mêtric. Nó là một không gian $T_1$ và thỏa tiên đề đếm được thứ hai, và nó không chính quy, đó là điều kiện của @thm:metz-urysohn không thỏa.
:::

::: solution exr:metz-sup-metric
Mỗi số hạng $\min(d_n, 1)/(n + 1)$ đối xứng và thỏa bất đẳng thức tam giác, và cận trên đúng của chúng cũng vậy, cận trên đúng này không vượt quá $1$. Nếu $D'(x, y) = 0$ thì $x_n = y_n$ với mọi $n$. Vậy $D'$ là một mêtric.

Cho $r > 0$, và chọn $N$ với $1/(N + 1) < r$. Nếu $d_n(x_n, y_n) < r/2$ với $n < N$ thì các số hạng với $n < N$ nhỏ hơn $r/2$, và các số hạng với $n \ge N$ không vượt quá $1/(N + 1)$. Vậy $D'(x, y) \le \max(r/2, 1/(N + 1)) < r$, và quả cầu $B_{D'}(x, r)$ chứa một tập mở cơ sở quanh $x$. Ngược lại, cho $x \in \prod_n U_n$ với $U_n = X_n$ bên ngoài một tập hữu hạn $F$. Chọn $0 < \varepsilon_n < 1$ với $B_{d_n}(x_n, \varepsilon_n) \subseteq U_n$ với $n \in F$, và cho $r$ là số nhỏ nhất trong các số $\varepsilon_n / (n + 1)$. Nếu $D'(x, y) < r$ thì $\min(d_n(x_n, y_n), 1) < \varepsilon_n < 1$ với $n \in F$, nên $y_n \in U_n$. Hai tôpô bằng nhau, như trong chứng minh của @thm:metz-countable-product.
:::

::: solution exr:metz-closed-paracompact
Cho $A$ đóng trong một không gian paracompact $X$, và cho $(O_i \cap A)_i$ là một phủ của $A$ bởi các tập mở của $A$, với mỗi $O_i$ mở trong $X$. Các tập $O_i$ và $X \setminus A$ tạo thành một phủ mở của $X$. Cho $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương. Một tập $V \in \mathcal{V}$ giao $A$ thì không nằm trong $X \setminus A$, nên nó nằm trong một $O_i$ nào đó, và $V \cap A \subseteq O_i \cap A$. Các tập $V \cap A$ với $V \in \mathcal{V}$ giao $A$ là mở trong $A$ và phủ $A$. Một lân cận trong $X$ giao hữu hạn tập của $\mathcal{V}$ cho một lân cận trong $A$ giao hữu hạn tập $V \cap A$. Vậy phủ mịn hơn này hữu hạn địa phương.
:::

::: solution exr:metz-lean
Mỗi định lý là một instance hoặc một định lý có tên của Mathlib. Định lý Stone đúng với mọi không gian mêtric, và định lý Dieudonné đúng với mọi không gian Hausdorff paracompact, nên việc tìm kiếm type class tìm ra chúng.

```lean
theorem metz_urysohn (X : Type*) [TopologicalSpace X] [T3Space X]
    [SecondCountableTopology X] : TopologicalSpace.MetrizableSpace X :=
  TopologicalSpace.metrizableSpace_of_t3_secondCountable X

theorem metz_stone (X : Type*) [MetricSpace X] : ParacompactSpace X :=
  inferInstance

theorem metz_dieudonne (X : Type*) [TopologicalSpace X] [ParacompactSpace X]
    [T2Space X] : NormalSpace X :=
  inferInstance

#print axioms metz_urysohn
#print axioms metz_stone
#print axioms metz_dieudonne
```

Ba dòng cuối in ra:

```text
'metz_urysohn' depends on axioms: [propext, Classical.choice, Quot.sound]
'metz_stone' depends on axioms: [propext, Classical.choice, Quot.sound]
'metz_dieudonne' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Các chứng minh dùng `Classical.choice`. Chứng minh của Rudin cho định lý Stone dùng một thứ tự tốt trên tập chỉ số, và do đó dùng tiên đề chọn.
:::

::: solution exr:metz-partition
1. Với mỗi $x$ chọn $i$ với $x \in U_i$. Không gian chính quy theo @thm:metz-paracompact-normal, nên có một tập mở $W_x \ni x$ với $\overline{W_x} \subseteq U_i$. Cho $\mathcal{W}$ là một phủ mịn hơn mở hữu hạn địa phương của phủ $(W_x)$. Với mỗi $W \in \mathcal{W}$ chọn một chỉ số $i(W)$ với $\overline{W} \subseteq U_{i(W)}$, và cho $V_i$ là hợp của các tập $W$ với $i(W) = i$. Các tập $V_i$ mở và phủ $X$. Một lân cận giao hữu hạn tập của $\mathcal{W}$ thì giao hữu hạn tập $V_i$, nên $(V_i)$ hữu hạn địa phương. Theo @lem:metz-closure-union, $\overline{V_i}$ là hợp của các tập $\overline{W}$ với $i(W) = i$, nên $\overline{V_i} \subseteq U_i$.
2. Bước 1 cho $(V_i)$ với $\overline{V_i} \subseteq U_i$. Áp dụng cho $(V_i)$, nó cho một phủ mở hữu hạn địa phương $(W_i)$ với $\overline{W_i} \subseteq V_i$. Theo @thm:ury-urysohn có một hàm liên tục $\psi_i \colon X \to [0, 1]$ với $\psi_i = 1$ trên $\overline{W_i}$ và $\psi_i = 0$ bên ngoài $V_i$. Khi đó $\operatorname{supp} \psi_i \subseteq \overline{V_i} \subseteq U_i$, và các giá tạo thành một họ hữu hạn địa phương theo @lem:metz-closure-union. Gần mỗi điểm, $\psi = \sum_i \psi_i$ là một tổng hữu hạn các hàm liên tục, nên $\psi$ liên tục, và $\psi \ge 1$ vì các tập $W_i$ phủ $X$. Các hàm $\varphi_i = \psi_i / \psi$ tạo thành một phân hoạch đơn vị phụ thuộc $(U_i)$.
:::

::: solution exr:metz-sigma-compact
Cho $X = C_1 \cup C_2 \cup \dots$ với mỗi $C_n$ compact. Mỗi điểm $x$ có một tập mở $W_x$ nằm trong một tập compact, và bao đóng của $W_x$ là compact. Thật vậy, một tập compact là đóng trong một không gian Hausdorff, và một tập con đóng của một tập compact là compact. Đặt $K_1 = C_1$. Khi đã có $K_n$, hữu hạn tập $W_x$ phủ tập compact $K_n \cup C_{n + 1}$, và ta cho $K_{n + 1}$ là hợp của các bao đóng của chúng. Khi đó $K_n$ nằm trong phần trong của $K_{n + 1}$, và $C_{n + 1} \subseteq K_{n + 1}$, nên các tập $K_n$ phủ $X$.

Đặt $K_0 = K_{-1} = \emptyset$. Cho $\mathcal{U}$ là một phủ mở. Với $n \ge 1$, tập $A_n = K_n \setminus \operatorname{int} K_{n - 1}$ là compact, và nó nằm trong tập mở $O_n = \operatorname{int} K_{n + 1} \setminus K_{n - 2}$. Phủ $A_n$ bởi hữu hạn tập $U \cap O_n$ với $U \in \mathcal{U}$. Tất cả các tập này với mọi $n$ tạo thành một phủ mịn hơn mở của $\mathcal{U}$, và chúng phủ $X$, vì mỗi điểm nằm trong $A_n$ với $n$ nhỏ nhất sao cho $x \in K_n$. Mỗi $x$ nằm trong một $\operatorname{int} K_m$ nào đó, và tập mở này không giao $O_n$ khi $n - 2 \ge m$. Vậy nó chỉ giao các tập được chọn với $n \le m + 1$, và các tập này có hữu hạn.
:::

::: solution exr:metz-long-line
Tập $L_\alpha$ là tia mở dưới $(\alpha + 1, 0)$, nên nó mở trong $L$, và tôpô không gian con của nó là tôpô thứ tự của nó. Nó có phần tử nhỏ nhất $(0, 0)$. Nó không có phần tử lớn nhất và nó trù mật: trên $(\beta, s)$ có $(\beta, (1 + s)/2)$, và giữa $(\beta, s) < (\gamma, t)$ có trung điểm của $s$ và $t$ nếu $\beta = \gamma$, và $(\beta, (1 + s)/2)$ nếu $\beta < \gamma$. Tập $D$ các điểm $(\beta, q)$ với $\beta \le \alpha$ và $q$ hữu tỉ là đếm được, vì $\alpha + 1$ đếm được, và cùng lập luận đó đặt một điểm của $D$ giữa hai điểm bất kỳ. Cận trên nhỏ nhất tồn tại: với một tập khác rỗng $A$ có một cận trên, cho $\gamma$ là cận trên đúng của các tọa độ thứ nhất của các điểm của $A$. Nếu không điểm nào của $A$ có tọa độ thứ nhất là $\gamma$ thì cận trên nhỏ nhất là $(\gamma, 0)$. Nếu có, nó là $(\gamma, s)$ với $s$ là cận trên đúng của các tọa độ thứ hai của các điểm đó, hoặc $(\gamma + 1, 0)$ khi cận trên đúng này bằng $1$; trong trường hợp đó cận trên của $A$ giữ cho $\gamma + 1 \le \alpha$.

Tập $D \setminus \{ (0, 0) \}$ là một thứ tự trù mật đếm được không có điểm đầu mút, và $\mathbb{Q} \cap (0, 1)$ cũng vậy. Theo @thm:dfn-cantor có một đẳng cấu thứ tự giữa chúng, và ta mở rộng nó bởi $(0, 0) \mapsto 0$ thành $\varphi \colon D \to \mathbb{Q} \cap [0, 1)$. Đặt $\Phi(p) = \sup \{ \varphi(d) : d \in D, d \le p \}$. Tính trù mật của $D$ và của $\mathbb{Q}$, cùng với cận trên nhỏ nhất ở cả hai phía, làm cho $\Phi$ là một đẳng cấu thứ tự từ $L_\alpha$ lên $[0, 1)$. Một đẳng cấu thứ tự biến các khoảng mở thành các khoảng mở, nên nó là một phép đồng phôi giữa các tôpô thứ tự. Mỗi điểm $(\beta, s)$ của $L$ nằm trong $L_\beta$, nên $L$ khả mêtric địa phương.
:::

::: solution exr:metz-urysohn-paper
Urysohn giả thiết rằng không gian chuẩn tắc và có một cơ sở đếm được. Ông lấy các cặp tập cơ sở trong đó bao đóng của tập thứ nhất nằm trong tập thứ hai. Với mỗi cặp ông lấy hàm của bổ đề của ông, hàm bằng $1$ trên một tập và bằng $0$ bên ngoài tập kia. Đó là các cặp tốt của @thm:metz-urysohn. Đếm được hàm này là các tọa độ của một ánh xạ vào khối lập phương Hilbert, và việc tách các điểm khỏi các tập đóng làm cho nó là một phép nhúng. Tính chính quy là đủ nhờ bước đầu tiên của chứng minh trong Mục 2. Một không gian thỏa tiên đề đếm được thứ hai là một không gian Lindelöf, và một không gian Lindelöf chính quy là chuẩn tắc (@thm:sax-lindelof-normal). Tychonoff đã nêu nhận xét này năm 1926.
:::

::: solution exr:metz-rudin-paper
Cố định $n$, và cho $\beta \ne \gamma$. Phần (b) của chứng minh của @thm:metz-stone cho thấy mỗi điểm của $V_{\beta, n}$ cách mỗi điểm của $V_{\gamma, n}$ một khoảng lớn hơn $2^{-n}$. Hai điểm của quả cầu $B(x, 2^{-n-1})$ cách nhau nhỏ hơn $2^{-n}$, nên quả cầu này giao nhiều nhất một tập $V_{\alpha, n}$. Vậy họ $\{ V_{\alpha, n} \}_\alpha$ là rời rạc. Với mỗi $m \ge 1$, áp dụng cách dựng cho phủ bởi các quả cầu bán kính $1/m$. Nó cho một phủ mịn hơn là hợp của các họ rời rạc $\{ V^{(m)}_{\alpha, n} \}_\alpha$ với $n \ge 1$. Chứng minh của @prop:metz-metric-basis chỉ dùng việc phủ mịn hơn ứng với $m$ phủ $X$ và có các tập nằm trong các quả cầu bán kính $1/m$. Vậy các tập $V^{(m)}_{\alpha, n}$ tạo thành một cơ sở, và nó là hợp của đếm được họ rời rạc đánh chỉ số theo $m$ và $n$.
:::

::: solution exr:metz-bing-paper
Cho $(F_s)_{s \in S}$ là một họ rời rạc các tập đóng trong một không gian mêtric. Một họ rời rạc là hữu hạn địa phương, nên với mỗi $s$ hợp $G_s$ của các tập $F_t$ với $t \ne s$ là đóng theo @lem:metz-closure-union. Ngoài ra $F_s \cap G_s = \emptyset$, vì một điểm của $F_s$ nằm trong một $F_t$ nào đó sẽ không có lân cận nào chỉ giao một tập. Với $x \in F_s$ đặt $r(x) = d(x, G_s)/3 > 0$, hoặc $r(x) = 1$ khi $G_s$ rỗng, và cho $U_s$ là hợp của các quả cầu $B(x, r(x))$ với $x \in F_s$. Giả sử $y \in U_s \cap U_t$ với $s \ne t$. Khi đó $y \in B(x, r(x))$ với một $x \in F_s$ nào đó và $y \in B(x', r(x'))$ với một $x' \in F_t$ nào đó; giả sử $r(x) \ge r(x')$. Khi đó $d(x, x') < 2 r(x)$. Nhưng $x' \in G_s$, nên $d(x, x') \ge 3 r(x)$, điều này sai. Vậy các tập $U_s$ rời nhau.

Với tính chuẩn tắc, cho $F$ và $G$ là các tập đóng rời nhau. Họ $\{ F, G \}$ là rời rạc: một điểm nằm ngoài $F \cup G$ có lân cận $X \setminus (F \cup G)$, một điểm của $F$ có lân cận $X \setminus G$, và một điểm của $G$ có lân cận $X \setminus F$. Vậy có các tập mở rời nhau quanh $F$ và quanh $G$.
:::

---
title: Lời giải
source: content/G1-topology/12-function-spaces/solutions.md
source_hash: "d7ada099"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fsp-pointwise
1. Có, về ánh xạ $0$: với mỗi $x$, các số $x/n$ dần về $0$. Theo @prop:fsp-pointwise-product, dãy hội tụ về $0$ trong $\mathbb{R}^{\mathbb{R}}$.
2. Có, về $0$. Tại $x = 0$ mọi giá trị đều bằng $0$. Tại $x > 0$ ta có $1/n < x$ với $n$ đủ lớn, và khi đó $f_n(x) = 0$. Các giá trị $n$ tăng lên, nhưng mỗi điểm chỉ gặp một trong số chúng.
3. Có. Ánh xạ $f \mapsto f(1) - f(0)$ liên tục, vì mỗi phép chiếu liên tục, và tập đã cho là nghịch ảnh của tập đóng $[0, \infty)$.
:::

::: answer chk:fsp-uniform
1. Không hội tụ đều: với mỗi $n$, giá trị tại $x = n \pi/2$ bằng $1$, nên $\rho(f_n, 0) = 1$. Theo tôpô hội tụ compact thì có: trên $[-a, a]$ ta có $|\sin(x/n)| \le a/n$.
2. Không. Trên không gian compact $[0, 1]$, đây là hội tụ đều, theo @prop:fsp-comparison. Giới hạn đều cũng là giới hạn từng điểm, mà giới hạn này không liên tục, và @thm:nsp-uniform-limit không cho phép điều đó.
3. Lấy $K = \{ 1, 2 \}$ và $\varepsilon = 1$. Nếu $|g(x)| < 1$ với $x = 1, 2$ thì $|g(1)| < 1$ và $|g(2)| < 3$.
:::

::: answer chk:fsp-compact-open
1. Đó là tập các hàm liên tục có $f(x) > 0$ với mọi $x$. Tập này mở theo mêtric đều: $f$ có giá trị nhỏ nhất $m > 0$ trên $[0, 1]$, và hình cầu bán kính $\min(m, 1)$ quanh $f$ nằm trong tập.
2. Một ánh xạ gửi $K \cup K'$ vào $U$ khi và chỉ khi nó gửi $K$ vào $U$ và gửi $K'$ vào $U$.
3. Có. Ánh xạ $f \mapsto f(0)$ liên tục, vì $V(\{ 0 \}, U)$ là mở, và tập đã cho là nghịch ảnh của tập đóng $\{ 0 \}$.
:::

::: answer chk:fsp-evaluation
1. Ánh xạ $y \mapsto 2 y$.
2. $H(x, t) = (1 - t) x$. Khi đó $H_0$ là ánh xạ đồng nhất và $H_1 = 0$.
3. Có: ánh xạ $(t, x) \mapsto t x$ liên tục, nên $\gamma$ liên tục theo phần 1 của @thm:fsp-exponential-law. Theo mêtric đều thì nó không phải là một đường đi: với $s \ne t$ ta có $\rho(\gamma(s), \gamma(t)) = \sup_x \min(|s - t| |x|, 1) = 1$.
:::

::: answer chk:fsp-ascoli
1. Có: $|f(y) - f(x)| = |y - x|$ với mỗi ánh xạ của họ, nên $\delta = \varepsilon$ thỏa mãn. Các giá trị tại $x$ nằm trong $[x, x + 1]$, nên họ bị chặn từng điểm, và bao đóng của nó compact theo @thm:fsp-ascoli.
2. Không: các giá trị tại mỗi điểm phủ kín $\mathbb{R}$. Họ này đồng liên tục, nên bao đóng của nó không compact chỉ vì thiếu tính bị chặn.
3. Mỗi phủ mở có một phần tử chứa giới hạn. Phần tử này chứa mọi số hạng kể từ một chỉ số nào đó, và hữu hạn phần tử nữa phủ các số hạng còn lại. Nếu $X$ là không gian Hausdorff compact địa phương thì @thm:fsp-ascoli cho thấy dãy đồng liên tục.
:::

::: answer chk:fsp-looking-back
1. Định lý Ascoli (@thm:fsp-ascoli) dùng định lý Tychonoff cho tích $\prod_x C_x$. Luật mũ (@thm:fsp-exponential-law) dùng bổ đề ống trong phần 1.
2. Chương 5 định nghĩa tính compact địa phương và chứng minh bổ đề ống, và Chương 11 cho các bao đóng compact nhỏ của @lem:cplt-lch-closures, mà chứng minh của @thm:fsp-evaluation dùng đến.
:::

## Bài tập

::: solution exr:fsp-neighbourhoods
Một lân cận hội tụ điểm là $\{ g : |g(0)| < 1 \}$. Một lân cận theo tôpô hội tụ compact là $B_{[-1, 1]}(0, 1)$, tập các ánh xạ có $|g(x)| < 1$ trên $[-1, 1]$. Một lân cận theo tôpô hội tụ đều là hình cầu $\{ g : \rho(g, 0) < 1/2 \}$. Ánh xạ $g(x) = x^2/100$ nằm trong hai lân cận đầu, vì $g(0) = 0$ và $|g| \le 1/100$ trên $[-1, 1]$. Nó không nằm trong lân cận thứ ba: $g(x) \ge 1$ khi $|x| \ge 10$, nên $\rho(g, 0) = 1$.
:::

::: solution exr:fsp-powers
Theo tôpô hội tụ điểm thì có: $x^n \to 0$ với mỗi $x \in [0, 1)$. Theo tôpô compact-mở cũng có: một tập compact $K \subseteq [0, 1)$ có một điểm lớn nhất $a < 1$, nên $\sup_K x^n = a^n \to 0$, và @thm:fsp-compact-open-metric cho sự hội tụ về $0$. Theo mêtric đều thì không. Giới hạn đều cũng là giới hạn từng điểm, nên nó phải là $0$, nhưng $\sup_{[0, 1)} x^n = 1$ với mọi $n$. Vậy $\rho(f_n, 0) = 1$.
:::

::: solution exr:fsp-homotopy-plane
Đặt $H((\cos s, \sin s), t) = (2 t + \cos s, \sin s)$. Ánh xạ này liên tục, $H_0 = f$ và $H_1 = g$. Mỗi $H_t$ là đường tròn $f$ dời đi theo vectơ $(2 t, 0)$, nên mỗi $H_t$ là đơn ánh.
:::

::: solution exr:fsp-pointwise-product
Cho $f_i \to f$ và $x \in X$. Cho $U$ là một tập mở của $Y$ với $f(x) \in U$. Tập $\{ g : g(x) \in U \}$ là một lân cận mở của $f$, nên theo @def:fil-net-limit nó chứa $f_i$ với mọi $i$ kể từ một chỉ số nào đó. Khi đó $f_i(x) \in U$ với các $i$ này, nên $f_i(x) \to f(x)$.

Ngược lại, cho $f_i(x) \to f(x)$ với mỗi $x$, và cho $W$ là một lân cận của $f$. Nó chứa một tập cơ sở $\{ g : g(x_k) \in U_k \text{ với } k = 1, \dots, m \}$ chứa $f$. Với mỗi $k$ có một chỉ số $i_k$ với $f_i(x_k) \in U_k$ với mọi $i \ge i_k$. Tập chỉ số là tập định hướng, nên có $i_0$ thỏa $i_0 \ge i_k$ với mọi $k$. Với $i \ge i_0$, ánh xạ $f_i$ nằm trong tập cơ sở, nên $f_i \to f$.
:::

::: solution exr:fsp-discrete
Mỗi tập con của $X$ là mở, nên mỗi nghịch ảnh là mở, và mỗi ánh xạ là liên tục. Mỗi điểm của $X$ là một tập mở, nên hữu hạn điểm phủ một tập compact của $X$, và tập đó hữu hạn. Với $K = \{ x_1, \dots, x_k \}$,
$$ V(K, U) = \{ f : f(x_1) \in U \} \cap \dots \cap \{ f : f(x_k) \in U \} , $$
là một giao hữu hạn các tập tiền cơ sở của tôpô tích. Ngược lại, mỗi tập tiền cơ sở $\{ f : f(x) \in U \}$ của tôpô tích là $V(\{ x \}, U)$. Vậy mỗi tiền cơ sở nằm trong tôpô kia, và hai tôpô bằng nhau.
:::

::: solution exr:fsp-convex
Cho $f, g \colon X \to C$ liên tục, và đặt $H(x, t) = (1 - t) f(x) + t g(x)$. Vì $C$ lồi nên $H(x, t) \in C$. Ánh xạ $H$ liên tục, vì tổng và tích của các ánh xạ liên tục là liên tục. Vậy $H$ là một đồng luân từ $f$ đến $g$. Theo phần 1 của @thm:fsp-exponential-law, ánh xạ $t \mapsto H_t$ là một đường đi trong $C(X, C)$ từ $f$ đến $g$. Vậy $C(X, C)$ liên thông đường khi $C$ khác rỗng. Nửa này của @prop:fsp-homotopy-paths không cần điều kiện nào trên $X$, nên kết quả đúng với mọi không gian $X$.
:::

::: solution exr:fsp-lean
Mathlib cho $C(X, Y)$ tôpô compact-mở. Phép lấy giá trị là `continuous_eval`, và hai nửa của luật mũ là `ContinuousMap.curry` và `ContinuousMap.uncurry`.

```lean
import Mathlib

theorem fsp_eval {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] [LocallyCompactSpace X] :
    Continuous (fun p : C(X, Y) × X => p.1 p.2) :=
  continuous_eval

theorem fsp_curry {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]
    (f : C(X × Y, Z)) : ∃ g : C(X, C(Y, Z)), ∀ x y, g x y = f (x, y) :=
  ⟨f.curry, fun _ _ => rfl⟩

theorem fsp_uncurry {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]
    [LocallyCompactSpace Y] (g : C(X, C(Y, Z))) : ∃ f : C(X × Y, Z), ∀ x y, f (x, y) = g x y :=
  ⟨g.uncurry, fun _ _ => rfl⟩

#print axioms fsp_eval
#print axioms fsp_curry
#print axioms fsp_uncurry
```

Ba dòng cuối in ra:

```text
'fsp_eval' depends on axioms: [propext, Classical.choice, Quot.sound]
'fsp_curry' depends on axioms: [propext, Classical.choice, Quot.sound]
'fsp_uncurry' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`LocallyCompactSpace` của Mathlib chỉ đòi mỗi điểm có một cơ sở gồm các lân cận compact, không có điều kiện Hausdorff, nên các phát biểu này tổng quát hơn @thm:fsp-evaluation một chút. Hai ánh xạ `curry` và `uncurry` trùng với $f$ và $g$ theo định nghĩa, nên `rfl` đóng các đẳng thức. Các chứng minh rằng chúng liên tục dùng `Classical.choice` qua các sự kiện tổng quát về tập compact.
:::

::: solution exr:fsp-closure-dense
Cho $h \in \mathbb{R}^{[0, 1]}$, và cho $W$ là một lân cận của $h$. Nó chứa một tập cơ sở cho bởi các điểm $x_1 < \dots < x_k$ và các khoảng mở $U_i \ni h(x_i)$. Gọi $g$ là ánh xạ bằng $h(x_1)$ trên $[0, x_1]$, bằng $h(x_k)$ trên $[x_k, 1]$, và tuyến tính trên mỗi $[x_i, x_{i + 1}]$ với $g(x_i) = h(x_i)$. Khi đó $g$ liên tục và $g(x_i) = h(x_i) \in U_i$, nên $g \in W$. Mỗi lân cận của mỗi điểm đều gặp $C([0, 1], \mathbb{R})$, nên tập này trù mật.
:::

::: solution exr:fsp-eval-rationals
Trước hết, một tập compact $K \subseteq \mathbb{Q}$ có phần trong rỗng. Nếu $K$ chứa $(a, b) \cap \mathbb{Q}$ với $a < b$, lấy một số vô tỉ $r \in (a, b)$ và các số hữu tỉ $q_n \in (a, b)$ với $q_n \to r$. Mỗi dãy con của $(q_n)$ dần về $r$ trong $\mathbb{R}$, nên nó không có giới hạn trong $\mathbb{Q}$. Một không gian mêtric compact là compact dãy, nên điều này vô lý.

Ta cũng ký hiệu ánh xạ không là $0$, và giả sử $\operatorname{ev}$ liên tục tại $(0, 0)$. Khi đó có một lân cận $W$ của ánh xạ không và một tập mở $N \ni 0$ trong $\mathbb{Q}$ với $\operatorname{ev}(W \times N) \subseteq (-1, 1)$. Ta có thể lấy $W = V(K_1, U_1) \cap \dots \cap V(K_m, U_m)$ với $0 \in U_j$ với mọi $j$. Đặt $K = K_1 \cup \dots \cup K_m$, một tập compact. Nó có phần trong rỗng, nên có $q \in N$ không thuộc $K$. Nếu $K$ rỗng, đặt $g = 2$. Nếu không, $K$ đóng, nên $d(q, K) > 0$. Đặt
$$ g(x) = 2 \min \bigl( 1, d(x, K)/d(q, K) \bigr) . $$
Khi đó $g$ liên tục, $g = 0$ trên mỗi $K_j$, nên $g \in W$, và $g(q) = 2$. Vậy $\operatorname{ev}(g, q) \notin (-1, 1)$, mâu thuẫn.
:::

::: solution exr:fsp-metric-r
Viết $p_n(f, g) = \min(\sup_{|x| \le n} |f(x) - g(x)|, 1)$. Mỗi $p_n$ đối xứng và thỏa bất đẳng thức tam giác, nên $D$ cũng vậy, và $D \le 1$. Nếu $D(f, g) = 0$ thì $f = g$ trên mỗi $[-n, n]$, nên $f = g$. Vậy $D$ là một mêtric.

Các tôpô trùng nhau. Cho $0 < \varepsilon < 1$ và $K \subseteq [-n, n]$ compact. Nếu $D(f, g) < 2^{-n} \varepsilon$ thì $p_n(f, g) < \varepsilon$, nên $g \in B_K(f, \varepsilon)$. Vậy mỗi tập $B_K(f, \varepsilon)$ là mở theo $D$, vì mỗi điểm $g$ của nó có một tập $B_K(g, \delta)$ như vậy nằm bên trong. Ngược lại, cho $r > 0$ và lấy $N$ với $2^{-N} < r/2$. Nếu $g \in B_{[-N, N]}(f, r/2)$ thì $p_n(f, g) < r/2$ với $n \le N$, và
$$ D(f, g) < \sum_{n \le N} 2^{-n} \frac{r}{2} + \sum_{n > N} 2^{-n} < \frac{r}{2} + 2^{-N} < r . $$
Vậy mỗi hình cầu theo $D$ là mở theo tôpô hội tụ compact. Theo @thm:fsp-compact-open-metric, đây là tôpô compact-mở.

Cho $(f_k)$ là một dãy Cauchy theo $D$. Đánh giá thứ nhất cho thấy $(f_k)$ là Cauchy đều trên mỗi $[-n, n]$. Theo @prop:nsp-uniformly-cauchy, dãy hội tụ đều trên $[-n, n]$, và các giới hạn trên các khoảng trùng nhau. Vậy $f_k \to f$ đều trên mỗi $[-n, n]$, và $f$ liên tục trên mỗi $(-n, n)$ theo @thm:nsp-uniform-limit. Vậy $f$ liên tục, và $D(f_k, f) \to 0$ theo đánh giá thứ hai.
:::

::: solution exr:fsp-regular
Tập $\{ f : f(K) \subseteq F \}$ đóng với mỗi $K \subseteq X$ và mỗi tập đóng $F$. Phần bù của nó là hợp, theo $x \in K$, của các tập mở $V(\{ x \}, Y \setminus F)$.

Không gian $Y$ chính quy, nên nó là một không gian Hausdorff, và $C(X, Y)$ là một không gian Hausdorff theo @prop:fsp-hausdorff. Vậy nó là một không gian $T_1$, và ta dùng được @prop:sax-regular-nbhd. Cho $f \in W = V(K_1, U_1) \cap \dots \cap V(K_m, U_m)$. Cố định $j$. Mỗi $y \in f(K_j)$ có một tập mở $O_y \ni y$ với $\overline{O_y} \subseteq U_j$. Hữu hạn tập trong số đó phủ tập compact $f(K_j)$; gọi $O_j$ là hợp của chúng. Khi đó $\overline{O_j}$ là hợp các bao đóng của chúng, nên $\overline{O_j} \subseteq U_j$. Bây giờ
$$ f \in V(K_j, O_j) \subseteq \{ g : g(K_j) \subseteq \overline{O_j} \} \subseteq V(K_j, U_j) . $$
Giao theo $j$ của các tập ở giữa là một tập đóng. Nó chứa tập mở $\bigcap_j V(K_j, O_j) \ni f$, và nằm trong $W$. Vậy $C(X, Y)$ chính quy.
:::

::: solution exr:fsp-ascoli-sin
Họ này không đồng liên tục tại $0$. Cho $N$ là một lân cận của $0$, và lấy $y \in N$ với $y > 0$. Với $t = \pi/(2 y)$ ta có $|f_t(y) - f_t(0)| = 1$. Vậy không có $N$ nào thỏa mãn với $\varepsilon = 1/2$. Theo @thm:fsp-ascoli, bao đóng của họ không compact.

Ánh xạ $(t, x) \mapsto \sin(t x)$ liên tục trên $[-1, 1] \times \mathbb{R}$. Theo phần 1 của @thm:fsp-exponential-law, ánh xạ $t \mapsto f_t$ từ $[-1, 1]$ vào $C(\mathbb{R}, \mathbb{R})$ liên tục. Vậy ảnh $\{ f_t : |t| \le 1 \}$ của nó compact theo @thm:tcpt-image.
:::

::: solution exr:fsp-fox-paper
Fox lấy một không gian $X$, một không gian $Y$ và tập $F$ các ánh xạ liên tục $X \to Y$. Một ánh xạ $h \colon X \times T \to Y$ liên tục theo $x$ cho một ánh xạ $h^* \colon T \to F$. Ông tìm một tôpô trên $F$ sao cho $h^*$ liên tục khi và chỉ khi $h$ liên tục, với mọi không gian $T$ [@fox1945]. Với $T = [0, 1]$, $h$ là một đồng luân và $h^*$ là một đường đi trong $F$, nên một tôpô như vậy làm cho đồng luân và đường đi là một. Đó là @prop:fsp-homotopy-paths.

Fox nhận xét rằng tôpô compact-mở có tính chất này khi $X$ compact địa phương. Đó là @thm:fsp-exponential-law với hai thừa số đổi thứ tự. Ông cũng chứng minh rằng khi $X$ là một không gian mêtric khả li, một tôpô như vậy chỉ tồn tại khi $X$ compact địa phương. Vậy nói chung, phần 2 của định lý cần điều kiện của nó trên $Y$.
:::

::: solution exr:fsp-arens-paper
Cho $\tau$ là một tôpô trên $C(X, Y)$ làm cho $\operatorname{ev}$ liên tục. Ta chứng minh rằng mỗi $V(K, U)$ là mở theo $\tau$. Cho $f \in V(K, U)$. Với mỗi $x \in K$, $\operatorname{ev}(f, x) = f(x) \in U$. Do $\operatorname{ev}$ liên tục, có một tập $\tau$-mở $W_x \ni f$ và một tập mở $N_x \ni x$ với $g(y) \in U$ với mọi $g \in W_x$ và $y \in N_x$. Đây là bổ đề ống cho tập compact $\{ f \} \times K$. Hữu hạn tập $N_{x_1}, \dots, N_{x_m}$ phủ $K$. Đặt $W = W_{x_1} \cap \dots \cap W_{x_m}$, một tập $\tau$-mở chứa $f$. Với $g \in W$ và $y \in K$, lấy $i$ với $y \in N_{x_i}$; khi đó $g(y) \in U$. Vậy $W \subseteq V(K, U)$, và $V(K, U)$ là $\tau$-mở.

Vậy $\tau$ mịn hơn tôpô compact-mở, mà không cần điều kiện nào trên $X$. Khi $X$ là không gian Hausdorff compact địa phương, chính tôpô compact-mở làm cho $\operatorname{ev}$ liên tục (@thm:fsp-evaluation). Vậy nó là tôpô thô nhất như vậy [@arens1946].
:::

::: solution exr:fsp-ascoli-paper
Ascoli nghiên cứu một họ đường cong $y = f(x)$ trên một đoạn $[a, b]$ [@ascoli1884]. Điều kiện của ông đòi rằng với mỗi $\varepsilon > 0$ có một số $\delta > 0$ chung với $|f(x) - f(x')| < \varepsilon$ khi $|x - x'| < \delta$, đồng thời cho mọi đường cong của họ. Theo ngôn ngữ của N3, họ đó đồng liên tục đều (@def:asc-uniformly-equicontinuous). Trên đoạn compact, điều này tương đương với tính đồng liên tục tại mỗi điểm (@thm:asc-uniform-equicontinuity), nên theo ngôn ngữ của chương này, họ đó đồng liên tục. Thêm một cận cho các giá trị, định lý Ascoli cho một dãy con hội tụ đều, và Arzelà chứng minh chiều ngược lại [@arzela1895].
:::

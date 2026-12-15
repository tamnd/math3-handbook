---
title: Lời giải
source: content/N3-real-analysis/06-connectedness/solutions.md
source_hash: "a999fb93"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcon-connected
1. Tập đó là $(-\infty, -1) \cup (1, \infty)$. Các tập mở $(-\infty, 0)$ và $(0, \infty)$ tách nó.
2. Các tập mở $(\tfrac34, 2)$ và $(-\infty, \tfrac34)$ tách $\{ 1/n : n \ge 1 \}$: tập thứ nhất chứa $1$ và tập thứ hai chứa các điểm còn lại. Cũng hai tập đó tách tập có thêm $0$, nên tập này cũng không liên thông.
3. Không. Cho $A = \{ 0, 2 \}$, $U = (-1, \tfrac32)$ và $V = (\tfrac12, 3)$. Các tập mở này tách $A$, và chúng giao nhau theo $(\tfrac12, \tfrac32)$, tập này không chứa điểm nào của $A$.
:::

::: answer chk:mcon-intervals
1. Tập $\{ 0 \}$ là một khoảng, nên nó liên thông. Ba tập còn lại không phải là khoảng, nên chúng không liên thông. Chẳng hạn, $(-\infty, 0)$ và $(0, \infty)$ tách $\mathbb{R} \setminus \mathbb{Q}$.
2. Các điểm $a$ và $b$ nằm trong khoảng $I$, nên $[a, b] \subseteq I$, và $a \le s \le b$.
3. Khoảng $[0, 1]$ liên thông theo @thm:mcon-intervals, và $0$ nằm giữa $f(0) = -1$ và $f(1) = 1$.
:::

::: answer chk:mcon-images
1. Parabol là ảnh của $\mathbb{R}$ qua $x \mapsto (x, x^2)$, và trục là ảnh qua $x \mapsto (x, 0)$. Cả hai đều liên thông theo @thm:mcon-image, và chúng có chung điểm $(0, 0)$. Vậy hợp của chúng liên thông theo @prop:mcon-unions.
2. Tập $(0, 1) \cup (1, 2)$ không liên thông: $(-\infty, 1)$ và $(1, \infty)$ tách nó. Tập $(0, 1) \cup [1, 2)$ liên thông. Tập $(0, 1]$ liên thông theo @prop:mcon-closure, và nó có chung điểm $1$ với $[1, 2)$.
3. Ảnh là một tập con liên thông của $\mathbb{R}$, nên là một khoảng. Nếu nó chứa hai số nguyên $m < n$, nó sẽ chứa $m + \tfrac12$, vốn không phải là số nguyên. Vậy ảnh là một điểm.
:::

::: answer chk:mcon-components
1. Tập đó là $\mathbb{R}$ bỏ đi các điểm $k\pi$, $k \in \mathbb{Z}$. Các thành phần liên thông của nó là các khoảng mở $(k\pi, (k+1)\pi)$.
2. Các thành phần liên thông của $\mathbb{Z}$ là các điểm của nó. Các thành phần liên thông của $\mathbb{R} \setminus \mathbb{Z}$ là các khoảng $(k, k + 1)$.
3. Các khoảng trống giữa các điểm kề nhau là $1$, $2$ và $4$, và trên đường thẳng một xích có thể chỉ đi qua các điểm kề nhau. Với $\varepsilon = 1.5$ các lớp là $\{ 0, 1 \}$, $\{ 3 \}$ và $\{ 7 \}$. Với $\varepsilon = 2.5$ các lớp là $\{ 0, 1, 3 \}$ và $\{ 7 \}$. Với $\varepsilon = 5$ chỉ có một lớp.
:::

::: answer chk:mcon-paths
1. Nối mỗi điểm với $(-1, 0)$. Một điểm $(x, y)$ với $y > 0$ được nối bởi một đoạn thẳng mà mọi điểm của nó khác $(-1, 0)$ đều có tọa độ thứ hai dương. Trường hợp $y < 0$ cũng vậy. Một điểm $(x, 0)$ với $x < 0$ được nối bởi một đoạn thẳng của nửa trục âm.
2. Tập $\mathbb{Q}^2$ không liên thông đường. Với một đường đi $\gamma = (x, y)$ trong tập đó, ảnh của $x$ là một khoảng của $\mathbb{R}$ nằm trong $\mathbb{Q}$, nên là một điểm, và điều tương tự đúng với $y$. Vậy mọi đường đi đều là hằng. Tập thứ hai liên thông đường. Mỗi điểm của nó nằm trên một đường thẳng $\{ q \} \times \mathbb{R}$ hoặc $\mathbb{R} \times \{ q \}$ với $q$ hữu tỉ. Một đường thẳng như vậy cắt một trong hai trục, và hai trục cắt nhau tại $(0, 0)$.
3. Tập $\gamma^{-1}(J)$ đóng và khác rỗng, nên nó chứa cận trên đúng $t_0$ của nó.
:::

::: answer chk:mcon-uses
1. Mọi điểm của chữ L khác hai đầu của nó đều là điểm cắt, kể cả điểm góc. Trong chữ E chỉ có điểm nơi nét giữa gặp nét đứng là để lại ba thành phần liên thông.
2. Ánh xạ biến $t \in (-1, 0)$ thành $(0, -t)$ và $t \in [0, 1)$ thành $(t, 0)$ là một phép đồng phôi từ $(-1, 1)$ lên $L$, và $(-1, 1)$ đồng phôi với $(0, 1)$. Vậy $L$ đồng phôi với $(0, 1)$. Mọi điểm của $L$ đều là điểm cắt, trong khi $0$ không phải là điểm cắt của $[0, 1)$. Vậy $L$ không đồng phôi với $[0, 1)$, theo @prop:mcon-cut-points.
3. Cả hai đều không. Ánh xạ $x \mapsto x/2$ của $(0, 1)$ không có điểm bất động, và ánh xạ $x \mapsto x + 1$ của $\mathbb{R}$ cũng không có.
:::

## Bài tập

::: solution exr:mcon-which-connected
1. Không liên thông. Trên hypebol ta có $x^2 = 1 + y^2 \ge 1$, nên $x \ne 0$, và các nửa mặt phẳng $x > 0$ và $x < 0$ tách nó.
2. Liên thông. Hình tròn và đoạn thẳng liên thông theo @sec:mcon-images, và chúng có chung điểm $(1, 0)$.
3. Liên thông. Trục $x$ liên thông, và mỗi đường thẳng $\{ q \} \times \mathbb{R}$ với $q \in \mathbb{Q}$ liên thông và cắt trục đó. Áp dụng phần 2 của @prop:mcon-unions.
4. Liên thông. Tập này là hợp của các góc phần tư đóng $[0, \infty)^2$ và $(-\infty, 0]^2$. Mỗi góc phần tư chứa đoạn thẳng nối hai điểm bất kỳ của nó, nên nó liên thông đường và do đó liên thông. Chúng có chung điểm $(0, 0)$.
5. Không liên thông. Các nửa mặt phẳng $y > 0$ và $y < 0$ tách nó.
:::

::: solution exr:mcon-components-practice
1. Bốn góc phần tư mở. Mỗi góc phần tư $Q$ liên thông, vì nó chứa đoạn thẳng nối hai điểm bất kỳ của nó. Mỗi $Q$ là tập mở, và hợp của ba góc phần tư còn lại cũng vậy, nên $Q$ vừa mở vừa đóng trong tập đó. Một tập liên thông giao $Q$ thì nằm trong $Q$. Vậy các thành phần liên thông là các góc phần tư, và chúng là tập mở.
2. Các đường thẳng $\{ k \} \times \mathbb{R}$. Mỗi đường thẳng liên thông, và là giao của tập đó với dải mở $(k - \tfrac12, k + \tfrac12) \times \mathbb{R}$, nên nó vừa mở vừa đóng trong tập. Các thành phần liên thông là các đường thẳng, và chúng là tập mở.
3. Các điểm đơn lẻ, vì tập đó đếm được (@exr:mcon-countable), hoặc vì một tập con liên thông của nó là một khoảng. Các điểm $1/n$ là điểm cô lập, nên thành phần liên thông của chúng là mở. Thành phần liên thông $\{ 0 \}$ không mở.
4. Tập này mở trong $\mathbb{R}$, nên theo @ex:mcon-open-line các thành phần liên thông của nó là các khoảng mở. Với $x > 0$, điều kiện nói rằng $1/x \in (2k\pi, (2k+1)\pi)$ với một $k \ge 0$ nào đó. Điều này cho $(1/\pi, \infty)$ và các khoảng $\big( 1/((2k+1)\pi), 1/(2k\pi) \big)$ với $k \ge 1$. Với $x < 0$, điều kiện cho các khoảng $\big( -1/((2j-1)\pi), -1/(2j\pi) \big)$ với $j \ge 1$.
:::

::: solution exr:mcon-annulus-path
1. Đường đi $\gamma(t) = \tfrac32 \big( \cos(\pi(1 - t)), \sin(\pi(1 - t)) \big)$ chạy dọc nửa trên của đường tròn bán kính $\tfrac32$.
2. Với $x \in A$, đoạn thẳng từ $x$ đến $\tfrac32 x / \lVert x \rVert$ nằm trên một tia, và các điểm của nó có chuẩn nằm giữa $\lVert x \rVert$ và $\tfrac32$, nên nó nằm trong $A$. Hai điểm của đường tròn bán kính $\tfrac32$ được nối bởi một cung của đường tròn đó. Ba đường đi nối tiếp nhau nối hai điểm bất kỳ của $A$.
3. Khi bỏ đoạn thẳng thứ nhất, $A$ là ảnh của tập $(1, 2) \times (0, 2\pi)$ qua $(r, \theta) \mapsto (r \cos \theta, r \sin \theta)$. Tập đó chứa đoạn thẳng nối hai điểm bất kỳ của nó, nên nó liên thông, và ảnh của nó cũng vậy. Khi bỏ cả hai đoạn thẳng, các nửa mặt phẳng $y > 0$ và $y < 0$ tách tập đó, vì mọi điểm của $A$ trên trục $x$ đều đã bị bỏ đi.
:::

::: solution exr:mcon-closure-interior
1. Các tập $U$ và $V$ không tách $A$, nên $A$ nằm trong một trong hai tập, chẳng hạn $U$. Khi đó $A \cap V = \emptyset$, vì $A \subseteq B$ và không điểm nào của $B$ thuộc cả hai tập. Lấy $b \in B \cap V$. Vì $V$ mở, một hình cầu tâm $b$ nằm trong $V$, và vì $b \in \overline{A}$, hình cầu này giao $A$. Điều này mâu thuẫn với $A \cap V = \emptyset$.
2. Các hình tròn liên thông và có chung điểm $(0, 0)$, nên hợp của chúng liên thông. Điểm $(0, 0)$ không phải là điểm trong: các điểm $(0, y)$ với $y \ne 0$ cách cả hai tâm một khoảng $\sqrt{1 + y^2} > 1$. Vậy phần trong là hợp của hai hình tròn mở, hai hình tròn này rời nhau và mở, và chúng tách phần trong đó.
3. Khoảng $[0, 1]$ liên thông, còn biên $\{ 0, 1 \}$ của nó thì không.
4. Một tập con liên thông của $\mathbb{R}$ là một khoảng. Phần trong của một khoảng có các đầu mút $a < b$ là $(a, b)$, với quy ước cho các đầu mút vô hạn, và phần trong của một điểm là rỗng. Cả hai đều liên thông.
:::

::: solution exr:mcon-countable
1. Hàm $f$ liên tục, nên $f(X)$ liên thông theo @thm:mcon-image, và nó là một khoảng theo @thm:mcon-intervals. Nó chứa $f(p) = 0$ và $f(q) = d(p, q)$, nên nó chứa $[0, d(p, q)]$.
2. Một tập đếm được có ảnh đếm được, còn $[0, d(p, q)]$ không đếm được.
3. Một thành phần liên thông có hai điểm sẽ là một không gian liên thông đếm được có hai điểm.
:::

::: solution exr:mcon-sphere
1. Ánh xạ này liên tục, và nó giữ nguyên mọi điểm của $S$, nên nó ánh xạ $\mathbb{R}^n \setminus \{ 0 \}$ lên $S$. Với $n \ge 2$, không gian $\mathbb{R}^n \setminus \{ 0 \}$ liên thông theo @ex:mcon-line-plane, nên $S$ liên thông theo @thm:mcon-image.
2. Trên $S \setminus \{ N \}$ ta có $x_n < 1$, nên $\sigma$ liên tục. Gọi $\tau(u)$ là ánh xạ đã cho. Một phép tính ngắn cho $\lVert \tau(u) \rVert = 1$, và tọa độ cuối của $\tau(u)$ nhỏ hơn $1$. Khi đó $\sigma(\tau(u)) = u$, vì $1 - (\lVert u \rVert^2 - 1)/(\lVert u \rVert^2 + 1) = 2/(\lVert u \rVert^2 + 1)$. Ngược lại, với $x \in S \setminus \{ N \}$ và $u = \sigma(x)$, hệ thức $\sum_{i < n} x_i^2 = 1 - x_n^2$ cho $\lVert u \rVert^2 + 1 = 2/(1 - x_n)$. Từ đó $\tau(u) = x$. Cả hai ánh xạ đều liên tục.
3. Một ánh xạ trực giao của $\mathbb{R}^n$ biến $p$ thành $N$ thì ánh xạ $S$ lên $S$ và là một phép đẳng cự. Vậy $S \setminus \{ p \}$ đồng phôi với $S \setminus \{ N \}$ và với $\mathbb{R}^{n-1}$, vốn liên thông. Do đó $S$ không có điểm cắt. Với $n \ge 3$, không gian $\mathbb{R}^{n-1}$ không có điểm cắt theo @ex:mcon-line-plane, trong khi mọi điểm của $\mathbb{R}$ đều là điểm cắt.
:::

::: solution exr:mcon-product
1. Ánh xạ $x \mapsto (x, y)$ là một phép đẳng cự từ $X$ lên $X \times \{ y \}$, vì $d_1((x, y), (x', y)) = d(x, x')$. Vậy $X \times \{ y \}$ liên thông theo @thm:mcon-image, và điều tương tự đúng với $\{ x \} \times Y$.
2. Hai phần của $T_x$ liên thông và có chung điểm $(x, y_0)$, nên $T_x$ liên thông. Nếu $X$ hoặc $Y$ rỗng thì không có gì phải chứng minh. Nếu không, cố định $x_0 \in X$. Mỗi $T_x$ chứa $(x_0, y_0)$, và $(x, y) \in T_x$. Vậy $X \times Y$ là hợp của các tập liên thông có một điểm chung.
3. Ánh xạ $(x, y) \mapsto x$ là một ánh xạ Lipschitz với hằng số $1$, và nó ánh xạ $X \times Y$ lên $X$ khi $Y$ khác rỗng. Vậy $X$ liên thông, và tương tự, $Y$ cũng liên thông.
4. Theo phần 2 và quy nạp, $\mathbb{R}^n = \mathbb{R}^{n-1} \times \mathbb{R}$ liên thông với mêtric tích $d_1$. Vì $d_2 \le d_1 \le \sqrt{n}\, d_2$, ánh xạ đồng nhất là một phép đồng phôi giữa hai mêtric, và tính liên thông là một tính chất tô pô.
:::

::: solution exr:mcon-discrete-values
1. Với mỗi giá trị $c$, tập $f^{-1}(\{ c \})$ chứa một hình cầu tâm tại mỗi điểm của nó, nên nó mở. Phần bù của nó là hợp của các tập $f^{-1}(\{ c' \})$ với $c' \ne c$, nên nó cũng mở. Với $c = f(x_0)$ tập này khác rỗng, nên nó là $X$ theo @prop:mcon-two-values.
2. Hàm $h = f/g$ liên tục và $h^2 = 1$, nên nó nhận giá trị trong $\{ -1, 1 \}$. Một ánh xạ liên tục từ $X$ vào một tập hai điểm là hằng, theo @prop:mcon-two-values. Vậy $h = 1$ hoặc $h = -1$.
3. Lấy $f(x) = x$ và $g(x) = \lvert x \rvert$.
:::

::: solution exr:mcon-lean
Trong phát biểu thứ hai, $a$ và $b$ là các điểm của không gian, và khẳng định nói rằng mọi giá trị nằm giữa $f(a)$ và $f(b)$ đều là một giá trị của $f$.

```lean
example (a b : ℝ) (f : ℝ → ℝ) (hf : Continuous f) :
    IsPreconnected (f '' Set.Icc a b) :=
  isPreconnected_Icc.image f hf.continuousOn

example {X : Type*} [TopologicalSpace X] [PreconnectedSpace X] (a b : X) {f : X → ℝ}
    (hf : Continuous f) : Set.Icc (f a) (f b) ⊆ Set.range f :=
  intermediate_value_univ a b hf

example {X : Type*} [TopologicalSpace X] {s : Set X} (h : IsPathConnected s) :
    IsConnected s :=
  h.isConnected
```
:::

::: solution exr:mcon-comb
1. Đế và mỗi răng là các đoạn thẳng, nên chúng liên thông đường. Một điểm của một răng được nối với đế dọc theo răng đó, nên hai điểm bất kỳ của $K$ được nối bởi một đường đi xuống theo một răng, dọc theo đế rồi đi lên theo một răng khác. Điểm $(0, 1)$ là giới hạn của các điểm $(1/n, 1)$ của $K$, nên $K \subseteq C \subseteq \overline{K}$, và $C$ liên thông theo @prop:mcon-closure.
2. Tập $T$ là nghịch ảnh của tập đóng $\{ (0, 1) \}$ qua ánh xạ liên tục $\gamma$.
3. Các điểm của $C$ trong hình cầu $B$ bán kính $\tfrac12$ tâm $(0, 1)$ là $(0, 1)$ và các điểm $(1/n, y)$ với $y > \tfrac12$, vì đế cách tâm một khoảng ít nhất là $1$. Vậy trên khoảng $(t_0 - \delta, t_0 + \delta) \cap [0, 1]$, tọa độ thứ nhất của $\gamma$ nhận giá trị trong $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$. Tập này đếm được, nên nó hoàn toàn không liên thông theo @exr:mcon-countable. Theo @prop:mcon-constant, tọa độ thứ nhất là hằng ở đó, và bằng $0$. Điểm duy nhất của $C \cap B$ có tọa độ thứ nhất bằng $0$ là $(0, 1)$. Vậy $\gamma(t) = (0, 1)$ ở gần $t_0$, và $T$ mở trong $[0, 1]$.
4. Tập $T$ chứa $0$, và nó vừa mở vừa đóng trong không gian liên thông $[0, 1]$. Vậy $T = [0, 1]$, và $\gamma$ là hằng. Không có đường đi nào nối $(0, 1)$ với một điểm khác của $C$.
:::

::: solution exr:mcon-injections
1. Cho $f \colon S \to \mathbb{R}$ là một đơn ánh liên tục. Đường tròn là compact, nên $f$ là một phép đồng phôi lên $f(S)$ theo @thm:mcont-compact-bijection. Tập $f(S)$ compact và liên thông, nên nó là một khoảng $[m, M]$, và $m < M$ vì $f$ là đơn ánh. Điều này mâu thuẫn với @ex:mcon-intervals-circle.
2. Một đơn ánh liên tục từ $\mathbb{R}^2$ vào $\mathbb{R}$ khi thu hẹp lên đường tròn sẽ cho một đơn ánh liên tục từ đường tròn.
3. Các điểm $x(t)$ và $y(t)$ nằm trong $I$, và $x(t) < y(t)$ với mọi $t \in [0, 1]$, vì $p < q$ và $r < s$. Hàm $h(t) = f(y(t)) - f(x(t))$ liên tục, với $h(0) = f(q) - f(p) < 0$ và $h(1) = f(s) - f(r) > 0$. Theo @cor:mcon-ivt có một $t$ với $h(t) = 0$, nên $f$ nhận cùng một giá trị tại hai điểm khác nhau $x(t)$ và $y(t)$. Điều này mâu thuẫn với tính đơn ánh.
:::

::: solution exr:mcon-letters
1. Mỗi chữ cái này được vẽ bằng một nét bút không tự giao. Vậy nó là ảnh của $[0, 1]$ qua một đơn ánh liên tục, ghép từ các đoạn thẳng và các cung nối tiếp nhau nhờ @exr:mcont-pasting. Theo @thm:mcont-compact-bijection, nó đồng phôi với $[0, 1]$.
2. Mỗi chữ E, F, T và Y là hợp của ba cung chỉ gặp nhau tại một đầu chung, là điểm nơi nét giữa hoặc các nhánh gặp nhau. Trong chữ E, các cung là nét giữa, nửa trên của nét đứng cùng với nét trên cùng, và nửa dưới cùng với nét dưới cùng. Hãy biến mỗi cung của một chữ lên một cung của chữ kia bằng một phép đồng phôi giữ nguyên đầu chung. Ánh xạ ghép lại là một song ánh liên tục giữa các tập compact, nên nó là một phép đồng phôi. Bỏ đi đầu chung của T thì còn lại ba thành phần liên thông, và không điểm nào của $[0, 1]$ làm được như vậy, nên T không đồng phôi với các chữ cái của phần 1.
3. Cả hai chữ đều là hợp của bốn cung chỉ gặp nhau tại một đầu chung, và lập luận của phần 2 áp dụng được.
4. Cả D và O đều là các đường cong đóng không tự giao, nên mỗi chữ là ảnh của đường tròn qua một đơn ánh liên tục, và cả hai đều đồng phôi với đường tròn. Chữ H có hai điểm mà khi bỏ đi thì còn lại ba thành phần liên thông. Các chữ cái của phần 2 có một điểm như vậy, các chữ cái của phần 1, 3 và 4 không có điểm nào, nên @prop:mcon-cut-points loại trừ từng chữ đó.
:::

::: solution exr:mcon-countable-complement
1. Nếu $a$ nằm trên đoạn thẳng từ $x$ đến $z$, thì $a \ne x$, và $z$ nằm trên đường thẳng qua $x$ và $a$. Đường thẳng này không phải là $L$, vì $x \notin L$, nên nó cắt $L$ tại nhiều nhất một điểm. Điều tương tự đúng với đoạn thẳng từ $z$ đến $y$. Vậy có nhiều nhất hai điểm $z$ là xấu đối với $a$.
2. Đường thẳng $L$ không đếm được, và chỉ có đếm được điểm của nó là xấu đối với một $a \in A$ nào đó. Với mọi $z$ khác, đường đi $P_z$ tránh $A$ và nối $x$ với $y$ trong $\mathbb{R}^2 \setminus A$.
3. Tập $\mathbb{Q}^2$ đếm được, nên phần 2 áp dụng được, và @thm:mcon-path-connected cho tính liên thông. Một tập con liên thông của $\mathbb{R} \setminus \mathbb{Q}$ có hai điểm sẽ là một khoảng có độ dài dương, và nó sẽ chứa các số hữu tỉ.
:::

::: solution exr:mcon-epsilon-chains
1. Các tập $U$ và $V$ đóng trong $K$, vì chúng là phần bù của nhau, nên chúng compact theo @prop:cpt-closed-subset. Theo phần 3 của @cor:mcont-nearest-point, có một $r > 0$ với $d(u, v) \ge r$ với mọi $u \in U$ và $v \in V$. Lấy một $r$-xích từ một điểm của $U$ đến một điểm của $V$. Có một bước đi từ một điểm của $U$ đến một điểm của $V$, và độ dài của bước đó nhỏ hơn $r$, điều này không thể xảy ra.
2. Một chiều là phần 1, và chiều kia là @prop:mcon-epsilon-chain.
3. Với các số hữu tỉ $x < y$ và một số nguyên $m > (y - x)/\varepsilon$, các điểm $x + k(y - x)/m$, $k = 0, \dots, m$, là hữu tỉ và tạo thành một ε-xích. Nhưng $\mathbb{Q} \cap [0, 1]$ không liên thông.
4. Tập Cantor nằm trong $[0, \tfrac13] \cup [\tfrac23, 1]$. Một xích từ $0$ đến $1$ có một bước đi từ một điểm không lớn hơn $\tfrac13$ đến một điểm không nhỏ hơn $\tfrac23$. Độ dài của bước đó ít nhất là $\tfrac13$, nên xích đó không phải là một $\tfrac13$-xích.
:::

::: solution exr:mcon-sierpinski
1. Giả sử chỉ có $F_1, \dots, F_m$ khác rỗng, với $m \ge 2$. Khi đó $F_1$ đóng, và phần bù $F_2 \cup \dots \cup F_m$ của nó cũng đóng. Vậy $F_1$ vừa mở vừa đóng trong $[0, 1]$, nó khác rỗng, và nó không phải là toàn bộ $[0, 1]$. Điều này mâu thuẫn với @thm:mcon-intervals.
2. Nếu $F_k$ không giao $[a, b]$, lấy $a' = a$ và $b' = b$. Nếu không, $a$ hoặc $b$ không thuộc $F_k$, vì chúng nằm trong hai tập khác nhau; do tính đối xứng, giả sử $a \notin F_k$. Tập $F_k \cap [a, b]$ đóng, bị chặn và khác rỗng, nên nó có một điểm nhỏ nhất $c$, và $c > a$. Giả sử $a \in F_i$, với $i \ne k$. Tập $F_i \cap [a, c]$ có một điểm lớn nhất $a'$, và $a' < c$ vì $c \in F_k$. Lấy một $b' \in (a', c)$ bất kỳ, và giả sử $b' \in F_m$. Khi đó $m \ne i$, vì $a'$ là điểm lớn nhất của $F_i$ trong $[a, c]$. Khoảng $[a', b']$ nằm trong $[a, c)$, nên nó không giao $F_k$.
3. Lấy $a_0 < b_0$ trong hai tập khác nhau, và đặt $J_0 = [a_0, b_0]$. Phần 2 với $k = 1, 2, \dots$ cho các khoảng đóng lồng nhau $J_k$ với $J_k \cap F_k = \emptyset$. Theo @prop:reals-nested-intervals, có một điểm $x$ nằm trong mọi $J_k$. Khi đó $x$ không thuộc $F_k$ nào, nhưng $x \in [0, 1]$.
4. Phần 2 và 3 chỉ dùng một khoảng $[a, b]$ có hai đầu mút trong hai tập khác nhau, nên cùng chứng minh đó có hiệu lực cho $\mathbb{R}$. Không gian $\mathbb{Q}$ là hợp của đếm được các tập đóng $\{ q \}$, $q \in \mathbb{Q}$, nên kết quả sai ở đó. Trong chứng minh, điểm chung của các khoảng lồng nhau không nhất thiết hữu tỉ.
:::

::: solution exr:mcon-epsilon-components-compute
1. Gói `examples/N3/components` làm việc này. Các bài kiểm thử của gói kiểm tra các kết quả đếm $2^j$ với $j = 0, \dots, 9$, với $\varepsilon$ hơi nhỏ hơn $3^{-j}$ và hơi lớn hơn $3^{-(j+1)}$. Chúng cũng kiểm tra rằng chương trình union-find khớp với kết quả đếm các khoảng trống lớn trên $300$ điểm ngẫu nhiên của đường thẳng.
2. Các điểm kề nhau trên một đường tròn cách nhau $2 \sin(\pi/100) \approx 0.063$, và hai đường tròn cách nhau $1$, tại các điểm $(1, 0)$ và $(2, 0)$. Với $\varepsilon = 0.5$, mỗi đường tròn là một ε-thành phần, và không bước nào nối hai đường tròn, nên có $2$ ε-thành phần. Với $\varepsilon = 1.5$, bước từ $(1, 0)$ đến $(2, 0)$ nối chúng, và chỉ có $1$. Các bài kiểm thử kiểm tra cả hai kết quả đếm.
3. Giá trị $\varepsilon$ nhỏ nhất là độ dài cạnh dài nhất của một cây ngắn nhất đi qua mọi điểm. Để tìm nó, ta sắp xếp các cặp điểm theo khoảng cách và hợp các lớp theo thứ tự này cho đến khi chỉ còn một lớp. Với ba mẫu ngẫu nhiên cho mỗi cỡ, chương trình tìm được các giá trị từ $0.13$ đến $0.21$ với $n = 100$, từ $0.050$ đến $0.061$ với $n = 1000$, và từ $0.018$ đến $0.023$ với $n = 10000$. Khoảng cách điển hình giữa $n$ điểm trong hình vuông đơn vị là $1/\sqrt{n}$, và khoảng trống lớn nhất co lại chậm hơn một chút. Các giá trị này gần với $\sqrt{\log n / (\pi n)}$, tức là $0.12$, $0.047$ và $0.017$.
:::

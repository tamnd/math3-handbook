---
title: "Một điểm bất động nhờ một ước lượng"
source: content/N11-elliptic-equations/11-quasilinear-equations/03-eql-leray-schauder.md
source_hash: "ec67245c"
translator: agent
reviewed_by: ""
---

## Từ một cận đến một nghiệm

Để giải $Qu = 0$, ta đóng băng các hệ số. Lấy một hàm $v$ và giải bài toán *tuyến tính*
$$ - \sum_{i,j} a_{ij}(\nabla v) \, \partial_{ij} u = 0 \ \text{ trong } U , \qquad u = g \ \text{ trên } \partial U . $$ {#eq:eql-frozen-problem}
Gọi nghiệm này là $Tv$. Một nghiệm của bài toán của chúng ta là một điểm bất động $u = Tu$. Định lý Schauder (@thm:fred-schauder-fixed-point) cần một tập lồi, đóng và bị chặn mà $T$ đưa vào chính nó. Khó tìm được một tập như thế: nếu $v$ dốc thì tính eliptic của bài toán tuyến tính yếu, và $Tv$ có thể dốc hơn $v$. Định lý sau đòi hỏi ít hơn nhiều.

::: theorem thm:eql-leray-schauder (Định lý Leray-Schauder)
Giả sử $X$ là một không gian Banach, và $T \colon X \to X$ là một ánh xạ liên tục sao cho $T(D)$ là compact tương đối với mỗi tập bị chặn $D$. Giả sử có một số $M$ với
$$ x \in X , \ t \in [0, 1] , \ x = t \, T(x) \quad \Longrightarrow \quad \lVert x \rVert \le M . $$ {#eq:eql-a-priori}
Khi đó $T$ có một điểm bất động.
:::

Đây là **định lý Leray-Schauder**. Nói bằng lời: nếu mọi nghiệm có thể có của mọi bài toán $x = tT(x)$ nằm trong cùng một hình cầu, thì có một nghiệm với $t = 1$. Cận này chỉ cần cho các nghiệm, không cần cho các phần tử $x$ khác. @fig:eql-homotopy có hai ví dụ trên đường thẳng.

::: proof
Đặt $R = M + 1$ và $D = \{ x \in X : \lVert x \rVert \le R \}$. Ánh xạ $\rho(y) = y$ với $\lVert y \rVert \le R$ và $\rho(y) = \frac{R}{\lVert y \rVert} \, y$ với $\lVert y \rVert > R$ là liên tục từ $X$ vào $D$. Đặt $T^* = \rho \circ T$. Ánh xạ này liên tục và đưa $D$ vào chính nó. Tập $T^*(D)$ là một tập con của $\rho \big( \overline{T(D)} \big)$, và tập sau là compact vì nó là ảnh liên tục của một tập compact. Vậy theo @thm:fred-schauder-fixed-point có $x \in D$ với $x = T^*(x)$.

Nếu $\lVert T(x) \rVert \le R$ thì $x = T(x)$, và ta có điều phải chứng minh. Nếu $\lVert T(x) \rVert > R$ thì $x = t \, T(x)$ với $t = \frac{R}{\lVert T(x) \rVert} < 1$, và $\lVert x \rVert = R > M$. Điều này mâu thuẫn với @eq:eql-a-priori.
:::

::: figure fig:eql-homotopy {fig=n11-eql-homotopy width=0.95}
Các nghiệm của $x = t \, T(x)$ trên đường thẳng, với $t$ trên trục ngang. (a) $T(x) = 2 \cos x$. Mọi nghiệm nằm trong dải $|x| \le 2$, và đường cong xuất phát từ $(0, 0)$ đi tới $t = 1$. (b) $T(x) = x + 1$. Các nghiệm $x = \frac{t}{1 - t}$ không có cận chung, và không có nghiệm nào với $t = 1$.
:::

Tham số $t$ nối bài toán $x = 0$, mà ta giải được, với bài toán mà ta muốn giải. Phương pháp liên tục trong @thm:esc-continuity làm điều tương tự cho các bài toán tuyến tính. Ở đó, bước từ $t$ đến $t + \varepsilon$ dựa vào việc các toán tử có nghịch đảo. Ở đây ta không cần nghịch đảo nào, và có thể có nhiều nghiệm với cùng một $t$. Điều ta cần là tính compact, và các phương trình eliptic có tính chất này: nghiệm có nhiều đạo hàm hơn dữ liệu.

## Bài toán Dirichlet

::: theorem thm:eql-reduction (Chỉ cần một cận của gradient)
Giả sử $U$ trơn, $Q$ như trong @def:eql-quasilinear, và $g \in C^\infty(\bar U)$. Giả sử có $\gamma \in (0, 1)$ và $M$ sao cho với mỗi $t \in [0, 1]$ và mỗi $u \in C^2(\bar U)$
$$ Qu = 0 \ \text{ trong } U , \quad u = tg \ \text{ trên } \partial U \quad \Longrightarrow \quad \lVert u \rVert_{C^{1,\gamma}(\bar U)} \le M . $$ {#eq:eql-gradient-bound}
Khi đó bài toán $Qu = 0$ trong $U$, $u = g$ trên $\partial U$ có đúng một nghiệm $u \in C^2(U) \cap C(\bar U)$, và $u \in C^\infty(\bar U)$.
:::

::: proof
*Kế hoạch.* Ta áp dụng @thm:eql-leray-schauder trong $X = C^{1,\gamma}(\bar U)$ cho ánh xạ $T$ của bài toán tuyến tính @eq:eql-frozen-problem.

*Ánh xạ $T$.* Lấy $v \in X$ với $\lVert v \rVert_X \le R$. Các giá trị của $\nabla v$ nằm trong hình cầu $|p| \le R$. Ở đó các hàm $a_{ij}$ liên tục Lipschitz, và giá trị riêng nhỏ nhất của $(a_{ij}(p))$ có một cận dưới dương. Vậy các hệ số $a_{ij}(\nabla v)$ thuộc $C^{0,\gamma}(\bar U)$, và các cận $a_0$ và $\Lambda$ của chúng chỉ phụ thuộc vào $R$. Theo @thm:esc-solvability có đúng một nghiệm $u = Tv \in C^{2,\gamma}(\bar U)$, và $\lVert u \rVert_{C^{2,\gamma}} \le C(R) \, \lVert g \rVert_{C^{2,\gamma}}$.

*Tính compact.* Vậy $T$ đưa hình cầu bán kính $R$ trong $X$ vào một tập bị chặn của $C^{2,\gamma}(\bar U)$. Theo @prop:esc-compact, mỗi dãy trong tập này có một dãy con hội tụ trong $C^2(\bar U)$. Hội tụ trong $C^2(\bar U)$ kéo theo hội tụ trong $W^{2,p}(U)$ với mỗi $p$, và do đó hội tụ trong $X$ theo @thm:esm-embedding với $p \ge \frac{n}{1 - \gamma}$, $p > n$. Vậy tập này là compact tương đối trong $X$.

*Tính liên tục.* Giả sử $v_j \to v$ trong $X$ và đặt $u_j = T v_j$. Một dãy con của $u_j$ hội tụ trong $C^2(\bar U)$ và trong $X$ tới một hàm $u$. Theo @prop:esc-rules, $u \in C^{2,\gamma}(\bar U)$. Lấy giới hạn, ta thấy $u$ là nghiệm của @eq:eql-frozen-problem ứng với $v$. Nghiệm là duy nhất, nên $u = Tv$. Vì mỗi dãy con của $u_j$ lại có một dãy con với giới hạn này, ta được $T v_j \to T v$ trong $X$.

*Cận.* Giả sử $u = t \, Tu$ với $t \in [0, 1]$. Khi đó $u \in C^{2,\gamma}(\bar U)$, $- \sum a_{ij}(\nabla u) \, \partial_{ij} u = 0$ và $u = tg$ trên $\partial U$. Điều này có nghĩa là $Qu = 0$. Theo @eq:eql-gradient-bound, $\lVert u \rVert_X \le M$. Vậy $T$ có một điểm bất động $u$, và $u$ là một nghiệm trong $C^{2,\gamma}(\bar U)$. Theo @cor:eql-unique, đó là nghiệm duy nhất.

*Tính trơn.* Giả sử $k \ge 1$ và $u \in C^{k+1,\gamma}(\bar U)$. Với $k = 1$ ta đã biết điều này. Khi đó các hệ số $a_{ij}(\nabla u)$ thuộc $C^{k,\gamma}(\bar U)$. Theo phần 2 của @thm:esc-higher, $u \in C^{k+2,\gamma}(\bar U)$. Vậy $u \in C^\infty(\bar U)$ theo quy nạp.
:::

Bài toán với $tg$ thay cho $g$ cũng thuộc cùng loại. Vậy một ước lượng tiên nghiệm chỉ phụ thuộc vào độ lớn của $g$ đúng cùng lúc với mọi $t$.

::: example ex:eql-one-step (Một bước với một sợi dây gần phẳng)
Gọi $U$ là đĩa đơn vị và đặt $g = \varepsilon (x^2 - y^2)$ với $\varepsilon$ nhỏ. Với phương trình mặt cực tiểu ở dạng @eq:eql-lagrange, ta tính $u = Tg$, tức là bước đầu tiên xuất phát từ $v = g$. Với $g_x = 2 \varepsilon x$ và $g_y = -2 \varepsilon y$, bài toán tuyến tính là
$$ \Delta u + 4 \varepsilon^2 \big( y^2 u_{xx} + 2xy \, u_{xy} + x^2 u_{yy} \big) = 0 \ \text{ trong } U , \qquad u = g \ \text{ trên } \partial U . $$
Đặt $u = g + \varepsilon^3 \psi$. Từ các số hạng cấp $\varepsilon^3$, ta được $\Delta \psi = 8 (x^2 - y^2)$ với $\psi = 0$ trên đường tròn. Với một đa thức điều hòa thuần nhất $q$ bậc $2$ trong mặt phẳng, $\Delta (|x|^2 q) = 4q + 8q = 12q$. Vậy $\psi = - \frac23 (1 - |x|^2)(x^2 - y^2)$, và
$$ Tg = g \, \Big( 1 - \tfrac23 \varepsilon^2 \, (1 - |x|^2) \Big) + O(\varepsilon^5) . $$ {#eq:eql-one-step}
Ở giữa, màng phẳng hơn hàm điều hòa một chút. Với $\varepsilon = 0.1$, thay đổi không vượt quá $0.17$ phần trăm của $\varepsilon$.
:::

::: check chk:eql-leray-schauder
1. Điều kiện nào của @thm:eql-leray-schauder không đúng với $T(x) = x + 1$ trên $\mathbb{R}$?
2. Giả sử $T$ như trong định lý và $T(X)$ bị chặn. Vì sao luôn có một điểm bất động?
3. Vì sao chứng minh lấy $R = M + 1$ mà không lấy $R = M$?
4. Chứng minh của @thm:eql-reduction dùng tính trơn của $U$ ở đâu?
:::

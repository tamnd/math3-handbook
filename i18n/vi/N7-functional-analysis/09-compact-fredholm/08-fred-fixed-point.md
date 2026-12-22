---
title: Định lý điểm bất động Schauder
source: content/N7-functional-analysis/09-compact-fredholm/08-fred-fixed-point.md
source_hash: "8d51ed3a"
translator: agent
reviewed_by: ""
---

Tính compact cũng giúp giải các phương trình không tuyến tính. N3 đã phát biểu định lý Brouwer: mỗi ánh xạ liên tục từ hình cầu đơn vị đóng của $\mathbb{R}^n$ vào chính nó có một điểm bất động (@thm:cmap-brouwer). Năm 1930, Schauder chứng minh điều tương tự cho các tập lồi compact của không gian Banach [@schauder1930]. Chứng minh xấp xỉ ánh xạ bằng các ánh xạ trên các tập hữu hạn chiều. Trong mục này các vô hướng là số thực. Một không gian định chuẩn phức cũng là một không gian định chuẩn thực, nên điều này không làm mất tính tổng quát.

::: lemma lem:fred-brouwer-convex (Định lý Brouwer cho tập lồi compact) {lean="none: Mathlib has no fixed point theorem of Brouwer"}
Cho $E$ là một không gian định chuẩn thực hữu hạn chiều, và cho $C \subseteq E$ khác rỗng, compact và lồi. Khi đó mỗi ánh xạ liên tục $f \colon C \to C$ có một điểm bất động.
:::

::: proof
Một cơ sở của $E$ cho một song ánh tuyến tính từ $E$ lên $\mathbb{R}^n$. Song ánh này là một phép đồng phôi theo @cor:nsp-finite-dim, nên ta có thể lấy $E = \mathbb{R}^n$ với chuẩn Euclid. Khi đó $C$ nằm trong một hình cầu đóng $\bar B$, và định lý Brouwer đúng với $\bar B$, vì $\bar B$ đồng phôi với hình cầu đơn vị. Với $x \in \bar B$, cho $r(x)$ là điểm của $C$ gần $x$ nhất (@thm:lsp-projection). Với $x, x' \in \bar B$, phần 2 của định lý đó cho $\langle x - r(x), r(x') - r(x) \rangle \le 0$ và $\langle x' - r(x'), r(x) - r(x') \rangle \le 0$. Cộng hai bất đẳng thức lại,
$$ \lVert r(x) - r(x') \rVert^2 \le \langle x - x', r(x) - r(x') \rangle \le \lVert x - x' \rVert \, \lVert r(x) - r(x') \rVert . $$
Vậy $r$ liên tục, và $f \circ r$ ánh xạ liên tục $\bar B$ vào $C \subseteq \bar B$. Nó có một điểm bất động $x$. Khi đó $x \in C$, nên $r(x) = x$, và $f(x) = x$.
:::

@fig:fred-schauder vẽ một ánh xạ từ một tập lồi vào chính nó cùng điểm bất động của nó, và phép xấp xỉ hữu hạn chiều trong chứng minh tiếp theo.

::: figure fig:fred-schauder {fig=n7-fred-schauder width=0.95}
Trái: một ánh xạ liên tục $f$ từ một hình tròn đóng vào chính nó, vẽ bằng các mũi tên từ các điểm $p$ tới $f(p)$, cùng điểm bất động của nó. Phải: phép xấp xỉ trong chứng minh của @thm:fred-schauder-fixed-point. Các điểm $x_i$ tạo thành một $\varepsilon$-lưới của tập, và $P_\varepsilon(x)$ là một trung bình của các $x_i$ nằm trong khoảng cách $\varepsilon$ tới $x$, nên nó nằm trong bao lồi của chúng.
:::

::: theorem thm:fred-schauder-fixed-point (Định lý điểm bất động Schauder) {lean="none: the proof needs the fixed point theorem of Brouwer, which Mathlib does not have"}
1. Cho $C$ là một tập con lồi compact khác rỗng của một không gian định chuẩn $X$. Mỗi ánh xạ liên tục $f \colon C \to C$ có một điểm bất động.
2. Cho $D$ là một tập con lồi đóng bị chặn khác rỗng của một không gian Banach $X$, và cho $f \colon D \to D$ liên tục với $f(D)$ compact tương đối. Khi đó $f$ có một điểm bất động.
:::

Đây là **định lý điểm bất động Schauder**.

::: proof
1. Cho $\varepsilon > 0$. Vì $C$ compact, nó có các điểm $x_1, \dots, x_m \in C$ sao cho với mỗi $x \in C$ có một $i$ với $\lVert x - x_i \rVert < \varepsilon$. Đặt $\mu_i(x) = \max(0, \varepsilon - \lVert x - x_i \rVert)$. Mỗi $\mu_i$ liên tục, và $\sum_i \mu_i(x) > 0$ với $x \in C$. Cho
$$ P_\varepsilon(x) = \frac{\sum_i \mu_i(x) \, x_i}{\sum_i \mu_i(x)} . $$
Ánh xạ $P_\varepsilon$ liên tục trên $C$, với giá trị trong bao lồi $C_\varepsilon$ của $x_1, \dots, x_m$. Tập $C_\varepsilon$ nằm trong $C$, và nó compact vì là ảnh của đơn hình chuẩn của $\mathbb{R}^m$ qua một ánh xạ liên tục. Ngoài ra $\lVert P_\varepsilon(x) - x \rVert < \varepsilon$, vì $P_\varepsilon(x)$ là một tổ hợp lồi của các điểm $x_i$ với $\lVert x_i - x \rVert < \varepsilon$. Theo @lem:fred-brouwer-convex trong không gian sinh bởi các $x_i$, ánh xạ $P_\varepsilon \circ f$ từ $C_\varepsilon$ vào chính nó có một điểm bất động $x_\varepsilon$. Khi đó $\lVert f(x_\varepsilon) - x_\varepsilon \rVert = \lVert f(x_\varepsilon) - P_\varepsilon(f(x_\varepsilon)) \rVert < \varepsilon$. Lấy $\varepsilon = 1/k$. Một dãy con của các $x_{1/k}$ hội tụ tới một $x \in C$ nào đó, và $f(x) = x$ do tính liên tục.
2. Cho $C_0$ là bao đóng của bao lồi của $f(D)$. Vì $D$ đóng và lồi, $C_0 \subseteq D$, và $f(C_0) \subseteq f(D) \subseteq C_0$. Tập $f(D)$ hoàn toàn bị chặn. Cho $N$ là một $\varepsilon$-lưới hữu hạn của nó. Bao lồi của $N$ compact, như trong phần 1, nên nó có một $\varepsilon$-lưới hữu hạn. Mỗi tổ hợp lồi $\sum_j t_j s_j$ của các điểm của $f(D)$ nằm trong khoảng cách $\varepsilon$ tới $\sum_j t_j n_j$, trong đó $n_j \in N$ nằm trong khoảng cách $\varepsilon$ tới $s_j$. Vậy lưới đó là một $2 \varepsilon$-lưới của bao lồi của $f(D)$. Do đó $C_0$ đóng và hoàn toàn bị chặn, và compact theo @cor:cpt-closed-totally-bounded. Áp dụng phần 1 cho $f$ trên $C_0$.
:::

## Hai phương trình

N3 đã chứng minh định lý Peano bằng các đa giác Euler (@thm:asc-peano, và @exr:asc-peano-rn cho các hệ). Định lý Schauder cho một chứng minh thứ hai, không cần nghiệm xấp xỉ.

::: corollary cor:fred-peano (Định lý Peano cho hệ phương trình) {lean="none: the proof needs the fixed point theorem of Schauder; Mathlib has only the theorem of Picard and Lindelöf, which needs a Lipschitz condition"}
Cho $t_0 \in \mathbb{R}$, $u_0 \in \mathbb{R}^n$ và $a, r, b > 0$. Cho $G$ liên tục trên $R = [t_0, t_0 + a] \times \{ u : |u - u_0| \le r \}$, với $|G| \le b$ trên $R$. Đặt $h = \min(a, r/b)$. Khi đó bài toán $u' = G(t, u)$, $u(t_0) = u_0$ có một nghiệm trên $J = [t_0, t_0 + h]$.
:::

::: proof
Cho $D$ là tập các hàm liên tục $u \colon J \to \mathbb{R}^n$ với $|u(t) - u_0| \le r$ với mọi $t$. Nó là một tập con lồi đóng bị chặn của không gian Banach $C(J, \mathbb{R}^n)$ với chuẩn sup. Với $u \in D$, đặt
$$ (\Phi u)(t) = u_0 + \int_{t_0}^t G(s, u(s)) \, ds . $$
Khi đó $|(\Phi u)(t) - u_0| \le b h \le r$, nên $\Phi(D) \subseteq D$. Ngoài ra $|(\Phi u)(t) - (\Phi u)(t')| \le b |t - t'|$. Vậy $\Phi(D)$ bị chặn và đồng liên tục, và compact tương đối theo @thm:asc-arzela-ascoli, áp dụng cho từng tọa độ. Hàm $G$ liên tục đều trên tập compact $R$. Vậy $u_k \to u$ đều kéo theo $G(s, u_k(s)) \to G(s, u(s))$ đều, và $\Phi u_k \to \Phi u$. Theo @thm:fred-schauder-fixed-point, $\Phi u = u$ với một $u \in D$ nào đó, và $u$ này là nghiệm của bài toán.
:::

Định lý chỉ cho sự tồn tại. Bài toán $u' = 2 \sqrt{|u|}$, $u(0) = 0$ có các nghiệm $u = 0$ và $u = t^2$, nên nguyên lý ánh xạ co, vốn cho đúng một nghiệm, không áp dụng được cho nó.

::: corollary cor:fred-nonlinear (Một phương trình tích phân phi tuyến) {lean="none: an application of the fixed point theorem of Schauder, which Mathlib does not have"}
Cho $k$ liên tục trên $[0, 1]^2$, và cho $g \in C[0, 1]$, với giá trị thực. Khi đó phương trình
$$ u(x) = g(x) + \int_0^1 k(x, y) \sin u(y) \, dy $$
có một nghiệm $u \in C[0, 1]$.
:::

::: proof
Cho $\Phi u$ là vế phải, và cho $m = \max |k|$. Khi đó $\lVert \Phi u \rVert_\infty \le \lVert g \rVert_\infty + m$ với mỗi $u \in C[0, 1]$. Vậy $\Phi$ ánh xạ hình cầu đóng $D$ bán kính $\lVert g \rVert_\infty + m$ vào chính nó. Cho $T$ là toán tử tích phân của $k$ trên $C[0, 1]$, compact theo @thm:asc-integral-operator. Khi đó $\Phi u = g + T(\sin \circ u)$, và $\sin \circ u$ nằm trong hình cầu đơn vị đóng. Vậy $\Phi(D)$ compact tương đối. Vì $|\sin s - \sin t| \le |s - t|$, ánh xạ $u \mapsto \sin \circ u$ liên tục, và $\Phi$ cũng vậy. Áp dụng @thm:fred-schauder-fixed-point.
:::

Nhân có thể lớn tùy ý. Nguyên lý ánh xạ co của N3 áp dụng được khi $m < 1$. Với $k = 3$ và $g = 0$, mỗi nghiệm là một hằng số $c$ với $c = 3 \sin c$. Vậy có ba nghiệm: $c = 0$ và $c = \pm c^*$ với $c^* \approx 2.2789$. Điều này thực hiện lời hứa ở Mục 8.7 của N3. Định lý Brouwer mở rộng được cho các tập lồi compact, và nó giải được các phương trình vi phân có vế phải liên tục nhưng không Lipschitz.

::: check chk:fred-fixed-point
1. Trên hình cầu đơn vị đóng của $\ell^2$, cho $f(x) = (\sqrt{1 - \lVert x \rVert^2}, x_1, x_2, \ldots)$. Chứng minh rằng $f$ liên tục, ánh xạ hình cầu vào chính nó và không có điểm bất động nào. Giả thiết nào của @thm:fred-schauder-fixed-point không thỏa?
2. Tìm một nghiệm của $u' = 2 \sqrt{|u|}$, $u(0) = 0$ khác $0$ và $t^2$.
3. Tìm mọi nghiệm $u \in C[0, 1]$ của $u(x) = \int_0^1 \sin u(y) \, dy$.
:::

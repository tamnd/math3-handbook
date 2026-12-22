---
title: Định lý hàm ngược
source: content/N3-real-analysis/11-banach-derivatives/06-bder-inverse.md
source_hash: "096f4056"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính bị chặn $A$ có nghịch đảo bị chặn là một song ánh từ $X$ lên $Y$. Một ánh xạ lớp $C^1$ gần với đạo hàm của nó gần một điểm. Định lý hàm ngược nói rằng song ánh còn tồn tại gần điểm đó khi $Df(a)$ có nghịch đảo bị chặn. Ta giải $f(x) = y$ bằng nguyên lý ánh xạ co của Chương 8, và chứng minh cho các bán kính tường minh.

## Nghịch đảo địa phương

::: definition def:bder-local-inverse (Nghịch đảo địa phương)
Cho $U \subseteq X$ mở, cho $f \colon U \to Y$, và cho $a \in U$. Cho $U_0 \subseteq U$ là một tập mở chứa $a$, và cho $V_0 \subseteq Y$ là một tập mở chứa $f(a)$, sao cho $f$ biến $U_0$ song ánh lên $V_0$. Ánh xạ ngược $g \colon V_0 \to U_0$ của song ánh này là một **nghịch đảo địa phương** của $f$ tại $a$.
:::

::: lean def:bder-local-inverse
:::

Một nghịch đảo địa phương mô tả mọi nghiệm $x \in U_0$ của phương trình $f(x) = y$ với $y \in V_0$: có đúng một nghiệm, và đó là $g(y)$. Các nghiệm khác có thể nằm ngoài $U_0$.

## Định lý

Ý tưởng của chứng minh nằm trong @fig:bder-contraction-inverse. Đặt $A = Df(a)$. Để giải $f(x) = y$, ta thay $f$ bằng phần tuyến tính của nó rồi hiệu chỉnh: $x_{k+1} = x_k + A^{-1}(y - f(x_k))$. Đây là phép lặp của ánh xạ $\varphi_y(x) = x + A^{-1}(y - f(x))$, có các điểm bất động là các nghiệm. Đạo hàm $I - A^{-1} Df(x)$ của nó nhỏ gần $a$, nên $\varphi_y$ là một ánh xạ co ở đó.

::: figure fig:bder-contraction-inverse {fig=n3-bder-contraction-inverse width=0.9}
Ánh xạ co cho $f(x) = x^3 + x$ gần $a = 1$, trong đó $f(a) = 2$ và $A = f'(1) = 4$. (a) Đồ thị của $f$ và đường thẳng ở độ cao $y = 2.3$, cắt đồ thị trong hình hộp tô bóng. (b) Ánh xạ $\varphi(x) = x + (2.3 - f(x))/4$ trên $[0.6, 1.4]$, trong đó $|\varphi'| \le 0.72$. Các bước lặp từ $0.6$ tiến dần vào điểm bất động $1.0712$, nghiệm của $f(x) = 2.3$.
:::

::: theorem thm:bder-inverse-function (Định lý hàm ngược)
Cho $X$ và $Y$ là các không gian Banach, cho $U \subseteq X$ mở, và cho $f \colon U \to Y$ là một ánh xạ lớp $C^1$. Cho $a \in U$, và cho $Df(a)$ khả nghịch. Khi đó $f$ có một nghịch đảo địa phương $g \colon V_0 \to U_0$ tại $a$. Ánh xạ $g$ thuộc lớp $C^1$, và
$$ Dg(y) = Df(g(y))^{-1} \qquad \text{với } y \in V_0 . $$ {#eq:bder-inverse-derivative-g}
:::

::: proof
*Bước 1: bán kính.* Đặt $A = Df(a)$ và $\beta = \lVert A^{-1} \rVert$. Vì $Df$ liên tục và $U$ mở, có $r > 0$ sao cho hình cầu đóng $\bar B = \bar B(a, r)$ nằm trong $U$ và
$$ \lVert Df(x) - A \rVert \le \frac{1}{2\beta} \qquad \text{với } x \in \bar B . $$ {#eq:bder-inverse-radius}

*Bước 2: ánh xạ co.* Với $y \in Y$, đặt $\varphi_y(x) = x + A^{-1}(y - f(x))$ trên $U$. Vì $A^{-1}$ là đơn ánh, $\varphi_y(x) = x$ đúng khi $f(x) = y$. Đạo hàm là $D\varphi_y(x) = I - A^{-1} Df(x) = A^{-1}(A - Df(x))$, với chuẩn nhiều nhất là $\beta / (2\beta) = \frac12$ trên $\bar B$. Hình cầu là lồi, nên @thm:bder-mean-value cho
$$ \lVert \varphi_y(x) - \varphi_y(x') \rVert \le \tfrac12 \lVert x - x' \rVert \qquad \text{với } x, x' \in \bar B . $$

*Bước 3: một cận dưới.* Với $x, x' \in \bar B$ ta có $x - x' = \varphi_y(x) - \varphi_y(x') + A^{-1}(f(x) - f(x'))$, nên $\lVert x - x' \rVert \le \frac12 \lVert x - x' \rVert + \beta \lVert f(x) - f(x') \rVert$. Do đó
$$ \lVert x - x' \rVert \le 2 \beta \, \lVert f(x) - f(x') \rVert \qquad \text{với } x, x' \in \bar B . $$ {#eq:bder-inverse-lower}
Đặc biệt, $f$ là đơn ánh trên $\bar B$.

*Bước 4: các nghiệm.* Đặt $V_0 = B(f(a), r / (2\beta))$, và cho $y \in V_0$. Với $x \in \bar B$,
$$ \lVert \varphi_y(x) - a \rVert \le \lVert \varphi_y(x) - \varphi_y(a) \rVert + \lVert \varphi_y(a) - a \rVert \le \tfrac12 r + \beta \lVert y - f(a) \rVert < r . $$
Vậy $\varphi_y$ biến $\bar B$ vào hình cầu mở $B(a, r)$. Hình cầu đóng $\bar B$ là một tập con đóng của một không gian Banach, nên nó đầy đủ, và @thm:cmap-banach cho một điểm bất động $x \in \bar B$. Điểm này nằm trong $B(a, r)$, vì $x = \varphi_y(x)$. Vậy mỗi $y \in V_0$ bằng $f(x)$ với đúng một $x \in \bar B$, và $x$ này nằm trong $B(a, r)$. Đặt $U_0 = B(a, r) \cap f^{-1}(V_0)$. Tập này mở, vì $f$ liên tục, và nó chứa $a$. Ánh xạ $f$ là một song ánh từ $U_0$ lên $V_0$, và ta gọi $g \colon V_0 \to U_0$ là ánh xạ ngược của nó. Theo @eq:bder-inverse-lower, $\lVert g(y) - g(y') \rVert \le 2\beta \lVert y - y' \rVert$, nên $g$ liên tục.

*Bước 5: đạo hàm của $g$.* Cho $y \in V_0$ và $x = g(y)$. Theo @eq:bder-inverse-radius và @prop:bder-inverse-operators, $B = Df(x)$ khả nghịch với $\lVert B^{-1} \rVert \le 2\beta$. Với $k$ nhỏ, đặt $h = g(y + k) - x$, để $f(x + h) = y + k$ và $\lVert h \rVert \le 2\beta \lVert k \rVert$. Gọi $r_x$ là phần dư của $f$ tại $x$. Khi đó
$$ g(y + k) - g(y) - B^{-1} k = h - B^{-1}\big( f(x + h) - f(x) \big) = -B^{-1} r_x(h) . $$
Cho $\varepsilon > 0$. Với $k$ nhỏ, $h$ nhỏ, $\lVert r_x(h) \rVert \le \varepsilon \lVert h \rVert$, và vế phải có chuẩn nhiều nhất là $2\beta \varepsilon \cdot 2\beta \lVert k \rVert$. Vậy $g$ khả vi tại $y$ với $Dg(y) = B^{-1}$, đó chính là @eq:bder-inverse-derivative-g.

*Bước 6: tính liên tục.* Ánh xạ $Dg$ là hợp của $g$, của $Df$ và của phép nghịch đảo $B \mapsto B^{-1}$. Cả ba đều liên tục, ánh xạ cuối theo @prop:bder-inverse-operators. Vậy $g$ thuộc lớp $C^1$.
:::

::: lean thm:bder-inverse-function
:::

Chứng minh cho các bán kính từ hai số: chuẩn $\beta$ của $A^{-1}$, và một bán kính mà trên đó $Df$ cách $A$ không quá $1/(2\beta)$. @fig:bder-inverse-balls cho thấy chúng với phép bình phương phức.

::: figure fig:bder-inverse-balls {fig=n3-bder-inverse-balls width=0.8}
Các bán kính của chứng minh cho $f(z) = z^2$ trên $\mathbb{C} = \mathbb{R}^2$ tại $a = 1 + 0.5i$. Ở đây $Df(p) h = 2 p h$, $\beta = 1/|2a| = 1/\sqrt5$ và $\lVert Df(p) - Df(a) \rVert = 2 |p - a|$, nên $r = \sqrt5 / 4$. (a) Hình cầu $B(a, r)$ và, tô bóng, tập $U_0$. (b) Ảnh $f(B(a, r))$ và hình cầu $V_0$ bán kính $r/(2\beta) = 5/8$ quanh $f(a) = 0.75 + i$, nét đứt.
:::

Định lý cho một nghịch đảo địa phương, không phải một nghịch đảo toàn cục, ngay cả khi $Df(x)$ khả nghịch với mọi $x$.

::: pitfall
Hàm mũ $f(z) = e^z$ trên $\mathbb{C} = \mathbb{R}^2$ có đạo hàm $h \mapsto e^z h$, khả nghịch tại mỗi $z$. Vậy $f$ có một nghịch đảo địa phương tại mỗi điểm, một nhánh của lôgarit. Nhưng $f$ không là đơn ánh, vì $e^{z + 2\pi i} = e^z$. Một nghịch đảo toàn cục cần nhiều hơn. Chẳng hạn, nếu $f$ thuộc lớp $C^1$ trên toàn bộ $X$ và $\lVert Df(x) - A \rVert \le 1/(2 \lVert A^{-1} \rVert)$ với mọi $x$ và một $A$ khả nghịch, thì $f$ là một song ánh từ $X$ lên $Y$ (@exr:bder-global-inverse).
:::

## Một phương trình vi phân

Định lý áp dụng được cho các ánh xạ giữa các không gian hàm. Nó giải một phương trình phi tuyến gần một nghiệm đã biết khi phương trình tuyến tính hóa có nghịch đảo bị chặn.

::: example ex:bder-riccati (Một phương trình Riccati)
Đặt $X = \{ u \in C^1[0, 1] : u(0) = 0 \}$ với chuẩn $\lVert u \rVert_{C^1} = \lVert u \rVert_\infty + \lVert u' \rVert_\infty$. Đây là một không gian con đóng của không gian Banach $C^1[0, 1]$ của @prop:nsp-derivative-limit, nên nó đầy đủ. Đặt $Y = C[0, 1]$, và đặt
$$ F(u) = u' + u^2 . $$
Ánh xạ $u \mapsto u'$ bị chặn và tuyến tính, và $u \mapsto u^2$ là tích song tuyến tính bị chặn của @ex:bder-linear-bilinear. Vậy $F$ thuộc lớp $C^1$ với $DF(u) h = h' + 2 u h$. Tại $u = 0$, đạo hàm $DF(0) h = h'$ có nghịch đảo $c \mapsto \int_0^x c$, và $\lVert \int_0^x c \rVert_{C^1} \le 2 \lVert c \rVert_\infty$. Theo @thm:bder-inverse-function, với mỗi $c \in C[0, 1]$ có chuẩn max nhỏ, bài toán
$$ u' + u^2 = c , \qquad u(0) = 0 $$
có đúng một nghiệm $u$ gần $0$ trong $X$, và $u$ phụ thuộc vào $c$ như một ánh xạ lớp $C^1$. Với một hằng số $c > 0$, nghiệm là $u(x) = \sqrt{c} \tanh(\sqrt{c} \, x)$. Với một hằng số $c < 0$, nghiệm là $u(x) = -\sqrt{|c|} \tan(\sqrt{|c|} \, x)$, chỉ tồn tại trên $[0, 1]$ khi $c > -\pi^2/4$. Với $c \le -\pi^2/4$ không có nghiệm trên $[0, 1]$. Vậy định lý cũng mang tính địa phương theo $c$.
:::

::: check chk:bder-inverse
1. Cho $f(x) = x^3 + x$ gần $a = 1$, như trong @fig:bder-contraction-inverse. Tính $g'(2)$ cho nghịch đảo địa phương $g$.
2. Cho $f(x) = x^2$ trên $\mathbb{R}$. Định lý cho một nghịch đảo địa phương ở đâu? Có nghịch đảo địa phương tại $0$ không?
3. Với ánh xạ Riccati $F$ của @ex:bder-riccati, tính $DG(0)$ cho nghịch đảo địa phương $G$ của $F$ tại $0$.
:::

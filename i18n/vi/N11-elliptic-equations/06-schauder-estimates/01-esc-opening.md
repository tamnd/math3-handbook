---
title: "Liên tục là chưa đủ"
source: content/N11-elliptic-equations/06-schauder-estimates/01-esc-opening.md
source_hash: "427e9b1b"
translator: agent
reviewed_by: ""
---

## Một lôgarit cản đường

Khi số chiều là $1$, $-u'' = f$ với $f$ liên tục kéo theo $u \in C^2$. Trong mặt phẳng, phương trình cho tổng của hai đạo hàm cấp hai, còn hiệu của chúng thì có thể có dáng điệu xấu. Ta tìm một hàm có $\Delta u$ liên tục và $\partial_{12} u$ không bị chặn.

Hãy bắt đầu với $xy$. Hàm này điều hòa, và đạo hàm hỗn hợp của nó là $1$. Nhân nó với một hàm $g(r)$ tiến tới vô cực tại $0$, nhưng chậm đến mức $\Delta(xy \, g)$ không nhận ra. Một phép tính (@exr:esc-product-laplacian) cho
$$ \Delta \big( xy \, g(r) \big) = xy \Big( g''(r) + \frac{5 g'(r)}{r} \Big) . $$ {#eq:esc-product-laplacian}
Với $g(r) = r^{-\beta}$, biểu thức trong ngoặc có cỡ $r^{-\beta-2}$, và như vậy là quá lớn. Ta cần một hàm với $r g'(r) \to 0$ và $g(r) \to \infty$. Lôgarit có $r g' = \pm 1$, và một căn của nó thì chậm hơn.

::: proposition prop:esc-counterexample (Một Laplacian liên tục với Hessian không bị chặn)
Trong đĩa $B_{1/4} \subset \mathbb{R}^2$, đặt $u(0) = 0$ và $u = xy \, \sqrt{s}$ với $s = -\log r$ khi $r > 0$. Khi đó $u$ thuộc lớp $C^1$ trên $B_{1/4}$ và trơn ở ngoài $0$. Laplacian của nó thác triển thành một hàm liên tục trên $B_{1/4}$ với giá trị $0$ tại $0$, và $u$ là một nghiệm yếu của $-\Delta u = f$ với hàm $f = -\Delta u$ này. Nhưng $\partial_{12} u \to +\infty$ tại $0$.
:::

::: proof
Đặt $g(r) = s^{1/2}$. Vì $s'(r) = -\frac1r$,
$$ g' = -\frac{1}{2r} \, s^{-1/2} , \qquad g'' = \frac{1}{2r^2} \, s^{-1/2} - \frac{1}{4r^2} \, s^{-3/2} . $$
Theo @eq:esc-product-laplacian,
$$ f = -\Delta u = \frac{xy}{r^2} \Big( 2 s^{-1/2} + \frac14 \, s^{-3/2} \Big) . $$ {#eq:esc-counter-f}
Ở đây $\big| \frac{xy}{r^2} \big| \le \frac12$, và $s \to \infty$ khi $r \to 0$. Vậy $f \to 0$. Với đạo hàm hỗn hợp, ta có $\partial_1 u = y g + x^2 y \, \frac{g'}{r}$, và
$$ \partial_{12} u = g + r g' + x^2 y^2 \, \frac1r \Big( \frac{g'}{r} \Big)' = s^{1/2} - \frac12 \, s^{-1/2} + \frac{x^2 y^2}{r^4} \Big( s^{-1/2} - \frac14 \, s^{-3/2} \Big) . $$ {#eq:esc-counter-mixed}
Mọi số hạng trừ $s^{1/2}$ đều bị chặn, nên $\partial_{12} u \to \infty$.

Các đạo hàm cấp một không vượt quá $C r \, s^{1/2}$ và tiến tới $0$. Vậy $u \in C^1(B_{1/4})$ với $\nabla u(0) = 0$. Với một hàm thử $\varphi$, lấy tích phân từng phần ở ngoài $B_\varepsilon$. Tích phân trên đường tròn không vượt quá $C \varepsilon \cdot \varepsilon (-\log \varepsilon)^{1/2} \to 0$. Do đó $\int \nabla u \cdot \nabla \varphi \, dx = \int f \varphi \, dx$.
:::

::: example ex:esc-counter-numbers (Chậm là chậm đến đâu?)
Trên đường chéo $x = y$ ta có $\frac{xy}{r^2} = \frac12$, và hai công thức cho các giá trị sau.

| $r$ | $s = -\log r$ | $-\Delta u$ | $\partial_{12} u$ |
| --- | --- | --- | --- |
| $10^{-2}$ | $4.605$ | $0.479$ | $2.02$ |
| $10^{-6}$ | $13.82$ | $0.271$ | $3.65$ |
| $10^{-12}$ | $27.63$ | $0.191$ | $5.21$ |

Từ một centimet tới một phần trăm bề rộng của một nguyên tử, đạo hàm cấp hai tăng $2.6$ lần. Không thí nghiệm số nào gọi hàm này là kỳ dị. Nhưng một định lý nói rằng "$D^2 u$ bị chặn bởi một bội của $\sup |f| + \sup |u|$" thì sai.
:::

Có thể nào $u$ là nghiệm chọn không đúng, và một nghiệm khác của cùng phương trình thì tốt hơn? Không. Hai nghiệm yếu khác nhau một hàm điều hòa, và hàm này trơn. Vậy *không* có hàm nào thuộc lớp $C^2$ là nghiệm của $-\Delta v = f$ ở gần $0$ (@exr:esc-no-solution).

## Một hệ số chỉ liên tục

Cũng hàm đó cho thấy rằng các hệ số liên tục cũng chưa đủ, ngay cả khi $f = 0$.

::: example ex:esc-continuous-coefficient (Một phương trình có vế phải 0)
Cho $u$ là hàm của @prop:esc-counterexample. Theo @eq:esc-counter-mixed, $\partial_{12} u > 0$ trong $B_{1/4}$. Thật vậy, ở đó $s \ge \log 4 > 1.38$, nên $s^{1/2} - \frac12 s^{-1/2} \ge 0.75$, và biểu thức trong ngoặc cuối cùng là dương. Đặt
$$ \eta = \frac{f}{2 \, \partial_{12} u} , \qquad A = \begin{pmatrix} 1 & \eta \\ \eta & 1 \end{pmatrix} . $$
Khi đó $\sum_{i,j} a_{ij} \, \partial_{ij} u = \Delta u + 2\eta \, \partial_{12} u = 0$. Theo @eq:esc-counter-f, $|f| \le s^{-1/2} + \frac18 s^{-3/2} \le 0.93$, nên $|\eta| \le 0.93 / 1.5 < 0.63$. Các trị riêng của $A$ là $1 \pm \eta$, nên $A$ là eliptic đều. Ở gần $0$ ta có $|\eta| \le \frac{C}{s} = \frac{C}{|\log r|}$, nên $A$ liên tục với $A(0) = I$. Vậy $u$ thỏa mãn một phương trình eliptic thuần nhất có hệ số liên tục tại mỗi điểm trừ $0$, và $D^2 u$ không bị chặn.
:::

Ở gần $0$, hệ số $\eta$ thay đổi khoảng $\frac{1}{|\log r|}$, và đại lượng này giảm chậm hơn mọi lũy thừa $r^\gamma$. Điều kiện đúng cho một môđun liên tục $\omega$ là $\int_0^1 \frac{\omega(r)}{r} \, dr$ hữu hạn. Điều kiện này sai với $\frac{1}{|\log r|}$, và đúng với mỗi lũy thừa. @exr:esc-dini xét điều kiện này. Các lũy thừa là đủ cho gần như mọi ứng dụng, và chúng cho nhiều hơn: $D^2 u$ có *cùng* lũy thừa với $f$.

## Có thể hy vọng điều gì

::: example ex:esc-gamma-zero (Cái giá của một số mũ nhỏ)
Trong tọa độ cực của mặt phẳng, $\Delta (r^m \sin 2\theta) = (m^2 - 4) \, r^{m-2} \sin 2\theta$. Vậy với $\gamma > 0$,
$$ u = \frac{r^{2+\gamma} \sin 2\theta}{\gamma (4 + \gamma)} \qquad \text{thỏa mãn} \qquad \Delta u = r^\gamma \sin 2\theta . $$ {#eq:esc-gamma-family}
Vế phải có cỡ $1$ trong đĩa đơn vị và liên tục Hölder với số mũ $\gamma$. Các đạo hàm cấp hai cũng có dạng $r^\gamma$ nhân với một hàm trơn của $\theta$, nên chúng có cùng số mũ. Nhưng cỡ của chúng vào khoảng $\frac{1}{2\gamma}$ khi $\gamma$ nhỏ. Vậy ước lượng mà ta muốn có một hằng số tiến tới vô cực khi $\gamma \to 0$.

Với $\gamma \to 1$ có một giới hạn thứ hai. Phương trình với $m = 3$ thì vô hại, nhưng $r^3 \log r \, \sin 3\theta$ có Laplacian $6 r \sin 3\theta$. Đây là một hàm Lipschitz, còn các đạo hàm cấp hai của $u$ có cỡ $r |\log r|$, nên chúng không Lipschitz. Số mũ $1$ bị loại.
:::

Vậy định lý phải đúng với $0 < \gamma < 1$ và hỏng ở cả hai đầu. Hằng số đếm số thang: ở gần một điểm có vô hạn hình cầu $B_{2^{-k}}$, mỗi thang thêm một sai số cỡ $2^{-k\gamma}$, và tổng của các sai số này vào khoảng $\frac1\gamma$.

::: check chk:esc-opening
1. Trong chứng minh của @prop:esc-counterexample, $g(r) = -\log r$ sẽ hỏng ở chỗ nào?
2. Hãy cho một hàm trên $\mathbb{R}^3$ có Laplacian liên tục và có một đạo hàm cấp hai không bị chặn.
3. Trong @ex:esc-continuous-coefficient, $\eta$ có liên tục Hölder tại $0$ không?
4. Hãy tính $\partial_{11} (xy \, g)$ với $g = \sqrt{-\log r}$ trên trục $y = 0$ và trên đường chéo. Nó có bị chặn không?
:::

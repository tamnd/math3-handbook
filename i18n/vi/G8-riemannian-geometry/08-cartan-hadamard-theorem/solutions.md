---
title: "Lời giải"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/solutions.md
source_hash: "93a4f7e5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chad-opening
1. Không. Theo @eq:chad-expand, đạo hàm của $\exp_p$ đơn ánh tại mỗi $v$, và các điểm liên hợp là các giá trị tới hạn của nó.
2. Các đường $t \mapsto (t, t)$ và $t \mapsto (t, -t)$, cả hai tại $t = \frac{1}{2}$, vì $(\frac{1}{2}, -\frac{1}{2})$ và $(\frac{1}{2}, \frac{1}{2})$ là cùng một điểm.
3. Phần đầu tiên. Ở nơi $K > 0$, các trường Jacobi có thể lại gần nhau, nên có thể có các điểm liên hợp. Chẳng hạn, xích đạo ngoài là một đường trắc địa mà dọc theo nó $K$ là hằng và $K > 0$, và nó có các điểm liên hợp.
:::

::: answer chk:chad-theorem
1. Việc $M$ đầy đủ: $\exp_p$ xác định trên cả $T_pM$, và các đường thẳng qua $0$ xác định với mọi thời gian, nên $\hat{g}$ đầy đủ. Việc $K \le 0$: chỉ dùng cho @eq:chad-expand, để $\exp_p$ là một vi phôi địa phương.
2. Không. Nó đơn liên, nên nó sẽ vi phôi với $\mathbb{R}^3$. Nhưng $H_2(S^2 \times \mathbb{R}) \cong \mathbb{Z}$.
3. Một đa tạp liên thông và đầy đủ có số chiều $1$ được phủ bởi $\mathbb{R}$. Vậy nó đẳng cự với $\mathbb{R}$ hoặc với một đường tròn.
:::

::: answer chk:chad-convexity
1. Khoảng cách $D = \sqrt{2E}$ chỉ trơn ở nơi nó dương. Hai đường trắc địa có thể gặp nhau, và ở đó $D$ có thể có một chỗ gãy. Lập luận với dây cung $\ell$ nối các khoảng lại với nhau.
2. Đường tròn $\mathbb{R}/\mathbb{Z}$, hoặc xuyến phẳng. Tại điểm $\frac{1}{2}$ của đường tròn, khoảng cách từ $0$ có một chỗ gãy, và bình phương của nó cũng vậy.
3. Không. Theo @thm:chad-cosine, tổng $180°$ cần một tam giác phẳng hoặc ba điểm trên một đường trắc địa. Trên $\mathbb{H}^2$ không có tam giác phẳng nào, và với các điểm trên một đường trắc địa, các góc là $0°$, $0°$ và $180°$.
:::

::: answer chk:chad-thin
1. Lần đầu cho điểm $z$ và cạnh $xy$, để chặn $d(a, z)$. Sau đó cho điểm $a$ và cạnh $xz$.
2. Mọi tam giác. Một tam giác trong $\mathbb{R}^n$ nằm trong một mặt phẳng, và nó là tam giác so sánh của chính nó.
3. Một góc vuông. Khoảng cách từ $x$ đến các điểm của $C$ có giá trị nhỏ nhất tại $\pi_C(x)$, nên biến phân bậc nhất triệt tiêu ở đó.
:::

::: answer chk:chad-fixed
1. Trung điểm $m$ của đường trắc địa từ $x$ đến $y$, với $r = \frac{1}{2}d(x, y)$. Với mỗi $z$, một trong hai khoảng cách đến $x$ và $y$ ít nhất là $r$, và $m$ đạt giá trị này. Tâm là duy nhất.
2. Không quỹ đạo nào bị chặn. Quỹ đạo của $x$ dưới các phép tịnh tiến theo các số nguyên là $x + \mathbb{Z}$.
3. Không. Đa tạp $\mathbb{R}P^3$ bỏ đi một điểm có kiểu đồng luân của $\mathbb{R}P^2$. Vậy nhóm cơ bản là $\mathbb{Z}/2$, trái với @cor:chad-torsion-free.
:::

::: answer chk:chad-axes
1. Các phép tịnh tiến $(x, y) \mapsto (x + a, y)$ với $a \ne 0$. Mỗi phép đó có mọi đường thẳng $y = \text{const}$ là trục.
2. Không. Theo @prop:chad-axis, một phép biến đổi phủ như vậy đạt độ dời nhỏ nhất của nó, nhưng độ dời của $z \mapsto z + 1$ có infimum $0$ và không bao giờ đạt giá trị đó.
3. Một hàm lồi bị chặn trên $\mathbb{R}$ là hằng. Trên $[0, \infty)$ nó có thể giảm, như khoảng cách của hai tia tiệm cận của $\mathbb{H}^2$.
:::

::: answer chk:chad-preissmann
1. Trong một nhóm abel, mọi phần tử giao hoán với mọi phần tử khác, nên $\pi_1(M)$ sẽ tầm thường theo @exr:chad-centre-trivial. Nhưng nó vô hạn theo @cor:chad-group.
2. Một phép tịnh tiến có nhiều trục, nên một phần tử giao hoán với $\alpha$ có thể dời một trục đến một trục khác. Khi đó số $b(\beta)$ không xác định.
3. Không. Phủ phổ dụng của nó không phải là $\mathbb{R}^3$ (@ex:chad-no-metric), nên ngay cả $K \le 0$ cũng không thể có. Nó cũng là một tích như trong @cor:chad-products.
:::

::: answer chk:chad-infinity
1. Như ánh xạ đồng nhất. Một phép tịnh tiến không làm thay đổi hướng của một tia.
2. Hai điểm, $+\infty$ và $-\infty$. Mặt cầu $S^0$ có hai điểm.
3. Các lớp của $t \mapsto c(t)$ và $t \mapsto c(-t)$ với $t \ge 0$, trong đó $c$ là một trục. Phép đẳng cự dời tham số đi $\ell$, và điều này không làm thay đổi lớp.
:::

::: answer chk:chad-computing
1. Nhân tử $\sinh(s - c)$ tiến đến $0$, nên $\tan \frac{\gamma}{2} \to \infty$ và $\gamma \to \pi$. Ở giới hạn, ba điểm nằm trên một đường trắc địa.
2. Nó dừng tại $i = 10\,000$, sau $9999$ bước.
3. Có, $c_2$ là trung điểm của hai điểm. Còn $c_3$ thì không: ở đó quy tắc đi một phần ba đoạn đường đến một trong hai điểm, nên $c_3$ không phải là tâm. Quy tắc không nhận ra rằng nó đã ở tâm.
:::

## Bài tập

::: solution exr:chad-which
Các đa tạp $S^3$ và $\mathbb{R}P^3$ compact và có nhóm cơ bản hữu hạn, nên chúng không có mêtric nào với $K \le 0$ (@cor:chad-group). Đa tạp $T^3$ có mêtric phẳng. Nó không có mêtric nào với $K < 0$, theo @cor:chad-products. Vậy không đa tạp nào trong ba đa tạp này có một mêtric với $K < 0$.
:::

::: solution exr:chad-hinge
Theo @eq:chad-half, $\sinh^2 \frac{c}{2} = \frac{1}{2} \sinh^2 2 = 6.5771$, vì $\sin^2 45° = \frac{1}{2}$. Vậy $\frac{c}{2} = \operatorname{arsinh} 2.5646 = 1.6710$ và $c = 3.342$. Trong mặt phẳng, cạnh thứ ba là $2\sqrt{2} = 2.828$.
:::

::: solution exr:chad-mobius
Các điểm bất động trên đường thẳng thực thỏa mãn $x(x + 1) = 2x + 1$, nên $x^2 - x - 1 = 0$ và $x = \frac{1 \pm \sqrt{5}}{2}$. Một phép đẳng cự của $\mathbb{H}^2$ biến hai điểm này thành $0$ và $\infty$. Khi đó ma trận trở thành ma trận chéo với cùng các trị riêng $\lambda = \frac{3 + \sqrt{5}}{2}$ và $\lambda^{-1}$, và ánh xạ trở thành $z \mapsto \lambda^2 z$ hoặc ánh xạ ngược của nó. Như trong @ex:chad-plane-isometries, nó có đúng một trục, với $\ell = \log \lambda^2 = 2 \log \frac{3 + \sqrt{5}}{2} = 1.9248$. Trục của $\varphi$ là nửa đường tròn từ $\frac{1 - \sqrt{5}}{2}$ đến $\frac{1 + \sqrt{5}}{2}$, có tâm $\frac{1}{2}$ và bán kính $\frac{\sqrt{5}}{2}$.

Điểm $i$ có $|i - \frac{1}{2}|^2 = \frac{5}{4}$, nên nó nằm trên trục. Ta có $\varphi(i) = \frac{2i + 1}{i + 1} = \frac{3 + i}{2}$. Vậy $\sinh^2 \frac{\delta(i)}{2} = \frac{|i - \frac{3 + i}{2}|^2}{4 \cdot \frac{1}{2}} = \frac{5/2}{2} = \frac{5}{4}$, và $\delta(i) = 2 \log\big(\frac{\sqrt{5}}{2} + \frac{3}{2}\big) = \ell$.
:::

::: solution exr:chad-plane-rays
1. Khoảng cách là $|x - x' + t(u - u')|$. Nó nằm giữa $t|u - u'| - |x - x'|$ và $t|u - u'| + |x - x'|$. Vậy nó bị chặn khi và chỉ khi $u = u'$.
2. Theo @eq:rmet-half-space-distance, $\sinh \frac{d}{2} = \frac{1}{2e^t}$, nên $d = 2\operatorname{arsinh}(\frac{1}{2}e^{-t})$. Với $t \ge 0$, nó bị chặn, và nó tiến đến $0$. Khi $t \to -\infty$, nó tiến đến $\infty$.
:::

::: solution exr:chad-sphere-square
Như trong @ex:chad-hessian, xét trường Jacobi $J$ trên $[0, 1]$ với $J(0) = 0$ và $J(1) = w$, trong đó $w$ trực giao với đường trắc địa. Trường này có $|J(t)| = \frac{\sin(rt)}{\sin r}|w|$. Vậy $\langle J(1), J'(1) \rangle = r \cot r \, |w|^2$. Theo hướng của đường trắc địa, $J(t) = tw$, và trị riêng là $1$. Vậy các trị riêng là $1$ và $r \cot r$.

Số $r \cot r$ dương với $r < \frac{\pi}{2}$, bằng không tại $\frac{\pi}{2}$ và âm với $\frac{\pi}{2} < r < \pi$. Vậy $\operatorname{Hess} f \ge 0$ đúng trên hình cầu bán kính $R$ khi và chỉ khi $R \le \frac{\pi}{2}$. Vì $\tan r > r$ với $0 < r < \frac{\pi}{2}$, ta có $r \cot r < 1$ với mọi $r \in (0, \pi)$. Vậy chỉ tại chính $p$ thì dạng Hesse mới không nhỏ hơn mêtric.
:::

::: solution exr:chad-product
Cho $H = H_1 \times H_2$. Nó liên thông, và nó đơn liên theo @prop:fgrp-product. Nó đầy đủ theo @exr:hori-product. Với $X = X_1 + X_2$ và $Y = Y_1 + Y_2$, độ cong của tích là một tổng (@exr:lcc-product):
$$ \langle R(X, Y)Y, X \rangle = \langle R_1(X_1, Y_1)Y_1, X_1 \rangle + \langle R_2(X_2, Y_2)Y_2, X_2 \rangle . $$
Mỗi số hạng không lớn hơn $0$, nên $K \le 0$. Với một tích của hai đa tạp bất kỳ có số chiều dương, lấy các vectơ đơn vị $X$ tiếp xúc với nhân tử thứ nhất và $Y$ tiếp xúc với nhân tử thứ hai. Cả hai số hạng đều bằng $0$, nên mặt phẳng này có $K = 0$.
:::

::: solution exr:chad-ideal
Trong @eq:chad-tangent, cho $a = b = c$. Khi đó $s = \frac{3a}{2}$ và $s - a = \frac{a}{2}$, nên
$$ \tan^2 \tfrac{\alpha}{2} = \frac{\sinh \frac{a}{2}}{\sinh \frac{3a}{2}} = \frac{1}{1 + 2 \cosh a} , $$
vì $\sinh 3u = \sinh u \, (1 + 2 \cosh 2u)$. Khi $a \to 0$, giá trị này là $\frac{1}{3}$, nên $\alpha \to \frac{\pi}{3}$, và tổng tiến đến $\pi$ như trong mặt phẳng. Khi $a \to \infty$, ta được $\alpha \to 0$, và tổng tiến đến $0$. Theo @prop:ccs-hyperbolic-area, diện tích là $\pi - 3\alpha$, nên nó tiến đến $\pi$.
:::

::: solution exr:chad-no-closed
1. Mỗi đường trắc địa $c \colon \mathbb{R} \to H$ có tốc độ dương thỏa mãn $d(c(0), c(t)) = |t| \, |c'|$. Vậy nó không bao giờ trở lại $c(0)$.
2. Một đường trắc địa của $dr^2 + f^2 d\theta^2$ thỏa mãn $r'' = f(r) f'(r) \theta'^2$. Giả sử nó đóng và có tốc độ dương. Khi đó $r$ đạt một giá trị lớn nhất tại một thời điểm nào đó. Ở đó $r' = 0$, nên $\theta' \ne 0$, và $r'' \le 0$ cho $f'(r) \le 0$. Điều này không thể xảy ra khi $f' > 0$. Với $f = \cosh$, nó nói rằng giá trị lớn nhất của $r$ không lớn hơn $0$. Tại giá trị nhỏ nhất của $r$, ta được $f'(r) \ge 0$, nên giá trị này ít nhất là $0$. Do đó $r = 0$. Đường tròn $r = 0$ là một đường trắc địa, vì $f'(0) = 0$.
:::

::: solution exr:chad-finite-motions
1. Không gian $\mathbb{R}^n$ là một đa tạp Hadamard, và một quỹ đạo hữu hạn $A$ thì bị chặn. Theo chứng minh của @thm:chad-cartan-fixed-point, tâm của nó là điểm bất động. Với trung bình cộng, đặt $m = \frac{1}{k} \sum_{i=1}^k a_i$ với $A = \{a_1, \dots, a_k\}$. Một phép đẳng cự $g$ của $\mathbb{R}^n$ có dạng $g(x) = Bx + b$, nên $g(m) = \frac{1}{k} \sum g(a_i)$. Vì $g$ hoán vị các điểm $a_i$, tổng này bằng $m$.
2. Khoảng nhỏ nhất chứa tập đó là $[0, 1]$, nên tâm là $\frac{1}{2}$. Trung bình cộng là $\frac{1}{3} \cdot \frac{5}{4} = \frac{5}{12}$.
:::

::: solution exr:chad-projection
Cho $p = \pi_C(x)$ và $q = \pi_C(y)$, với $p \ne q$. Cho $c \colon [0, 1] \to C$ là đường trắc địa từ $p$ đến $q$. Cho $x_s$ và $y_s$, $s \in [0, 1]$, là các đường trắc địa từ $p$ đến $x$ và từ $q$ đến $y$; chúng có thể là hằng. Hàm $d(x, c(t))$ nhỏ nhất tại $t = 0$, vì $C$ chứa $c$. Với $x \ne p$, biến phân bậc nhất cho $\langle x_0', c'(0) \rangle \le 0$, trong đó $x_0'$ là vận tốc tại $s = 0$. Theo cùng cách đó, $\langle y_0', c'(1) \rangle \ge 0$. Với các đường trắc địa hằng, cả hai số đều bằng $0$.

Đặt $D(s) = d(x_s, y_s)$. Theo @prop:chad-convex, $D$ là lồi. Theo biến phân bậc nhất, với $T = c'$ tại $s = 0$,
$$ D(0) D'(0) = \langle y_0', c'(1) \rangle - \langle x_0', c'(0) \rangle \ge 0 . $$
Một hàm lồi với $D'(0) \ge 0$ thì không giảm trên $[0, 1]$. Vậy $d(p, q) = D(0) \le D(1) = d(x, y)$.
:::

::: solution exr:chad-quadrilateral
*Tổng.* Vẽ đường chéo từ $x_1$ đến $x_3$. Góc giữa hai vectơ không lớn hơn tổng các góc của chúng với một vectơ thứ ba. Vậy góc tại $x_1$ không lớn hơn tổng các góc tại $x_1$ trong các tam giác $x_1 x_2 x_3$ và $x_1 x_3 x_4$, và điều này cũng đúng tại $x_3$. Do đó tổng của bốn góc không lớn hơn tổng mọi góc của hai tam giác, và tổng này không lớn hơn $2\pi$ theo @thm:chad-cosine.

*Dấu bằng.* Khi đó cả hai tam giác đều có tổng các góc bằng $\pi$, và tại $x_1$ và $x_3$ các góc cộng lại với nhau. Đặt $v_i = \exp_{x_1}^{-1}(x_i)$ với $i = 2, 3, 4$. Góc giữa $v_2$ và $v_4$ là tổng của góc giữa $v_2, v_3$ và góc giữa $v_3, v_4$. Nó nhỏ hơn $\pi$, vì $x_2, x_1, x_4$ không nằm trên một đường trắc địa. Vậy $v_3$ nằm trong mặt phẳng của $v_2$ và $v_4$, ở giữa chúng. Chứng minh của @thm:chad-cosine cho thấy rằng $\exp_{x_1}$ bảo toàn khoảng cách trên các tam giác $\Delta_1 = 0 v_2 v_3$ và $\Delta_2 = 0 v_3 v_4$. Chúng nằm ở hai phía khác nhau của đường thẳng qua $0$ và $v_3$. Cho $Q$ là hợp của chúng, một tứ giác trong mặt phẳng. Các góc của nó là các góc tại $x_1, \dots, x_4$, vì tại $0$ và $v_3$ các góc cộng lại với nhau. Mọi góc đều nhỏ hơn $\pi$, nên $Q$ là lồi.

Cho $\Phi = \exp_{x_1}|_Q$ và $u, v \in Q$. Đoạn thẳng từ $u$ đến $v$ nằm trong $Q$. Nó gồm không quá hai phần trong $\Delta_1$ và $\Delta_2$, và $\Phi$ bảo toàn độ dài của chúng. Vậy $d(\Phi(u), \Phi(v)) \le |u - v|$. Bất đẳng thức ngược lại là @eq:chad-log.
:::

::: solution exr:chad-centre-trivial
Cho $\alpha \ne \mathrm{id}$ là một phép biến đổi phủ giao hoán với mọi phép khác, và cho $c$ là trục của nó. Như trong chứng minh của @thm:chad-preissmann, mỗi phép biến đổi phủ $\beta$ biến tập $c(\mathbb{R})$ thành chính nó. Vậy hàm $f(x) = d(x, c(\mathbb{R}))$ trên $H$ thỏa mãn $f \circ \beta = f$ với mọi $\beta$. Do đó nó đến từ một hàm liên tục trên $M$. Vì $M$ compact, $f$ bị chặn.

Nhưng vì $n \ge 2$, có một đường trắc địa $\sigma$ có tốc độ đơn vị với $\sigma(0) = c(0)$ và $\sigma'(0) \perp c'(0)$. Theo @thm:chad-cosine, $d(\sigma(t), c(s))^2 \ge t^2 + s^2 \ge t^2$. Vậy $f(\sigma(t)) = t$ với $t \ge 0$, và $f$ không bị chặn. Đây là một mâu thuẫn.
:::

::: solution exr:chad-normal
Cho $N \ne 1$ là một nhóm con abel chuẩn tắc của nhóm các phép biến đổi phủ, và cho $\alpha \in N$, $\alpha \ne \mathrm{id}$, có trục $c$. Theo chứng minh của @thm:chad-preissmann, mỗi phần tử của $N$ trừ $\mathrm{id}$ dời các điểm của $c$ dọc theo $c$, nên $c(\mathbb{R})$ cũng là trục của nó, sai khác hướng. Cho $\beta$ là một phép biến đổi phủ. Khi đó $\beta\alpha\beta^{-1} \in N$ khác $\mathrm{id}$, và nó có trục $\beta(c(\mathbb{R}))$. Chỉ có một trục, nên $\beta(c(\mathbb{R})) = c(\mathbb{R})$. Vậy mọi phép biến đổi phủ đều biến $c(\mathbb{R})$ thành chính nó, và lời giải của @exr:chad-centre-trivial cho một mâu thuẫn.
:::

::: solution exr:chad-join
1. *Các trường Jacobi.* Cho $J$ là một trường Jacobi khác không dọc theo một đường trắc địa có tốc độ đơn vị từ $z$, với $J(0) = 0$ và $J \perp T$, và cho $u = |J| > 0$ với $t > 0$. Vì $|J|\,u' = \langle J, J' \rangle$ và $K \le -1$,
$$ u'' = \frac{|J'|^2 |J|^2 - \langle J, J' \rangle^2}{|J|^3} - \frac{\langle R(J, T)T, J \rangle}{|J|} \ge u . $$
Vậy $(u' \sinh t - u \cosh t)' = (u'' - u) \sinh t \ge 0$, và hàm này bằng $0$ tại $t = 0$. Do đó $u/\sinh t$ không giảm. Giới hạn của nó tại $0$ là $|J'(0)|$, nên $|J(t)| \ge \sinh(t) |J'(0)|$.

*So sánh.* Cho $\iota \colon T_zH \to T_o\mathbb{H}^n$ là một phép đẳng cự tuyến tính, và $\Psi = \exp_o \circ \iota \circ \exp_z^{-1} \colon H \to \mathbb{H}^n$. Theo bổ đề Gauss, $\Psi$ bảo toàn độ dài của các vectơ xuyên tâm và biến các vectơ trực giao với chúng thành các vectơ trực giao. Theo ước lượng trên, nó không làm tăng độ dài của các vectơ loại thứ hai, vì trong $\mathbb{H}^n$ dấu bằng xảy ra. Vậy $\Psi$ không làm tăng độ dài của các đường cong, và $d(x, y) \ge d(\Psi(x), \Psi(y))$. Các điểm $o, \Psi(x), \Psi(y)$ tạo thành một tam giác có các cạnh $a, b$ và góc $\gamma$. Cạnh thứ ba của nó được cho bởi @eq:chad-law, và $\cosh$ là hàm tăng.

2. Với $h = 0$, khẳng định đúng. Cho $q$ là điểm gần $p$ nhất của đoạn trắc địa đó, với $h = d(p, q) > 0$. Cho $x$ là một trong hai đầu mút, được chọn sao cho góc $\varphi$ tại $p$ giữa $q$ và $x$ ít nhất là $\frac{\theta}{2}$. Ta chọn được như vậy, vì hai góc có tổng ít nhất là $\theta$. Nếu chính $q$ là một đầu mút, thì lấy đầu mút kia. Vậy $x \ne q$, và theo biến phân bậc nhất, góc tại $q$ giữa $p$ và $x$ ít nhất là $\frac{\pi}{2}$. Đặt $e = d(q, x)$. Theo phần 1 tại $q$ và tại $p$,
$$ \cosh s \ge \cosh h \cosh e, \qquad \cosh e \ge \cosh h \cosh s - \sinh h \sinh s \cos \varphi . $$
Thay bất đẳng thức thứ hai vào bất đẳng thức thứ nhất. Với $\cosh^2 h - 1 = \sinh^2 h$, điều này cho $\cosh h \sinh h \sinh s \cos \varphi \ge \sinh^2 h \cosh s$. Vậy $\cos \frac{\theta}{2} \ge \cos \varphi \ge \tanh h \coth s \ge \tanh h$.

3. *Sự tồn tại.* Cho $p \in H$, và cho $\sigma$ và $\rho$ là các tia từ $p$ trong $\xi$ và $\eta$. Góc $\theta$ giữa chúng là dương. Nếu $\theta = \pi$, thì hai tia tạo thành một đường trắc địa. Nếu không, đặt $h_0 = \operatorname{artanh} \cos \frac{\theta}{2}$, và cho $c_s$ là đường trắc địa có tốc độ đơn vị qua $\rho(s)$ và $\sigma(s)$ theo hướng này, với $c_s(0)$ là điểm giữa chúng gần $p$ nhất. Theo phần 2, $d(p, c_s(0)) \le h_0$. Các vectơ đơn vị $c_s'(0)$ nằm trong một tập compact, nên $c_s'(0) \to c'(0)$ với một dãy các giá trị $s \to \infty$, trong đó $c$ là một đường trắc địa. Cho $\sigma(s) = c_s(b_s)$. Khi đó $|b_s - s| \le h_0$. Xét các đường trắc địa từ $p$ đến $\sigma(s)$ và từ $c_s(0)$ đến $\sigma(s)$, cả hai có tham số trong $[0, 1]$. Theo tính lồi, chúng cách nhau một khoảng không quá $h_0$. Vậy với một $t \ge 0$ cố định và $s$ lớn,
$$ d(c_s(t), \sigma(t)) \le h_0 + t \Big| 1 - \frac{s}{b_s} \Big| \le h_0 + \frac{t h_0}{b_s} . $$
Khi $s \to \infty$, ta được $d(c(t), \sigma(t)) \le h_0$. Vậy $c$ tiến đến $\xi$ khi $t \to \infty$. Theo cùng cách đó, nó tiến đến $\eta$ khi $t \to -\infty$.

*Tính duy nhất.* Cho $c$ và $c'$ là hai đường trắc địa như vậy. Khi đó $d(c(t), c'(t))$ bị chặn trên $\mathbb{R}$. Theo @lem:chad-flat-strip, chúng trùng nhau, sai khác một phép dời tham số, hoặc chúng bao một dải phẳng. Trường hợp thứ hai không thể xảy ra khi $K \le -1$.
:::

::: solution exr:chad-byers
Cho $G \ne 1$ là một nhóm giải được các phép biến đổi phủ của phủ phổ dụng. Cho $N$ là nhóm cuối cùng không tầm thường trong các nhóm $G, G' = [G, G], G'' = [G', G'], \dots$. Khi đó $N$ là một nhóm abel, và nó chuẩn tắc trong $G$. Như trong lời giải của @exr:chad-normal, mọi phần tử của $N$ trừ $\mathrm{id}$ có cùng một trục $c(\mathbb{R})$, và mỗi $\beta \in G$ biến tập này thành chính nó. Vậy $\beta(c(t)) = c(\pm t + b)$. Dấu $-$ cho một điểm bất động $c(\frac{b}{2})$, và điều này không thể xảy ra. Vậy $\beta(c(t)) = c(t + b(\beta))$. Như trong chứng minh của @thm:chad-preissmann, $b \colon G \to \mathbb{R}$ là một đồng cấu đơn ánh, và $|b(\beta)| \ge \varepsilon$ với $\beta \ne \mathrm{id}$, với một số $\varepsilon > 0$. Vậy $G \cong \mathbb{Z}$.
:::

::: solution exr:chad-milnor
1. Độ cong thiết diện liên tục trên không gian compact gồm mọi mặt phẳng tiếp xúc của $M$. Vậy có $a > 0$ với $K \le -a^2$ trên $M$ và trên $H$. Như trong lời giải của @exr:chad-join, với $\sinh(at)/a$ thay cho $\sinh t$, một trường Jacobi $J \perp T$ với $J(0) = 0$ có $|J(t)| \ge \frac{\sinh(at)}{a} |J'(0)|$. Vậy ánh xạ tuyến tính $J'(0) \mapsto J(t)$ giữa các không gian có số chiều $n - 1$ kéo dài mỗi vectơ ít nhất theo hệ số này, nên định thức của nó ít nhất là $(\sinh(at)/a)^{n-1}$. Theo @eq:jac-polar-volume, với $\omega$ là thể tích của mặt cầu đơn vị $S^{n-1}$,
$$ \operatorname{vol} B_r(p) \ge \omega \int_0^r \Big( \frac{\sinh(at)}{a} \Big)^{n-1} dt \ge C_1 e^{(n-1)ar} \qquad \text{với } r \ge 1, $$
với một $C_1 > 0$ nào đó. Cho $D$ là đường kính của $M$. Với mỗi $x \in H$ có một phép biến đổi phủ $\gamma$ với $d(x, \gamma p) \le D$, vì một đường cong ngắn nhất trong $M$ nâng được lên $H$. Khi $d(p, x) \le r - D$, phép $\gamma$ này có $d(p, \gamma p) \le r$. Vậy hình cầu đóng bán kính $r - D$ nằm trong hợp của $N(r)$ hình cầu $\gamma \bar{B}_D(p)$, và mọi hình cầu này có cùng thể tích. Do đó $N(r) \ge \operatorname{vol} \bar{B}_{r-D}(p) / \operatorname{vol} \bar{B}_D(p)$, và số này ít nhất là $Ce^{\lambda r}$ với $\lambda = (n - 1)a$ khi $r \ge D + 1$. Với $r$ nhỏ hơn, ta có $N(r) \ge 1$, nên chỉ cần một $C$ nhỏ hơn.

2. Cho $\gamma$ có $d(p, \gamma p) \le r$. Chọn các điểm $p = x_0, x_1, \dots, x_k = \gamma p$ trên đường trắc địa sao cho hai điểm kề nhau cách nhau không quá $1$ và $k \le r + 1$. Chọn $\gamma_i$ với $d(x_i, \gamma_i p) \le D$, với $\gamma_0 = \mathrm{id}$ và $\gamma_k = \gamma$. Khi đó $d(p, \gamma_{i-1}^{-1}\gamma_i p) \le 2D + 1$. Tập $S_0$ gồm mọi phép biến đổi phủ dời $p$ đi không quá $2D + 1$ là hữu hạn, vì một hình cầu compact chỉ chứa hữu hạn điểm của quỹ đạo. Vậy $\gamma$ là một tích của không quá $r + 1$ phần tử của $S_0$. Mỗi phần tử của $S_0$ là một tích của không quá $m$ nhân tử lấy từ $S \cup S^{-1}$, với cùng một số $m$. Vậy số các tích của không quá $m(r + 1)$ nhân tử ít nhất là $N(r)$. Theo phần 1, nó tăng ít nhất theo hàm mũ.
:::

::: solution exr:chad-hundred-centres
Chương trình là `TestTenPoints` của gói `examples/G8/hadamard`, với hạt giống $(8, 11)$ và các điểm $A$ từ `cloud(r, 10, 2)`. Điểm xuất phát là điểm đầu tiên của mỗi tập.

1. Hai điểm xác định $42$ trong số $100$ hình cầu, và ba điểm xác định $58$ hình cầu còn lại. Hàm `Ball` cần trung bình $2.47$ vòng và nhiều nhất $4$ vòng.
2. Trung bình là $151$ bước, và số lớn nhất là $211$, trong các lượt chạy gồm $500$ bước. Theo @prop:chad-rate, một điểm xuất phát trong $A$ cho $d(c_i, c) \le r/\sqrt{i}$, nên $(r/0.01)^2$ bước luôn đủ. Với $r = 1.5$, đó là $22\,500$ bước. Vậy với các tập này, quy tắc nhanh hơn cận rất nhiều.
:::

::: solution exr:chad-lean
Viết $z - m = \frac{1}{2}((z - x) + (z - y))$ và $x - y = (z - y) - (z - x)$. Đẳng thức hình bình hành cho các vectơ $z - x$ và $z - y$ là điều cần chứng minh.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (x y z : V) :
    ‖z - (1 / 2 : ℝ) • (x + y)‖ ^ 2 =
      1 / 2 * ‖z - x‖ ^ 2 + 1 / 2 * ‖z - y‖ ^ 2 - 1 / 4 * ‖x - y‖ ^ 2 := by
  have h := parallelogram_law_with_norm ℝ (z - x) (z - y)
  have h₁ : z - (1 / 2 : ℝ) • (x + y) = (1 / 2 : ℝ) • ((z - x) + (z - y)) := by module
  have h₂ : (z - x) - (z - y) = -(x - y) := by abel
  rw [h₂, norm_neg] at h
  rw [h₁, norm_smul, mul_pow]
  norm_num
  linarith
```
:::

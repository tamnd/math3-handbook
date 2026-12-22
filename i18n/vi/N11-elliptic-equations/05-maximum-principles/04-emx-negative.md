---
title: "Khi c âm"
source: content/N11-elliptic-equations/05-maximum-principles/04-emx-negative.md
source_hash: "3022b5a1"
translator: agent
reviewed_by: ""
---

## Một nghiệm trên dương là đủ

Hàm $\sin x$ trong @ex:emx-sine cho thấy nguyên lý sai như thế nào khi $c < 0$, và cũng cho thấy cách cứu nó. Trên một khoảng ngắn hơn $(\delta, \pi - \delta)$, nghiệm này dương cho tới tận hai đầu, và ta có thể chia cho nó.

::: proposition prop:emx-supersolution (Một nghiệm trên dương)
Cho $U$ bị chặn, và cho $L$ là eliptic đều ở dạng không divergence với các hệ số bị chặn, $c$ có dấu bất kỳ. Giả sử có một hàm $w$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$ với $w > 0$ trên $\bar U$ và $Lw \ge 0$ trong $U$. Cho $u$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$. Nếu $Lu \le 0$ trong $U$ và $u \le 0$ trên $\partial U$, thì $u \le 0$ trong $U$.
:::

::: proof
Đặt $v = u / w$, nên $u = vw$. Theo quy tắc đạo hàm của tích và tính đối xứng của $A$,
$$ \frac{L(vw)}{w} = -\sum_{i,j} a_{ij} \, \partial_{ij} v + \Big( b - \frac2w A \nabla w \Big) \cdot \nabla v + \frac{Lw}{w} \, v . $$ {#eq:emx-quotient}
Vế phải là một toán tử $\tilde L$ áp dụng vào $v$. Hệ số cuối $Lw / w$ của nó không âm, và $\tilde L v \le 0$. Hệ số trôi của nó bị chặn trên mỗi tập con compact của $U$, nhưng có thể không bị chặn ở gần $\partial U$.

Giả sử $v$ có giá trị lớn nhất $M > 0$ trên $\bar U$. Vì $v \le 0$ trên $\partial U$, tập mở $V = \{ x \in U : v(x) > \frac M2 \}$ có bao đóng nằm trong $U$. Ở đó hệ số trôi bị chặn. Theo @thm:emx-weak, phần 2, $M = \max_{\bar V} v \le \max_{\partial V} v_+ = \frac M2$. Điều này vô lý.
:::

Bằng hình ảnh: hạ một bội $Mw$ của nghiệm trên xuống cho tới khi nó chạm vào đồ thị của $u$ (@fig:emx-contact). Thương $u/w$ đạt giá trị lớn nhất tại điểm tiếp xúc. Hiệu $Mw - u$ bằng $0$ ở đó, nên dấu của $c$ không có vai trò gì.

::: figure fig:emx-contact {fig=n11-emx-contact width=0.95}
(a) Một hàm $u$, nét liền, nằm dưới bội $Mw$ của một hàm dương $w$, nét đứt. Chúng chạm nhau tại một điểm. (b) Thương $u / w$, với giá trị lớn nhất $M$ tại cùng điểm đó. Ở đây $w = \cos(2.6 (x - \frac12))$ và $u = 4 x (1 - x) (\frac12 + x)$ trên $(0, 1)$, nên $M = 1.179$ tại $x = 0.763$.
:::

::: example ex:emx-threshold (Ngưỡng chính xác trên một khoảng)
Trên $U = (0, 1)$ đặt $Lu = -u'' - \mu u$. Với những $\mu$ nào thì kết luận của mệnh đề đúng?

Cho $0 < \mu < \pi^2$. Hàm $w = \cos \big( \sqrt\mu \, (x - \frac12) \big)$ thỏa mãn $Lw = 0$. Nó dương trên $[0, 1]$, vì $\sqrt\mu \, |x - \frac12| \le \frac12 \sqrt\mu < \frac\pi2$. Vậy nguyên lý đúng, và với $\mu \le 0$ nó đúng theo @thm:emx-weak. Với $\mu \ge \pi^2$, hàm $u = \sin \pi x$ bằng $0$ tại hai đầu và dương ở bên trong, và $Lu = (\pi^2 - \mu) \sin \pi x \le 0$. Vậy nguyên lý sai. Ngưỡng là $\mu = \pi^2 = 9.8696$, trị riêng thứ nhất của $-u''$. Chương 8 tìm một số như vậy cho mọi toán tử $L$.
:::

## Các miền mỏng

::: proposition prop:emx-narrow (Nguyên lý cực đại trong một miền mỏng)
Cho $U$ bị chặn và nằm giữa hai mặt phẳng song song cách nhau một khoảng $d$. Cho $L$ là eliptic đều ở dạng không divergence với các hệ số bị chặn và $c \ge -\gamma$ với một số $\gamma \ge 0$. Nếu
$$ \gamma \, \big( e^{kd} - 1 \big) < a_0 , \qquad k = 1 + \frac{\lVert b \rVert_\infty}{a_0} , $$ {#eq:emx-narrow}
thì kết luận của @prop:emx-supersolution đúng: $Lu \le 0$ trong $U$ và $u \le 0$ trên $\partial U$ kéo theo $u \le 0$ trong $U$.
:::

::: proof
Ta chọn tọa độ sao cho $0 < x_1 < d$ trong $U$. Hàm $z$ trong @eq:emx-barrier thỏa mãn $L_0 z \ge 1$ và $0 \le z \le C$ với $C = (e^{kd} - 1) / a_0$. Theo giả thiết, $\gamma C < 1$. Đặt $w = 1 + sz$ với $s = \gamma / (1 - \gamma C) \ge 0$. Khi đó $w \ge 1$ trên $\bar U$ và $Lw \ge s - \gamma w \ge s - \gamma (1 + sC) = 0$. Bây giờ dùng @prop:emx-supersolution.
:::

Với $b = 0$, một hàm cosin cho một điều kiện tốt hơn, $d < \pi \sqrt{a_0 / \gamma}$, và với $-\Delta - \gamma$ điều kiện này là chặt (@exr:emx-narrow, @fig:emx-narrow).

::: figure fig:emx-narrow {fig=n11-emx-narrow width=0.95}
(a) Một tập $U$ nằm giữa các mặt phẳng $x_1 = 0$ và $x_1 = d$. (b) Hàm $w = \cos \big( \sqrt\gamma \, (x_1 - \frac d2) \big)$ với $\gamma = 4$, nên $\pi / \sqrt\gamma = 1.571$. Với $d = 1.2$, nét liền, nó dương trong dải. Với $d = 2$, nét đứt, nó âm ở gần cả hai cạnh.
:::

## Các miền nhỏ

Một lớp vỏ hay một mạng các ống mảnh có thể tích nhỏ, nhưng không mỏng theo hướng nào. Với toán tử $-\Delta + c$, thể tích nhỏ là đủ. Năng lượng thay thế cho hàm so sánh.

::: lemma lem:emx-volume (Bất đẳng thức Poincaré theo thể tích)
Cho $U$ bị chặn và $v \in H_0^1(U)$. Khi đó
$$ \lVert v \rVert \le C_n \, |\{ v \ne 0 \}|^{1/n} \, \lVert \nabla v \rVert , \qquad C_1 = 1 , \quad C_n = \frac{n - 1}{n \sqrt n} \ \ (n \ge 2) . $$ {#eq:emx-volume}
:::

::: proof
Thác triển $v$ bằng $0$. Đặt $E = \{ v \ne 0 \}$. Theo @lem:esb-truncation, $\nabla v = 0$ hầu khắp nơi bên ngoài $E$.

Cho $n \ge 2$ và $p = \frac{2n}{n + 2}$. Khi đó $1 \le p < 2$, $p < n$ và $p^* = 2$. Hàm $v$ thuộc $W^{1,p}(\mathbb{R}^n)$, vì $|E|$ hữu hạn. @thm:esm-sobolev và bất đẳng thức Hölder trên $E$ cho
$$ \lVert v \rVert \le K_{n,p} \, \lVert \nabla v \rVert_{L^p(E)} \le K_{n,p} \, |E|^{\frac1p - \frac12} \, \lVert \nabla v \rVert = K_{n,p} \, |E|^{1/n} \, \lVert \nabla v \rVert . $$ {#eq:emx-volume-step}
Ở đây $n - p = \frac{n^2}{n + 2}$, nên $K_{n,p} = \frac{1}{2 \sqrt n} \cdot \frac{p (n - 1)}{n - p} = \frac{n - 1}{n \sqrt n}$.

Với $n = 1$ ta có $|v(x)| \le \int_E |v'| \, dy \le |E|^{1/2} \lVert v' \rVert$ với hầu hết mọi $x$. Vậy $\int v^2 \, dx \le |E| \cdot |E| \, \lVert v' \rVert^2$.
:::

::: proposition prop:emx-small-volume (Nguyên lý cực đại trong một miền nhỏ)
Cho $U$ bị chặn, và cho $c$ đo được và bị chặn với $c \ge -\gamma$, $\gamma \ge 0$. Cho $u \in H^1(U)$ với $u_- \in H_0^1(U)$, và giả sử $\int_U ( \nabla u \cdot \nabla v + c u v ) \, dx \ge 0$ với mọi $v \in H_0^1(U)$ mà $v \ge 0$. Nếu $\gamma \, C_n^2 \, |U|^{2/n} < 1$ với $C_n$ từ @lem:emx-volume, thì $u \ge 0$ hầu khắp nơi trong $U$.
:::

::: proof
Dùng hàm thử $v = u_-$. Theo @lem:esb-truncation, $\nabla u \cdot \nabla u_- = -|\nabla u_-|^2$ và $u u_- = -u_-^2$ hầu khắp nơi. Vậy
$$ \lVert \nabla u_- \rVert^2 \le -\int_U c \, u_-^2 \, dx \le \gamma \, \lVert u_- \rVert^2 \le \gamma \, C_n^2 \, |U|^{2/n} \, \lVert \nabla u_- \rVert^2 . $$
Thừa số ở vế phải nhỏ hơn $1$. Vậy $\nabla u_- = 0$, và $u_- = 0$ theo @lem:emx-volume.
:::

Cho $u$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$, với các đạo hàm cấp một bị chặn và $\Delta u$ bị chặn. Giả sử $-\Delta u + cu \ge 0$ trong $U$ và $u \ge 0$ trên $\partial U$. Khi đó các giả thiết được thỏa mãn: $u_- \in H_0^1(U)$ theo @prop:esb-zero-boundary, và bất đẳng thức yếu suy ra từ @prop:ewk-classical. Đây là trường hợp mà ta cần trong @sec:emx-moving-planes.

::: check chk:emx-negative
1. Trong @prop:emx-supersolution ta đòi hỏi $w > 0$ trên $\bar U$. Hãy dùng $\mu = \pi^2$ trong @ex:emx-threshold để chứng tỏ rằng $w > 0$ trong $U$ là không đủ.
2. Một đĩa có thể lớn đến đâu để @prop:emx-small-volume còn dùng được cho $-\Delta u - u \ge 0$? Hãy so sánh với ngưỡng thật: với đĩa bán kính $r$, trị riêng thứ nhất là $5.783 / r^2$.
3. Cho $\gamma = 100$, $a_0 = 1$ và $b = 0$. @eq:emx-narrow cho phép những $d$ nào, và hàm cosin cho phép những $d$ nào?
:::

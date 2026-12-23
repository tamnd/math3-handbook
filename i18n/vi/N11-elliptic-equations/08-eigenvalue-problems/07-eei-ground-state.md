---
title: "Một bài toán trị riêng phi tuyến"
source: content/N11-elliptic-equations/08-eigenvalue-problems/07-eei-ground-state.md
source_hash: "5655824f"
translator: agent
reviewed_by: ""
---

## Cực tiểu trên một mặt cầu khác

Hàm riêng đầu tiên làm cho $\lVert \nabla v \rVert^2$ nhỏ nhất trong các hàm có $\lVert v \rVert_{L^2} = 1$. Nếu thay vào đó ta cố định chuẩn của $L^p$ thì ta được gì? Phương trình trở thành phi tuyến, và nó mô tả các sóng dừng trong một môi trường làm hội tụ ánh sáng. Ta tìm các nghiệm dương của
$$ -\Delta u = |u|^{p-2} u \ \text{ trong } U , \qquad u = 0 \ \text{ trên } \partial U . $$ {#eq:eei-power}

Với $n \ge 3$, đặt $2^* = \frac{2n}{n-2}$, là số mũ Sobolev của @def:esm-sobolev-exponent với $p = 2$. Với $n \le 2$, ta viết $2^* = \infty$. *Năng lượng* của $w \in H_0^1(U)$ là
$$ J(w) = \frac12 \int_U |\nabla w|^2 \, dx - \frac1p \int_U |w|^p \, dx . $$ {#eq:eei-energy}

::: theorem thm:eei-ground-state (Một nghiệm dương có năng lượng nhỏ nhất)
Cho $U$ bị chặn và liên thông với biên thuộc lớp $C^\infty$, và cho $2 < p < 2^*$.

1. Số $m = \min \{ \lVert \nabla v \rVert^2 : v \in H_0^1(U), \, \lVert v \rVert_{L^p} = 1 \}$ dương và đạt được tại một $v \ge 0$ nào đó.
2. Hàm $u = m^{1/(p-2)} v$ là một nghiệm của @eq:eei-power. Nó thuộc $C^{2,\gamma}(\bar U)$ với mọi $\gamma \in (0, 1)$, nó dương trong $U$, và $u \in C^\infty(U)$.
3. Mỗi nghiệm yếu $w \ne 0$ của @eq:eei-power trong $H_0^1(U)$ có $J(w) \ge J(u) = \big( \frac12 - \frac1p \big) m^{p/(p-2)}$.
:::

Một nghiệm có năng lượng nhỏ nhất trong tất cả các nghiệm khác $0$ được gọi là một **nghiệm trạng thái cơ bản**.

::: proof
*Phần 1.* Lấy một dãy $v_j$ với $\lVert v_j \rVert_{L^p} = 1$ và $\lVert \nabla v_j \rVert^2 \to m$, trong đó $m$ là cận dưới đúng. Dãy này bị chặn trong $H_0^1(U)$. Một dãy con hội tụ yếu trong $H_0^1(U)$ tới một $v$ nào đó, và hội tụ mạnh trong $L^p(U)$ theo @thm:esm-rellich-kondrachov, vì $p < 2^*$. Vậy $\lVert v \rVert_{L^p} = 1$ và $\lVert \nabla v \rVert^2 \le m$. Do đó giá trị nhỏ nhất đạt được tại $v$, và $m > 0$ vì $v \ne 0$. Hàm $|v|$ có cùng các chuẩn đó theo @lem:esb-truncation. Vậy có thể giả sử $v \ge 0$.

*Phương trình.* Cho $\psi \in H_0^1(U)$. Hàm $s \mapsto \lVert \nabla (v + s\psi) \rVert^2 \, \lVert v + s\psi \rVert_{L^p}^{-2}$ đạt giá trị nhỏ nhất tại $s = 0$. Đạo hàm của $\int |v + s\psi|^p$ tại $0$ là $p \int v^{p-1} \psi$, theo định lý hội tụ bị trội. Vậy
$$ \int_U \nabla v \cdot \nabla \psi \, dx = m \int_U v^{p-1} \psi \, dx . $$
Đặt $u = \alpha v$ với $\alpha = m^{1/(p-2)}$. Khi đó $\alpha m = \alpha^{p-1}$, và $u$ là một nghiệm yếu của $-\Delta u = u^{p-1}$.

*Nghiệm bị chặn.* Giả sử $n \ge 3$. Ta biết rằng $u \in L^q(U)$ với $q = 2^*$. Giả sử $u \in L^q(U)$ với một $q \ge 2^*$. Khi đó $u^{p-1} \in L^r(U)$ với $r = \frac{q}{p-1} > 1$. Theo phần 2 của @thm:ecz-solvability, $u \in W^{2,r}(U)$. Nếu $r > \frac n2$ thì $u$ bị chặn, theo @thm:esm-embedding. Nếu $r < \frac n2$ thì $u \in L^{q'}(U)$ với $\frac{1}{q'} = \frac1r - \frac2n$. Với $x = \frac1q$, đây là bước
$$ x \mapsto (p - 1) x - \frac2n , \qquad \text{với điểm bất động } x_* = \frac{2}{n (p - 2)} . $$ {#eq:eei-ladder}
Sau mỗi bước, khoảng cách tới $x_*$ được nhân với thừa số $p - 1 > 1$. Giá trị đầu tiên $\frac{1}{2^*} = \frac{n-2}{2n}$ nhỏ hơn $x_*$, chính vì $p < 2^*$. Vậy các giá trị giảm, và sau một số hữu hạn bước thì $r > \frac n2$. Nếu gặp $r = \frac n2$, ta giảm $q$ một chút trước bước này. Với $n \le 2$, ngay từ đầu ta có $u \in L^q(U)$ với mọi $q < \infty$, và một bước là đủ.

*Nghiệm trơn.* Bây giờ $u^{p-1}$ bị chặn, nên $u \in W^{2,r}(U)$ với mọi $r < \infty$, và $u \in C^1(\bar U)$. Hàm $s \mapsto s^{p-1}$ thuộc lớp $C^1$ với $s \ge 0$, nên $u^{p-1} \in C^{0,\gamma}(\bar U)$ với mọi $\gamma < 1$. Theo @thm:esc-solvability, có một nghiệm trong $C^{2,\gamma}(\bar U)$ với vế phải này. Nó cũng là một nghiệm yếu, và chỉ có một nghiệm yếu. Vậy $u \in C^{2,\gamma}(\bar U)$. Ta có $-\Delta u \ge 0$, $u \ge 0$ và $u \ne 0$. Theo @cor:emx-positive, $u > 0$ trong $U$. Trong một hình cầu $B$ với $\bar B \subset U$, các giá trị của $u$ nằm trong một đoạn $[\delta, M]$ với $\delta > 0$. Trên đoạn này $s^{p-1}$ trùng với một hàm thuộc $C^\infty(\mathbb{R})$, và $u \in C^\infty(B)$ theo @prop:esc-semilinear.

*Phần 3.* Cho $w \ne 0$ là một nghiệm yếu. Hàm thử $w$ cho ta $\lVert \nabla w \rVert^2 = \lVert w \rVert_{L^p}^p$, nên $J(w) = \big( \frac12 - \frac1p \big) \lVert w \rVert_{L^p}^p$. Theo định nghĩa của $m$, ta có $m \lVert w \rVert_{L^p}^2 \le \lVert w \rVert_{L^p}^p$, do đó $\lVert w \rVert_{L^p}^{p-2} \ge m$. Với $w = u$ thì có đẳng thức.
:::

::: example ex:eei-ladder (Cần bao nhiêu bước)
Lấy $n = 3$, nên $2^* = 6$ và giá trị $q$ đầu tiên là $6$. Với $p = 4$, ta được $r = \frac63 = 2 > \frac32$, và $u$ bị chặn sau một bước. Với $p = 5.5$, ta được $r = \frac{6}{4.5} = \frac43$ và $\frac{1}{q'} = \frac34 - \frac23 = \frac1{12}$. Vậy $q$ đi từ $6$ tới $12$, và giá trị tiếp theo $r = \frac{12}{4.5} = 2.67$ đủ lớn. Với $p = 6$, điểm $\frac16$ là điểm bất động, và cái thang này không dẫn tới đâu cả.
:::

::: example ex:eei-cubic (Phương trình trên một khoảng)
Xét $-u'' = u^3$ trên $(0, 1)$ với $u(0) = u(1) = 0$ và $u > 0$. Nhân với $u'$: $\frac12 u'^2 + \frac14 u^4 = \frac14 M^4$, trong đó $M$ là giá trị lớn nhất, đạt được tại $x = \frac12$. Vậy
$$ \frac12 = \int_0^M \frac{\sqrt2 \; du}{\sqrt{M^4 - u^4}} = \frac{\sqrt2}{M} \int_0^1 \frac{ds}{\sqrt{1 - s^4}} , \qquad M = 2 \sqrt2 \cdot 1.311029 = 3.7081 . $$
Có đúng một $M$ như vậy, nên có đúng một nghiệm dương. Với một phương trình tuyến tính, mỗi bội của một nghiệm là một nghiệm. Ở đây phương trình tự chọn độ lớn.
:::

## Số mũ tới hạn

Điều gì xảy ra với $p \ge 2^*$? Phép nhúng compact không còn, và phần 1 của chứng minh cũng vậy. Đó có thể chỉ là một điểm yếu của phương pháp. Nhưng không phải thế.

::: theorem thm:eei-pohozaev (Đồng nhất thức Pohozaev)
Cho $U$ bị chặn với biên thuộc lớp $C^\infty$, và cho $p > 2$.

1. Cho $u$ là một nghiệm của @eq:eei-power thuộc lớp $C^2$ trên $\bar U$. Khi đó
$$ \Big( \frac np - \frac{n-2}{2} \Big) \int_U |u|^p \, dx = \frac12 \int_{\partial U} (\partial_\nu u)^2 \; x \cdot \nu \, dS . $$ {#eq:eei-pohozaev}
2. Cho $n \ge 3$, và cho $U$ liên thông và có hình sao đối với $0$. Với $p > 2^*$, không có nghiệm $u \ne 0$ nào thuộc lớp $C^2$ trên $\bar U$. Với $p = 2^*$, không có nghiệm dương nào.
:::

::: proof
*Phần 1.* Với $F = (x \cdot \nabla u) \nabla u - \frac12 |\nabla u|^2 x + \frac1p |u|^p x$, ta tính được
$$ \operatorname{div} F = \nabla (x \cdot \nabla u) \cdot \nabla u + (x \cdot \nabla u) \Delta u - \frac n2 |\nabla u|^2 - \frac12 x \cdot \nabla |\nabla u|^2 + \frac np |u|^p + |u|^{p-2} u \, x \cdot \nabla u . $$
Số hạng đầu tiên là $|\nabla u|^2 + \frac12 x \cdot \nabla |\nabla u|^2$. (Mọi đạo hàm xuất hiện ở đây đều liên tục, vì $u$ thuộc lớp $C^2$.) Số hạng thứ hai và số hạng cuối cùng triệt tiêu nhau nhờ phương trình. Vậy
$$ \operatorname{div} F = - \frac{n-2}{2} |\nabla u|^2 + \frac np |u|^p . $$
Trên $\partial U$ ta có $u = 0$ và $\nabla u = (\partial_\nu u) \nu$, nên $F \cdot \nu = \frac12 (\partial_\nu u)^2 \, x \cdot \nu$. Lấy tích phân, và dùng $\int |\nabla u|^2 = \int |u|^p$, là đẳng thức ta được từ hàm thử $u$.

*Phần 2.* Nếu $x \in \partial U$ thì đoạn thẳng từ $0$ tới $x$ nằm trong $\bar U$. Vậy hướng $-x$ không chỉ hẳn ra ngoài $U$, tức là $x \cdot \nu \ge 0$. Vế phải của @eq:eei-pohozaev là $\ge 0$. Với $p > 2^*$, thừa số ở vế trái âm, nên $\int |u|^p = 0$. Với $p = 2^*$, vế trái bằng $0$. Nếu $u > 0$ thì $\partial_\nu u < 0$ trên $\partial U$ theo @cor:emx-positive, nên $x \cdot \nu = 0$ trên toàn bộ $\partial U$. Nhưng $\int_{\partial U} x \cdot \nu \, dS = n |U| > 0$.
:::

Đẳng thức @eq:eei-pohozaev là **đồng nhất thức Pohozaev**. Chứng minh này đi theo đúng cách của công thức Hadamard: ta di chuyển miền theo $V(x) = x$, và so sánh các thay đổi. Khi thay đổi tỉ lệ, hai tích phân trong $J$ được nhân với các lũy thừa khác nhau. Nếu ta nhân thêm $u$ với thừa số giữ nguyên tích phân thứ nhất, thì chỉ với $p = 2^*$ tích phân thứ hai mới không đổi. Trong trường hợp đó một nghiệm có thể co về một điểm mà không thay đổi năng lượng, và một dãy cực tiểu hóa làm đúng như thế. Trong hình cầu đơn vị, @fig:eei-pohozaev cho thấy điều gì xảy ra với $p$ gần $2^*$.

::: figure fig:eei-pohozaev {fig=n11-eei-pohozaev width=0.8}
Giá trị lớn nhất $u(0)$ của nghiệm xuyên tâm dương của $-\Delta u = u^{p-1}$ trong hình cầu đơn vị của $\mathbb{R}^3$, theo $p$. Nó là $6.897$ với $p = 4$ và $7.22$ với $p = 5.5$. Nó có một cực tiểu bằng $5.98$ ở gần $p = 4.75$, và nó tăng không bị chặn khi $p \to 6 = 2^*$ và khi $p \to 2$.
:::

Tính hình sao là một điều kiện về hình dạng, và ta cần nó. Trong hình vành khăn $1 < |x| < 2$, giá trị nhỏ nhất trong các hàm *xuyên tâm* đạt được với mỗi $p > 2$, vì các hàm xuyên tâm trong một hình vành khăn là các hàm một biến. Trên một hình cầu, đồng nhất thức nói được nhiều hơn (@exr:eei-pohozaev-ball).

::: check chk:eei-ground-state
1. Chứng minh của @thm:eei-ground-state dùng $p > 2$ ở đâu?
2. Cho $u$ là một nghiệm của @eq:eei-power trong $U$. Bội nào của $u(x / R)$ là nghiệm của nó trong $RU$?
3. Trong @eq:eei-pohozaev, lấy $n = 1$, $U = (-\frac12, \frac12)$ và $p = 4$. Hãy kiểm tra đồng nhất thức với @ex:eei-cubic.
4. Dùng hàm thử $\varphi_1$, hãy chứng tỏ rằng $-\Delta u = \mu u + u^{p-1}$ không có nghiệm dương nào với $\mu \ge \lambda_1$.
:::

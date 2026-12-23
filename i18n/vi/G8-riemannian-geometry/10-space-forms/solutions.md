---
title: "Lời giải"
source: content/G8-riemannian-geometry/10-space-forms/solutions.md
source_hash: "f5c34713"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scc-opening
1. Một lớp, vì mỗi phép tịnh tiến biến hai đỉnh thành hai đỉnh kia. Tổng là $4 \cdot 90° = 360°$.
2. Mặt đối diện bị xoay đi $36°$. Một phép xoay $72°$ vẫn để lại độ lệch này, nên hình ngũ giác không trùng với hình ngũ giác kia.
3. Không. Các độ cong là $\frac{1}{4}$ và $1$, và một phép đẳng cự địa phương bảo toàn độ cong.
:::

::: answer chk:scc-killing-hopf
1. Để $\exp_p$ xác định trên cả hình cầu $B$. Một đĩa mở trong $\mathbb{R}^2$ có $K = 0$. Nó không đầy đủ, nên nó không là thương của $\mathbb{R}^2$ theo một nhóm như vậy.
2. Ánh xạ đầu tiên $F$ không xác định tại $-\bar{p}$.
3. Chỉ $M_k^n$, là mặt cầu bán kính $1/\sqrt{k}$, vì $\Gamma \cong \pi_1(M)$ là tầm thường.
:::

::: answer chk:scc-models
1. Vô hạn. Đường thẳng là $\mathbb{H}^3 \cap U$ với $\dim U = 2$, và mỗi không gian con tuyến tính có số chiều $3$ chứa $U$ cho một siêu phẳng.
2. Ta được $\cos c = \cos a \cos b$, là định lý Pythagoras trên mặt cầu.
3. Theo @eq:scc-angle-law, $\cosh c = (\cos\frac{\pi}{4} + \cos^2\frac{\pi}{4})/\sin^2\frac{\pi}{4} = 1 + \sqrt{2}$.
:::

::: answer chk:scc-spherical
1. Chỉ $S^4$. Số chiều là chẵn, và $\mathbb{R}P^4$ không định hướng được.
2. Không. Bình phương của phép quay là ánh xạ đồng nhất trong mặt phẳng của $x_3$, $x_4$ và có điểm bất động trên $S^3$, nhưng nó không là $1$.
3. Không. Chỉ $-1$ có thể có cấp $2$.
:::

::: answer chk:scc-lens
1. Ta có $L(8, 3) \cong L(8, 5)$, vì $5 \equiv -3$. Không gian $L(8, 1)$ không đẳng cự với chúng, vì $3 \not\equiv \pm 1$ theo môđun $8$.
2. Bốn. Có $120$ ô, $120 \cdot 12/2 = 720$ mặt và $120 \cdot 30/3 = 1200$ cạnh. Đặc trưng Euler của $S^3$ là $0$, nên có $1200 - 720 + 120 = 600$ đỉnh. Mỗi ô có $20$ đỉnh, và $120 \cdot 20/600 = 4$.
3. Nhóm con hoán tử của $Q_8$ là $\{1, -1\}$, không phải $Q_8$. Ảnh $\rho(Q_8)$ là nhóm abel. Vậy $H_1 = Q_8/\{1, -1\} \cong (\mathbb{Z}/2)^2$.
:::

::: answer chk:scc-bieberbach
1. Thương không compact, vì khoảng cách đến trục không đổi.
2. Trong Bước 1, nơi các hoán tử $h_i$ chỉ gồm hữu hạn phần tử, và trong Bước 3, nơi các phép tịnh tiến theo $(A - 1)^kc$ tiến đến $0$. Cũng trong Bước 4, cho chỉ số $m$.
3. Dàn là $L = \mathbb{Z}^2$, sinh bởi $\alpha^2$ và $\beta$, với chỉ số $2$.
:::

::: answer chk:scc-flat
1. Ta có $a = b = 1$, và diện tích là $\frac{1}{2}$.
2. Các dàn chữ nhật. Điểm là $it$, trong đó $t \ge 1$ là tỉ số của các cạnh.
3. Ta có $1 = |v_1|^2\operatorname{Im} z$ với $|v_1| = \frac{1}{2}$. Vậy $\operatorname{Im} z = 4$.
:::

::: answer chk:scc-hyperbolic
1. Hai lớp, mỗi lớp ba đỉnh. Mỗi lớp có tổng $3 \cdot 120° = 360°$, nên điều kiện được thỏa mãn. Kết quả là một xuyến phẳng.
2. Cả bốn đỉnh nằm trong một lớp, và $4 \cdot 90° = 360°$. Vậy điều kiện được thỏa mãn. Từ không định hướng được và $\chi = 1 - 2 + 1 = 0$, nên mặt là một chai Klein. Với $aabbcc$, cả sáu đỉnh nằm trong một lớp, nên góc phải là $60°$. Một hình lục giác như vậy nằm trong $\mathbb{H}^2$.
3. Ta có $\chi = 1 - 6 + 1 = -4$, nên giống là $3$. Góc là $\frac{2\pi}{12} = 30°$.
:::

::: answer chk:scc-computing
1. Ta có $\cosh\ell = 7$, nên $\ell = 2.63392$.
2. Không, vì $m = 2$ là số chẵn.
3. Ta có $z = 5 + i$, và $z - 5 = i$ nằm trong $D$. Đó là dàn vuông.
:::

## Bài tập

::: solution exr:scc-volume
Ta có $\mathrm{vol}(S^3) = 2\pi^2$, nên $\mathrm{vol}\,L(p, q) = \frac{2\pi^2}{p}$ và $\mathrm{vol}(\mathbb{R}P^3) = \pi^2$. Theo @thm:lgp-su2-so3, phần tử $\cos\frac{\theta}{2} + \sin\frac{\theta}{2}\,\mathbf{n}$ của $S^3$ ứng với phép quay một góc $\theta$. Khoảng cách từ nó đến $1$ là $\frac{\theta}{2}$, và đến $-1$ là $\pi - \frac{\theta}{2} \ge \frac{\theta}{2}$. Vậy với $K = 1$, phép quay có khoảng cách $\frac{\theta}{2}$ đến $1$. Mọi độ dài phải được nhân đôi. Thể tích trở thành $8\pi^2$, và $K = \frac{1}{4}$.
:::

::: solution exr:scc-area
1. Theo định lý của Gauss và Bonnet, $K \cdot \text{diện tích} = 2\pi\chi = 4\pi(1 - g)$. Vậy diện tích là $4\pi(g - 1)$ với $K = -1$ và $4\pi(g - 1)/|k|$ với $K = k$.
2. Một tam giác có diện tích $\pi - \frac{3\pi}{7} = \frac{4\pi}{7}$, và mặt có diện tích $8\pi$. Vậy $N = 14$. Kiểm tra lại: các tam giác có $21$ cạnh và $14 \cdot 3/14 = 3$ đỉnh, và $3 - 21 + 14 = -4 = \chi$.
:::

::: solution exr:scc-seven
Các lớp của các phần tử khả nghịch theo môđun $7$ dưới $q \mapsto -q$ và $q \mapsto q^{-1}$ là $\{1, 6\}$ và $\{2, 5, 4, 3\}$, vì $2 \cdot 4 \equiv 1$ và $3 \cdot 5 \equiv 1$. Theo @prop:scc-lens-isometry, có hai không gian khác nhau: $L(7, 1) \cong L(7, 6)$ và $L(7, 2) \cong L(7, 3) \cong L(7, 4) \cong L(7, 5)$.
:::

::: solution exr:scc-spherical-triangle
1. Nếu $\alpha + \beta \ge \pi$, thì khẳng định đúng vì $\gamma > 0$. Nếu không, $\cos c < 1$ và @eq:scc-angle-law cho $\cos\gamma < -\cos\alpha\cos\beta + \sin\alpha\sin\beta = \cos(\pi - \alpha - \beta)$. Hàm côsin giảm trên $[0, \pi]$, nên $\gamma > \pi - \alpha - \beta$.
2. Theo @thm:lgb-girard, diện tích là $3 \cdot \frac{2\pi}{3} - \pi = \pi$. Bốn tam giác như vậy lấp đầy mặt cầu, có diện tích $4\pi$. Chúng là các mặt của một khối tứ diện, được chiếu lên mặt cầu từ tâm của nó. Cạnh có $\cos c = (-\frac{1}{2} + \frac{1}{4})/\frac{3}{4} = -\frac{1}{3}$, nên $c = 1.91063$, tức là $109.47°$.
:::

::: solution exr:scc-hyperboloid
Cho $p \in \mathbb{H}^2$ là đỉnh có góc $\gamma$, và cho $u$, $v$ là các vectơ đơn vị tại $p$ dọc theo các cạnh. Theo @eq:rgeo-models, hai đỉnh kia là $x = \cosh a\,p + \sinh a\,u$ và $y = \cosh b\,p + \sinh b\,v$. Hai điểm $x$ và $y = \cosh t\,x + \sinh t\,w$ của một đường trắc địa có $\langle x, y \rangle = -\cosh t$. Vậy $\cosh c = -\langle x, y \rangle$. Với $\langle p, p \rangle = -1$, $\langle p, u \rangle = \langle p, v \rangle = 0$ và $\langle u, v \rangle = \cos\gamma = 1 - 2\sin^2\frac{\gamma}{2}$, ta được
$$ \cosh c = \cosh a\cosh b - \sinh a\sinh b\cos\gamma = \cosh(a - b) + 2\sinh a\sinh b\sin^2\tfrac{\gamma}{2} . $$
Thay $\cosh t = 1 + 2\sinh^2\frac{t}{2}$ vào hai vế, trừ đi $1$ và chia cho $2$.
:::

::: solution exr:scc-orientable
Cho $n$ lẻ và $A \in O(n+1)$ với $\det A = -1$. Vì $n + 1$ chẵn,
$$ \det(A - 1) = \det A\,\det(1 - A^T) = -\det(1 - A) = -\det(A - 1) . $$
Vậy $\det(A - 1) = 0$, và $A$ có một điểm bất động trên $S^n$. Do đó $\Gamma$ không chứa $A$ nào như vậy, và $\Gamma \subset SO(n+1)$. Các phần tử của $\Gamma$ bảo toàn định hướng của $S^n$, nên $S^n/\Gamma$ có một định hướng. Đây là phần 2 của @thm:svar-synge với $K = 1$.
:::

::: solution exr:scc-rpn
Mỗi $A \in O(n+1)$ giao hoán với $-1$, nên nó cảm sinh một phép đẳng cự của $\mathbb{R}P^n$. Điều này cho một đồng cấu từ $O(n+1)$ đến nhóm đẳng cự. Nó là toàn ánh, vì theo chứng minh của @thm:scc-killing-hopf, mỗi phép đẳng cự của thương nâng được lên thành một phép đẳng cự của $S^n$. Cho $A$ cảm sinh ánh xạ đồng nhất. Khi đó $Ax = \pm x$ với mỗi $x \in S^n$, và dấu là hằng vì $S^n$ liên thông. Vậy $A = \pm 1$, và hạt nhân là $\{1, -1\}$.

Với $n$ chẵn, ma trận $-1$ có định thức $-1$. Vậy mỗi lớp $\{A, -A\}$ chứa đúng một phần tử của $SO(n+1)$, và $SO(n+1) \to O(n+1)/\{1, -1\}$ là một đẳng cấu.
:::

::: solution exr:scc-even-order
1. Với $g \ne 1$, số Lefschetz $L(g) = \sum_k (-1)^k\operatorname{tr}\big(g \mid H_k(X; \mathbb{Q})\big)$ bằng $0$ theo @prop:lef-free-action, và $L(1) = \chi(X)$. Vậy
$$ \frac{\chi(X)}{|G|} = \frac{1}{|G|}\sum_{g \in G} L(g) = \sum_k (-1)^k\,\frac{1}{|G|}\sum_{g \in G}\operatorname{tr}\big(g \mid H_k(X; \mathbb{Q})\big) = \sum_k (-1)^k\dim H_k(X; \mathbb{Q})^G , $$
và đây là một số nguyên.
2. Ta có $\chi(S^n) = 2$ và $\chi(S^n \times S^n) = 4$. Vậy $|G|$ là ước của $2$ và của $4$. Ở đây phép đồng phôi cấp $2$ của $S^n$ không nhất thiết là $-1$, vì ta không giả thiết nó là phép đẳng cự.
3. Bốn ánh xạ $(x, y) \mapsto (\pm x, \pm y)$ là các phép đẳng cự. Mỗi ánh xạ trong số đó trừ $1$ đổi $x$ thành $-x$ hoặc $y$ thành $-y$, nên nó không có điểm bất động.
:::

::: solution exr:scc-klein-group
1. Ta có $\alpha^{-1}(x, y) = (x - \frac{a}{2}, -y)$, nên $\alpha\beta\alpha^{-1}(x, y) = \alpha(x - \frac{a}{2}, -y + b) = (x, y - b) = \beta^{-1}(x, y)$. Vậy $\alpha\beta = \beta^{-1}\alpha$ và $\alpha^{-1}\beta = \beta^{-1}\alpha^{-1}$. Với các quy tắc này, mọi lũy thừa của $\alpha$ chuyển được sang bên phải. Ánh xạ $\beta^l\alpha^m$ là $(x, y) \mapsto (x + \frac{ma}{2}, (-1)^my + lb)$, nên nó xác định $l$ và $m$.
2. Hai ánh xạ $\alpha^2$ và $\beta$ là các phép tịnh tiến theo $(a, 0)$ và $(0, b)$. Chúng sinh ra các phép tịnh tiến theo một dàn. Đó là các phần tử $\beta^l\alpha^m$ với $m$ chẵn, nên chỉ số là $2$.
3. Hai ánh xạ $\alpha$ và $\beta^2$ là các phần tử sinh của $K_{a,2b}$. Các phần tử của $\langle \alpha, \beta^2 \rangle$ là các $\beta^l\alpha^m$ với $l$ chẵn, nên chỉ số là $2$. Vậy $K_{a,2b}$ là một phủ hai lá của $K_{a,b}$, và chai Klein phủ chính nó khi xét như một không gian tôpô.
:::

::: solution exr:scc-quaternion
1. Ta có $\mathrm{vol}(M) = \frac{2\pi^2}{8} = \frac{\pi^2}{4}$. Vì $iji^{-1}j^{-1} = -1$, nhóm con hoán tử của $Q_8$ là $\{1, -1\}$, nên $H_1(M) \cong (\mathbb{Z}/2)^2$. Một phép nhân từ bên phải với một quaternion đơn vị giao hoán với các phép nhân từ bên trái, nên nó cảm sinh một phép đẳng cự của $M$. Trên $S^3$, các ánh xạ này tác động bắc cầu, nên chúng tác động bắc cầu trên $M$.

2. Như trong @thm:scc-killing-hopf, các phép đẳng cự của $M$ được cảm sinh bởi các $\psi \in O(4)$ chuẩn hóa nhóm các ánh xạ $\lambda_g(x) = gx$, $g \in Q_8$. Với $\psi(x) = pxq^{-1}$, ta có $\psi\lambda_g\psi^{-1} = \lambda_{pgp^{-1}}$. Vậy $p$ phải nằm trong $N = \{p : pQ_8p^{-1} = Q_8\}$, và $q$ tùy ý. Với $\psi(x) = p\bar{x}q^{-1}$, một phép tính cho $\psi\lambda_g\psi^{-1}(x) = x\,qg^{-1}q^{-1}$. Nếu đây là $\lambda_h$, thì $x = 1$ cho $h = qg^{-1}q^{-1}$, và $hx = xh$ với mọi $x$, nên $h = \pm 1$. Điều này sai với $g = i$. Vậy các $\psi$ này không xuất hiện.

Một ánh xạ $x \mapsto pxq^{-1}$ cảm sinh ánh xạ đồng nhất của $M$ khi và chỉ khi nó là một trong các $\lambda_g$. Khi đó $x = 1$ cho $g = pq^{-1}$, và $gx = pxq^{-1}$ với mọi $x$ cho $qx = xq$, nên $q = \pm 1$ và $p \in Q_8$. Vậy nhóm đẳng cự là $(N \times S^3)/(Q_8 \times \{1, -1\}) \cong N/Q_8 \times SO(3)$.

Phần tử $p$ nằm trong $N$ khi và chỉ khi $\rho(p)$ biến ba trục tọa độ thành chính chúng theo một thứ tự nào đó. Vậy $\rho(N)$ là nhóm gồm $24$ phép quay của hình lập phương, và $|N| = 48$. Nhóm $N/Q_8$ có $6$ phần tử. Nó tác động lên ba trục. Một phần tử biến mỗi trục thành chính nó thì nằm trong $\rho(Q_8)$, nên tác động là đơn ánh và $N/Q_8 \cong S_3$.
:::

::: solution exr:scc-noncompact
Ta có $M = \mathbb{R}^2/\Gamma$, và $\Gamma$ rời rạc và tác động tự do. Gọi $L$ là nhóm gồm các phép tịnh tiến của nó. Nếu $L$ có hai phép tịnh tiến độc lập, thì thương sẽ compact. Vậy $L$ là tầm thường hoặc được sinh bởi một phép tịnh tiến $t \ne 1$. Như trong chứng minh của @prop:scc-flat-surfaces, các phần tử khác của $\Gamma$ là các phép đối xứng trượt, và bình phương của một phép đối xứng trượt là một phép tịnh tiến khác $1$.

Nếu $L = 1$, thì $\Gamma = 1$ và $M$ là mặt phẳng. Nếu $\Gamma = L \ne 1$, thì $M$ là mặt trụ với $c$ là độ dài của $t$. Nếu không, cho $\gamma(x, y) = (x + s, -y)$ nằm trong $\Gamma$. Khi đó $\gamma^2 \in L$ có hướng dọc theo trục $x$, nên $L$ gồm các phép tịnh tiến theo các bội của một $(c', 0)$ nào đó, và $2s \in c'\mathbb{Z}$. Nếu $s \in c'\mathbb{Z}$, thì tích của một phép tịnh tiến của $L$ với $\gamma$ có các điểm bất động. Vậy $s \in \frac{c'}{2} + c'\mathbb{Z}$, và sau khi thay đổi $\gamma$ bởi $L$, ta có $s = \frac{c'}{2}$. Khi đó $\gamma^2$ sinh ra $L$, và $\Gamma = L \cup L\gamma = \langle\gamma\rangle$. Vậy $M$ là dải Möbius với $c = \frac{c'}{2}$.

Mặt phẳng co rút về một điểm. Trong các trường hợp khác, các ánh xạ $f_t(x, y) = (x, (1 - t)y)$, $0 \le t \le 1$, giao hoán với $\Gamma$. Vậy chúng xác định một phép co rút biến dạng của $M$ lên ảnh của đường thẳng $y = 0$, là một đường trắc địa đóng có độ dài $c$.
:::

::: solution exr:scc-hw-homology
Ta viết $H_1$ theo phép cộng. Chứng minh của @prop:scc-hantzsche-wendt cho $2[e_i] = 0$, $2[a] = [e_1]$, $2[b] = [e_2]$, $2[c] = [e_3]$ và $[a] + [b] = -[e_3] + [c] = -[c]$. Vậy $[a]$ và $[b]$ sinh ra $H_1$, và cả hai có cấp là ước của $4$. Do đó $H_1$ là một thương của $(\mathbb{Z}/4)^2$.

Bây giờ định nghĩa $f \colon \Gamma \to \mathbb{Z}/4$ bởi $f(vw) = 2(v_1 + v_3) + f(w)$ với $v \in \mathbb{Z}^3$ và $w \in \{1, a, b, c\}$, trong đó $f(1) = 0$, $f(a) = 1$, $f(b) = 0$ và $f(c) = -1$. Các phần quay chỉ làm thay đổi các dấu của $v$, và $2 = -2$ trong $\mathbb{Z}/4$. Vậy $f(wv) = f(vw)$, và chỉ cần kiểm tra các tích của $a$, $b$, $c$:

| Tích | $a^2$ | $b^2$ | $c^2$ | $ab$ | $ba$ | $ac$ | $ca$ | $bc$ | $cb$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Phép tịnh tiến $v$ | $e_1$ | $e_2$ | $e_3$ | $(0,0,-1)$ | $(-1,1,0)$ | $(1,0,-1)$ | $(0,-1,0)$ | $(-1,0,0)$ | $(0,-1,1)$ |
| Phần tử $w$ | $1$ | $1$ | $1$ | $c$ | $c$ | $b$ | $b$ | $a$ | $a$ |
| $f$ | $2$ | $0$ | $2$ | $1$ | $1$ | $0$ | $0$ | $-1$ | $-1$ |

Trong mỗi cột, dòng cuối là tổng các giá trị của hai nhân tử. Vậy $f$ là một đồng cấu. Phép hoán vị vòng quanh $x \to y \to z \to x$ của các tọa độ biến $a$ thành $b$, $b$ thành $c$ và $c$ thành $a$. Vậy cũng có một đồng cấu $f'$ với $f'(b) = 1$, $f'(c) = 0$ và $f'(a) = -1$. Ánh xạ $(f, f')$ biến $a$ thành $(1, -1)$ và $b$ thành $(0, 1)$, nên nó là toàn ánh lên $(\mathbb{Z}/4)^2$. Do đó $H_1 \cong (\mathbb{Z}/4)^2$.
:::

::: solution exr:scc-opposite
Đặt $s_j = v_jv_{j+1}$, theo môđun $N$. Phép tịnh tiến biến $s_{j+N/2}$ thành $s_j$ và $v_{j+N/2}$ thành $v_{j+1}$. Vậy $v_i$ được dán với $v_{i - (N/2 - 1)}$, và số lớp là ước chung lớn nhất của $\frac{N}{2} - 1$ và $N$. Nó cũng là ước chung lớn nhất của $\frac{N}{2} - 1$ và $2$, vì $N = 2(\frac{N}{2} - 1) + 2$. Các phép ghép cạnh bằng phép tịnh tiến cho một từ định hướng được.

1. Số $\frac{N}{2} - 1 = 2g - 1$ là lẻ, nên có một lớp, và góc là $\frac{2\pi}{4g} = \frac{\pi}{2g}$. Theo @eq:scc-regular, $\cosh R = \cot^2\frac{\pi}{4g}$. Hơn nữa $\chi = 1 - 2g + 1$, nên giống là $g$.
2. Số $\frac{N}{2} - 1 = 2g$ là chẵn, nên có hai lớp, mỗi lớp có $2g + 1$ đỉnh. Góc là $\frac{2\pi}{2g + 1}$. Hơn nữa $\chi = 2 - (2g + 1) + 1 = 2 - 2g$, nên giống là $g$. Với $g = 1$, góc là $120°$, và ta có hình lục giác của $\mathbb{R}^2$ và một xuyến phẳng.
:::

::: solution exr:scc-seifert-weber
Các mặt kề với $1$ là $0$, $2$, $5$, $3'$, $4'$. Các mặt kề với các mặt khác $2, \dots, 5$ suy ra từ đó bằng các bước trong vòng $1, 2, 3, 4, 5$. Ta dùng chiều xoay mà với nó, phép dán $0' \to 0$ biến cạnh kề với mặt $2'$ thành cạnh kề với mặt $1$. Khi đó nó biến $(i + 1)'$ thành $i$. Phép dán $1' \to 1$ biến các mặt kề $0', 2', 3, 4, 5'$ của $1'$ thành các mặt kề $2, 4', 5, 3', 0$ của $1$. Các phép dán khác suy ra bằng các bước trong vòng. Chiều xoay kia là ảnh qua gương.

Viết $fg$ cho cạnh giữa hai mặt $f$ và $g$. Mỗi lần, ta đi qua mặt thứ hai. Ta được dãy
$$ 01 \to 1'5' \to 53' \to 32 \to 2'0' \to 01 , $$
nên năm cạnh này là một lớp. Các bước trong vòng cho bốn lớp nữa có dạng này. Chúng chứa năm cạnh $0i$, năm cạnh $0'i'$, năm cạnh $i(i+1)$, năm cạnh $i'(i+1)'$, và năm trong số mười cạnh $ij'$. Năm cạnh còn lại là lớp cuối cùng
$$ 13' \to 35' \to 52' \to 24' \to 41' \to 13' . $$
Chương trình `Dodecahedron` tìm được cùng các số đó. Theo @thm:scc-gluing, kết quả $X$ là một đa tạp đóng có số chiều $3$, nên $\chi(X) = 0$ theo @thm:pdual-closed. Nó có một ô có số chiều $3$, sáu mặt và sáu cạnh. Vậy số đỉnh $V$ thỏa mãn $V - 6 + 6 - 1 = 0$, và $V = 1$.
:::

::: solution exr:scc-buser
Đặt $\mu = |A - 1| \le \frac12$. Ma trận $(A - 1)^T(A - 1) = 2 - A - A^T$ đối xứng và giao hoán với $A$. Không gian $E$ là không gian riêng của nó ứng với trị riêng lớn nhất $\mu^2$. Vậy $A$ biến $E$ và $E^\perp$ thành chính chúng, và có một $\mu' < \mu$ với $|(A - 1)x| \le \mu'|x|$ trên $E^\perp$. Chọn $\eta > 0$ với $\eta < \frac{1}{12}(\mu - \mu')$. Nói riêng $\eta < \frac{1}{24}$. Viết $b = b' + b''$ với $b' \in E$ và $b'' \in E^\perp$.

Gọi $S$ là tập các $h \in \Gamma$ với $|B - 1| \le \eta$ và $|b''| < |b'|$. Theo Bước 2 với một vectơ đơn vị $u \in E$, nó khác rỗng. Vì $\Gamma$ rời rạc, có một $h \in S$ với $|b|$ nhỏ nhất, và $b \ne 0$. Cho $[g, h]$ có các phần $C$ và $c$. Theo @eq:scc-commutator, $|C - 1| \le 2\mu\eta \le \eta$. Theo @eq:scc-commutator-shift, $c = (A - 1)b + e$ với $|e| \le \eta|a| + 2\mu\eta(|a| + |b|)$. Nếu $B = 1$, thì $e = 0$. Nếu $B \ne 1$, thì $h$ cũng có phần quay nhỏ và khác $1$, nên $|a| \le |b|$ theo cách chọn $g$, và $|e| \le 3\eta|b|$. Trong cả hai trường hợp
$$ |c'| - |c''| \ge \mu|b'| - \mu'|b''| - 2|e| \ge (\mu - \mu')|b'| - 6\eta|b| \ge (\mu - \mu' - 12\eta)|b'| > 0 , $$
vì $|b| \le \sqrt{2}\,|b'| \le 2|b'|$. Vậy $[g, h] \in S$. Nhưng $|c| \le (\frac12 + 3\eta)|b| < |b|$, mâu thuẫn với cách chọn $h$.

Vậy mỗi phần tử với $|A - 1| \le \frac12$ là một phép tịnh tiến. Chứng minh này dùng hai phần tử ngắn nhất và một hoán tử, và không dùng bổ đề nào về các ma trận giao hoán. Chứng minh trong bài dùng nhiều hoán tử, trước hết cho thấy rằng các phần quay nhỏ giao hoán với nhau, và cần $|A - 1| < \frac14$. Khi đọc bài báo, bạn hãy tìm ba điều: những phép quay nào được coi là nhỏ, phần tử nào được chọn làm phần tử ngắn nhất, và thương compact được dùng ở đâu.
:::

::: solution exr:scc-wolf
Sai khác đẳng cấu, các nhóm là các nhóm sau đây và các tích trực tiếp của chúng với một nhóm cyclic $\mathbb{Z}/m$ có cấp nguyên tố cùng nhau với cấp của nhóm.

1. Nhóm tầm thường. Với nhân tử $\mathbb{Z}/m$, nó cho mọi nhóm cyclic.
2. Các nhóm $Q_{4n}$, $n \ge 2$, có cấp $4n$, sinh bởi $e^{i\pi/n}$ và $j$ trong $SU(2)$.
3. Các nghịch ảnh $\mathcal{T}^*$, $\mathcal{O}^*$, $\mathcal{I}^*$ trong $SU(2)$ của các nhóm quay của khối tứ diện, hình lập phương và khối hai mươi mặt, có các cấp $24$, $48$ và $120$.
4. Các nhóm $D_{2^k(2n+1)} = \langle x, y \mid x^{2^k} = y^{2n+1} = 1,\ xyx^{-1} = y^{-1} \rangle$ với $k \ge 3$ và $n \ge 1$.
5. Các nhóm $T'_{8 \cdot 3^r}$ với $r \ge 2$. Chúng được sinh bởi $Q_8$ và một phần tử $z$ cấp $3^r$ với $ziz^{-1} = j$, $zjz^{-1} = k$, $zkz^{-1} = i$.

Việc danh sách là đầy đủ là định lý trong nguồn. Ta kiểm tra các tác động. Ánh xạ $x \mapsto pxq$ với các quaternion đơn vị $p$, $q$ có một điểm bất động $x$ khi và chỉ khi $p = xq^{-1}x^{-1}$, tức là khi $\operatorname{Re} p = \operatorname{Re} q$. Khi đó $p$ và $q$ có cùng cấp.

*Các nhóm từ 1 đến 3* là các nhóm con của $SU(2)$ và tác động bằng phép nhân từ bên trái.

*Nhóm 4.* Cho $y$ tác động bởi $p = e^{2\pi i/(2n+1)}$ từ bên trái, và $x$ bởi $p = j$ từ bên trái và $q = e^{2\pi i/2^k}$ từ bên phải. Các hệ thức đúng, vì $j^{2^k} = 1$ với $k \ge 2$. Xét $y^sx^t$. Nếu $t$ lẻ, thì $p$ trực giao với $1$ và có cấp $4$, nhưng $q$ có cấp $2^k \ge 8$. Nếu $t$ chẵn, thì $p = \pm e^{2\pi is/(2n+1)}$ và cấp của $q$ là một lũy thừa của $2$. Nếu hai cấp bằng nhau, thì $p = \pm 1$, nên $q = p$. Bây giờ $p = (-1)^{t/2}$, và $q = e^{2\pi it/2^k}$. Nếu $q = 1$, thì $2^k$ là ước của $t$, và phần tử là $1$. Nếu $q = -1$, thì $t$ là một bội lẻ của $2^{k-1}$, nên $\frac{t}{2}$ chẵn và $p = 1$, mâu thuẫn. Vậy tác động là tự do, và nó trung thành.

*Nhóm 5.* Cho $Q_8$ tác động từ bên trái. Cho $z$ tác động bởi $p = -\frac{1}{2}(1 + i + j + k)$ từ bên trái, có cấp $3$ và cho $pip^{-1} = j$, $pjp^{-1} = k$, $pkp^{-1} = i$, và bởi $q = e^{2\pi i/3^r}$ từ bên phải. Xét $hz^t$ với $h \in Q_8$. Nếu $3$ không là ước của $t$, thì $p \in \mathcal{T}^*$ có cấp $3$ hoặc $6$, và $q$ có cấp $3^r \ge 9$. Nếu $3$ là ước của $t$, thì $p = h$ có cấp $1$, $2$ hoặc $4$, và cấp của $q$ là một lũy thừa của $3$. Vậy cả hai là $1$, và phần tử là $1$.

*Nhân tử* $\mathbb{Z}/m$ tác động bởi $e^{2\pi i/m}$ từ bên phải. Tác động này giao hoán với các ánh xạ khác, vì các nhân tử bên phải của chúng là các số phức. Với một tích của $g$ và một phần tử của $\mathbb{Z}/m$, ta so sánh $p$ với $qq'$, trong đó $q'$ là một căn bậc $m$ của $1$. Các cấp của $p$ và $q$ nguyên tố cùng nhau với $m$. Vậy nếu $p$ và $qq'$ có cùng cấp, thì $q' = 1$, và khi đó $g$ có một điểm bất động, nên $g = 1$.
:::

::: solution exr:scc-words
Dùng `Lengths(8)` của gói `examples/G8/spaceforms`. Hàm này duyệt qua $8(1 + 7 + \dots + 7^7) = 7\,686\,400$ từ. Các số $\alpha$ và $\beta/\sqrt{u}$ của @prop:scc-octagon-lengths được lưu dưới dạng các tổ hợp nguyên của $1, \varepsilon, \varepsilon^2, \varepsilon^3$, nên các độ dài bằng nhau được nhận ra một cách chính xác.

| $(m, n)$ | $\ell$ | số chữ cái | | $(m, n)$ | $\ell$ | số chữ cái |
| --- | --- | --- | --- | --- | --- | --- |
| $(1, 1)$ | $3.05714$ | $1$ | | $(9, 6)$ | $7.10738$ | $4$ |
| $(3, 2)$ | $4.89690$ | $2$ | | $(9, 7)$ | $7.26316$ | $4$ |
| $(5, 3)$ | $5.82807$ | $2$ | | $(11, 8)$ | $7.59569$ | $4$ |
| $(5, 4)$ | $6.11428$ | $2$ | | $(13, 9)$ | $7.88069$ | $3$ |
| $(7, 5)$ | $6.67201$ | $3$ | | $(15, 10)$ | $8.13008$ | $4$ |

Theo @prop:scc-octagon-lengths, mỗi độ dài ứng với một cặp có $m$ lẻ và $|m - n\sqrt{2}| \le 1$. Hàm `Candidates` liệt kê các cặp này theo thứ tự của $m + n\sqrt{2}$. Mười cặp của bảng là mười cặp đầu tiên của danh sách đó, và mỗi cặp đều xuất hiện. Vậy danh sách không có chỗ trống. Các từ có không quá $4$ chữ cái đã đủ. Độ dài $6.11428$ gấp hai lần độ dài nhỏ nhất: nó là đường trắc địa ngắn nhất được đi hai vòng.
:::

::: solution exr:scc-lean
Từ $AA^T = 1$, ta được $A - 1 = A(1 - A)^T$. Định thức của ma trận chuyển vị không đổi, và một ma trận cỡ $3$ có $\det(-X) = -\det X$.

```lean
open Matrix in
example (A : Matrix (Fin 3) (Fin 3) ℝ) (h : A * Aᵀ = 1) (hd : A.det = 1) :
    (A - 1).det = 0 := by
  have h₁ : A - 1 = A * (1 - A)ᵀ := by
    rw [transpose_sub, transpose_one, mul_sub, mul_one, h]
  have h₂ : (A - 1).det = (1 - A).det := by
    conv_lhs => rw [h₁, det_mul, hd, one_mul, det_transpose]
  have h₃ : (1 - A).det = -(A - 1).det := by
    rw [← neg_sub A 1, det_neg]
    norm_num
  linarith
```
:::

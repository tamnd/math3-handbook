---
title: "Lời giải"
source: content/T5-local-fields/07-ramification-groups/solutions.md
source_hash: "431c94bf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lrmg-opening
1. Hiệu $\sigma(\Pi) - \Pi = -2\sqrt2$ có định giá $3$.
2. Tổng là $2 + 4 + 2 = 8$. Đa thức tối tiểu là $g(x) = (x + 1)^4 + 1$, nên $g'(\Pi) = 4\zeta^3$ cũng có định giá $8$. Đây không phải là ngẫu nhiên, vì $g'(\Pi)$ là tích của các $\Pi - \sigma_a(\Pi)$.
3. Có. Vì $3 \cdot 7 = 21 \equiv 5 \pmod 8$ nên $\sigma_3\sigma_7 = \sigma_5$.
:::

::: answer chk:lrmg-monogenic
1. Cả hai câu trả lời đều là không. Vì $(i\sqrt3)^2 = -3$, vành thứ nhất có hạng $2$ trên $\mathbb{Z}_3$, còn $\mathcal{O}_L$ có hạng $4$. Vành thứ hai là $\mathbb{Z}_3[i]$, cũng có hạng $2$.
2. Chẳng hạn $x = \zeta_3 + \sqrt2$. Với $h(X) = X^2 + X + 1$, ta được $h(x) = 2 + \sqrt2(2\zeta_3 + 1)$, có định giá $v_L = 1$.
3. Đó là bước chuyển sang một $x$ với $v_L(h(x)) = 1$. Khi $e = 1$, chỉ có $j = 0$ xuất hiện trong @eq:lrmg-basis, nên mỗi $a$ trong lớp $\alpha$ đều là một phần tử sinh.
:::

::: answer chk:lrmg-lower
1. Nhóm $G_0$ là nhóm Galois của $L$ trên $\mathbb{Q}_2(\sqrt5)$, có cấp $2$. Phần tử không tầm thường của nó biến $\Pi = \sqrt3 - 1$ thành $-\sqrt3 - 1$. Hiệu của chúng có định giá $v_L(2) = 2$. Do đó $G_{-1} = G$, $G_0 = G_1$ có cấp $2$, và $G_2 = 1$.
2. Ta có $\mathcal{O}_L = \mathcal{O}_K[\Pi]$, nên $i_G(\sigma) = v_L(\sigma(\Pi) - \Pi) = v_L(a - 2\Pi)$. Điểm nhảy là $i_G(\sigma) - 1$.
3. Phần tử $\Pi$ sinh ra $\mathcal{O}_L$ trên $\mathcal{O}_{L_0}$, nhưng nói chung không sinh ra $\mathcal{O}_L$ trên $\mathcal{O}_K$. Với $L = \mathbb{Q}_3(i, \sqrt3)$, lấy $\sigma$ sao cho $\sigma(i) = -i$ và $\sigma(\sqrt3) = \sqrt3$. Khi đó $\frac{\sigma(\Pi)}\Pi = 1$ với $\Pi = \sqrt3$, nhưng $\sigma \notin G_0$.
:::

::: answer chk:lrmg-quotients
1. Ta có $\frac{\sigma_4(\Pi)}\Pi - 1 = \frac{\zeta^4 - \zeta}\Pi = \frac{\zeta(\zeta^3 - 1)}\Pi$. Ở đây $\zeta^3 - 1 = \Pi^3 + 3\Pi^2 + 3\Pi \equiv \Pi^3 \pmod{\Pi^4}$, vì $v_L(3) = 6$. Do đó thương này đồng dư với $\Pi^2$ modulo $\Pi^3$, và $\theta_2(\sigma_4) = 1$.
2. Ta có $\lvert G_0 \rvert = e = 20$, và $G_1$ có cấp $5$, là lũy thừa của $5$ trong $20$.
3. Nhóm $G_1$ là một $2$-nhóm nằm trong một nhóm cấp lẻ, nên $G_1 = 1$. Khi đó $e = \lvert G_0 \rvert$ là số lẻ, và mở rộng phân nhánh hiền.
:::

::: answer chk:lrmg-herbrand
1. Nhóm Galois của $L/M$ là $\{1, \sigma_5\}$ với điểm nhảy $3$. Do đó $\varphi_{L/M}(u) = u$ khi $u \leq 3$ và $\varphi_{L/M}(u) = 3 + \frac{u - 3}2$ khi $u \geq 3$. Ảnh của $G_1$ có số thứ tự $\varphi_{L/M}(1) = 1$, và đây là điểm nhảy của $\mathbb{Q}_2(i)$.
2. Giá trị cần tìm là $\frac u{e'}$, vì $G_t = 1$ với mọi $t > 0$.
3. Các tự đẳng cấu $\sigma_2, \sigma_5, \sigma_8$ có ảnh là $s$, và mỗi tự đẳng cấu đó có $i_G = 1$. Tổng chia cho $e(L/M) = 3$ là $1$. Trong $M$, phần tử đơn trị hóa $\zeta_3 - 1$ được biến thành $\zeta_3^{-1} - 1$. Hiệu của chúng có định giá $1$, nên $i_{G/H}(s) = 1$.
:::

::: answer chk:lrmg-upper
1. Các trường là $\mathbb{Q}_2(\sqrt3)$ và $\mathbb{Q}_2(\sqrt7)$. Vì $21 \equiv 5 \pmod 8$, trường thứ ba là $\mathbb{Q}_2(\sqrt5)$, với điểm nhảy $-1$.
2. Ta có $G^v = S_3$ khi $-1 \leq v \leq 0$, $G^v = A_3$ khi $0 < v \leq \frac32$, và $G^v = 1$ khi $v > \frac32$.
3. Số $\varphi(t) = \frac{9 + 3(t - 1)}9 = 1 + \frac{t - 1}3$ là một số nguyên, nên $t \equiv 1 \pmod 3$.
:::

::: answer chk:lrmg-cyclotomic
1. Các điểm nhảy dưới là $0$ và $4$, các điểm nhảy trên là $0$ và $1$.
2. Đẳng thức $a - 1 = -2$ cho $i_G(\sigma_{-1}) = 2$. Với $n = 3$, trường cố định của $\{1, \sigma_{-1}\}$ là $\mathbb{Q}_2(\sqrt2)$, với điểm nhảy $2$.
3. Ta có $G^{5/2} = G(3)$. Nhóm này gồm các $a$ modulo $81$ với $a \equiv 1 \pmod{27}$, nên có cấp $3$.
:::

::: answer chk:lrmg-norm-index
1. Chuẩn của $\sqrt3$ là $-3$. Mở rộng này phân nhánh hiền, nên các chuẩn khả nghịch là các phần tử khả nghịch có lớp trong $\mathbb{F}_3^\times$ là một bình phương. Đó là các phần tử của $1 + 3\mathbb{Z}_3$. Nhóm chuẩn là $\langle -3 \rangle \times (1 + 3\mathbb{Z}_3)$, có chỉ số $2$.
2. Hàm $s(m) = \lfloor \frac{m + 4}3 \rfloor$ nhận các giá trị $1, 1, 2, 2, 2$.
3. Trong trường hợp phân nhánh hiền, giả thiết này được dùng cho cấp của $k^\times$. Trong trường hợp hoang dã, ánh xạ $x \mapsto x^p$ trên $k$ là toàn ánh vì $k$ hữu hạn, và ảnh của $x^p - \beta x$ có chỉ số $p$ vì hạt nhân có $p$ phần tử.
:::

::: answer chk:lrmg-computing
1. Các điểm là $(1, 1)$ và $(2, 0)$, vì $v_L(c_1) = \min(2 + 1 - 2, 2 + 2 - 2) = 1$. Có một cạnh với hệ số góc $-1$, nên điểm nhảy là $1$. Các nghiệm là $1 \pm \sqrt3$, và trường là $\mathbb{Q}_2(\sqrt3)$.
2. Ta có $c_n = a_n = 1$. Hệ số của $x$ trong $g(\Pi x + \Pi)$ là $\Pi g'(\Pi)$, nên $c_1 = \frac{g'(\Pi)}{\Pi^{n - 1}}$.
3. Giá trị $\varphi(1) = 1$ cho $g_1 = g_0$, và hệ số góc cuối cùng cho $g_0 = 8$. Khi đó $g_2 + g_3 = 8 \cdot \frac12 = 4$. Các cấp là lũy thừa của $2$ với $g_2 \geq g_3$, nên danh sách là $8, 8, 2, 2, 1$.
:::

## Bài tập

::: solution exr:lrmg-zeta-five
Mở rộng này phân nhánh hoàn toàn và có bậc $p - 1$, với $\Pi = \zeta - 1$. Với $a \neq 1$, số $\zeta^{a - 1}$ cũng là một căn nguyên thủy bậc $p$ của đơn vị. Do đó $\sigma_a(\Pi) - \Pi = \zeta(\zeta^{a - 1} - 1)$ có định giá $1$. Vậy $G_{-1} = G_0 = G$ và $G_1 = 1$. Hàm Herbrand là $\varphi(u) = \frac u{p - 1}$ với $u \geq 0$, tức là $\frac u4$ khi $p = 5$. Khi $p = 2$, trường này là $\mathbb{Q}_2$, và $G = 1$.
:::

::: solution exr:lrmg-sqrt-three
Hiệu $\sigma(\sqrt3) - \sqrt3 = -2\sqrt3$ có định giá $1$, nên điểm nhảy là $0$. Trong trường hợp tổng quát, cấp của $G$ là $2$, nên $p$-nhóm $G_1$ là tầm thường khi $p$ lẻ. Mở rộng là phân nhánh, nên $G_0 = G$. Vậy điểm nhảy là $0$.
:::

::: solution exr:lrmg-phi-nine
Cấp của $G_0, \dots, G_3$ lần lượt là $6, 3, 3, 1$. Do đó các giá trị của $\varphi$ là $0$, $\frac12$, $1$ và $\frac76$. Hệ số góc là $\frac12$ khi $0 < u < 2$ và là $\frac16$ khi $u > 2$. Hàm ngược có các hệ số góc $2$ và $6$. Do đó $\psi(1) = 2$ và $\psi(2) = 2 + 6 = 8$. Số $8$ là điểm nhảy dưới tiếp theo trong $\mathbb{Q}_3(\zeta_{27})$.
:::

::: solution exr:lrmg-norms-unramified
Mở rộng này không phân nhánh và có bậc $2$. Theo @prop:lunr-norm-units, mỗi phần tử khả nghịch là một chuẩn, và định giá của một chuẩn là số chẵn. Do đó nhóm chuẩn gồm các lớp $1, 3, 5, 7$. Số $2$ không phải là một chuẩn. Phần tử $2 + \sqrt5$ có chuẩn $4 - 5 = -1$.
:::

::: solution exr:lrmg-subgroup-upper
Nhóm $H$ có điểm nhảy dưới $2$. Hàm Herbrand ứng với nhóm con này bằng $u$ cho đến điểm $2$, nên điểm nhảy trên của nó cũng là $2$. Do đó $H^v = H$ khi $v \leq 2$ và $H^v = 1$ khi $v > 2$. Các điểm nhảy trên của $G$ là $0$ và $1$, và $G^v = H$ khi $0 < v \leq 1$. Do đó $H \cap G^v$ là $H$ khi $v \leq 1$ và là $1$ khi $v > 1$. Hai nhóm này khác nhau khi $1 < v \leq 2$.

Trường con bậc ba ứng với nhóm thương theo $\{1, \sigma_8\}$. Theo @thm:lrmg-upper, ảnh của $G^v$ có cấp $3$ khi $v \leq 1$ và có cấp $1$ khi $v > 1$. Do đó điểm nhảy trên là $1$. Với mở rộng bậc ba này, điểm nhảy dưới là $\psi(1) = 1$, vì hàm Herbrand của nó là $u$ cho đến điểm nhảy dương đầu tiên.
:::

::: solution exr:lrmg-biquadratic
1. Các trường con là $\mathbb{Q}_2(\sqrt2)$, $\mathbb{Q}_2(\sqrt3)$ và $\mathbb{Q}_2(\sqrt6)$, với các điểm nhảy lần lượt là $2, 1, 2$. Như trong @ex:lrmg-composite, $G^v = G$ khi $v \leq 1$. Khi $1 < v \leq 2$, đó là nhóm cấp $2$ có trường cố định $\mathbb{Q}_2(\sqrt3)$, và khi $v > 2$, đó là $1$. Các điểm nhảy trên là $1$ và $2$. Các điểm nhảy dưới là $\psi(1) = 1$ và $\psi(2) = 1 + 2 = 3$.
2. Các trường con $\mathbb{Q}_2(\sqrt2)$, $\mathbb{Q}_2(\sqrt5)$, $\mathbb{Q}_2(\sqrt{10})$ có các điểm nhảy lần lượt là $2, -1, 2$. Do đó các điểm nhảy trên là $-1$ và $2$, và $G_0$ có cấp $2$. Khi đó $\varphi(u) = u$ cho đến $2$, và các điểm nhảy dưới cũng là các số đó.
3. Gọi các điểm nhảy là $v_1 \leq v_2 \leq v_3$. Khi $v > v_2$, nhóm $G^v$ tầm thường trên hai trường bậc hai khác nhau, theo @thm:lrmg-upper. Hai trường này sinh ra $L$, nên $G^v = 1$. Khi đó $G^v$ cũng tầm thường trên trường thứ ba, và $v_3 \leq v_2$.
:::

::: solution exr:lrmg-tame
Gọi $p$ là đặc số của $k$. Khi $p = 0$, mọi mở rộng đều phân nhánh hiền và $G_1 = 1$. Giả sử $p > 0$. Mở rộng phân nhánh hiền khi và chỉ khi $e = \lvert G_0 \rvert$ nguyên tố cùng nhau với $p$. Theo @cor:lrmg-structure, $G_1$ là $p$-nhóm con Sylow của $G_0$. Do đó điều kiện này có nghĩa là $G_1 = 1$.

Nhóm $G_1$ là nhóm con chuẩn tắc của $G$. Với $M = L^{G_1}$, nhóm quán tính của $M/K$ là ảnh $G_0/G_1$ của $G_0$, theo @thm:lrmg-herbrand với $u = 0$. Cấp của nó nguyên tố cùng nhau với $p$, nên $M/K$ phân nhánh hiền. Cho $M'/K$ là một mở rộng phân nhánh hiền trong $L$ và $H' = \operatorname{Gal}(L/M')$. Khi đó $e(M'/K) = \frac{\lvert G_0 \rvert}{\lvert G_0 \cap H' \rvert}$ nguyên tố cùng nhau với $p$. Do đó $G_0 \cap H'$ chứa một $p$-nhóm con Sylow của $G_0$. Nhóm con đó là $G_1$, vì chỉ có một nhóm như thế. Từ $G_1 \subseteq H'$ ta được $M' \subseteq M$.
:::

::: solution exr:lrmg-artin-schreier
Ta xét ngay trường hợp $t^{-m}$. Vì $y^p - y$ có cực điểm, ta có $v_L(y) < 0$, và khi đó $v_L(y^p - y) = p\,v_L(y)$. Do đó $p\,v_L(y) = -m\,e(L/K)$. Vì $p$ không là ước của $m$, số nguyên tố này là ước của $e(L/K) \leq [L : K] \leq p$. Vậy $L/K$ phân nhánh hoàn toàn và có bậc $p$, và $v_L(y) = -m$. Khi $m = 1$, phần tử $\frac1y$ là một phần tử đơn trị hóa.

Chọn các số nguyên $b, c$ với $-mb + pc = 1$. Khi đó $\Pi = y^bt^c$ là một phần tử đơn trị hóa, và $p \nmid b$. Với $\sigma(y) = y + a$ và $a \neq 0$, ta có
$$ \frac{\sigma(\Pi)}\Pi = \Bigl( 1 + \frac ay \Bigr)^b \equiv 1 + \frac{ab}y \pmod{\Pi^{m + 1}} . $$
Ở đây $ab \neq 0$ trong $\mathbb{F}_p$, nên $\frac{\sigma(\Pi)}\Pi - 1$ có định giá $m$. Theo phần 6 của @prop:lrmg-lower, $\sigma \in G_m$ và $\sigma \notin G_{m + 1}$. Vậy điểm nhảy là $m$. Do đó khi đặc số là $p$, các điểm nhảy của các mở rộng bậc $p$ không bị chặn.
:::

::: solution exr:lrmg-a5-s4
1. Nhóm $A_5$ là nhóm đơn và không phải là nhóm abel, nên nó không giải được. Theo @cor:lrmg-solvable, nó không thể xuất hiện.
2. Các nhóm con chuẩn tắc của $S_4$ là $1$, $V$, $A_4$ và $S_4$, với $V$ có cấp $4$. Nhóm thương $S_4/G_0$ là nhóm cyclic, nên $G_0$ là $A_4$ hoặc $S_4$. Nhóm $G_1$ là một $p$-nhóm con chuẩn tắc của $S_4$, nên $G_1$ là $1$, hoặc là $V$ với $p = 2$. Nhóm thương $G_0/G_1$ là nhóm cyclic. Các nhóm $A_4$, $S_4$ và $S_4/V \cong S_3$ không phải là nhóm cyclic. Vậy $G_0 = A_4$, $G_1 = V$ và $p = 2$.
3. Đa thức $x^4 + 2x + 2$ là một đa thức Eisenstein. Do đó nó bất khả quy, và $4$ là ước của cấp của nhóm $G$. Các điểm $(0, 2), (1, 3), (3, 0)$ cho đa giác Newton của $y^3 - 8y - 4$, gồm một cạnh với hệ số góc $-\frac23$. Do đó các nghiệm $y$ có định giá $\frac23$ và có bậc $3$, và $3$ là ước của cấp của $G$. Các nhóm con của $S_4$ có cấp chia hết cho $12$ là $A_4$ và $S_4$. Biệt thức là $16 \cdot 101$ với $101 \equiv 5 \pmod 8$, nên nó không phải là một bình phương trong $\mathbb{Q}_2$. Vậy $G$ không nằm trong $A_4$, và $G = S_4$. Lớp bình phương $5$ phù hợp với phần 2: trường cố định của $A_4 = G_0$ là trường không phân nhánh $\mathbb{Q}_2(\sqrt5)$.
:::

::: solution exr:lrmg-psi-whole
Với $v = -1$ và $v = 0$, ta có $\psi(v) = v$. Cho $v > 0$ là số nguyên và đặt $u = \psi(v)$. Gọi $m$ là số nguyên với $m < u \leq m + 1$. Theo @eq:lrmg-herbrand-sum,
$$ \lvert G_0 \rvert v = \lvert G_1 \rvert + \dots + \lvert G_m \rvert + (u - m)\lvert G_{m + 1} \rvert . $$
Cấp của $G_{m + 1}$ là ước của cấp của mỗi nhóm $G_0, \dots, G_m$. Do đó $u - m$ là một số nguyên. Với $\mathbb{Q}_2(\zeta_8)$, ta có $\varphi(2) = \frac32$. Hệ số góc của $\psi$ tại $\varphi(t)$ là $[G_0 : G_t]$, và nó tăng theo $t$. Vậy $\psi$ là hàm lồi.
:::

::: solution exr:lrmg-norm-squares
Với $x \in K^\times$, chuẩn của $x$ là $x^2$. Ngoài ra $N(\sqrt d) = \sqrt d \cdot (-\sqrt d) = -d$.

Trường $\mathbb{Q}_2(i)$ có $d = 7$ và điểm nhảy $1$. Do đó nhóm chuẩn chứa $1 + 4\mathbb{Z}_2$, và vì thế chứa các lớp $1$ và $5$. Chuẩn của $1 + i$ là $2$. Do đó các lớp $2$ và $10$ cũng nằm trong nhóm này. Chỉ số là $2$, nên nhóm chuẩn gồm các lớp $1, 2, 5, 10$.

Chuẩn của $x + yi$ là $x^2 + y^2$. Do đó một số lẻ $n$ là tổng của hai bình phương trong $\mathbb{Q}_2$ khi và chỉ khi nó thuộc lớp $1$ hoặc $5$, tức là khi và chỉ khi $n \equiv 1 \pmod 4$.
:::

::: solution exr:lrmg-commutator
Ta có $v_L(a) \geq i$ và $v_L(b) \geq j$. Ta viết $b = \beta\Pi^j$ với $\beta \in \mathcal{O}_L$. Vì $\sigma \in G_i$, ta có $\sigma(\beta) \equiv \beta \pmod{\Pi^{i + 1}}$. Do đó
$$ \sigma(b) = \sigma(\beta)\Pi^j(1 + a)^j \equiv b + jab \pmod{\Pi^{i + j + 1}} . $$
Tương tự, $\tau(a) \equiv a + iab$. Do đó modulo $\Pi^{i + j + 2}$, ta có
$$ \sigma\tau(\Pi) - \tau\sigma(\Pi) = \Pi(1 + a)(1 + \sigma(b)) - \Pi(1 + b)(1 + \tau(a)) \equiv (j - i)ab\,\Pi . $$
Đặt $\rho = \sigma\tau\sigma^{-1}\tau^{-1}$ và $\Pi' = \tau\sigma(\Pi)$. Đây là một phần tử đơn trị hóa với $\rho(\Pi') = \sigma\tau(\Pi)$ và $\frac{\Pi'}\Pi \in U_L^{(1)}$. Do đó $\frac{\rho(\Pi')}{\Pi'} \equiv 1 + (j - i)ab \pmod{\Pi^{i + j + 1}}$. Theo phần 6 của @prop:lrmg-lower, $\rho \in G_{i + j}$. Theo @thm:lrmg-quotients, ta có thể dùng $\Pi'$ để tính lớp của $\rho$. Lớp của $a\Pi^{-i}$ là $\theta_i(\sigma)$ và lớp của $b\Pi^{-j}$ là $\theta_j(\tau)$. Từ đó ta được công thức cần chứng minh.
:::

::: solution exr:lrmg-breaks-congruent
Gọi $j$ là điểm nhảy lớn nhất, khi đó $G_{j + 1} = 1$, và cho $i \geq 1$ là một điểm nhảy bất kỳ. Chọn $\sigma \in G_i$ với $\sigma \notin G_{i + 1}$ và $\tau \in G_j$ với $\tau \neq 1$. Hoán tử của $\sigma$ và $\tau$ thuộc $G_{i + j} \subseteq G_{j + 1} = 1$. Do đó @exr:lrmg-commutator cho $(j - i)\theta_i(\sigma)\theta_j(\tau) = 0$ trong $\ell$. Cả hai thừa số $\theta_i(\sigma)$ và $\theta_j(\tau)$ đều khác $0$. Vậy $p$ là ước của $j - i$. Mỗi điểm nhảy $\geq 1$ đồng dư với điểm nhảy lớn nhất, nên hai điểm nhảy như thế bất kỳ đồng dư với nhau.

Với $\mathbb{Q}_p(\zeta_{p^n})$, các điểm nhảy $\geq 1$ là các số dạng $p^m - 1$ với $m \geq 1$, và tất cả đều $\equiv -1 \pmod p$.
:::

::: solution exr:lrmg-quaternion
1. Cấp của $G_0, \dots, G_4$ lần lượt là $8, 8, 2, 2, 1$. Do đó các điểm nhảy trên là $\varphi(1) = 1$ và $\varphi(3) = \frac{8 + 2 + 2}8 = \frac32$. Nhóm quaternion không phải là nhóm abel, nên định lý không áp dụng được ở đây.
2. Mọi nhóm con của nhóm quaternion đều chuẩn tắc. Ba nhóm con cấp $4$ cho ba mở rộng bậc hai của $K$, và $\{\pm1\}$ cho hợp thành của chúng, có nhóm Galois $\mathbb{Z}/2 \times \mathbb{Z}/2$. Khi $v \leq 1$, ảnh của $G^v = G$ là toàn bộ nhóm thương. Khi $v > 1$, ảnh này tầm thường, vì $G^v \subseteq \{\pm1\}$. Do đó mỗi trường trong bốn trường này có điểm nhảy duy nhất là $1$ theo cách đánh số trên, và cũng như vậy theo cách đánh số dưới. Đối với $L$, các điểm nhảy dưới là $1$ và $3$.
3. Nhóm thương $G_1/G_2$ có $4$ phần tử và đẳng cấu với một nhóm con của $\ell$. Vì $L/K$ phân nhánh hoàn toàn, ta có $\ell = k$. Do đó không thể có $K = \mathbb{Q}_2$.
:::

::: solution exr:lrmg-norm-tame
Cho $w \in U_L^{(n)}$ với $n \geq 1$. Mọi phần tử liên hợp của $w$ đều thuộc $U_L^{(n)}$, nên $N(w)$ thuộc $U_L^{(n)} \cap K = U_K^{(\lceil n/e \rceil)}$. Với $m \geq 1$, điều này cho thấy chuẩn ánh xạ $U_L^{(em)}$ vào $U_K^{(m)}$ và $U_L^{(em + 1)}$ vào $U_K^{(m + 1)}$. Vì $\ell = k$, mỗi lớp trong $U_L^{(em)}/U_L^{(em + 1)}$ chứa một phần tử $1 + a\pi^m$ với $a \in \mathcal{O}_K$ và $\pi$ là một phần tử đơn trị hóa của $K$. Chuẩn của nó là $(1 + a\pi^m)^e \equiv 1 + ea\pi^m \pmod{\pi^{m + 1}}$. Do đó trên mức này, chuẩn là $x \mapsto ex$. Ánh xạ này là song ánh, vì $e$ nguyên tố cùng nhau với $p$. Ở đây ta lại thấy mức được cho bởi hàm $\psi_{L/K}(m) = em$.

Trên mức $0$, mọi phần tử liên hợp của $w$ có cùng một lớp, nên chuẩn là $x \mapsto x^e$ trên $k^\times$. Theo @cor:lrmg-structure, $e$ là ước của $q - 1$. Do đó hạt nhân và đối hạt nhân đều có $e$ phần tử.

Như trong chứng minh của @thm:lrmg-norm-index, mỗi phần tử của $U_K^{(1)}$ là một chuẩn. Do đó $[U_K : N(U_L)] = [k^\times : k^{\times e}] = e$. Chuẩn của một phần tử đơn trị hóa của $L$ là một phần tử đơn trị hóa của $K$, và @eq:lrmg-units-index cho ta khẳng định cần chứng minh.
:::

::: solution exr:lrmg-hasse-arf
1. Viết $\tau(\Pi) = \Pi(1 + b)$ với $b = \beta\Pi^t$, và đặt $\Pi' = \sigma(\Pi)$. Khi đó
$$ \sigma\tau\sigma^{-1}(\Pi') = \sigma(\tau(\Pi)) = \Pi'(1 + \sigma(\beta)\sigma(\Pi)^t) . $$
Ở đây $\sigma(\beta) \equiv \beta \pmod \Pi$, và lớp của $\frac{\sigma(\Pi)}\Pi$ là $\theta_0(\sigma)$. Do đó $\theta_t(\sigma\tau\sigma^{-1}) = \theta_0(\sigma)^t\theta_t(\tau)$. Nhóm $G$ là nhóm abel, nên vế trái là $\theta_t(\tau)$. Vì $t$ là một điểm nhảy, có một $\tau$ với $\theta_t(\tau) \neq 0$. Do đó $\theta_0(\sigma)^t = 1$ với mọi $\sigma \in G_0$. Nhóm $\theta_0(G_0)$ là nhóm cyclic cấp $m$, nên $m$ là ước của $t$.
2. Các điểm nhảy $-1$ và $0$ giữ nguyên. Nếu có một điểm nhảy $t \geq 1$ thì $\varphi(t) = \frac{t\lvert G_1 \rvert}{m\lvert G_1 \rvert} = \frac tm$, là một số nguyên theo phần 1. Nếu có hai điểm nhảy $1 \leq t_1 < t_2$ thì $\lvert G_1 \rvert = p^2$ và $\lvert G_{t_2} \rvert = p$. Do đó
$$ \varphi(t_1) = \frac{t_1}m , \qquad \varphi(t_2) = \frac{t_1}m + \frac{t_2 - t_1}{mp} . $$
Theo phần 1, $m$ là ước của $t_2 - t_1$, và theo @exr:lrmg-breaks-congruent, $p$ cũng là ước của hiệu này. Vì $m$ nguyên tố cùng nhau với $p$, tích $mp$ là ước của $t_2 - t_1$.
3. Với ba điểm nhảy và các cấp $p^3, p^2, p$, ta phải chứng tỏ rằng $p^2$ là ước của $t_3 - t_2$. @exr:lrmg-breaks-congruent chỉ cho một thừa số $p$.
:::

::: solution exr:lrmg-small-degrees
| $K$ | bậc | các mở rộng | điểm nhảy |
| --- | --- | --- | --- |
| $\mathbb{Q}_2$ | $2$ | $\sqrt5$ | $-1$ |
| $\mathbb{Q}_2$ | $2$ | $\sqrt3$, $\sqrt7$ | $1$ |
| $\mathbb{Q}_2$ | $2$ | $\sqrt2$, $\sqrt6$, $\sqrt{10}$, $\sqrt{14}$ | $2$ |
| $\mathbb{Q}_2$ | $3$ | mở rộng không phân nhánh | $-1$ |
| $\mathbb{Q}_3$ | $2$ | $\sqrt{-1}$ | $-1$ |
| $\mathbb{Q}_3$ | $2$ | $\sqrt3$, $\sqrt{-3}$ | $0$ |
| $\mathbb{Q}_3$ | $3$ | mở rộng không phân nhánh | $-1$ |
| $\mathbb{Q}_3$ | $3$ | ba mở rộng phân nhánh (@ex:lunr-cubic-three) | $1$ |

Một mở rộng cyclic bậc ba phân nhánh của $\mathbb{Q}_2$ sẽ phân nhánh hiền, và khi đó $3$ phải là ước của $q - 1 = 1$ theo @cor:lrmg-structure. Vậy không có mở rộng nào như thế.

Với $\mathbb{Q}_3$, chương trình tìm được $54$ đa thức Eisenstein có hệ số từ $0$ đến $26$ và có biệt thức là một bình phương. Tất cả đều có điểm nhảy $1$. Để chứng minh, cho $x^3 + ax^2 + bx + c$ là một đa thức Eisenstein của một mở rộng cyclic với điểm nhảy $t$. Khi đó $t \geq 1$, và cạnh duy nhất của đa giác có độ dài $2$ và hệ số góc $-t$. Do đó $v_L(c_1) = 2t$. Theo @eq:lrmg-polygon-points,
$$ v_L(c_1) = \min\bigl( 3v_3(b) - 2, \; 3v_3(2a) - 1, \; 3 \bigr) \leq 3 . $$
Do đó $2t \leq 3$ và $t = 1$. Ta cũng thấy rằng $v_3(a) = 1$ và $v_3(b) \geq 2$.
:::

::: solution exr:lrmg-lean-inertia
Nhóm quán tính được định nghĩa là hạt nhân của một đồng cấu, và một hạt nhân luôn là nhóm con chuẩn tắc.

```lean
theorem inertia_normal (K : Type*) {L : Type*} [Field K] [Field L] [Algebra K L]
    (A : ValuationSubring L) : (A.inertiaSubgroup K).Normal := by
  unfold ValuationSubring.inertiaSubgroup
  exact MonoidHom.normal_ker _
```

Đối với phần thứ hai, ta dùng giả thiết về $g$ cho phần tử $h^{-1}x$ rồi áp dụng $h$.

```lean
theorem ram_conj {G R : Type*} [Group G] [CommRing R] [MulSemiringAction G R] (I : Ideal R)
    (hI : ∀ g : G, ∀ x ∈ I, g • x ∈ I) (g h : G) (hg : ∀ x : R, g • x - x ∈ I) (x : R) :
    (h * g * h⁻¹) • x - x ∈ I := by
  have h1 := hI h _ (hg (h⁻¹ • x))
  rw [smul_sub, smul_inv_smul] at h1
  rwa [mul_smul, mul_smul]
```
:::

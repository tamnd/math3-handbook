---
title: "Số chiều chính xác"
source: content/T8-diophantine-approximation/11-metric-approximation/05-dmet-jarnik.md
source_hash: "43137996"
translator: agent
reviewed_by: ""
---

Với $\tau > 2$, tập $W(\tau)$ có độ đo $0$, vì $\sum q^{1-\tau}$ hội tụ. Một số thuộc $W(\tau)$ với một $\tau > 2$ nào đó được gọi là **xấp xỉ rất tốt**. Vậy hầu như không có số nào như thế. Nhưng các tập $W(\tau)$ khác nhau, và [[hausdorff-dimension|số chiều Hausdorff]] cho thấy điều đó (@fig:dmet-dimension).

::: theorem thm:dmet-jarnik-besicovitch (Jarník và Besicovitch) {lean="none: Mathlib has dimH but not this theorem"}
Với $\tau \geq 2$, tập $W(\tau)$ gồm các $\xi \in [0, 1)$ có $\lvert\xi - \frac aq\rvert < q^{-\tau}$ với vô hạn phân số tối giản, có số chiều Hausdorff $\frac2\tau$.
:::

**Định lý Jarník-Besicovitch** là từ các năm 1929 [@jarnik1929] và 1934 [@besicovitch1934]. Với $\tau = 2$, tập này chứa mọi số vô tỉ của $[0, 1)$ (T1, @prop:cfr-dirichlet), nên số chiều của nó là $1$. Từ đây trở đi, cho $\tau > 2$.

::: figure fig:dmet-dimension {fig=t8-dmet-dimension width=0.75}
Số chiều $\frac2\tau$ của $W(\tau)$. Độ đo (nét đứt) rơi từ $1$ xuống $0$ tại $\tau = 2$, nhưng số chiều liên tục ở đó. Nó tiến đến $0$, là số chiều của tập các [[liouville-number|số Liouville]].
:::

::: proof
*Nửa trên.* Cho $s > \frac2\tau$. Với mỗi $Q$, tập $W(\tau)$ được phủ bởi các khoảng có độ dài $2q^{-\tau}$ quanh các phân số $\frac aq$ với $q \geq Q$ và $0 \leq a \leq q$. Với mỗi $q$, đây là không quá $2q$ khoảng. Vậy
$$ \sum_{q\geq Q}2q\,(2q^{-\tau})^s \leq 2^{1+s}\sum_{q\geq Q}q^{1-\tau s} \to 0 \quad \text{khi } Q \to \infty , $$ {#eq:dmet-upper}
vì $\tau s > 2$. Các độ dài tiến đến $0$, nên độ đo $s$ chiều là $0$, và số chiều không quá $s$.

*Nửa dưới.* Dưới đây ta dựng một tập đóng $E \subseteq W(\tau)$ và một độ đo $\mu$ với $\mu(E) = 1$ sao cho $\mu(U) \leq 32\,h(d)$ với mỗi khoảng đóng $U$ có độ dài nhỏ $d$, trong đó $h(d) = d^{2/\tau}\log\frac1d$ (@prop:dmet-mass). Cho $0 < s < \frac2\tau$. Khi đó $h(d) \leq bd^s$ với một hằng số $b$ và mọi $d \leq 1$. Một tập đóng có đường kính $d > 0$ nằm trong một khoảng đóng có độ dài $d$, và một điểm có khối lượng $0$. Vậy $\mu(U) \leq 32b(\operatorname{diam}U)^s$ với mọi tập đóng $U$ có đường kính nhỏ. Theo nguyên lý phân bố khối lượng (N6, @thm:haus-mass-distribution), số chiều của $E$ ít nhất là $s$, và số chiều của $W(\tau)$ cũng vậy.
:::

::: example ex:dmet-cover (Số mũ 4)
Cho $\tau = 4$, nên $\frac2\tau = \frac12$. Các phân số tối giản có mẫu số từ $10$ đến $100$ và các khoảng có độ dài $2q^{-4}$ cho $\sum\varphi(q)(2q^{-4})^{1/2} = 2.01\ldots$. Các mẫu số từ $100$ đến $1000$ cho $1.98\ldots$. Bắt đầu muộn hơn không làm tổng nhỏ đi. Với $s = 0.6$, hai tổng là $0.56\ldots$ và $0.22\ldots$, và chúng tiếp tục giảm về $0$.
:::

## Một tập Cantor gồm các số xấp xỉ tốt

Ta dùng một dãy số nguyên $n_1 < n_2 < \dots$ tăng nhanh. Với mỗi $k$, đặt
$$ \rho_k = (2n_k)^{-\tau}, \qquad g_k = \frac1{8n_k^2} . $$ {#eq:dmet-cantor-sizes}
Với một phân số tối giản $\frac aq$ có $n_k < q \leq 2n_k$, gọi $J(\frac aq)$ là khoảng đóng có độ dài $\rho_k$ và tâm $\frac aq$. Hai tâm như vậy cách nhau ít nhất $\frac1{4n_k^2}$. Nếu $n_k$ lớn đến mức $\rho_k \leq g_k$, thì các khe hở giữa các khoảng $J(\frac aq)$ ít nhất là $g_k$.

::: lemma lem:dmet-cantor (Nhiều khoảng bên trong một khoảng) {lean="none: Mathlib has no count of fractions in a short interval"}
Cho $I \subseteq [0, 1]$ là một khoảng đóng có độ dài $\ell > 0$. Nếu $n_k$ đủ lớn, tùy theo $\ell$ và $\tau$, thì $I$ chứa ít nhất $\frac12\ell n_k^2$ khoảng $J(\frac aq)$ với $n_k < q \leq 2n_k$.
:::

::: proof
Viết $n$ thay cho $n_k$. Chỉ cần $\frac aq$ nằm trong khoảng $I'$ có cùng tâm với $I$ và có độ dài $\ell - \rho_k$. Theo @lem:dmet-count, khoảng $qI'$ chứa ít nhất $(\ell - \rho_k)\varphi(q) - 5q^{1/4}$ số nguyên nguyên tố cùng nhau với $q$. Cộng theo $n < q \leq 2n$. Tổng ít nhất là $(\ell - \rho_k)(\Phi(2n) - \Phi(n)) - 10n^{5/4}$. Ở đây $\Phi(2n) - \Phi(n)$ chia cho $n^2$ tiến đến $\frac9{\pi^2} > \frac12$, và $\rho_k$ tiến đến $0$.
:::

*Tập.* Đặt $E_0 = [0, 1]$ và $\rho_0 = 1$. Khi $E_{k-1}$ là một hợp hữu hạn các khoảng rời nhau có độ dài $\rho_{k-1}$, hãy chọn $n_k$ lớn đến mức có ba điều sau.

1. $n_k > e^\tau$ và $\rho_k \leq g_k$, và $n_k > 2n_{k-1}$ với $k \geq 2$.
2. Mỗi khoảng của $E_{k-1}$ chứa ít nhất $m_k = \lceil\frac12\rho_{k-1}n_k^2\rceil$ khoảng $J(\frac aq)$.
3. $\log\frac1{\rho_k} \geq 8/\rho_{k-1}$.

Chọn đúng $m_k$ khoảng trong số đó ở mỗi khoảng của $E_{k-1}$, và gọi $E_k$ là hợp của chúng. Tập $E = \bigcap E_k$ là đóng. @fig:dmet-cantor cho thấy các tầng đầu tiên. Nếu $\xi \in E$, thì với mỗi $k \geq 1$ có một phân số tối giản với $n_k < q \leq 2n_k$ và $\lvert\xi - \frac aq\rvert \leq \frac12\rho_k < q^{-\tau}$. Vậy $E \subseteq W(\tau)$.

::: figure fig:dmet-cantor {fig=t8-dmet-cantor width=0.95}
Ba tầng với $\tau = \frac52$ và các giá trị nhỏ $n_1 = 3$, $n_2 = 30$ và $n_3 = 550$. Hàng thứ hai và hàng thứ ba cho thấy một khoảng của hàng phía trên, được phóng to. Ở đây mọi khoảng được giữ lại, không chỉ $m_k$ khoảng. Trong hàng thứ ba, chúng mảnh hơn các nét vẽ.
:::

*Độ đo.* Cho mỗi khoảng trong $m_1\cdots m_k$ khoảng của $E_k$ khối lượng $1/(m_1\cdots m_k)$, trải đều. Các hàm phân phối $F_k$ của các khối lượng này thỏa mãn $\lvert F_{k+1} - F_k\rvert \leq 1/(m_1\cdots m_k)$, và chúng hội tụ đều đến một hàm liên tục tăng. Trong mục này, $\mu$ là độ đo ứng với hàm ấy (N6, @thm:omeas-stieltjes). Nó cho mỗi khoảng của $E_k$ khối lượng $1/(m_1\cdots m_k)$, và $\mu(E) = 1$.

::: proposition prop:dmet-mass (Khối lượng của một khoảng) {lean="none: this is about the Cantor set of the text"}
Nếu $U$ là một khoảng đóng có độ dài $d$ với $0 < d < \rho_1$, thì $\mu(U) \leq 32\,h(d)$ với $h(d) = d^{2/\tau}\log\frac1d$.
:::

::: proof
*Một khoảng của cách dựng.* Theo các lựa chọn 2 và 3, và vì $\rho_k^{2/\tau} = (2n_k)^{-2}$, một khoảng $J$ của $E_k$ thỏa mãn
$$ \mu(J) \leq \frac1{m_k} \leq \frac2{\rho_{k-1}n_k^2} = \frac8{\rho_{k-1}}\,\rho_k^{2/\tau} \leq h(\rho_k) . $$ {#eq:dmet-mass-interval}
*Vị trí của $d$.* Chọn $k \geq 2$ với $\rho_k \leq d < \rho_{k-1}$. Vì $d < \rho_{k-1} \leq g_{k-1}$, khoảng $U$ gặp không quá một khoảng của $E_{k-1}$. Có ba miền.

1. $\rho_k \leq d < g_k$. Khi đó $U$ gặp không quá một khoảng của $E_k$. Vậy $\mu(U) \leq h(\rho_k)$. Đạo hàm của $h$ dương ở những chỗ có $\log\frac1d > \frac\tau2$. Điều này đúng trong toàn miền, vì $\log\frac1d > \log\frac1{g_k} > 2\log n_k > 2\tau$. Vậy $h(\rho_k) \leq h(d)$.
2. $g_k \leq d < \frac1{32}\rho_{k-1}$. Khi đó $U$ gặp không quá $1 + \frac d{g_k} \leq \frac{2d}{g_k} = 16dn_k^2$ khoảng của $E_k$. Mỗi khoảng có phần $\frac1{m_k}$ khối lượng của khoảng chứa nó trong $E_{k-1}$. Vậy
$$ \mu(U) \leq h(\rho_{k-1})\frac{16dn_k^2}{m_k} \leq h(\rho_{k-1})\frac{32d}{\rho_{k-1}} . $$ {#eq:dmet-mass-middle}
Với $x = \frac{32d}{\rho_{k-1}} < 1$ và $x \leq x^{2/\tau}$, vế phải không quá $(32d)^{2/\tau}\log\frac1{\rho_{k-1}} \leq 32\,h(d)$.
3. $\frac1{32}\rho_{k-1} \leq d < \rho_{k-1}$. Khi đó $\mu(U) \leq h(\rho_{k-1}) \leq (32d)^{2/\tau}\log\frac1{\rho_{k-1}} \leq 32\,h(d)$.
:::

Vậy chứng minh của @thm:dmet-jarnik-besicovitch đã đầy đủ. Nó cho nhiều hơn số chiều: @exr:dmet-exact-order dùng lôgarit trong $h$.

## Từ độ đo đến số chiều

Hai định lý về $W(\psi)$, một về độ đo và một về số chiều, trông khác nhau. Beresnevich và Velani phát hiện rằng định lý thứ nhất cho định lý thứ hai [@beresnevichvelani2006]. Với $s > 0$, gọi $\mathcal{H}^s$ là độ đo Hausdorff $s$ chiều (N6, @def:haus-measure).

::: theorem thm:dmet-mass-transference (Beresnevich và Velani, phát biểu mà không chứng minh) {lean="none: the proof is not in Mathlib"}
Cho $x_i$ là các điểm của $[0, 1]$, cho $r_i > 0$ tiến đến $0$, và cho $0 < s < 1$. Giả sử hầu mọi điểm của $[0, 1]$ nằm trong vô hạn khoảng có bán kính $r_i^s$ quanh $x_i$. Gọi $L$ là tập các điểm của $[0, 1]$ nằm trong vô hạn khoảng có bán kính $r_i$ quanh $x_i$. Khi đó $\mathcal{H}^s(L) = \infty$.
:::

Đây là **nguyên lý chuyển khối lượng** trên đường thẳng. Với $r = q^{-\tau}$ và $s = \frac2\tau$, các khoảng dài hơn có bán kính $q^{-2}$, và định lý Dirichlet cho giả thiết cần có. Vậy $\mathcal{H}^{2/\tau}(W(\tau)) = \infty$ với $\tau > 2$, và nửa dưới của @thm:dmet-jarnik-besicovitch suy ra trong một dòng. Ta không dùng điều này.

::: check chk:dmet-jarnik
1. Tìm số chiều của $W(3)$ và của $W(200)$.
2. Vì sao chứng minh của nửa dưới không dùng được với $\tau = 2$?
3. Vì sao lựa chọn 3 của cách dựng là có thể?
:::

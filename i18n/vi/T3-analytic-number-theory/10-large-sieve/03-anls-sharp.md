---
title: "Dạng tốt nhất"
source: content/T3-analytic-number-theory/10-large-sieve/03-anls-sharp.md
source_hash: "19072386"
translator: agent
reviewed_by: ""
---

Theo @lem:anls-duality, ta cần một cận cho tổng của $\big|\sum_r b_r e(n\alpha_r)\big|^2$ trên $M < n \le M + N$. Ta nhân ra và lấy tổng theo $n$ trước. Các số hạng với $r = s$ cho $N \sum |b_r|^2$. Các số hạng còn lại là
$$ \sum_{r \ne s} b_r \overline{b_s} \sum_{n = M + 1}^{M + N} e(n(\alpha_r - \alpha_s)) , \qquad \sum_{n = M + 1}^{M + N} e(n\theta) = \frac{e((M + N + \frac12)\theta) - e((M + \frac12)\theta)}{2i \sin \pi\theta} . $$ {#eq:anls-geometric}
Công thức ở bên phải đúng với $\theta \notin \mathbb Z$: hãy nhân với $e(\frac\theta2) - e(-\frac\theta2) = 2i \sin \pi\theta$. Với $\theta$ nhỏ, mẫu số xấp xỉ $2\pi i \theta$, nên ta gặp các tổng của $b_r \overline{b_s}$ chia cho một hiệu.

## Các dạng có một hiệu ở mẫu

Hilbert nghiên cứu dạng $\sum_{r \ne s} \frac{u_r \overline{u_s}}{r - s}$. Với $u_r = 1$, các giá trị tuyệt đối của các số hạng có tổng khoảng $2R \log R$. Nhưng các dấu thay đổi, và cả tổng có giá trị tuyệt đối không vượt quá $\pi \sum |u_r|^2$ (@exr:anls-hilbert-classical). @fig:anls-hilbert cho thấy ma trận với các điểm khác. Montgomery và Vaughan mở rộng cận này cho mọi hệ điểm tách nhau [@montgomeryvaughan1974].

::: figure fig:anls-hilbert {fig=t3-anls-hilbert width=0.72}
Ma trận $\frac1{\lambda_r - \lambda_s}$ với mười hai điểm $\lambda_1 < \dots < \lambda_{12}$ có các khoảng cách ít nhất bằng 1. Diện tích của một hình vuông là độ lớn của phần tử tương ứng. Hình vuông đặc là phần tử dương và hình vuông rỗng là phần tử âm.
:::

::: theorem thm:anls-hilbert (Bất đẳng thức Hilbert tổng quát)
Cho $\lambda_1, \dots, \lambda_R$ là các số thực và $u_1, \dots, u_R$ là các số phức.

1. Nếu $\delta > 0$ và $|\lambda_r - \lambda_s| \ge \delta$ với $r \ne s$, thì
$$ \Big| \sum_{r \ne s} \frac{u_r \overline{u_s}}{\lambda_r - \lambda_s} \Big| \le \frac\pi\delta \sum_r |u_r|^2 . $$ {#eq:anls-hilbert}
2. Nếu $\delta_r > 0$ và $|\lambda_r - \lambda_s| \ge \max(\delta_r, \delta_s)$ với $r \ne s$, thì
$$ \Big| \sum_{r \ne s} \frac{u_r \overline{u_s}}{\lambda_r - \lambda_s} \Big| \le 2\pi \sum_r \frac{|u_r|^2}{\delta_r} . $$ {#eq:anls-hilbert-weighted}
:::

Cả hai phần đều gọi là **bất đẳng thức Hilbert tổng quát**. Trong phần 2 ta chứng minh hằng số $2\pi$. Montgomery và Vaughan chứng minh $\frac{3\pi}2$ ở đó [@montgomeryvaughan1974], và ta không cần đến điều này.

::: proof
Trong phần 1, đặt $\delta_r = \delta$ với mọi $r$. Ta xét cả hai phần cùng nhau và viết $u_r = \sqrt{\delta_r} \, v_r$. Khẳng định cần chứng minh là
$$ F(v) = \sum_{r \ne s} h_{rs} v_r \overline{v_s} , \qquad h_{rs} = \frac{i \sqrt{\delta_r \delta_s}}{\lambda_r - \lambda_s} , $$
thỏa mãn $|F(v)| \le \pi \sum |v_r|^2$ trong phần 1, và cũng như vậy với $2\pi$ trong phần 2.

*Một vectơ riêng.* Ta có $h_{sr} = \overline{h_{rs}}$. Vậy $F(v)$ là số thực, và nó là một dạng toàn phương theo $2R$ phần thực và phần ảo của các $v_r$. Gọi $\nu$ là giá trị của $F$ có giá trị tuyệt đối lớn nhất trên mặt cầu $\sum |v_r|^2 = 1$. Theo @prop:rayleigh-quotient-extremum, giá trị này đạt được tại một vectơ riêng $v$, và điều đó có nghĩa là $\sum_{r \ne s} h_{rs} v_r = \nu v_s$ với mọi $s$. Viết theo $u$, đẳng thức này là
$$ \sum_{r \ne s} \frac{u_r}{\lambda_r - \lambda_s} = -i\nu \, \frac{u_s}{\delta_s} \quad\text{với mỗi } s . $$ {#eq:anls-eigenvector}

*Bình phương của $\nu$.* Từ $\nu^2 = \sum_s |\nu v_s|^2$ và @eq:anls-eigenvector ta được
$$ \nu^2 = \sum_s \delta_s \Big| \sum_{r \ne s} \frac{u_r}{\lambda_r - \lambda_s} \Big|^2 = \sum_s \delta_s \sum_{r, t \ne s} \frac{u_r \overline{u_t}}{(\lambda_r - \lambda_s)(\lambda_t - \lambda_s)} . $$
Với $r \ne t$, phân số cuối là $\frac1{\lambda_r - \lambda_t} \big( \frac1{\lambda_t - \lambda_s} - \frac1{\lambda_r - \lambda_s} \big)$. Đặt $B_r = \sum_{s \ne r} \frac{\delta_s}{\lambda_r - \lambda_s}$. Tổng theo mọi $s$ khác $r$ và $t$ là
$$ \sum_{s \ne r, t} \delta_s \Big( \frac1{\lambda_t - \lambda_s} - \frac1{\lambda_r - \lambda_s} \Big) = B_t - B_r + \frac{\delta_r + \delta_t}{\lambda_r - \lambda_t} . $$
Trong phần chứa $B_t$, ta lấy tổng theo $r$ trước. Theo @eq:anls-eigenvector, phần này bằng $-i\nu \sum_t B_t |u_t|^2/\delta_t$. Trong phần chứa $B_r$, ta lấy tổng theo $t$ trước, và liên hợp của @eq:anls-eigenvector cho cùng một số nhưng với dấu ngược lại. Vậy hai phần triệt tiêu nhau. Còn lại
$$ \nu^2 = \sum_r |u_r|^2 \sum_{s \ne r} \frac{\delta_s}{(\lambda_r - \lambda_s)^2} + \sum_{r \ne t} u_r \overline{u_t} \, \frac{\delta_r + \delta_t}{(\lambda_r - \lambda_t)^2} . $$ {#eq:anls-nu}

*Phần 1.* Ở đây mọi $\delta_r$ đều bằng $\delta$. Với $|u_r u_t| \le \frac12(|u_r|^2 + |u_t|^2)$, tổng thứ hai trong @eq:anls-nu không vượt quá hai lần tổng thứ nhất. Ở mỗi phía của $\lambda_r$, điểm kề thứ $k$ có khoảng cách ít nhất $k\delta$, nên
$$ \nu^2 \le 3\delta \sum_r |u_r|^2 \sum_{s \ne r} \frac1{(\lambda_r - \lambda_s)^2} \le 3\delta \sum_r |u_r|^2 \cdot 2 \sum_{k \ge 1} \frac1{k^2 \delta^2} = \frac{\pi^2}\delta \sum_r |u_r|^2 = \pi^2 \sum_r |v_r|^2 = \pi^2 . $$

*Phần 2, hai tổng.* Các khoảng mở $J_s$ có độ dài $\delta_s$ quanh $\lambda_s$ rời nhau, vì $|\lambda_r - \lambda_s| \ge \frac12(\delta_r + \delta_s)$. Hàm $x \mapsto (x - \lambda_r)^{-2}$ là lồi trên $J_s$ với $s \ne r$, nên $\delta_s (\lambda_s - \lambda_r)^{-2}$ không vượt quá tích phân của hàm này trên $J_s$. Điều này cũng đúng với số mũ $-4$. Các khoảng $J_s$ nằm ngoài $J_r$, và do đó
$$ \sum_{s \ne r} \frac{\delta_s}{(\lambda_s - \lambda_r)^2} \le 2 \int_{\delta_r/2}^\infty \frac{dx}{x^2} = \frac4{\delta_r} , \qquad \sum_{s \ne r} \frac{\delta_s}{(\lambda_s - \lambda_r)^4} \le 2 \int_{\delta_r/2}^\infty \frac{dx}{x^4} = \frac{16}{3\delta_r^3} . $$ {#eq:anls-two-sums}
Vậy tổng thứ nhất trong @eq:anls-nu không vượt quá $4 \sum_r |u_r|^2/\delta_r = 4$.

*Phần 2, tổng thứ hai.* Do tính đối xứng, giá trị tuyệt đối của nó không vượt quá $2W$, trong đó
$$ W = \sum_{r \ne t} |v_r v_t| \, \frac{\delta_r^{3/2} \delta_t^{1/2}}{(\lambda_r - \lambda_t)^2} . $$
Ta đặt tổng theo $t$ ở ngoài và dùng bất đẳng thức Cauchy-Schwarz với $\sum_t |v_t|^2 = 1$:
$$ W^2 \le \sum_t \delta_t \Big( \sum_{r \ne t} \frac{|v_r| \, \delta_r^{3/2}}{(\lambda_r - \lambda_t)^2} \Big)^2 = \sum_{r, s} |v_r v_s| (\delta_r \delta_s)^{3/2} \sum_{t \ne r, s} \frac{\delta_t}{(\lambda_r - \lambda_t)^2 (\lambda_s - \lambda_t)^2} . $$
Các số hạng với $r = s$ cho nhiều nhất $\frac{16}3$, theo @eq:anls-two-sums. Với $r \ne s$, đặt $D = |\lambda_r - \lambda_s|$, $x = |\lambda_r - \lambda_t|$ và $y = |\lambda_s - \lambda_t|$. Khi đó $x + y \ge D$, nên $\frac1{xy} \le \frac1D (\frac1x + \frac1y)$ và $\frac1{x^2 y^2} \le \frac2{D^2} (\frac1{x^2} + \frac1{y^2})$. Với @eq:anls-two-sums, tổng theo $t$ không vượt quá $\frac8{D^2} (\frac1{\delta_r} + \frac1{\delta_s})$. Vậy các số hạng với $r \ne s$ cho nhiều nhất
$$ 8 \sum_{r \ne s} |v_r v_s| (\delta_r \delta_s)^{1/2} \, \frac{\delta_r + \delta_s}{(\lambda_r - \lambda_s)^2} = 16 W . $$
Từ $W^2 \le \frac{16}3 + 16W$ ta được $W \le 8 + \sqrt{64 + \frac{16}3} < 17$. Do đó $\nu^2 < 4 + 34 = 38 < (2\pi)^2$.
:::

## Hằng số $N + \frac1\delta$

::: theorem thm:anls-additive (Bất đẳng thức sàng lớn)
Cho $\alpha_1, \dots, \alpha_R$ là các điểm tách nhau với khoảng cách $\delta$, trong đó $0 < \delta \le 1$ nếu $R = 1$. Khi đó với mọi số phức $a_n$
$$ \sum_{r = 1}^R |S(\alpha_r)|^2 \le \Big(N + \frac1\delta\Big) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$ {#eq:anls-additive}
:::

::: proof
Với $R = 1$, điều này suy ra từ @eq:anls-trivial. Giả sử $R \ge 2$, khi đó $\delta \le \frac12$.

*Hàm sin thay cho hiệu.* Ta khẳng định rằng với mọi số phức $b_r$
$$ \Big| \sum_{r \ne s} \frac{b_r \overline{b_s}}{\sin \pi(\alpha_r - \alpha_s)} \Big| \le \frac1\delta \sum_r |b_r|^2 . $$ {#eq:anls-sine}
Cho $K \ge 1$. Áp dụng phần 1 của @thm:anls-hilbert cho $RK$ số $\alpha_r + m$ với $1 \le m \le K$, có các khoảng cách ít nhất bằng $\delta$, và cho các hệ số $(-1)^m b_r$. Hai số có cùng $r$ và có $m \ne k$ cho một số hạng đổi dấu khi ta đổi chỗ $m$ và $k$, nên các số hạng này triệt tiêu nhau. Ta chia cho $K$ và được
$$ \Big| \sum_{r \ne s} b_r \overline{b_s} \sum_{|j| < K} \Big(1 - \frac{|j|}K\Big) \frac{(-1)^j}{\alpha_r - \alpha_s + j} \Big| \le \frac\pi\delta \sum_r |b_r|^2 . $$
Tổng bên trong là trung bình của các tổng trên $|j| \le J$ với $0 \le J < K$. Với $x \notin \mathbb Z$, các tổng này có giới hạn $\frac\pi{\sin \pi x}$: hãy dùng $\pi \cot \pi x = \lim_J \sum_{|j| \le J} \frac1{x + j}$ (@prop:ent-cotangent) và $\frac1{\sin \pi x} = \cot \frac{\pi x}2 - \cot \pi x$. Các trung bình có cùng giới hạn đó. Cho $K \to \infty$ rồi chia cho $\pi$.

*Dạng đối ngẫu.* Theo @eq:anls-geometric, phần gồm các số hạng với $r \ne s$ là hiệu của hai tổng như trong @eq:anls-sine, chia cho $2i$. Một tổng có $b_r e((M + N + \frac12)\alpha_r)$ thay cho $b_r$, và tổng kia có $b_r e((M + \frac12)\alpha_r)$. Mỗi tổng có giá trị tuyệt đối không vượt quá $\frac1\delta \sum |b_r|^2$. Vậy
$$ \sum_{n = M + 1}^{M + N} \Big| \sum_r b_r e(n\alpha_r) \Big|^2 \le N \sum_r |b_r|^2 + \frac12 \cdot \frac2\delta \sum_r |b_r|^2 . $$
Bây giờ @lem:anls-duality cho điều phải chứng minh.
:::

Hằng số $N + \frac1\delta - 1$ cũng đúng. Nó suy ra từ định lý bằng một mẹo ngắn (@exr:anls-minus-one). Với các điểm $\frac rR$ và $N = kR + 1$, đó là hằng số tốt nhất (@exr:anls-random-points). Với $N$ điểm $\frac rN$, hằng số tốt nhất chỉ là $N$ (@chk:anls-opening), và nó không bao giờ nhỏ hơn thế (@exr:anls-lower).

## Các phân số có mẫu số bị chặn

::: corollary cor:anls-farey (Bất đẳng thức sàng lớn cho các phân số)
Với mọi số nguyên $Q \ge 1$ ta có
$$ \sum_{q \le Q} {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 \le (N + Q^2) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$ {#eq:anls-farey}
:::

::: proof
Với $Q = 1$ chỉ có một điểm, và @eq:anls-trivial là đủ. Cho $Q \ge 2$, và cho $\frac aq$ và $\frac{a'}{q'}$ là hai điểm khác nhau. Với một số nguyên $k$, số $\frac aq - \frac{a'}{q'} - k$ khác 0, và nó là một bội của $\frac1{qq'}$. Nếu $q \ne q'$, thì $qq' \le Q(Q - 1)$. Nếu $q = q'$, thì nó là một bội của $\frac1q$, và $q \le Q(Q - 1)$. Vậy các điểm có khoảng cách $\delta = \frac1{Q(Q - 1)}$, và @thm:anls-additive cho hằng số $N + Q(Q - 1)$.
:::

Với $Q = 10$ có 32 điểm, và khoảng cách nhỏ nhất là $\frac1{90}$. Vậy với $N = 100$, hệ quả cho 200, và @thm:anls-additive với cải tiến bớt đi 1 cho $100 + 90 - 1 = 189$.

::: check chk:anls-sharp
1. Hãy viết phần 1 của @thm:anls-hilbert với $R = 2$. Với những $u_1, u_2$ nào thì vế trái lớn nhất, và khi đó hằng số tốt nhất là gì?
2. @cor:anls-farey cho điều gì với $N = 200$ và $Q = 20$?
:::

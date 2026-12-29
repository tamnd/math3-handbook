---
title: "Độ ổn định với nhiễu của hàm đa số"
source: content/D9-boolean-functions/04-noise-stability/03-nstb-majority.md
source_hash: "67856b02"
translator: agent
reviewed_by: ""
---

Với hàm độc tài, $\operatorname{Stab}_\rho = \rho$ với mọi $n$. Với hàm đa số, độ ổn định phụ thuộc vào $n$, nhưng nó có giới hạn khi $n$ tăng. Ý tưởng như sau. Các tổng $x_1 + \dots + x_n$ và $y_1 + \dots + y_n$ của một cặp đầu vào tương quan với hệ số $\rho$, khi chia cho $\sqrt{n}$, dần tới hai biến chuẩn với hệ số tương quan $\rho$. Hàm đa số chỉ đọc dấu của hai tổng này. Vậy giới hạn là trung bình của tích các dấu của hai biến chuẩn tương quan. Một công thức của Sheppard từ năm 1899 cho trung bình này.

Trong mục này, $\operatorname{sgn}(t) = 1$ với $t \ge 0$ và $\operatorname{sgn}(t) = -1$ với $t < 0$. Với một biến chuẩn, giá trị $t = 0$ có xác suất $0$, nên quy ước tại $0$ không làm thay đổi một xác suất nào.

::: lemma lem:nstb-sheppard (Công thức Sheppard) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $-1 < \rho < 1$, và cho $(X, Y)$ có phân phối chuẩn hai chiều tiêu chuẩn với hệ số tương quan $\rho$ (@def:bivariate-normal). Khi đó
$$ \Pr[X \le 0, \ Y \le 0] = \frac{1}{4} + \frac{\arcsin \rho}{2\pi} , \qquad \mathbb{E}[\operatorname{sgn} X \cdot \operatorname{sgn} Y] = \frac{2}{\pi} \arcsin \rho . $$ {#eq:nstb-sheppard}
:::

::: proof
Đặt $\theta = \arcsin \rho$, khi đó $-\frac{\pi}{2} < \theta < \frac{\pi}{2}$, $\rho = \sin \theta$ và $s = \sqrt{1 - \rho^2} = \cos \theta > 0$. Cho $Z = (Z_1, Z_2)$ có các tọa độ độc lập với phân phối chuẩn tắc. Theo phần 3 của @prop:jd-bivariate-normal, $(X, Y)$ có cùng phân phối với $(Z_1, \rho Z_1 + s Z_2) = (\langle Z, u \rangle, \langle Z, v \rangle)$, với $u = (1, 0)$ và $v = (\sin \theta, \cos \theta)$.

Mật độ của $Z$ là $\frac{1}{2\pi} e^{-|z|^2/2}$, và nó chỉ phụ thuộc vào $|z|$. Viết $z = r(\cos \varphi, \sin \varphi)$ với $r > 0$. Trong tọa độ cực này, phần tử diện tích là $r \, dr \, d\varphi$. Vậy với một khoảng góc $I$ có độ dài $\alpha \le 2\pi$, hình quạt gồm các điểm có $\varphi \in I$ có xác suất
$$ \frac{1}{2\pi} \int_I \int_0^\infty e^{-r^2/2} \, r \, dr \, d\varphi = \frac{\alpha}{2\pi} . $$
Ta có $\langle z, u \rangle = r \cos \varphi \le 0$ khi và chỉ khi $\varphi \in [\frac{\pi}{2}, \frac{3\pi}{2}]$. Và $\langle z, v \rangle = r(\cos \varphi \sin \theta + \sin \varphi \cos \theta) = r \sin(\varphi + \theta)$. Với $\varphi$ trong $[\frac{\pi}{2}, \frac{3\pi}{2}]$, góc $\varphi + \theta$ nằm trong $(0, 2\pi)$, và ở đó $\sin(\varphi + \theta) \le 0$ khi và chỉ khi $\varphi + \theta \ge \pi$. Vậy cả hai điều kiện cùng đúng khi và chỉ khi $\varphi \in [\pi - \theta, \frac{3\pi}{2}]$, một khoảng có độ dài $\frac{\pi}{2} + \theta$. Điểm $z = 0$ có xác suất $0$. Vậy $\Pr[X \le 0, Y \le 0] = (\frac{\pi}{2} + \theta) / (2\pi)$, đó là công thức thứ nhất. @fig:nstb-sheppard vẽ hình quạt này với $\rho = \frac{1}{2}$.

Mật độ của @def:bivariate-normal không thay đổi khi $(x, y)$ trở thành $(-x, -y)$. Vậy $\Pr[X > 0, Y > 0] = \Pr[X < 0, Y < 0]$, và số này bằng xác suất ở trên, vì $X = 0$ có xác suất $0$. Vậy hai dấu trùng nhau với xác suất $\frac{1}{2} + \frac{\theta}{\pi}$, và $\mathbb{E}[\operatorname{sgn} X \operatorname{sgn} Y] = 2(\frac{1}{2} + \frac{\theta}{\pi}) - 1 = \frac{2\theta}{\pi}$.
:::

::: figure fig:nstb-sheppard {fig=d9-nstb-sheppard width=0.9 panels=2}
Công thức Sheppard với $\rho = \frac{1}{2}$. (a) Góc phần tư $X \le 0$, $Y \le 0$, cùng ba elip mà trên đó mật độ của $(X, Y)$ là hằng số. (b) Cũng tập đó trong tọa độ $(Z_1, Z_2)$, ở đó các đường mức của mật độ là các đường tròn. Tập này là một hình quạt nằm giữa các hướng $\pi - \theta$ và $\frac{3\pi}{2}$, với góc $\frac{\pi}{2} + \theta = \frac{2\pi}{3}$, trong đó $\theta = \arcsin \frac{1}{2} = \frac{\pi}{6}$. Xác suất của nó là $\frac{1}{3}$.
:::

Bây giờ định lý giới hạn trung tâm chuyển công thức này sang hình lập phương.

::: theorem thm:nstb-majority (Độ ổn định với nhiễu của hàm đa số) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $n$ dần tới vô cùng qua các số lẻ.

1. Với mỗi $\rho \in [-1, 1]$, $\operatorname{Stab}_\rho[\mathrm{Maj}_n] \to \frac{2}{\pi} \arcsin \rho$. Vậy với $0 \le \delta \le 1$, $\operatorname{NS}_\delta[\mathrm{Maj}_n] \to \frac{1}{\pi} \arccos(1 - 2\delta)$.
2. Với mỗi $k \ge 0$, $W^k[\mathrm{Maj}_n] \to c_k$, hệ số của $\rho^k$ trong chuỗi lũy thừa của $\frac{2}{\pi} \arcsin \rho$:
$$ \frac{2}{\pi} \arcsin \rho = \sum_{k \text{ lẻ}} c_k \rho^k , \qquad c_k = \frac{2}{\pi} \cdot \frac{1}{k \, 2^{k-1}} \binom{k - 1}{(k-1)/2} \quad (k \text{ lẻ}), $$ {#eq:nstb-arcsin}
và $c_k = 0$ với $k$ chẵn. Vậy $c_1 = \frac{2}{\pi}$, $c_3 = \frac{1}{3\pi}$, $c_5 = \frac{3}{20\pi}$ và $c_7 = \frac{5}{56\pi}$.
:::

::: proof
*Phần 1.* Với $\rho = 1$, cả hai vế bằng $1$. Với $\rho = -1$, cặp này là $(x, -x)$, và $\mathrm{Maj}_n(-x) = -\mathrm{Maj}_n(x)$, nên cả hai vế bằng $-1$. Cho $-1 < \rho < 1$ và $s = \sqrt{1 - \rho^2}$, và cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$. Các vectơ $V_i = (x_i, y_i)$ trong $\mathbb{R}^2$ là độc lập, có cùng phân phối và có trung bình $0$. Lấy một dãy vô hạn $V_1, V_2, \dots$ gồm các vectơ độc lập có phân phối này; $n$ vectơ đầu tiên cho cặp đầu vào với $n$ người bỏ phiếu. Ma trận hiệp phương sai của chúng là $\Sigma = \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}$, vì $\mathbb{E}[x_i^2] = 1$ và $\mathbb{E}[x_i y_i] = \rho$. Theo @thm:lind-multivariate,
$$ (S_n, T_n) = \frac{1}{\sqrt{n}} \Big( \sum_{i=1}^n x_i, \ \sum_{i=1}^n y_i \Big) \Rightarrow W \sim N(0, \Sigma) . $$
Ma trận $A = \begin{pmatrix} 1 & 0 \\ \rho & s \end{pmatrix}$ thỏa $A A^{\mathsf T} = \Sigma$. Vậy theo phần 1 của @prop:lind-gaussian-linear, $(Z_1, \rho Z_1 + s Z_2)$ có phân phối $N(0, \Sigma)$, và theo @def:lind-gaussian-vector phân phối này được xác định bởi $\Sigma$. Theo phần 3 của @prop:jd-bivariate-normal, $W$ có cùng phân phối với cặp $(X, Y)$ của @lem:nstb-sheppard.

Đặt $h(a, b) = \operatorname{sgn}(a) \operatorname{sgn}(b)$. Với $n$ lẻ, các tổng là số lẻ, không bao giờ bằng $0$, nên $\mathrm{Maj}_n(x) \mathrm{Maj}_n(y) = h(S_n, T_n)$. Hàm $h$ liên tục bên ngoài hai trục tọa độ. Theo phần 2 của @prop:jd-bivariate-normal, $X$ và $Y$ có phân phối chuẩn tắc, nên $W$ nằm trên một trục với xác suất $0$. Theo @thm:wconv-mapping, $h(S_n, T_n) \Rightarrow h(W)$. Hàm $c(t) = \max(-1, \min(1, t))$ bị chặn và liên tục, và $c(t) = t$ tại các giá trị $\pm 1$ của $h$. Vậy theo @def:wconv-weak,
$$ \begin{aligned} \operatorname{Stab}_\rho[\mathrm{Maj}_n] &= \mathbb{E}[c(h(S_n, T_n))] \to \mathbb{E}[c(h(W))] \\ &= \mathbb{E}[\operatorname{sgn} X \operatorname{sgn} Y] = \frac{2}{\pi} \arcsin \rho , \end{aligned} $$
theo @eq:nstb-sheppard. Giới hạn của $\operatorname{NS}_\delta$ suy ra từ @eq:nstb-sensitivity, vì $\frac{1}{2} - \frac{1}{\pi} \arcsin t = \frac{1}{\pi} \arccos t$.

*Phần 2.* Trước hết là chuỗi. Với $|t| < 1$, chuỗi nhị thức cho $(1 - t^2)^{-1/2} = \sum_{j \ge 0} \binom{2j}{j} 4^{-j} t^{2j}$. Lấy tích phân từng số hạng từ $0$ đến $\rho$. Với $k = 2j + 1$, ta được @eq:nstb-arcsin. Viết $F(\rho) = \frac{2}{\pi} \arcsin \rho$ và $w^n_k = W^k[\mathrm{Maj}_n]$, với $w^n_k = 0$ khi $k > n$. Khi đó $\operatorname{Stab}_\rho[\mathrm{Maj}_n] = \sum_k w^n_k \rho^k$ theo @eq:nstb-stability, các số $w^n_k$ nằm trong $[0, 1]$, và $\sum_k w^n_k = 1$.

Giả sử phần 2 sai tại một $k$ nào đó. Khi đó có $\varepsilon > 0$ và một tập vô hạn $N_0$ gồm các số lẻ sao cho $|w^n_k - c_k| \ge \varepsilon$ với mọi $n \in N_0$. Mỗi dãy $(w^n_j)_n$ bị chặn. Áp dụng định lý Bolzano-Weierstrass lần lượt cho $j = 0, 1, 2, \dots$, và lấy đường chéo của các tập lồng nhau. Ta được một tập vô hạn $N_1 \subseteq N_0$ mà dọc theo nó $w^n_j \to d_j$ với mọi $j$. Mỗi tổng hữu hạn của các $d_j$ không vượt quá $1$.

Cố định $|\rho| < 1$ và $J \ge 0$. Phần đuôi $\sum_{j > J} w^n_j \rho^j$ có giá trị tuyệt đối không vượt quá $|\rho|^{J+1} \sum_j w^n_j = |\rho|^{J+1}$, và theo cùng cách đó $|\sum_{j > J} d_j \rho^j| \le |\rho|^{J+1}$. Dọc theo $N_1$, $J + 1$ số hạng đầu tiên hội tụ, và phần 1 cho giới hạn $F(\rho)$ của cả tổng. Vậy $|F(\rho) - \sum_j d_j \rho^j| \le 2 |\rho|^{J+1}$. Cho $J \to \infty$: $\sum_j d_j \rho^j = F(\rho) = \sum_j c_j \rho^j$ với mọi $|\rho| < 1$. Một chuỗi lũy thừa trên $(-1, 1)$ xác định các hệ số của nó, vì hệ số của $\rho^j$ là đạo hàm cấp $j$ tại $0$ chia cho $j!$. Vậy $d_k = c_k$, mâu thuẫn với $|w^n_k - c_k| \ge \varepsilon$ trên $N_1$.
:::

Với $k = 1$, phần 2 là giới hạn $W^1[\mathrm{Maj}_n] \to \frac{2}{\pi}$ mà Chương 1 đã tìm ra bằng tích Wallis. Tổng của tất cả các $c_k$ bằng $1$. Mỗi tổng hữu hạn của các $c_k$ không vượt quá $1$, vì nó là giới hạn của các tổng hữu hạn của các trọng lượng. Với $0 < \rho < 1$, ta có $F(\rho) = \sum_k c_k \rho^k \le \sum_k c_k$, vì $c_k \ge 0$, và $F(\rho) \to F(1) = 1$ khi $\rho \to 1$. Vậy ở giới hạn, không có trọng lượng nào thoát ra các mức vô hạn, và khoảng $64$ phần trăm trọng lượng ở lại mức 1. @fig:nstb-weights so sánh các trọng lượng của $\mathrm{Maj}_9$ với các giới hạn $c_k$.

Với $\delta$ nhỏ, $\arccos(1 - 2\delta)$ gần bằng $2\sqrt{\delta}$, vì $\cos(2\sqrt{\delta}) = 1 - 2\delta + O(\delta^2)$. Vậy với một $\delta$ nhỏ cố định và mọi $n$ lớn, hàm đa số đổi kết quả với xác suất khoảng $\frac{2}{\pi} \sqrt{\delta}$. Với $\delta$ nhỏ, số này lớn hơn nhiều so với số $\delta$ của một hàm độc tài, nhưng nhỏ hơn nhiều so với $\frac{1}{2}$.

::: example ex:nstb-majority-half (Các hàm đa số tại hệ số tương quan một nửa)
Một chương trình tính các trọng lượng của $\mathrm{Maj}_n$ theo @prop:wcub-majority, rồi tính @eq:nstb-stability tại $\rho = \frac{1}{2}$.

| $n$ | $\operatorname{Stab}_{1/2}[\mathrm{Maj}_n]$ | Số thập phân |
| --- | --- | --- |
| $3$ | $\frac{13}{32}$ | $0.40625$ |
| $5$ | $\frac{769}{2048}$ | $0.37549$ |
| $7$ | $\frac{11869}{32768}$ | $0.36221$ |
| $9$ | $\frac{2979769}{8388608}$ | $0.35522$ |
| giới hạn | $\frac{2}{\pi} \arcsin \frac{1}{2} = \frac{1}{3}$ | $0.33333$ |

Bốn giá trị này giảm dần về $\frac{1}{3}$, nhưng giảm chậm. Với $n = 3$, @ex:nstb-majority-three cho $\frac{3}{4} \cdot \frac{1}{2} + \frac{1}{4} \cdot \frac{1}{8} = \frac{13}{32}$.
:::

::: figure fig:nstb-weights {fig=d9-nstb-weights width=0.8}
Các trọng lượng $W^k[\mathrm{Maj}_9]$ tại các mức lẻ $k = 1, 3, 5, 7, 9$ dưới dạng các cột, và các giới hạn $c_k$ của @eq:nstb-arcsin dưới dạng các chấm. Mỗi cột nằm cao hơn chấm của nó. Tổng các cột bằng $1$, và tổng của năm chấm nhỏ hơn $1$. Cột cuối cùng cao hơn chấm của nó rất nhiều, vì nó còn chứa phần trọng lượng mà giới hạn đặt ở các mức trên $9$.
:::

Định lý này cũng đúng với $n$ chẵn, với một quy tắc bất kỳ cho trường hợp hòa phiếu. Tích $\mathrm{Maj}_n(x) \mathrm{Maj}_n(y)$ chỉ khác $h(S_n, T_n)$ khi có một tổng bằng $0$. Theo @thm:stirling, điều này có xác suất không vượt quá $2 \binom{n}{n/2} 2^{-n}$, và số này dần tới $0$.

::: pitfall pit:nstb-more-stable (Hàm đa số không ổn định hơn hàm độc tài)
Với mỗi $\delta$ cố định, @thm:nstb-majority cho giới hạn của $\operatorname{NS}_\delta[\mathrm{Maj}_n]$, và giới hạn này dần tới $0$ cùng với $\delta$. Định lý không nói rằng hàm đa số ổn định hơn hàm độc tài. Với một $\delta$ nhỏ cố định và mọi $n$ lớn, hàm đa số đổi kết quả với xác suất khoảng $\frac{2}{\pi} \sqrt{\delta}$, và số này lớn hơn $\delta$. Với $\delta = \frac{1}{10}$, bảng của @sec:nstb-opening cho $0.176$ so với $0.1$.
:::

::: check chk:nstb-majority

1. Giới hạn của $\operatorname{NS}_{1/2}[\mathrm{Maj}_n]$ là bao nhiêu? Hãy giải thích kết quả mà không dùng công thức.
2. Giới hạn của $\operatorname{Stab}_{-1/2}[\mathrm{Maj}_n]$ là bao nhiêu?
3. Vì sao các trọng lượng của $\mathrm{Maj}_n$ tại các mức chẵn bằng $0$?
:::

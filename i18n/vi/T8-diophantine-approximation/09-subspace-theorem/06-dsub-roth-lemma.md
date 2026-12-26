---
title: "Bổ đề Roth cho siêu phẳng"
source: content/T8-diophantine-approximation/09-subspace-theorem/06-dsub-roth-lemma.md
source_hash: "3c17d608"
translator: agent
reviewed_by: ""
---

Chương 8 chặn chỉ số tại một điểm có các tọa độ hữu tỉ với mẫu số lớn (@thm:drot-roth-lemma). Ở đây, một tích của các siêu phẳng có độ cao lớn thay cho điểm đó. Trong mỗi khối, ta giữ lại hai tọa độ, và siêu phẳng trở thành một phân số.

## Hai tọa độ

Cho $S$ là một siêu phẳng hữu tỉ trong $\mathbb{Q}^n$ với pháp vectơ nguyên thủy $N$, và gọi $H = \lvert N\rvert$ là số lớn nhất trong các $\lvert N_k\rvert$. Chọn $a$ với $\lvert N_a\rvert = H$. Với $b \neq a$, đặt $g_b = \gcd(N_a, N_b)$.

::: lemma lem:dsub-two-coordinates (Một cặp tọa độ tốt) {lean="none: Mathlib has no heights of subspaces"}
Có $b \neq a$ với $\lvert N_a\rvert/g_b \geq H^{1/(n-1)}$.
:::

::: proof
Ta chứng tỏ rằng $\prod_{b\neq a}g_b \leq \lvert N_a\rvert^{n-2}$; khi đó $g_b$ nhỏ nhất không quá $\lvert N_a\rvert^{(n-2)/(n-1)}$. Cho $\ell$ là một số nguyên tố, và gọi $\ell^e$ là lũy thừa của $\ell$ trong $N_a$. Vì $N$ nguyên thủy, có một $N_b$ không chia hết cho $\ell$, và khi đó $\ell \nmid g_b$. Mỗi số trong $n - 2$ số $g_b$ còn lại chứa nhiều nhất thừa số $\ell^e$. Vậy lũy thừa của $\ell$ trong tích không quá $\ell^{(n-2)e}$, với mọi $\ell$.
:::

Khi đó $-N_b/N_a = p/q$ dưới dạng phân số tối giản, với $q = \lvert N_a\rvert/g_b \geq H^{1/(n-1)}$. Với $n = 2$, tích trên chỉ có một thừa số, $g_b = 1$, và $q = H$.

::: example ex:dsub-two-coordinates (Không phải cặp nào cũng tốt)
Cho $N = (6, 10, 15)$, nên $H = 15$, $a = 3$ và $H^{1/2} = 3.87\ldots$. Ở đây $g_1 = 3$ và $g_2 = 5$, và tích $15$ của chúng không quá $15^{n-2} = 15$. Cặp $(3, 1)$ cho $-\frac6{15} = -\frac25$ với $q = 5$, và nó tốt. Cặp $(3, 2)$ cho $-\frac{10}{15} = -\frac23$ với $q = 3 < 3.87$.
:::

@fig:dsub-two-coordinates cho thấy hai giao tuyến của mặt phẳng này.

::: figure fig:dsub-two-coordinates {fig=t8-dsub-two-coordinates width=0.9}
Mặt phẳng $6x_1 + 10x_2 + 15x_3 = 0$ cắt mặt phẳng tọa độ $x_2 = 0$ theo một đường thẳng qua $(5, 0, -2)$, bên trái, và cắt mặt phẳng $x_1 = 0$ theo một đường thẳng qua $(0, 3, -2)$, bên phải. Đường thẳng thứ nhất cho phân số $-\frac25$ với mẫu số $5 \geq \sqrt{15}$.
:::

## Bổ đề

::: theorem thm:dsub-roth-lemma (Bổ đề Roth cho siêu phẳng) {lean="none: Mathlib has no generalized Wronskians"}
Cho $n \geq 2$, $m \geq 1$, cho $\omega$ là một số thực, và cho $r_1, \dots, r_m$ là các số nguyên dương. Cho $S_1, \dots, S_m$ là các siêu phẳng hữu tỉ trong $\mathbb{Q}^n$ với các pháp vectơ nguyên thủy $N_h$, và $H_h = \lvert N_h\rvert$. Cho $P \neq 0$ có hệ số nguyên và thuần nhất theo từng khối với bậc $r$. Giả sử

1. ta có $0 < \omega \leq 10^{-2^{m-1}}$;
2. ta có $r_{h+1} \leq \omega r_h$ với $1 \leq h < m$;
3. ta có $H_h^{r_h} \geq H_1^{(n-1)r_1}$ với $2 \leq h \leq m$, và $H_1^{\omega/(n-1)} \geq 64$;
4. ta có $H(P) \leq H_1^{\omega r_1/(n-1)}$.

Khi đó chỉ số của $P$ dọc theo $S_1 \times \dots \times S_m$ không quá $10\,\omega^{2^{1-m}}$.
:::

Các giả thiết là các giả thiết của @thm:drot-roth-lemma với $d_h = r_h$ và $H_h$ thay cho $q_h$, với thừa số $n - 1$ trong 3 và 4. Thừa số này bù cho phần mất trong @lem:dsub-two-coordinates.

::: proof
Gọi $\theta_0$ là chỉ số của $P$ dọc theo $S = S_1 \times \dots \times S_m$. Với mỗi $h$, chọn $a = a_h$ và $b = b_h$ theo @lem:dsub-two-coordinates, và viết $p_h/q_h = -N_{hb}/N_{ha}$ dưới dạng phân số tối giản. Gọi $X_D$ là $n - 2$ tọa độ còn lại của mỗi khối.

*Bước 1: tọa độ của các siêu phẳng.* Trong khối $h$, dùng các tọa độ $y_h = N_h \cdot X_h$, $X_{hb}$ và $X_D$. Điều này làm được vì $N_{ha} \neq 0$. Khi đó $S_h$ là $y_h = 0$. Lấy $w_h = e_a$ trong @eq:dsub-expansion. Nó cộng $t_hN_{ha}$ vào $y_h$ và không làm thay đổi tọa độ nào khác. Vậy $\theta_0$ là trọng số nhỏ nhất của một $j$ sao cho hệ số của $y^j$ trong $P$, một đa thức theo các $X_{hb}$ và $X_D$, khác $0$.

*Bước 2: một cặp tọa độ.* Viết $P = \sum_\mu X_D^\mu P_\mu$, trong đó các $P_\mu$ là đa thức theo các $X_{ha}$ và $X_{hb}$. Chúng có hệ số nguyên, $H(P_\mu) \leq H(P)$, và $P_\mu$ có bậc không quá $r_h$ theo cặp của khối $h$. Chọn $\mu$ với $P_\mu \neq 0$ sao cho $P_\nu = 0$ với mọi $\nu \neq \mu$ có $\nu \leq \mu$ theo từng tọa độ. Trong các tọa độ mới, $X_{ha} = (y_h - N_{hb}X_{hb} - \dots)/N_{ha}$, trong đó dấu ba chấm thay cho các hạng tử theo $X_D$. Vậy $X_D^\nu P_\nu$ chỉ góp vào các lũy thừa $X_D^{\nu'}$ với $\nu' \geq \nu$. Theo cách chọn $\mu$, hệ số của $X_D^\mu$ là $R = P_\mu$ tại $X_{ha} = (y_h - N_{hb}X_{hb})/N_{ha}$. Hệ số của $y^j$ trong $R$ là hệ số của $X_D^\mu$ trong hệ số của $y^j$ trong $P$. Vậy nó bằng $0$ với các trọng số nhỏ hơn $\theta_0$.

*Bước 3: một phân số.* Đặt $G(x_1, \dots, x_m) = P_\mu$ tại $X_{ha} = x_h$ và $X_{hb} = 1$. Khi đó $G \neq 0$, vì $P_\mu$ thuần nhất theo mỗi cặp. Đa thức này có hệ số nguyên, có bậc không quá $r_h$ theo $x_h$, và $H(G) \leq H(P)$. Với $X_{hb} = 1$, ta được $y_h = N_{ha}(x_h - p_h/q_h)$. Vậy hệ số Taylor của $G$ tại $(p_1/q_1, \dots, p_m/q_m)$ ứng với $j$ là $\prod_hN_{ha}^{j_h}$ nhân với hệ số của $y^j$ trong $R$ tại $X_{hb} = 1$. Nó bằng $0$ với các trọng số nhỏ hơn $\theta_0$, và $\operatorname{ind}G \geq \theta_0$ với các trọng số $1/r_h$.

*Bước 4: các giả thiết.* Giả thiết 1 và 2 của @thm:drot-roth-lemma với $d_h = r_h$ là 1 và 2 ở đây. Vì $H_h^{1/(n-1)} \leq q_h \leq H_h$, giả thiết 3 cho $q_h^{r_h} \geq H_h^{r_h/(n-1)} \geq H_1^{r_1} \geq q_1^{r_1}$ và $q_1^\omega \geq H_1^{\omega/(n-1)} \geq 64$. Giả thiết 4 cho $H(G) \leq H_1^{\omega r_1/(n-1)} \leq q_1^{\omega r_1}$. Vậy $\theta_0 \leq \operatorname{ind}G \leq 10\,\omega^{2^{1-m}}$.
:::

Trong @sec:dsub-three, các $S_h$ là các mặt phẳng $S(Q_h)$ của @prop:dsub-dichotomy, với $H_h$ ít nhất là $Q_h^\gamma/\sqrt n$.

::: check chk:dsub-roth-lemma
1. Với $N = (4, 6, 9)$, tìm $a$, các số $g_b$ và một $b$ tốt.
2. Vì sao chứng minh không thể lấy $X_D = 0$, tức là $\mu = 0$, trong Bước 2?
3. Giả thiết nào của @thm:dsub-roth-lemma không đúng với $P = (N_1 \cdot X_1)^{r_1}$ và $m = 1$, và chỉ số của $P$ này là bao nhiêu?
:::

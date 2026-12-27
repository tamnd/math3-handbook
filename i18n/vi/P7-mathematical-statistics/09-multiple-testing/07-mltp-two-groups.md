---
title: "Hai nhóm và tỉ lệ địa phương"
source: content/P7-mathematical-statistics/09-multiple-testing/07-mltp-two-groups.md
source_hash: "d55e5dba"
translator: agent
reviewed_by: ""
---

Xác suất để một kết quả trong danh sách là sai sẽ có ý nghĩa nếu việc các giả thuyết đúng hay sai cũng là ngẫu nhiên.

## Mô hình

Trong **mô hình hai nhóm** [@efron2001], có $m$ cặp độc lập $(\theta_i, T_i)$ có cùng phân phối. Giả thuyết $H_i$ đúng nếu $\theta_i = 0$, và điều này có xác suất $\pi_0 \in (0, 1)$. Khi biết $\theta_i = 0$, thống kê $T_i$ có mật độ $f_0$, còn trong trường hợp ngược lại nó có mật độ $f_1$. Vậy $T_i$ có mật độ $f = \pi_0 f_0 + (1 - \pi_0) f_1$. **Tỉ lệ phát hiện sai địa phương** là xác suất để một giả thuyết đúng khi biết thống kê của nó:
$$ \ell(t) = P(\theta_i = 0 \mid T_i = t) = \frac{\pi_0 f_0(t)}{f(t)} . $$
Ta đặt $\ell(t) = 1$ tại những nơi $f(t) = 0$. *Tỉ lệ ở đuôi* $Q(z) = P(\theta_i = 0 \mid T_i \ge z)$ là kỳ vọng của $\ell(T_i)$ khi biết $T_i \ge z$.

::: example ex:mltp-two-groups (Tỉ lệ tại ngưỡng)
Cho $\pi_0 = 0.95$, và cho $f_0$ và $f_1$ là các mật độ của $N(0, 1)$ và $N(3, 1)$. Tỉ lệ ở đuôi là $0.1$ tại $z = 2.6826$, và một kiểm định với ngưỡng này tìm ra một hiệu ứng với xác suất $0.625$. Nhưng một kết quả có $T_i = 2.6826$ là sai với xác suất $\ell(2.6826) = 0.354$ (@fig:mltp-two-groups). Nếu ta muốn $\ell(T_i) \le 0.2$ với mỗi kết quả thì ngưỡng là $2.944$, và tỉ lệ ở đuôi tại đó là $0.056$.
:::

::: figure fig:mltp-two-groups {fig=p7-mltp-two-groups width=1.0 panels=2}
Mô hình của @ex:mltp-two-groups. Hình (a) vẽ $0.95 f_0$ và $0.05 f_1$; diện tích của hai miền được tô màu ở bên phải $2.6826$ có tỉ số $1$ trên $9$. Hình (b) vẽ tỉ lệ ở đuôi $Q(z)$ (đường đen) và tỉ lệ địa phương $\ell(z)$ (đường màu).
:::

## Quy tắc tìm ra nhiều hiệu ứng nhất

Trong mục này, một quy tắc có thể dùng mọi thống kê $T = (T_1, \ldots, T_m)$ và có thể rút thăm: quy tắc bác bỏ $H_i$ với xác suất $\delta_i(T) \in [0, 1]$. Các cặp độc lập, nên $P(\theta_i = 0 \mid T) = \ell(T_i)$. Do đó
$$ E V = E \sum_i \delta_i(T) \, \ell(T_i) , \qquad E(R - V) = E \sum_i \delta_i(T) \, (1 - \ell(T_i)) . $$
Số thứ hai là số trung bình các hiệu ứng tìm được. *Tỉ lệ biên* $\frac{E V}{E R}$ là tỉ số của hai kỳ vọng, không phải kỳ vọng của $\frac{V}{R}$.

::: theorem thm:mltp-local-fdr (Quy tắc tốt nhất đặt ngưỡng cho tỉ lệ địa phương) {lean="none: không có trong Mathlib"}
Cho $0 < q < \pi_0$ và $P(\ell(T_1) < q) > 0$.

1. Tồn tại $c \in (q, 1]$ và $\gamma \in [0, 1]$ sao cho quy tắc sau có $E R > 0$ và $E V = q \, E R$: $\delta_i$ bằng $1$ khi $\ell(T_i) < c$, bằng $\gamma$ khi $\ell(T_i) = c$, và bằng $0$ khi $\ell(T_i) > c$.
2. Trong mọi quy tắc có $E V \le q \, E R$, quy tắc này có số trung bình các hiệu ứng tìm được lớn nhất.
:::

::: proof
*Phần 1.* Đặt $H(a) = E \big[ (\ell(T_1) - q) \, \mathbf{1}\{\ell(T_1) < a\} \big]$ với $q \le a \le 1$. Hàm này không giảm và liên tục trái, và $H(q) < 0$. Gọi $c$ là cận trên đúng của mọi $a \in [q, 1]$ có $H(a) \le 0$. Khi đó $H(c) \le 0$. Khi $a \downarrow q$, các giá trị $H(a)$ tiến tới $H(q) < 0$, nên $c > q$. Đặt $h = (c - q) \, P(\ell(T_1) = c)$. Khi đó $H(c) + h \ge 0$: với $c < 1$, đây là giới hạn của $H(a) > 0$ khi $a \downarrow c$, còn với $c = 1$, đây là $E \ell(T_1) - q = \pi_0 - q > 0$. Vậy có một $\gamma \in [0, 1]$ cho $H(c) + \gamma h = 0$. Phương trình này là $E V - q \, E R = 0$ chia cho $m$. Ngoài ra $E R > 0$, vì biến cố $\ell < q$ có xác suất dương.

*Phần 2.* Với một quy tắc $\delta$, đặt $\psi(t) = \frac1m \sum_i E[\delta_i(T) \mid T_i = t]$. Đây là một kiểm định dựa trên một thống kê, và
$$ \begin{aligned} E V - q \, E R &= m \int \psi \, (\ell - q) f \, dt , \\ E(R - V) &= m \int \psi \, (1 - \ell) f \, dt . \end{aligned} $$
Vậy ta tìm giá trị lớn nhất của $\int \psi g_0 \, dt$ dưới điều kiện $\int \psi g_1 \, dt \le 0$, trong đó $g_0 = (1 - \ell) f$ và $g_1 = (\ell - q) f$. Theo phần 2 của @thm:umpt-generalized, với một điều kiện và $c_1 = 0$, chỉ cần chứng tỏ rằng, với một $k \ge 0$ nào đó, quy tắc ở phần 1 bác bỏ tại những nơi $g_0 > k g_1$ và giữ lại tại những nơi $g_0 < k g_1$. Lấy $k = \frac{1 - c}{c - q}$. Tại những nơi $f > 0$,
$$ (1 - \ell)(c - q) > (1 - c)(\ell - q) \iff c \, (1 - q) > \ell \, (1 - q) \iff \ell < c , $$
và điều tương tự đúng khi thay $>$ bằng $<$. Tại những nơi $f = 0$, cả hai hàm bằng $0$.
:::

Quy tắc tốt nhất xét riêng từng thống kê, mặc dù mọi quy tắc đều được phép. Nếu $q \ge \pi_0$ thì quy tắc bác bỏ tất cả thỏa mãn điều kiện và tìm ra mọi hiệu ứng. Trong @ex:mltp-two-groups, $\ell$ giảm theo $t$, nên quy tắc tốt nhất là đặt một ngưỡng cho $T_i$. Nói chung không nhất thiết như vậy.

## Trong thực tế

Ta không biết $f$ và $\pi_0$. Khi $m$ lớn, ta có thể ước lượng $f$ từ tất cả các thống kê, bằng một đường cong trơn qua biểu đồ tần số ghép nhóm của chúng, và ước lượng $\pi_0$ bằng @eq:mltp-share hoặc bằng cận $1$. Phần giữa của biểu đồ này có thể không khớp với $N(0, 1)$. Khi đó Bradley Efron đề xuất dùng một *phân phối quy chiếu thực nghiệm* (empirical null): một phân phối được khớp với phần giữa thay cho $f_0$ [@efron2004c]. Nhưng cách làm này cũng có thể che mất nhiều hiệu ứng nhỏ.

::: check chk:mltp-two-groups
1. Chỉ ra rằng $Q(z)$ ít nhất bằng $\pi_0 \, (1 - F_0(z))$, trong đó $F_0$ là hàm phân phối của $f_0$.
2. Trong @ex:mltp-two-groups, tính $\ell(3)$.
3. Vì sao quy tắc “bác bỏ nếu $\ell(T_i) \le 0.2$” có $E V \le 0.2 \, E R$? Đây có phải là quy tắc tốt nhất với $q = 0.2$ không?
:::

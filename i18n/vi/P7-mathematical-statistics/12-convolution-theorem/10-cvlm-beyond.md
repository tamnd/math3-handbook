---
title: "Khi số tham số không hữu hạn"
source: content/P7-mathematical-statistics/12-convolution-theorem/10-cvlm-beyond.md
source_hash: "2e184642"
translator: agent
reviewed_by: ""
---

Ta chỉ biết rằng phân phối của dữ liệu có phương sai hữu hạn. Đi qua phân phối đúng có nhiều mô hình nhỏ với một tham số, và mỗi mô hình cho ta một cận cho kỳ vọng.

## Các đường cong gồm các phân phối

Cho $P$ là một phân phối trên $\mathbb{R}$ với kỳ vọng $\mu_P$ và phương sai $\sigma^2 \in (0, \infty)$. Cho $g$ là một hàm Borel bị chặn với $\int g \, dP = 0$ và không phải là hàm bằng $0$ hầu khắp nơi. Với $\lvert t \rvert$ nhỏ,
$$ dP_{t,g} = (1 + t g) \, dP $$ {#eq:cvlm-tilt}
là một độ đo xác suất. Đây là một mô hình với một tham số thực $t$, và $P_{0,g} = P$. Với $\lvert t g \rvert \le \frac12$, ta có $\lvert \sqrt{1 + tg} - 1 - \frac12 t g \rvert \le t^2 g^2$. Vậy mô hình khả vi theo trung bình bình phương tại $t = 0$, với hàm điểm $g$ và thông tin $E_P g^2$. Kỳ vọng của $P_{t,g}$ là
$$ \mu_P + t \, E_P [x g(x)] = \mu_P + t \, E_P [(x - \mu_P) g(x)] . $$ {#eq:cvlm-mean-curve}
Theo @thm:cvlm-convolution, cận cho kỳ vọng trong mô hình nhỏ này là
$$ v_g = \frac{\big( E_P [(x - \mu_P) g(x)] \big)^2}{E_P g^2} . $$ {#eq:cvlm-vg}

Một ước lượng không biết phân phối phải tốt dọc theo mọi đường cong này (@fig:cvlm-submodels).

::: theorem thm:cvlm-mean (Kỳ vọng của một phân phối chưa biết) {lean="none: dựa trên thm:cvlm-convolution"}
Cho $P$ có kỳ vọng $\mu_P$ và phương sai $\sigma^2 \in (0, \infty)$.

1. Supremum của $v_g$ trên mọi hàm $g$ bị chặn như trên là $\sigma^2$.
2. Giả sử có một phân phối chung $L$ sao cho với mỗi $g$ như vậy, các ước lượng $T_n$ chính quy đối với kỳ vọng tại $t = 0$ trong mô hình $(P_{t,g})$, với phân phối giới hạn $L$. Khi đó $L = N(0, \sigma^2) * M$ với một phân phối $M$ nào đó.
3. Trung bình mẫu chính quy theo nghĩa này, với $L = N(0, \sigma^2)$.
:::

::: proof
*Phần 1.* Theo bất đẳng thức Cauchy-Schwarz, $v_g \le E_P (x - \mu_P)^2 = \sigma^2$. Với $c > 0$, đặt $f_c(x) = (x - \mu_P) \mathbf{1}\{\lvert x - \mu_P \rvert \le c\}$ và $g_c = f_c - E_P f_c$. Hàm $g_c$ bị chặn và có kỳ vọng $0$. Khi $c \to \infty$, ta có $f_c \to x - \mu_P$, và $\lvert f_c \rvert \le \lvert x - \mu_P \rvert$. Theo định lý hội tụ trội, $E_P f_c \to 0$, $E_P g_c^2 \to \sigma^2$ và $E_P [(x - \mu_P) g_c] \to \sigma^2$. Vậy $v_{g_c} \to \sigma^2$.

*Phần 2.* Lấy $g = g_c$ với $c$ lớn, nên $v_g > 0$. Theo @thm:cvlm-convolution, $L = N(0, v_g) * M_g$. Vậy $\varphi_L(u) \, e^{\frac12 v_g u^2}$ là hàm đặc trưng của $M_g$. Khi $c \to \infty$, các hàm này hội tụ với mọi $u$ đến $\varphi_L(u) \, e^{\frac12 \sigma^2 u^2}$, một hàm liên tục tại $0$. Theo @thm:chf-levy-continuity, đây là hàm đặc trưng của một phân phối $M$. Vậy $\varphi_L$ là tích của các hàm đặc trưng của $N(0, \sigma^2)$ và $M$.

*Phần 3.* Ta có $\sqrt n \, (\bar X - \mu_P) = n^{-1/2} \sum_i a(X_i)$ với $a(x) = x - \mu_P$. Đạo hàm của kỳ vọng dọc theo đường cong là $E_P [a g]$ theo @eq:cvlm-mean-curve. Đây là @eq:cvlm-condition. Theo @prop:cvlm-linear-regular, trung bình mẫu chính quy với $L = N(0, E_P a^2)$.
:::

Vậy khi không có mô hình, không ước lượng chính quy nào của kỳ vọng tốt hơn trung bình mẫu. Khi có mô hình thì có thể có: đối với một phân phối logistic, cận là $3$ còn phương sai là $3.290$.

::: figure fig:cvlm-submodels {fig=p7-cvlm-submodels width=0.98 panels=2}
Các đường cong gồm các phân phối, đi qua phân phối mũ $P$ với kỳ vọng $1$ và phương sai $1$. (a) Mật độ của $P$ (nét liền) và của $P_{t,g}$ với $t = 0.4$: với $g = \mathrm{sign}(x - \ln 2)$ (nét đứt) và với $g = g_c$, trong đó $c = 2$ (đường đậm có màu). (b) Cận $v_{g_c}$ của các đường cong có hướng $g_c$, theo $c$. Cận này tăng đến phương sai $1$ (đường nét đứt). Đường nét chấm là cận $0.480$ của hàm dấu.
:::

## Các từ của lý thuyết tổng quát

Chứng minh này cũng dùng được cho một hàm khả vi $F$ của nhiều kỳ vọng $E_P b$, trong đó $b \colon \mathcal{X} \to \mathbb{R}^d$ có các mômen bậc hai hữu hạn. Đặt $a = \dot F (b - E_P b)$ với $\dot F$ là đạo hàm tại $E_P b$. Nếu $E_P a^2 > 0$, thì định lý đúng khi thay $\sigma^2$ bằng $E_P a^2$ và thay $\bar X$ bằng $F$ của các trung bình mẫu. Một ví dụ là hệ số tương quan mẫu (@exr:cvlm-correlation).

Các hàm điểm $g$ của mọi đường cong trơn đi qua $P$ trong một mô hình sinh ra *không gian tiếp xúc* của mô hình tại $P$. Với $k$ tham số, số chiều của không gian này nhiều nhất là $k$. Nếu không biết gì về $P$, đó là không gian mọi hàm $g \in L^2(P)$ có kỳ vọng $0$. P16 nghiên cứu các mô hình ở giữa hai trường hợp này.

::: check chk:cvlm-beyond
1. Tính $v_g$ với $g = \mathrm{sign}(x - q)$, trong đó $P$ có hàm phân phối liên tục và $q$ là trung vị của $P$. Biểu diễn kết quả qua $E_P \lvert x - q \rvert$.
2. Giả sử đã biết rằng $P$ đối xứng quanh kỳ vọng của nó. Những hàm $g$ nào được chấp nhận cho các đường cong có tâm cố định?
3. Vì sao phần 2 đòi hỏi cùng một phân phối $L$ cho mọi $g$?
:::

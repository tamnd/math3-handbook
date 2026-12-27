---
title: "Các cận không dùng đạo hàm"
source: content/P7-mathematical-statistics/03-unbiased-estimation/06-unbi-hcr.md
source_hash: "69fb2fa8"
translator: agent
reviewed_by: ""
---

Cận Cramér-Rao so sánh $P_\theta$ với các phân phối ở gần nó. Với một phân phối khác $P_{\theta'}$, ta không cần đạo hàm nào.

## Hai phân phối là đủ

::: theorem thm:unbi-hcr (Cận Hammersley-Chapman-Robbins) {lean="none: không có trong Mathlib"}
Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình bất kỳ, cho $\theta, \theta' \in \Theta$, cho $P_{\theta'}$ liên tục tuyệt đối đối với $P_\theta$, và đặt $L = \frac{dP_{\theta'}}{dP_\theta}$. Giả sử
$$ \chi^2 = E_\theta (L - 1)^2 $$ {#eq:unbi-chi}
dương và hữu hạn. Cho $T$ là một ước lượng không chệch của một $\psi(\theta)$ thực với $E_\theta T^2 < \infty$. Khi đó
$$ \operatorname{Var}_\theta T \ge \frac{(\psi(\theta') - \psi(\theta))^2}{\chi^2} . $$ {#eq:unbi-hcr}
Dấu bằng xảy ra khi và chỉ khi $T = \psi(\theta) + c \, (L - 1)$ $P_\theta$-hầu chắc chắn với một số $c$.
:::

::: proof
Ta có $E_\theta (L - 1) = 0$. Vì $T$ và $L$ có bình phương khả tích dưới $P_\theta$, ta có $\psi(\theta') = E_{\theta'} T = E_\theta (T L)$. Vậy
$$ \psi(\theta') - \psi(\theta) = E_\theta ( T (L - 1) ) = E_\theta ( (T - \psi(\theta))(L - 1) ) . $$
Bình phương của số này không quá $\operatorname{Var}_\theta T \cdot \chi^2$ theo @thm:cauchy-schwarz-expectation. Dấu bằng nghĩa là $T - \psi(\theta)$ là một bội của $L - 1$, vì $\chi^2 > 0$.
:::

Số $\chi^2$ được gọi là khoảng cách khi bình phương của $P_{\theta'}$ tới $P_\theta$. Ta có thể lấy cận trên đúng theo $\theta'$. Cả @eq:unbi-hcr và cận trên đúng này đều được gọi là **cận Hammersley-Chapman-Robbins** [@hammersley1950; @chapmanrobbins1951].

::: example ex:unbi-hcr-poisson (Trở lại xác suất của một giây im lặng)
Với $n \ge 2$ số đếm Poisson có tổng $S$ và hai cường độ $\lambda$ và $\lambda'$, ta có
$$ L = e^{-n(\lambda' - \lambda)} \Big( \frac{\lambda'}{\lambda} \Big)^S , \qquad \chi^2 = E_\lambda L^2 - 1 = e^{n (\lambda' - \lambda)^2/\lambda} - 1 . $$ {#eq:unbi-chi-poisson}
Lấy $\psi(\lambda) = e^{-\lambda}$ và $\lambda' = \lambda (1 - \frac1n)$. Tử số của @eq:unbi-hcr là $e^{-2\lambda} (e^{\lambda/n} - 1)^2$ và $\chi^2 = e^{\lambda/n} - 1$. Vậy cận đúng bằng phương sai của ước lượng không chệch tốt nhất, tức là @eq:unbi-silent-variance với $n$ thay cho $10$. Lý do là $L$ là một bội của $(1 - \frac1n)^S$.

Khi $\lambda' \to \lambda$, cận tiến đến $\frac{\lambda}{n} e^{-2\lambda}$, chính là cận Cramér-Rao (@fig:unbi-hcr (b)).
:::

## Một mật độ có đầu mút di động

::: example ex:unbi-uniform (Các phân phối đều trên một khoảng)
Cho $X_1, \ldots, X_n$ độc lập và có phân phối đều trên $(0, \theta)$, $\theta > 0$. Giá trị lớn nhất $M$ là đủ, với mật độ $n m^{n - 1} \theta^{-n}$ trên $(0, \theta)$. Nó là đầy đủ: nếu $\int_0^\theta g(m) m^{n - 1} \, dm = 0$ với mọi $\theta > 0$, thì $g = 0$ hầu khắp nơi (@thm:ldiff-ftc). Từ $E_\theta M = \frac{n}{n + 1} \theta$ và $E_\theta M^2 = \frac{n}{n + 2} \theta^2$, ước lượng không chệch tốt nhất của $\theta$ là
$$ \frac{n + 1}{n} M , \qquad \text{với phương sai } \frac{\theta^2}{n(n + 2)} . $$ {#eq:unbi-uniform-variance}
Với $\theta' > \theta$, phân phối $P_{\theta'}$ không liên tục tuyệt đối đối với $P_\theta$. Vậy lấy $\theta' = (1 - u) \theta$ với $0 < u < 1$. Khi đó $L = (1 - u)^{-n}$ nếu $M \le \theta'$ và $0$ nếu không, và $\chi^2 = (1 - u)^{-n} - 1$. Mỗi ước lượng không chệch có phương sai ít nhất là
$$ \theta^2 \sup_{0 < u < 1} \frac{u^2}{(1 - u)^{-n} - 1} . $$ {#eq:unbi-uniform-bound}
Với $n = 10$, giá trị lớn nhất là $0.00559 \, \theta^2$, tại khoảng cách $u = 0.131$. Ước lượng không chệch tốt nhất có phương sai $\frac{\theta^2}{120} = 0.00833 \, \theta^2$ (@fig:unbi-hcr (a)).
:::

::: figure fig:unbi-hcr {fig=p7-unbi-hcr width=1.0 panels=2}
Cận được xem như một hàm của khoảng cách giữa hai tham số, với $n = 10$. Đường nét đứt là phương sai của ước lượng không chệch tốt nhất. (a) Các phân phối đều với $\theta = 1$. Cận có giá trị lớn nhất $0.00559$ tại $u = 0.131$ (chấm). (b) Các số đếm Poisson với $\lambda = 3.6$ và mục tiêu $e^{-\lambda}$, theo đơn vị $10^{-4}$. Đường cong bắt đầu tại cận Cramér-Rao $2.69$ (chấm rỗng). Tại khoảng cách $0.36$ (chấm) nó chạm đường nét đứt.
:::

Phương sai có bậc $\frac{1}{n^2}$, chứ không phải $\frac1n$. Cận trên đúng trong @eq:unbi-uniform-bound nhân với $n^2$ tiến đến $0.6476$ theo @exr:unbi-hcr-constant. Công thức Cramér-Rao sẽ cho “cận” $\frac{\theta^2}{n^2}$, từ đạo hàm hằng $-\frac n\theta$ của lôgarit của mật độ. Phương sai @eq:unbi-uniform-variance nhỏ hơn số này.

::: check chk:unbi-hcr
1. Cho $X$ có phân phối $N(\theta, 1)$. Chứng minh rằng $\chi^2 = e^{h^2} - 1$ với $\theta' = \theta + h$, và tìm cận @eq:unbi-hcr tốt nhất cho $\psi(\theta) = \theta$.
2. Tính cận @eq:unbi-uniform-bound với $n = 1$. Khi đó phương sai của ước lượng không chệch tốt nhất là bao nhiêu?
3. Cho $\Theta$ là tập các số nguyên, và cho $X$ có phân phối $N(\theta, 1)$. Từ @thm:unbi-hcr, ta được cận nào cho phương sai của một ước lượng không chệch của $\theta$?
:::

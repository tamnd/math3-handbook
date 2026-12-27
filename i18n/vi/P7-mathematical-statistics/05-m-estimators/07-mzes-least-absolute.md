---
title: "Tiêu chuẩn không có đạo hàm"
source: content/P7-mathematical-statistics/05-m-estimators/07-mzes-least-absolute.md
source_hash: "d6d89c80"
translator: agent
reviewed_by: ""
---

Hàm $\operatorname{sgn}(x - \theta)$ có bước nhảy, nên trung vị không thỏa mãn các điều kiện cổ điển. Nhưng tiêu chuẩn của trung vị là lồi. Ta trình bày theo chứng minh của Nils Lid Hjort và David Pollard [@hjortpollard1993].

## Một hàm lồi ở gần một hàm bậc hai

::: theorem thm:mzes-convex-normal (Phân phối giới hạn cho các tiêu chuẩn lồi) {lean="none: Mathlib không có lý thuyết tiệm cận của ước lượng"}
1. Cho $A_n$ là các hàm lồi ngẫu nhiên trên $\mathbb{R}^k$, có giá trị thực, với
$$ A_n(h) = \tfrac12 h^{\mathsf T} V h + U_n^{\mathsf T} h + C_n + r_n(h) , $$ {#eq:mzes-quadratic}
trong đó $V$ đối xứng và xác định dương, $U_n = O_P(1)$, các $C_n$ là các số ngẫu nhiên, và $r_n(h) \to 0$ theo xác suất với mỗi $h$. Nếu $A_n(\hat h_n) \le \inf A_n + o_P(1)$ thì $\hat h_n = - V^{-1} U_n + o_P(1)$.
2. Cho $X_1, X_2, \ldots$ là các biến thực độc lập và có cùng một phân phối. Cho $\rho$ lồi trên $\mathbb{R}$, và cho $\psi(u)$ nằm giữa đạo hàm trái và đạo hàm phải của $\rho$ tại $u$. Đặt $\lambda(s) = E \, \psi(X_1 - \theta_0 - s)$. Giả sử $E \, \psi(X_1 - \theta_0 - s)^2 < \infty$ với mọi $s$ ở gần $0$, giả sử $\lambda(0) = 0$, và giả sử $\lambda$ có đạo hàm $\lambda'(0) = -V < 0$. Nếu $\sum_i \rho(X_i - \hat\theta_n) \le \inf_\theta \sum_i \rho(X_i - \theta) + o_P(1)$ thì
$$ \sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N \Big( 0, \frac{E \, \psi(X_1 - \theta_0)^2}{V^2} \Big) . $$ {#eq:mzes-location-law}
:::

::: proof
*Phần 1.* Các hàm $A_n(h) - U_n^{\mathsf T} h - C_n$ là lồi và hội tụ về $\frac12 h^{\mathsf T} V h$ tại mỗi điểm. Theo @lem:mzes-convexity, $\Delta_n = \sup \{ \lvert r_n(h) \rvert : \lvert h \rvert \le K \} \to 0$ theo xác suất với mỗi $K$. Đặt $a_n = - V^{-1} U_n$. Phần bậc hai của $A_n$ bằng $\frac12 (h - a_n)^{\mathsf T} V (h - a_n)$ cộng với một số hạng không chứa $h$. Gọi $\lambda_1 > 0$ là trị riêng nhỏ nhất của $V$, và cho $0 < \delta < 1$. Nếu $\lvert a_n \rvert \le K - 1$ thì mỗi $h$ với $\lvert h - a_n \rvert = \delta$ thỏa mãn $A_n(h) - A_n(a_n) \ge \frac12 \lambda_1 \delta^2 - 2 \Delta_n$. Nếu cận này dương thì, do tính lồi, nó đúng với mọi $h$ có $\lvert h - a_n \rvert \ge \delta$, như trong @eq:mzes-cone. Vậy $\lvert \hat h_n - a_n \rvert < \delta$, trừ một biến cố có xác suất nhiều nhất là $P(\lvert a_n \rvert > K - 1) + o(1)$. Vì $a_n = O_P(1)$, xác suất này nhỏ tùy ý khi $K$ lớn, với mọi $n$ đủ lớn.

*Phần 2.* Đặt $Y_i = X_i - \theta_0$ và $h = \sqrt n (\theta - \theta_0)$. Hàm $A_n(h) = \sum_i \big( \rho(Y_i - \frac{h}{\sqrt n}) - \rho(Y_i) \big)$ là lồi và có cùng các điểm thấp nhất với tiêu chuẩn. Với $s = h/\sqrt n$, ta có $\rho(Y - s) - \rho(Y) = - \int_0^s \psi(Y - u) \, du = - s \psi(Y) + R$ với
$$ R = \int_0^s \big( \psi(Y) - \psi(Y - u) \big) \, du , \qquad 0 \le R \le \lvert s \rvert \, \lvert \psi(Y) - \psi(Y - s) \rvert , $$
vì $\psi$ không giảm. Gọi $R_i$ là phần dư ứng với $Y_i$. Theo định lý Fubini, $E R = - \int_0^s \lambda(u) \, du = \frac12 V s^2 + o(s^2)$, nên $\sum_i E R_i \to \frac12 V h^2$. Phương sai của tổng nhiều nhất là $n E R^2 \le h^2 E \lvert \psi(Y) - \psi(Y - s) \rvert^2$. Khi $s \downarrow 0$, hiệu $\psi(Y) - \psi(Y - s) \ge 0$ giảm về một giới hạn $J \ge 0$. Kỳ vọng $\lambda(0) - \lambda(s)$ của hiệu này tiến tới $0$, nên $J = 0$ hầu chắc chắn. Theo định lý hội tụ trội, kỳ vọng của bình phương hiệu cũng tiến tới $0$. Trường hợp $s \uparrow 0$ cũng như vậy. Vậy $\sum_i R_i \to \frac12 V h^2$ theo xác suất, và @eq:mzes-quadratic đúng với $k = 1$, $C_n = 0$ và $U_n = - \frac{1}{\sqrt n} \sum_i \psi(Y_i)$. Theo phần 1 và định lý giới hạn trung tâm, $\sqrt n (\hat\theta_n - \theta_0) = - U_n / V + o_P(1)$ có phân phối giới hạn @eq:mzes-location-law.
:::

Chỉ kỳ vọng $\lambda$ của $\psi$ cần có đạo hàm, và chỉ tại một điểm.

::: example ex:mzes-quantiles (Phân vị và ước lượng Huber)
*Phân vị.* Đặt $\psi(u) = \tau - \mathbf{1}\{u < 0\}$, và giả sử hàm phân phối $F$ có đạo hàm $f(\xi) > 0$ tại phân vị mức $\tau$, ký hiệu $\xi$. Khi đó $\lambda(s) = \tau - P(X < \xi + s)$, $V = f(\xi)$ và $E \psi^2 = \tau (1 - \tau)$. Vậy phân phối giới hạn của phân vị mẫu có phương sai $\tau (1 - \tau) / f(\xi)^2$. Đây là @prop:sdist-quantile-asymptotic, với một điều kiện chỉ tại một điểm. Với trung vị, phương sai là $1/(4 f(\xi)^2)$. Giá trị này là $\frac\pi2 = 1.571$ đối với $N(0, 1)$ và $\frac{\pi^2}{4} = 2.467$ đối với phân phối Cauchy.

*Ước lượng Huber.* Đặt $\psi(u) = \max(-k, \min(k, u))$, và cho phân phối của $Y = X - \theta_0$ đối xứng, không có khối lượng tại $\pm k$. Khi đó $V = P(\lvert Y \rvert < k)$, và nếu $V > 0$ thì phương sai của phân phối giới hạn là $E \min(Y^2, k^2) / V^2$. Với $N(0, 1)$ và $k = 1.345$, phương sai này là $1/0.950$. Vậy với dữ liệu chuẩn, ước lượng Huber giữ được $95$ phần trăm hiệu quả của trung bình.
:::

## Tổng sai số tuyệt đối nhỏ nhất

Định lý Gauss-Markov chỉ so sánh phương pháp bình phương tối thiểu với các ước lượng tuyến tính không chệch (@thm:nlm-gauss-markov). Ước lượng tiếp theo không phải là tuyến tính.

::: example ex:mzes-lad (Hồi quy với sai số tuyệt đối)
Cho $y_i = z_i^{\mathsf T} \beta_0 + e_i$ với các vectơ cố định $z_i \in \mathbb{R}^k$. Các sai số $e_i$ độc lập và có cùng một hàm phân phối $F$, với $F(0) = \frac12$ và có đạo hàm $f(0) > 0$ tại $0$. Giả sử $\frac1n \sum_{i \le n} z_i z_i^{\mathsf T} \to Q$ với $Q$ xác định dương, và $\max_{i \le n} \lvert z_i \rvert / \sqrt n \to 0$. Gọi $\hat\beta_n$ là một điểm thấp nhất của $\sum_i \lvert y_i - z_i^{\mathsf T} \beta \rvert$. Khi đó
$$ \sqrt n \, (\hat\beta_n - \beta_0) \Rightarrow N \Big( 0, \frac{1}{4 f(0)^2} Q^{-1} \Big) . $$ {#eq:mzes-lad-law}
*Chứng minh.* Đặt $h = \sqrt n (\beta - \beta_0)$ và $c_i = z_i^{\mathsf T} h / \sqrt n$, và đặt $c = \max_i \lvert c_i \rvert$. Khi đó $c \to 0$. Hàm lồi $A_n(h) = \sum_i (\lvert e_i - c_i \rvert - \lvert e_i \rvert)$ hầu chắc chắn bằng $\sum_i R_i - \sum_i c_i \operatorname{sgn}(e_i)$, với $R_i = 2 \int_0^{c_i} (\mathbf{1}\{e_i \le u\} - \mathbf{1}\{e_i \le 0\}) \, du$. Vậy $E R_i = 2 \int_0^{c_i} (F(u) - F(0)) \, du = f(0) c_i^2 + o(1) c_i^2$, trong đó số hạng $o(1)$ là đều theo $i$ vì $c \to 0$. Do đó $\sum_i E R_i \to f(0) \, h^{\mathsf T} Q h$. Hơn nữa, $0 \le R_i \le 2 \lvert c_i \rvert \mathbf{1}\{\lvert e_i \rvert \le c\}$, nên phương sai của tổng nhiều nhất là $4 \sum_i c_i^2 \, P(\lvert e_1 \rvert \le c) \to 0$. Vậy @eq:mzes-quadratic đúng với $V = 2 f(0) Q$ và $U_n = - \frac{1}{\sqrt n} \sum_i z_i \operatorname{sgn}(e_i)$. Với $a \ne 0$, các số hạng của $a^{\mathsf T} U_n$ có một cận tiến tới $0$, và phương sai tiến tới $a^{\mathsf T} Q a$. Theo @thm:lind-lindeberg-feller và @thm:chf-cramer-wold, $U_n \Rightarrow N(0, Q)$. Phần 1 của @thm:mzes-convex-normal cho phân phối giới hạn của $V^{-1} U_n$, và đó là @eq:mzes-lad-law.
:::

Phương pháp bình phương tối thiểu có phương sai giới hạn $\sigma^2 Q^{-1}$ nếu các sai số có kỳ vọng $0$ và phương sai $\sigma^2$. Hai phương sai khác nhau một thừa số $1/(4 f(0)^2 \sigma^2)$, giống như đối với trung vị và trung bình (@prop:pest-median-efficiency). Giờ đây, một $e_i$ lớn chỉ có ảnh hưởng bị chặn, nhưng một vectơ $z_i$ nằm rất xa vẫn có thể kéo lệch toàn bộ phép khớp. Với các phân vị khác của $y$ khi biết $z$, ta thay giá trị tuyệt đối bằng hàm kiểm tra [@koenker1978].

::: check chk:mzes-least-absolute
1. Tính phương sai của phân phối giới hạn của trung vị cho phân phối đều trên $(0, 1)$ và cho mật độ $\frac12 e^{-\lvert x \rvert}$.
2. Phần 2 của @thm:mzes-convex-normal không áp dụng được ở chỗ nào đối với trung vị của kết quả tung một đồng xu cân đối, với các giá trị $0$ và $1$?
3. Trong @ex:mzes-lad, cho $k = 1$ và $z_i = 2^i$. Điều kiện nào không đúng?
:::

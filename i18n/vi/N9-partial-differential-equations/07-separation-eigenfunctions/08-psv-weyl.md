---
title: "Luật Weyl"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/08-psv-weyl.md
source_hash: "35439c89"
translator: agent
reviewed_by: ""
---

Có bao nhiêu trị riêng của $U$ không vượt quá $\lambda$? Với một dây có độ dài $L$, có khoảng $\frac{L\sqrt\lambda}{\pi}$ trị riêng như vậy (@eq:strm-weyl). Trong số chiều cao hơn, nói chung không có công thức nào cho các $\lambda_k$, nhưng số đếm có một giới hạn đơn giản. Giới hạn đó chỉ thấy thể tích của $U$ và không thấy gì khác. Ta bắt đầu với một hình lập phương, ở đó việc đếm trị riêng là việc đếm điểm nguyên.

::: lemma lem:psv-cube (Đếm trên một hình lập phương) {lean="none: Mathlib has no comparison of the number of lattice points in a ball with its volume"}
Cho $a, \lambda > 0$ và $R = \frac{a\sqrt\lambda}{\pi}$. Cho $N_0$ là số các $m \in \mathbb{Z}^n$ với mọi $m_i \ge 1$ và $|m| \le R$, và $N_1$ là số tương ứng với mọi $m_i \ge 0$ và $|m| \le R$. Khi đó $N_0$ là hàm $N(\lambda)$ của một hình lập phương mở cạnh $a$, và
$$ \frac{\omega_n}{2^n} \max(R - \sqrt n, 0)^n \le N_0 \le \frac{\omega_n}{2^n} R^n \le N_1 \le \frac{\omega_n}{2^n} (R + \sqrt n)^n . $$ {#eq:psv-cube}
:::

::: proof
Các trị riêng của hình lập phương là $\frac{\pi^2}{a^2} |m|^2$ với $m_i \ge 1$ (@eq:psv-box và nhận xét sau @prop:psv-classical). Đây là khẳng định thứ nhất. Cho $O$ là tập các điểm $y \in \mathbb{R}^n$ với mọi $y_i \ge 0$. Phần của hình cầu $|y| \le \rho$ nằm trong $O$ có thể tích $2^{-n} \omega_n \rho^n$.

Với $N_0$, gắn cho $m$ hình lập phương đơn vị nhận $m$ làm đỉnh xa $0$ nhất. Các hình lập phương này không chồng lên nhau, và chúng nằm trong $O$ và trong hình cầu bán kính $R$. Chúng phủ mọi $y \in O$ với $|y| \le R - \sqrt n$ và mọi $y_i > 0$, vì phép làm tròn lên dịch chuyển $y$ không quá $\sqrt n$. Với $N_1$, gắn cho $m$ hình lập phương đơn vị nhận $m$ làm đỉnh gần $0$ nhất. Nhờ phép làm tròn xuống, các hình lập phương này phủ phần của hình cầu bán kính $R$ nằm trong $O$. Chúng nằm trong $O$ và trong hình cầu bán kính $R + \sqrt n$.
:::

::: theorem thm:psv-weyl (Luật Weyl) {lean="none: Mathlib has no Weyl law for the Dirichlet eigenvalues"}
Cho $U \subset \mathbb{R}^n$ bị chặn, mở và khác rỗng, và cho $\partial U$ là một tập có độ đo không. Khi đó
$$ \lim_{\lambda \to \infty} \frac{N(\lambda)}{\lambda^{n/2}} = \frac{\omega_n |U|}{(2\pi)^n} . $$ {#eq:psv-weyl}
:::

Đây là **luật Weyl**. Kế hoạch chứng minh như sau. Các hình lập phương nằm trong $U$ chặn $N(\lambda)$ từ dưới theo @cor:psv-monotone. Các hình lập phương phủ $U$ chặn nó từ trên, nếu trên mỗi hình lập phương ta đếm các côsin chứ không đếm các sin. @fig:psv-bracketing cho thấy cả hai họ.

::: figure fig:psv-bracketing {fig=n9-psv-bracketing width=0.95}
Một miền phẳng nằm giữa hai họ hình vuông cạnh $a$. Các hình vuông sẫm màu nằm trong miền. Các hình vuông sáng màu cũng chạm vào miền. (a) $a = \frac14$. (b) $a = \frac18$. Khi $a \to 0$, tổng diện tích các hình vuông sáng màu tiến tới $0$, vì biên là một tập có độ đo không.
:::

::: proof
Cố định $a > 0$ và chia $\mathbb{R}^n$ thành các hình lập phương đóng cạnh $a$ có đỉnh thuộc $a\mathbb{Z}^n$. Cho $p$ là số các hình lập phương này chứa trong $U$, và $q$ là số các hình lập phương chạm vào $U$.

*Bước 1, chặn dưới.* Phần trong của $p$ hình lập phương bên trong là các tập con mở rời nhau của $U$. Theo phần 2 của @cor:psv-monotone và bổ đề,
$$ N(\lambda) \ge p N_0 \ge p \, \frac{\omega_n}{2^n} \Big( \frac{a\sqrt\lambda}{\pi} - \sqrt n \Big)^n \quad \text{với giá trị lớn của } \lambda , \qquad \liminf_{\lambda \to \infty} \frac{N(\lambda)}{\lambda^{n/2}} \ge \frac{\omega_n}{(2\pi)^n} \, p a^n . $$

*Bước 2, một hàm trên một hình lập phương bên ngoài.* Cho $u \in V(U)$, thác triển bằng $0$, và cho $Q$ là một trong các hình lập phương bên ngoài mở, được dời về $(0, a)^n$. Với $m$ có mọi $m_i \ge 0$, đặt $C_m = \prod_i \cos \frac{m_i \pi x_i}{a}$ và $\lambda_m = \frac{\pi^2}{a^2} |m|^2$. Với $m_i \ge 1$, cho $C_{m,i}$ là cùng tích đó nhưng thay côsin theo biến $x_i$ bằng sin. Khi đó
$$ \int_Q \partial_i u \; C_{m,i} \, dx = -\frac{m_i \pi}{a} \int_Q u \, C_m \, dx . $$ {#eq:psv-by-parts}
Với một hàm thử $u$, đây là một phép tích phân từng phần theo $x_i$, không có số hạng biên vì sin bằng $0$ khi $x_i = 0$ và $x_i = a$. Với $u \in V(U)$, đẳng thức suy ra bằng cách qua giới hạn. Theo @prop:psv-rectangle, các $C_m$ đầy đủ trên $Q$, và các $C_{m,i}$ cũng vậy với mỗi $i$ cố định. Với $m_i \ge 1$, các chuẩn thỏa mãn $\lVert C_{m,i} \rVert = \lVert C_m \rVert$. Đặt $u_m = \int_Q u \, C_m \, dx \, / \, \lVert C_m \rVert$. Theo đẳng thức Parseval cho cả hai hệ,
$$ \int_Q u^2 \, dx = \sum_m u_m^2 , \qquad \int_Q |\nabla u|^2 \, dx = \sum_{i=1}^n \sum_m \Big( \frac{m_i \pi}{a} \Big)^2 u_m^2 = \sum_m \lambda_m u_m^2 . $$
Vậy nếu $u_m = 0$ với mọi $m$ có $\lambda_m \le \lambda$ thì $\int_Q |\nabla u|^2 \, dx > \lambda \int_Q u^2 \, dx$, hoặc $u = 0$ hầu khắp nơi trên $Q$.

*Bước 3, chặn trên.* Ta khẳng định rằng $N(\lambda) \le q N_1$. Cho $E$ là không gian sinh bởi các $\varphi_k$ với $\lambda_k \le \lambda$. Số chiều của nó là $N(\lambda)$, và $D(u, u) \le \lambda \lVert u \rVert^2$ trên $E$. Giả sử $N(\lambda) > q N_1$. Trên mỗi hình lập phương trong $q$ hình lập phương bên ngoài có $N_1$ tích $C_m$ với $\lambda_m \le \lambda$. Điều kiện trực giao với tất cả các tích đó là một hệ gồm $q N_1$ phương trình tuyến tính cho $u \in E$. Vậy hệ có một nghiệm $u \ne 0$ trong $E$. Các hình lập phương bên ngoài phủ $U$, sai khác một tập có độ đo không. Ta cộng bất đẳng thức của Bước 2 trên mọi hình lập phương bên ngoài và được $D(u, u) > \lambda \lVert u \rVert^2$, mâu thuẫn. Cùng với bổ đề,
$$ N(\lambda) \le q \, \frac{\omega_n}{2^n} \Big( \frac{a\sqrt\lambda}{\pi} + \sqrt n \Big)^n , \qquad \limsup_{\lambda \to \infty} \frac{N(\lambda)}{\lambda^{n/2}} \le \frac{\omega_n}{(2\pi)^n} \, q a^n . $$

*Bước 4, các hình lập phương nhỏ.* Các giới hạn theo $\lambda$ được lấy với mỗi $a$ cố định. Bây giờ cho $a \to 0$. Mỗi điểm của $U$ nằm trong một hình lập phương bên trong khi $a$ đủ nhỏ, nên theo định lý hội tụ bị trội, $p a^n \to |U|$. Các hình lập phương bên ngoài chứa $U$, và chúng nằm trong tập các điểm có khoảng cách tới $U$ không quá $a\sqrt n$. Khi $a \to 0$, các tập này giảm về $\overline U$. Do đó $\limsup q a^n \le |\overline U| = |U|$, vì $\partial U$ là một tập có độ đo không. Hai chặn trùng nhau ở giới hạn.
:::

Trị riêng thứ $k$ thỏa mãn $N(\lambda) < k \le N(\lambda_k)$ với mọi $\lambda < \lambda_k$. Vậy @eq:psv-weyl cho $\frac{k}{\lambda_k^{n/2}} \to \frac{\omega_n |U|}{(2\pi)^n}$, tức là
$$ \lambda_k \sim (2\pi)^2 \Big( \frac{k}{\omega_n |U|} \Big)^{2/n} \qquad (k \to \infty) . $$ {#eq:psv-weyl-k}
Với $n = 1$ và $\omega_1 = 2$, đây là $\lambda_k \sim \big( \frac{k\pi}{L} \big)^2$, quy tắc cho dây.

::: example ex:psv-count (Đếm cho một hình vuông và một hình tròn)
Với $n = 2$, luật này là $N(\lambda) \approx \frac{|U| \lambda}{4\pi}$. Nó bằng $\frac{\pi\lambda}{4}$ với hình vuông cạnh $\pi$ và $\frac\lambda4$ với hình tròn đơn vị.

| $\lambda$ | $N$, hình vuông | luật | $N$, hình tròn | luật |
|---|---|---|---|---|
| $100$ | $69$ | $78.5$ | $21$ | $25$ |
| $1000$ | $756$ | $785.4$ | $232$ | $250$ |
| $10000$ | $7754$ | $7854.0$ | $2456$ | $2500$ |

Số đếm cho hình vuông là số điểm nguyên với $m, k \ge 1$ trong một phần tư hình tròn. Số đếm cho hình tròn dùng @alg:psv-bessel-zeros, và mỗi không điểm của $J_m$ với $m \ge 1$ được đếm hai lần. @fig:psv-weyl cho thấy số đếm luôn nằm dưới giá trị của luật.
:::

::: figure fig:psv-weyl {fig=n9-psv-weyl width=0.95}
Số đếm $N(\lambda)$ (các bậc thang) và số hạng thứ nhất của luật Weyl (đường thẳng) với $0 \le \lambda \le 200$. Đường cong nét đứt là số hạng thứ nhất trừ đi $\frac{|\partial U| \sqrt\lambda}{4\pi}$. (a) Hình vuông cạnh $\pi$. (b) Hình tròn đơn vị.
:::

Khoảng cách trong hình có lý do của nó. Với hình vuông, số hạng thứ nhất cũng đếm các điểm trên các trục, khoảng một nửa số điểm đó. Như vậy là thừa $\frac12 \cdot 2\sqrt\lambda = \sqrt\lambda$ điểm, và $785.4 - 31.6 = 753.8$ gần với $756$. Vì $|\partial U| = 4\pi$ nên số hạng hiệu chỉnh là $\frac{|\partial U| \sqrt\lambda}{4\pi}$. Với hình tròn, nó cho $250 - 15.8 = 234.2$, so với $232$. Ta không chứng minh số hạng thứ hai cho các tập tổng quát.

Vậy các trị riêng của một cái trống xác định diện tích của nó. Chúng có xác định hình dạng của nó không? Đây là câu hỏi nổi tiếng của Kac [@kac1966], và @exr:psv-isospectral cho câu trả lời.

::: check chk:psv-weyl
1. Hình cầu đơn vị trong $\mathbb{R}^3$ có $\omega_3 = \frac{4\pi}{3}$. Luật này dự đoán có bao nhiêu trị riêng không vượt quá $\lambda$?
2. Vì sao ta dùng các côsin trên các hình lập phương bên ngoài?
3. Chứng minh dùng điều kiện $\partial U$ là một tập có độ đo không ở đâu?
4. Trong chứng minh, giới hạn nào được lấy trước, $\lambda \to \infty$ hay $a \to 0$, và vì sao?
:::

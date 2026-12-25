---
title: Phép đánh dấu và định lý Campbell
source: content/P4-stochastic-processes/05-poisson-processes/05-ppp-campbell.md
source_hash: "b891011e"
translator: agent
reviewed_by: ""
---

Một trận động đất có một thời điểm và một độ lớn, và một khoản bồi thường gửi tới công ty bảo hiểm có một thời điểm và một số tiền. Ta gắn cho mỗi điểm $X_i$ một dấu ngẫu nhiên $Y_i$ trong một không gian Ba Lan thứ hai $M$. Phân phối của dấu có thể phụ thuộc vào vị trí của điểm, thông qua một hạch xác suất $K$ từ $S$ tới $M$ (@def:cexp-kernel).

::: theorem thm:ppp-marking (Định lý đánh dấu) {lean="none: định lý đánh dấu cần phiếm hàm Laplace của một quá trình Poisson, mà Lean chưa có"}
Cho $N$ là một quá trình điểm Poisson trên $S$ với các điểm $X_i$ và cường độ $\Lambda$. Giả sử rằng, khi biết $\kappa, X_1, X_2, \ldots$, các dấu $Y_1, Y_2, \ldots$ độc lập có điều kiện và $Y_i$ có phân phối $K(X_i, \cdot)$. Khi đó các cặp $(X_i, Y_i)$ tạo thành một quá trình điểm Poisson trên $S \times M$ với cường độ $\hat\Lambda$ cho bởi
$$ \hat\Lambda(A \times B) = \int_A K(x, B) \, \Lambda(dx) . $$ {#eq:ppp-marked-intensity}
Nếu $K(x, \cdot) = \nu$ với mỗi $x$ thì $\hat\Lambda = \Lambda \otimes \nu$.
:::

::: proof
Với một tập Borel $C \subseteq S \times M$, đặt $\hat\Lambda(C) = \int K(x, \{y : (x, y) \in C\}) \, \Lambda(dx)$. Đây là một độ đo, nó thỏa mãn @eq:ppp-marked-intensity, và nó σ-hữu hạn vì $\hat\Lambda(S_n \times M) = \Lambda(S_n)$. Với hàm đo được $g \ge 0$ trên $S \times M$, tích phân là $\int g \, d\hat\Lambda = \int \int g(x, y) \, K(x, dy) \, \Lambda(dx)$. Điều này đúng trước hết với các hàm chỉ tiêu, rồi với các hàm đơn giản, và theo định lý hội tụ đơn điệu thì đúng với mọi $g \ge 0$.

Gọi $\hat N$ là quá trình điểm của các cặp, và đặt $e^{-F(x)} = \int e^{-g(x, y)} \, K(x, dy) \in [0, 1]$, với $F(x) = \infty$ khi tích phân bằng $0$. Khi đã biết các điểm, các dấu là độc lập, nên
$$ \mathbb{E}\Big[\exp\Big(-\int g \, d\hat N\Big) \Bigm| \kappa, X_1, X_2, \ldots\Big] = \prod_{i=1}^{\kappa} e^{-F(X_i)} = \exp\Big(-\int F \, dN\Big) . $$
Với $\kappa = \infty$, ta dùng các tích hữu hạn và định lý hội tụ bị trội. Theo @eq:ppp-laplace,
$$ \begin{aligned} L_{\hat N}(g) &= \exp\Big(-\int (1 - e^{-F(x)}) \, \Lambda(dx)\Big) \\ &= \exp\Big(-\int \int (1 - e^{-g(x, y)}) \, K(x, dy) \, \Lambda(dx)\Big) \\ &= \exp\Big(-\int (1 - e^{-g}) \, d\hat\Lambda\Big) . \end{aligned} $$
Theo @prop:ppp-laplace, $\hat N$ là một quá trình điểm Poisson với cường độ $\hat\Lambda$.
:::

Một quá trình có các dấu như vậy là một **quá trình Poisson có đánh dấu**. Phép tỉa là trường hợp $M = \{0, 1\}$. Các dấu ứng với một hạch cho trước tồn tại theo @thm:kext-ionescu-tulcea. Số hạng đầu tiên của nó là toàn bộ dãy $(\kappa, X_1, X_2, \ldots)$, một phần tử của một không gian Ba Lan $D$. Các số hạng tiếp theo là $Y_1, Y_2, \ldots$ trong $M$, và không gian trạng thái là hợp rời của $D$ và $M$.

::: example ex:ppp-quake-marks (Độ lớn làm dấu)
Ta xem các trận động đất của phần mở đầu là các điểm trong thời gian, với độ lớn làm dấu. Giả sử các dấu độc lập với các thời điểm và có cùng một phân phối $\nu$. Trong $457$ trận động đất có $30$ trận với độ lớn từ $8$ trở lên, nên ta ước lượng $\nu([8, \infty)) = 30/457$. Theo @thm:ppp-marking, cường độ của các trận động đất rất lớn trong thời gian là $\frac{457}{30} \cdot \frac{30}{457} = 1$ trận mỗi năm, và chúng độc lập với các trận nhỏ hơn. Một năm không có trận động đất rất lớn nào với xác suất $e^{-1} = 0.368$. Vậy ta kỳ vọng có $11.0$ năm như thế trong $30$ năm, và danh mục có $9$ năm. @fig:ppp-marks biểu diễn các dấu thành độ cao.
:::

::: figure fig:ppp-marks {fig=p4-ppp-marks width=1.0 panels=2}
Các điểm trong thời gian với dấu biểu diễn thành độ cao. (a) Một quá trình Poisson mô phỏng cường độ $2$ trên $[0, 20]$ với các dấu mũ độc lập có trung bình $1$, từ hạt giống numpy $4$. (b) Toàn bộ $457$ trận động đất cùng độ lớn của chúng. Các trận với độ lớn từ $8$ trở lên, gồm $30$ trận, là các chấm lớn hơn.
:::

## Tổng lấy trên các điểm

**Định lý Campbell** cho phân phối của một tổng lấy trên các điểm, chẳng hạn tổng của mọi khoản bồi thường.

::: theorem thm:ppp-campbell (Định lý Campbell) {lean="none: thư viện này chỉ có kỳ vọng cho hàm không âm, chưa có trường hợp khả tích và các phần 2 đến 4"}
Cho $N$ là một quá trình điểm trên $S$ với cường độ $\Lambda$ và các điểm $X_i$, và cho $f \colon S \to \mathbb{R}$ là đo được.

1. Nếu $f \ge 0$ hoặc $\int \lvert f \rvert \, d\Lambda < \infty$ thì $\mathbb{E}\big[\sum_i f(X_i)\big] = \int f \, d\Lambda$. Trong trường hợp thứ hai, tổng hội tụ tuyệt đối hầu chắc chắn.

Giả sử thêm $N$ là một quá trình điểm Poisson với $\Lambda$ σ-hữu hạn.

2. Nếu $f$ và $g$ khả tích và bình phương khả tích đối với $\Lambda$ thì
$$ \operatorname{Var}\Big(\sum_i f(X_i)\Big) = \int f^2 \, d\Lambda , \qquad \operatorname{Cov}\Big(\sum_i f(X_i), \sum_i g(X_i)\Big) = \int f g \, d\Lambda . $$
3. Nếu $\int \min(\lvert f \rvert, 1) \, d\Lambda < \infty$ thì tổng hội tụ tuyệt đối hầu chắc chắn, và với mỗi số thực $\theta$
$$ \mathbb{E}\Big[\exp\Big(i \theta \sum_i f(X_i)\Big)\Big] = \exp\Big(\int (e^{i \theta f} - 1) \, d\Lambda\Big) . $$ {#eq:ppp-campbell-chf}
Nếu tích phân này vô hạn thì $\sum_i \lvert f(X_i) \rvert = \infty$ hầu chắc chắn.
4. Nếu $f \ge 0$ thì $\mathbb{E}\big[\exp(-\sum_i f(X_i))\big] = \exp\big(-\int (1 - e^{-f}) \, d\Lambda\big)$.
:::

::: proof
Phần 4 là @prop:ppp-laplace.

*Phần 1.* Với $f = \mathbf{1}_A$, đây là định nghĩa của $\Lambda$. Công thức mở rộng cho các hàm đơn giản $f \ge 0$ nhờ tính tuyến tính, và cho mọi $f \ge 0$ nhờ định lý hội tụ đơn điệu, cả bên trong lẫn bên ngoài kỳ vọng. Nếu $\int \lvert f \rvert \, d\Lambda < \infty$ thì $\sum_i \lvert f(X_i) \rvert$ có trung bình hữu hạn, nên nó hữu hạn hầu chắc chắn. Ta trừ các công thức cho $f^+$ và $f^-$.

*Phần 2.* Trước hết cho $f = \sum_j a_j \mathbf{1}_{A_j} \ge 0$ là hàm đơn giản với các $A_j$ rời nhau có khối lượng hữu hạn. Các số đếm $N(A_j)$ độc lập với các phương sai $\Lambda(A_j)$, nên phương sai của $\sum_j a_j N(A_j)$ là $\sum_j a_j^2 \Lambda(A_j) = \int f^2 \, d\Lambda$. Kết hợp với phần 1, $\mathbb{E}\big[\big(\int f \, dN\big)^2\big] = \int f^2 \, d\Lambda + \big(\int f \, d\Lambda\big)^2$. Với một hàm $f \ge 0$ tổng quát, lấy các hàm đơn giản $f_n \uparrow f$. Mỗi giá trị dương của $f_n$ được nhận trên một tập có khối lượng hữu hạn, vì $f$ khả tích. Cả hai vế hội tụ theo định lý hội tụ đơn điệu, và điều này chứng minh công thức cho $f$. Với $f$ thực, các tập $\{f > 0\}$ và $\{f < 0\}$ rời nhau. Vậy $\int f^+ \, dN$ và $\int f^- \, dN$ độc lập theo @prop:ppp-restriction, và phương sai của hiệu của chúng là $\int (f^+)^2 \, d\Lambda + \int (f^-)^2 \, d\Lambda = \int f^2 \, d\Lambda$. Hiệp phương sai suy ra từ $\operatorname{Cov}(U, V) = \frac14 (\operatorname{Var}(U + V) - \operatorname{Var}(U - V))$.

*Phần 3, sự hội tụ.* Đặt $W = \sum_i \lvert f(X_i) \rvert \in [0, \infty]$. Khi $\theta \downarrow 0$ ta có $e^{-\theta W} \to \mathbf{1}\{W < \infty\}$, nên theo @eq:ppp-laplace và định lý hội tụ bị trội, $\mathbb{P}(W < \infty) = \lim_{\theta \downarrow 0} \exp(-\int (1 - e^{-\theta \lvert f \rvert}) \, d\Lambda)$. Với $0 < \theta \le 1$ và $a \ge 0$, ta có $1 - e^{-\theta a} \le \min(a, 1)$. Nếu $\int \min(\lvert f \rvert, 1) \, d\Lambda < \infty$ thì định lý hội tụ bị trội cho giới hạn $e^0 = 1$. Mặt khác $1 - e^{-\theta a} \ge (1 - e^{-\theta}) \min(a, 1)$: với $a \ge 1$ điều này là rõ ràng, và với $a \le 1$ thì vế trái lõm theo $a$, với dấu bằng tại $a = 0$ và $a = 1$. Vậy nếu $\int \min(\lvert f \rvert, 1) \, d\Lambda = \infty$ thì vế phải bằng $0$ với mỗi $\theta$.

*Phần 3, hàm đặc trưng.* Cho $f = \sum_j a_j \mathbf{1}_{A_j}$ là hàm đơn giản với các $A_j$ rời nhau có khối lượng hữu hạn. Theo @prop:chf-table và tính độc lập, vế trái của @eq:ppp-campbell-chf là $\prod_j \exp(\Lambda(A_j)(e^{i \theta a_j} - 1))$, chính là vế phải. Với một hàm $f$ tổng quát, lấy các hàm đơn giản $f_n \to f$ với $\lvert f_n \rvert \le \lvert f \rvert$. Các tập trên đó $f_n$ nhận một giá trị khác không có khối lượng hữu hạn, vì $\int \min(\lvert f_n \rvert, 1) \, d\Lambda < \infty$. Trên biến cố $W < \infty$, ta có $\sum_i f_n(X_i) \to \sum_i f(X_i)$ theo định lý hội tụ bị trội cho tổng. Vậy các vế trái hội tụ. Ở vế phải, $\lvert e^{i \theta f_n} - 1 \rvert \le \min(2, \lvert \theta f_n \rvert) \le (2 + \lvert \theta \rvert) \min(\lvert f \rvert, 1)$, và định lý hội tụ bị trội lại áp dụng được.
:::

::: example ex:ppp-shot-noise (Nhiễu bắn)
Các electron tới một điện cực tại các điểm $X_i$ của một quá trình Poisson thuần nhất cường độ $\lambda$ trên $\mathbb{R}$. Một electron tới vào thời điểm $x$ đóng góp dòng điện $h(t - x)$ tại thời điểm $t$, với $h(s) = 0$ khi $s < 0$. Dòng điện tổng là $I(t) = \sum_i h(t - X_i)$. Nếu $h$ khả tích và bình phương khả tích, @thm:ppp-campbell với $f(x) = h(t - x)$ cho
$$ \mathbb{E}[I(t)] = \lambda \int_0^\infty h(s) \, ds , \quad \operatorname{Var}(I(t)) = \lambda \int_0^\infty h(s)^2 \, ds , \quad \operatorname{Cov}(I(t), I(t + u)) = \lambda \int_0^\infty h(s) h(s + u) \, ds $$
với $u \ge 0$. Với $h(s) = e^{-s}$, $s \ge 0$, và $\lambda = 5$, các đại lượng này là $5$, $2.5$ và $2.5 e^{-u}$. Hàm Go `ShotNoise` mô phỏng $(I(0), I(1))$ trong $10^4$ lần chạy với hạt giống $3$, với các electron tính từ thời điểm $-20$ trở đi. Trung bình là $5.034$, phương sai là $2.480$ và hiệp phương sai là $0.913$, so với $5$, $2.5$ và $0.920$. @fig:ppp-shot-noise cho thấy một quỹ đạo.
:::

::: figure fig:ppp-shot-noise {fig=p4-ppp-shot-noise width=1.0}
Nhiễu bắn mô phỏng với $h(s) = e^{-s}$ và cường độ $5$, từ hạt giống numpy $6$. Các vạch là các lần đến. Dòng điện nhảy lên $1$ tại mỗi lần đến và giảm dần giữa các lần đến. Đường nét đứt là trung bình $5$, và dải là một độ lệch chuẩn $\sqrt{2.5}$ về mỗi phía.
:::

::: check chk:ppp-campbell
1. Trong @ex:ppp-shot-noise, cho electron thứ $i$ đóng góp $Y_i h(t - X_i)$, với các dấu độc lập $Y_i$ có phân phối $\nu$. Hãy tìm trung bình và phương sai của dòng điện.
2. Cho $N$ là quá trình thuần nhất cường độ $1$ trên $[1, \infty)$. Với những $a > 0$ nào thì $\sum_i X_i^{-a}$ hữu hạn hầu chắc chắn? Với những $a$ nào thì nó có trung bình hữu hạn?
3. Phần 2 của @thm:ppp-campbell có đúng cho quá trình gồm $n$ điểm độc lập của @ex:ppp-binomial-process không?
:::

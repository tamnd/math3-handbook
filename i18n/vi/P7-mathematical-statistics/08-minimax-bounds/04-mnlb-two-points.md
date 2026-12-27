---
title: "Cận dưới từ hai điểm"
source: content/P7-mathematical-statistics/08-minimax-bounds/04-mnlb-two-points.md
source_hash: "4982c5a1"
translator: agent
reviewed_by: ""
---

Sai số trong trường hợp xấu nhất có thể nhỏ đến mức nào? Một cận dưới phải đúng với mọi phương pháp, kể cả những phương pháp chưa ai tìm ra.

Gọi $P_\theta$, $\theta \in \Theta$, là các phân phối có thể có của toàn bộ mẫu. Ta ước lượng $q(\theta)$, một điểm của một không gian mêtric có khoảng cách $d$. Một ước lượng $T$ là một hàm của mẫu, nhận giá trị trong không gian này, sao cho mọi $d(T, q(\theta))$ đều đo được. **Rủi ro minimax** ứng với bình phương khoảng cách là
$$ \inf_T \, \sup_{\theta \in \Theta} \, E_\theta \, d \big( T, q(\theta) \big)^2 . $$ {#eq:mnlb-minimax-risk}
Một [[minimax-rule|quy tắc minimax]] đạt được cận dưới đúng này. Trong chương này ta chỉ hỏi về cấp theo $n$. Một dãy $r_n$ là **tốc độ minimax** nếu có các hằng số $0 < c \le C$ sao cho với mọi $n$ đủ lớn, rủi ro minimax ứng với $n$ quan sát nằm giữa $c \, r_n$ và $C r_n$.

## Từ ước lượng đến kiểm định

::: lemma lem:mnlb-reduction (Một ước lượng cho một kiểm định) {lean="none: Mathlib có rủi ro minimax, nhưng không có phép quy về này"}
Cho $P_1, \ldots, P_M$ là các phân phối của mẫu, và cho $q_1, \ldots, q_M$ là các điểm sao cho $d(q_i, q_j) \ge 2s > 0$ với mọi $i \ne j$. Cho $T$ là một ước lượng. Ta giả sử rằng $d(T, q_i)$ đo được với mỗi $i$. Gọi $\psi$ là chỉ số $i$ nhỏ nhất mà $d(T, q_i)$ đạt giá trị nhỏ nhất. Khi đó với mọi $i$
$$ E_i \, d(T, q_i)^2 \ge s^2 P_i \big( d(T, q_i) \ge s \big) \ge s^2 P_i(\psi \ne i) . $$ {#eq:mnlb-reduction}
:::

::: proof
Bất đẳng thức thứ nhất là bất đẳng thức Markov. Với bất đẳng thức thứ hai, giả sử $d(T, q_i) < s$. Khi đó với mỗi $j \ne i$, bất đẳng thức tam giác cho $d(T, q_j) \ge 2s - d(T, q_i) > s > d(T, q_i)$, nên $\psi = i$.
:::

Với $M = 2$, đây là **phương pháp hai điểm của Le Cam**.

::: theorem thm:mnlb-le-cam (Cận từ hai điểm) {lean="none: dự định, xem bài tập về Lean của chương này"}
Cho $\theta_0, \theta_1 \in \Theta$ với $d \big( q(\theta_0), q(\theta_1) \big) \ge 2s > 0$. Khi đó với mỗi ước lượng $T$
$$ \max_{i = 0, 1} E_{\theta_i} \, d \big( T, q(\theta_i) \big)^2 \ge \frac{s^2}{2} \Big( 1 - d_{TV} \big( P_{\theta_0}, P_{\theta_1} \big) \Big) . $$ {#eq:mnlb-le-cam}
:::

::: proof
Giá trị lớn nhất ít nhất bằng trung bình của hai rủi ro. Theo @lem:mnlb-reduction, trung bình này ít nhất bằng $\frac{s^2}{2}$ nhân với tổng hai xác suất sai lầm của kiểm định $\psi$. Theo @prop:umpt-error-sum, tổng đó ít nhất là $1 - d_{TV}(P_{\theta_0}, P_{\theta_1})$.
:::

Cận này cũng đúng với các ước lượng ngẫu nhiên hóa. Một quy tắc như vậy là một hàm của mẫu và của một số ngẫu nhiên có phân phối không phụ thuộc vào $\theta$, và số ngẫu nhiên này không làm thay đổi $d_{TV}$.

Hai điểm phải cách xa nhau, nhưng hai phân phối của *toàn bộ* mẫu phải gần nhau. Với $n$ quan sát độc lập, ta có thể dùng độ tương hợp, vì đại lượng này là một tích (@eq:umpt-affinity-bounds), hoặc dùng [[pinsker-inequality|bất đẳng thức Pinsker]] (@eq:lsi-pinsker). Trong trường hợp thứ hai, entropy tương đối của mẫu là tổng các entropy tương đối của từng quan sát.

::: example ex:mnlb-normal-mean (Kỳ vọng của một phân phối chuẩn)
Mẫu gồm $n$ giá trị độc lập từ $N(\theta, 1)$. Lấy hai điểm $\theta = \pm \frac{s}{\sqrt n}$. Trung bình mẫu là thống kê đủ, có phân phối $N \big( \theta, \frac1n \big)$. Vậy $1 - d_{TV} = 2 \Phi(-s)$, và cận là $\frac{s^2 \Phi(-s)}{n}$. Giá trị lớn nhất của cận là $\frac{0.1657}{n}$, với $s = 1.19$.

Bất đẳng thức Pinsker là đủ để tìm cấp. Entropy tương đối của hai mẫu là $\frac n2 \big( \frac{2s}{\sqrt n} \big)^2 = 2s^2$, nên $d_{TV} \le s$. Cận $\frac{s^2 (1 - s)}{2n}$ có giá trị lớn nhất $\frac{2}{27n} = \frac{0.0741}{n}$, với $s = \frac23$.

Rủi ro minimax thật sự là $\frac1n$ (@prop:dcsn-mean-minimax). Vậy hai điểm tìm được tốc độ, nhưng không tìm được hằng số. Muốn có hằng số, ta cần một tiên nghiệm trên cả đường thẳng, như trong Mục 2.4.
:::

Với bình phương khoảng cách, việc đi qua kiểm định làm mất một thừa số $2$. Thật vậy, $d(T, q_0)^2 + d(T, q_1)^2 \ge \frac12 (2s)^2$ tại mỗi mẫu. Nếu $p_0$ và $p_1$ là mật độ của hai phân phối thì tổng hai rủi ro ít nhất là $\int 2s^2 \min(p_0, p_1) \, d\mu$. Vậy
$$ \max_{i = 0, 1} E_{\theta_i} \, d \big( T, q(\theta_i) \big)^2 \ge s^2 \Big( 1 - d_{TV} \big( P_{\theta_0}, P_{\theta_1} \big) \Big) . $$ {#eq:mnlb-direct}
Với kỳ vọng của phân phối chuẩn, cận này là $\frac{0.331}{n}$. Nhưng cách đi qua kiểm định mở rộng được cho nhiều giả thuyết.

## Mật độ tại một điểm

Bây giờ hai điểm là một mật độ trơn và chính mật độ đó có thêm một cái bướu nhỏ (@fig:mnlb-two-points).

::: theorem thm:mnlb-point-lower (Cận dưới tại một điểm) {lean="none: Mathlib không có ước lượng hạch của mật độ"}
Cho $\beta > 0$ và $L > 0$. Có một số $c > 0$ chỉ phụ thuộc vào $\beta$ và $L$ sao cho với mọi $n \ge 1$ và mọi $x_0 \in \mathbb{R}$
$$ \inf_T \, \sup_{f \in \mathcal{P}(\beta, L)} E_f \big( T - f(x_0) \big)^2 \ge c \, n^{-2\beta/(2\beta + 1)} . $$ {#eq:mnlb-point-lower}
Ở đây $T$ chạy qua mọi ước lượng từ $n$ quan sát độc lập với mật độ $f$. Vậy cùng với @thm:mnlb-kernel-upper, tốc độ minimax là $n^{-2\beta/(2\beta + 1)}$.
:::

::: proof
*Một hàm trơn thuộc lớp này.* Cho $K$ khả vi vô hạn lần, với $\lvert K^{(l)} \rvert \le A$ và $\lvert K^{(l+1)} \rvert \le B$. Khi đó
$$ \lvert K^{(l)}(u) - K^{(l)}(v) \rvert \le \min \big( 2A, B \lvert u - v \rvert \big) \le (2A + B) \lvert u - v \rvert^{\beta - l} , $$
vì $0 < \beta - l \le 1$. Vậy $K \in \Sigma(\beta, 2A + B)$. Khi đó theo quy tắc dây chuyền, hàm $a K \big( \frac{x - x_0}{h} \big)$ thuộc $\Sigma(\beta, a (2A + B) h^{-\beta})$.

*Mật độ thứ nhất.* Đặt $f_0(x) = \frac1\tau \varphi \big( \frac{x - x_0}{\tau} \big)$, với $\varphi$ là mật độ của $N(0, 1)$. Hàm này thuộc $\Sigma(\beta, C_\varphi \tau^{-1 - \beta})$ với một số $C_\varphi$ phụ thuộc vào $\beta$. Lấy $\tau$ lớn đến mức $f_0 \in \mathcal{P}(\beta, \frac L2)$. Gọi $b > 0$ là giá trị nhỏ nhất của $f_0$ trên $[x_0 - 3, x_0 + 3]$.

*Cái bướu.* Đặt $\eta(u) = \exp \big( 1 - \frac{1}{1 - u^2} \big)$ với $\lvert u \rvert < 1$ và $\eta(u) = 0$ ở ngoài. Hàm này khả vi vô hạn lần, với giá trị lớn nhất $\eta(0) = 1$. Đặt $K(u) = \eta(u) - \eta(u - 2)$. Khi đó $K(0) = 1$, $\lvert K \rvert \le 1$ và $\int K = 0$, và $K$ bằng $0$ ở ngoài $[-1, 3]$. Giả sử $K \in \Sigma(\beta, H)$. Với $0 < h \le 1$, đặt
$$ f_1(x) = f_0(x) + L_1 h^\beta K \Big( \frac{x - x_0}{h} \Big) , \qquad L_1 = \min \Big( \frac{L}{2H} , \frac b2 \Big) . $$ {#eq:mnlb-bump}
Tích phân của $f_1$ bằng $1$. Trên giá của bướu, $f_1 \ge b - \frac b2 > 0$. Bướu này thuộc $\Sigma(\beta, \frac L2)$, nên $f_1 \in \mathcal{P}(\beta, L)$.

*Hai phân phối gần nhau.* Theo bất đẳng thức Jensen cho hàm lôgarit
$$ \begin{aligned} \int f_1 \ln \frac{f_1}{f_0} &\le \ln \int \frac{f_1^2}{f_0} = \ln \Big( 1 + \int \frac{(f_1 - f_0)^2}{f_0} \Big) \\ &\le \frac{L_1^2 h^{2\beta}}{b} \cdot h \int K^2 . \end{aligned} $$ {#eq:mnlb-chi-bound}
Đặt $C = \max \big( \frac12, \frac{L_1^2}{b} \int K^2 \big)$. Entropy tương đối của hai mẫu không vượt quá $n C h^{2\beta + 1}$. Chọn $h = (2Cn)^{-1/(2\beta + 1)} \le 1$. Khi đó entropy tương đối này không vượt quá $\frac12$, và $d_{TV} \le \frac12$ theo bất đẳng thức Pinsker.

*Cận.* Đặt $2s = f_1(x_0) - f_0(x_0) = L_1 h^\beta$. Theo @thm:mnlb-le-cam, rủi ro lớn hơn trong hai rủi ro ít nhất là $\frac{s^2}{4} = \frac{L_1^2}{16} h^{2\beta} = \frac{L_1^2}{16} (2C)^{-2\beta/(2\beta + 1)} \, n^{-2\beta/(2\beta + 1)}$. Các số $\tau$, $b$, $H$, $L_1$ và $C$ chỉ phụ thuộc vào $\beta$ và $L$.
:::

::: figure fig:mnlb-two-points {fig=p7-mnlb-two-points width=0.8}
Hai mật độ khó phân biệt. Đường cong nét liền là $f_0$, một mật độ chuẩn. Đường cong nét đứt là $f_1$, có một cái bướu nhỏ tại $x_0$ và một chỗ trũng bằng như thế ở bên cạnh. Hai giá trị tại $x_0$ khác nhau $2s$. Khoảng cách biến phân toàn phần cho một quan sát bằng một nửa diện tích nằm giữa hai đường cong.
:::

Một cái bướu với $n h^{2\beta + 1} \approx 1$ vẫn không bị phát hiện, và đây chính là phương trình cho độ rộng băng tốt nhất.

## Những số nào có tốc độ của một trung bình?

Giá trị $f(x_0)$ là một phiếm hàm tuyến tính của mật độ $f$. Tích phân $\int a f \, dx$ với một hàm $a$ đã biết cũng vậy. Nếu $\lvert a \rvert \le 1$ thì trung bình của các $a(X_i)$ có sai số bình phương không vượt quá $\frac1n$ với mọi mật độ. Một ví dụ là hàm phân phối tại một điểm, với $a = \mathbf{1}_{(-\infty, x_0]}$.

Với giá trị tại một điểm, tốc độ chậm hơn (@thm:mnlb-point-lower). Cái bướu làm $f(x_0)$ thay đổi một lượng cấp $h^\beta$, nhưng làm $\int a f \, dx$ thay đổi nhiều nhất một lượng cấp $h^{\beta + 1}$. Với đạo hàm $f'(x_0)$ khi $\beta > 1$, cấp là $h^{\beta - 1}$, và tốc độ còn chậm hơn nữa (@exr:mnlb-derivative).

::: check chk:mnlb-two-points
1. @thm:mnlb-le-cam cho gì nếu hai phân phối bằng nhau và $q(\theta_0) \ne q(\theta_1)$?
2. Trong chứng minh của @thm:mnlb-point-lower, vì sao tích phân của bướu phải bằng $0$?
3. Cho $n = 100$ và $\theta = \pm 0.1$ trong @ex:mnlb-normal-mean. Khi đó $1 - d_{TV}$ là số nào, và bạn được cận nào?
:::

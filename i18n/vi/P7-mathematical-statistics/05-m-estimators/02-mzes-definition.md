---
title: "Hai cách định nghĩa một ước lượng"
source: content/P7-mathematical-statistics/05-m-estimators/02-mzes-definition.md
source_hash: "bfeaf7ac"
translator: agent
reviewed_by: ""
---

## Trung bình dưới hai phân phối

Cho $X_1, X_2, \ldots$ là các biến độc lập có phân phối $P$ trên một không gian $\mathcal{X}$. Với một hàm $f$ trên $\mathcal{X}$ có giá trị trong $\mathbb{R}$, $\mathbb{R}^k$ hoặc một không gian các ma trận, ta viết
$$ P f = \int f \, dP , \quad P_n f = \frac1n \sum_{i = 1}^n f(X_i) , \quad G_n f = \sqrt n \, (P_n f - P f) . $$ {#eq:mzes-means}
Ở đây $P_n$ là phân phối thực nghiệm, tức là phân phối đặt khối lượng $\frac1n$ tại mỗi điểm dữ liệu. Nếu $f$ khả tích thì $P_n f \to P f$ hầu chắc chắn (@prop:slaw-iid-truncation). Nếu $f$ có giá trị trong $\mathbb{R}^k$ và $P \lvert f \rvert^2 < \infty$ thì $G_n f \Rightarrow N(0, \operatorname{Cov}_P f)$ theo định lý giới hạn trung tâm (@thm:lind-multivariate).

Một dãy vectơ hoặc ma trận ngẫu nhiên là $o_P(1)$ nếu dãy đó hội tụ về $0$ theo xác suất. Dãy đó là $O_P(1)$ nếu nó bị chặn theo xác suất: với mỗi $\varepsilon > 0$ có một số $M$ sao cho $P(\lvert Y_n \rvert > M) < \varepsilon$ với mọi $n$ đủ lớn. Một dãy có phân phối giới hạn là $O_P(1)$, và $o_P(1) \cdot O_P(1) = o_P(1)$. Ta viết $o_P(1/\sqrt n)$ thay cho $o_P(1)/\sqrt n$. Mục 6.2 trình bày đầy đủ các quy tắc tính toán này.

## Định nghĩa

::: definition def:mzes-estimators (Ước lượng M và ước lượng Z)
Cho $\Theta$ là một không gian mêtric, thường là một tập con của $\mathbb{R}^k$, và cho $\hat\theta_n$ là các hàm đo được của $X_1, \ldots, X_n$ có giá trị trong $\Theta$.

1. Với mỗi $\theta \in \Theta$, cho $m_\theta \colon \mathcal{X} \to [-\infty, \infty)$ là một hàm đo được. Các $\hat\theta_n$ là *ước lượng M* với tiêu chuẩn $m_\theta$ nếu
$$ P_n m_{\hat\theta_n} \ge \sup_{\theta \in \Theta} P_n m_\theta - o_P(1) . $$ {#eq:mzes-near-max}
2. Với mỗi $\theta \in \Theta$, cho $\psi_\theta \colon \mathcal{X} \to \mathbb{R}^k$ là một hàm đo được. Các $\hat\theta_n$ là **ước lượng Z** với hàm $\psi_\theta$ nếu chúng là nghiệm của **phương trình ước lượng** $P_n \psi_{\hat\theta_n} = 0$, một cách chính xác hoặc với một sai số nhỏ được nêu trong từng định lý.
:::

Cận trên đúng trong @eq:mzes-near-max không nhất thiết đo được. Khi đó, ta yêu cầu cận trên đúng này trừ đi vế trái không vượt quá một biến đo được thuộc loại $o_P(1)$. Tại một điểm trong mà ở đó một tiêu chuẩn trơn đạt giá trị lớn nhất, gradient của tiêu chuẩn bằng $0$. Vậy với $\psi_\theta = \nabla_\theta m_\theta$, một điểm cao nhất chính xác nằm ở phần trong là một ước lượng Z. Điều ngược lại không đúng: một không điểm có thể là một điểm thấp nhất.

## Một danh sách ví dụ

Nếu cần làm cho một tổn thất $\rho_\theta$ nhỏ, ta lấy $m_\theta = -\rho_\theta$.

| Ước lượng | Tổn thất hoặc tiêu chuẩn | $\psi_\theta(x)$ |
| --- | --- | --- |
| trung bình | $\rho = \frac12 (x - \theta)^2$ | $x - \theta$ |
| trung vị | $\rho = \lvert x - \theta \rvert$ | $\operatorname{sgn}(x - \theta)$ |
| phân vị mức $\tau$ | $\rho = (\tau - \mathbf{1}\{x < \theta\})(x - \theta)$ | $\tau - \mathbf{1}\{x < \theta\}$ |
| Huber | $\rho$ trong @eq:mzes-huber-loss | $\max(-k, \min(k, x - \theta))$ |
| hợp lý cực đại | $m = \ln p_\theta(x)$ | hàm điểm $s_\theta(x)$ |
| mômen | | $g(x) - E_\theta \, g(X)$ |
| bình phương tối thiểu, $x = (z, y)$ | $\rho = \frac12 (y - z^{\mathsf T} \theta)^2$ | $z \, (y - z^{\mathsf T} \theta)$ |

Tổn thất của phân vị, với $0 < \tau < 1$, được gọi là hàm kiểm tra (check function) vì đồ thị của nó giống một dấu kiểm. Kỳ vọng của tổn thất này nhỏ nhất tại các phân vị mức $\tau$, tương tự @prop:desc-median-minimizes cho trung vị. Tổn thất Huber là hàm bậc hai ở giữa và là hàm bậc nhất ở bên ngoài,
$$ \rho(r) = \begin{cases} \frac12 r^2, & \lvert r \rvert \le k , \\ k \lvert r \rvert - \frac12 k^2, & \lvert r \rvert > k , \end{cases} \qquad r = x - \theta . $$ {#eq:mzes-huber-loss}
Đạo hàm của nó là $r$ bị cắt ở $-k$ và $k$, nên một giá trị nằm xa kéo ước lượng với lực $k$ và không hơn (@fig:mzes-criteria).

::: example ex:mzes-newcomb-huber (Ước lượng Huber cho dữ liệu của Newcomb)
Ngưỡng phải phù hợp với độ phân tán của dữ liệu. Trung vị của các khoảng cách $\lvert x_i - 27 \rvert$, tức là MAD (@def:desc-mad), bằng $3$. Với một phân phối chuẩn, độ lệch chuẩn bằng $1.4826$ lần MAD, nên ta lấy đơn vị tỉ lệ là $4.448$. Với $k = 1.345$ đơn vị tỉ lệ, ngưỡng là $5.982$. Tổng các hiệu $x_i - \theta$ đã bị cắt bằng $0$ tại $27.38$, nằm giữa trung vị và trung bình khi bỏ hai giá trị thấp.
:::

::: figure fig:mzes-criteria {fig=p7-mzes-criteria width=0.8}
Ba tiêu chuẩn cho dữ liệu của Newcomb như các hàm của tâm $\theta$: tổng các bình phương (nét liền), tổng các giá trị tuyệt đối (nét đứt) và tổn thất Huber (nét chấm). Mỗi đường cong được trừ đi giá trị nhỏ nhất của nó, và phần còn lại được chia cho giá trị tại $\theta = 34$. Các điểm thấp nhất là $26.21$, $27$ và $27.38$.
:::

## Đích

Theo luật số lớn, $P_n m_\theta$ gần $P m_\theta$, và $P_n \psi_\theta$ gần $P \psi_\theta$. Vậy ước lượng sẽ nằm gần điểm $\theta_0$ mà tại đó $P m_\theta$ lớn nhất, hoặc $P \psi_\theta = 0$. Điểm này là *đích*. Đích phụ thuộc vào tiêu chuẩn và vào phân phối $P$. Với một phân phối đối xứng có kỳ vọng hữu hạn và có trung vị duy nhất, trung bình và trung vị có cùng một đích là tâm đối xứng. Với một phân phối lệch, nói chung các đích khác nhau, và khi đó chọn phương trình cũng là chọn câu hỏi.

Ta nói rằng đích là *xác định được* nếu nó là điểm duy nhất tại đó $P m_\theta$ đạt giá trị lớn nhất, hoặc là không điểm duy nhất của $P \psi_\theta$. Phương pháp hợp lý cực đại có tính chất này trong một mô hình đúng với tham số khả định, như mục tiếp theo cho thấy. Mục đó cũng cho thấy rằng tính chất này chưa đủ để có tính vững.

::: check chk:mzes-definition
1. Hàm $\psi_\theta$ nào ứng với cặp (kỳ vọng, phương sai) với $\theta = (\mu, v)$?
2. Dữ liệu của Newcomb có $28$ giá trị nhỏ hơn $27$ và $32$ giá trị lớn hơn. Vì sao trung vị không phải là nghiệm chính xác của $P_n \psi_\theta = 0$?
3. Đích của phân vị mức $\tau$ là gì nếu $P$ có hàm phân phối liên tục và tăng ngặt?
:::

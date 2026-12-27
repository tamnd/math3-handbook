---
title: "Thống kê Pearson với tham số được ước lượng"
source: content/P7-mathematical-statistics/06-delta-method/07-dlth-pearson.md
source_hash: "a365f318"
translator: agent
reviewed_by: ""
---

Nếu các số đếm kỳ vọng của thống kê Pearson chứa các tham số được ước lượng, thì mỗi tham số làm mất một bậc tự do. Điều này đúng với những ước lượng nào?

Có $m$ ô, và một quan sát rơi vào ô $j$ với xác suất $\pi_j(\theta)$, $\theta \in \Theta \subseteq \mathbb{R}^k$. Gọi $N_1, \ldots, N_m$ là các số đếm của $n$ quan sát độc lập. Ước lượng $\hat\theta$ là một điểm đạt giá trị lớn nhất của hàm hợp lý của các ô, tức của $\sum_j N_j \ln \pi_j(\theta)$. Hai thống kê là
$$ X_n^2 = \sum_{j=1}^m \frac{(N_j - n \pi_j(\hat\theta))^2}{n \pi_j(\hat\theta)} , \qquad G_n^2 = 2 \sum_{j=1}^m N_j \ln \frac{N_j}{n \pi_j(\hat\theta)} . $$ {#eq:dlth-pearson-statistic}

::: theorem thm:dlth-pearson (Các xác suất ô được ước lượng) {lean="none: không có trong Mathlib"}
Cho $\theta_0$ là tham số thật và là một điểm trong của $\Theta$, cho mọi $\pi_j(\theta_0) > 0$, và cho $\theta \mapsto \pi(\theta) \in \mathbb{R}^m$ khả vi liên tục hai lần gần $\theta_0$ với đạo hàm có hạng $k$ tại $\theta_0$. Cho $k < m - 1$.

1. Nếu $\hat\theta \to \theta_0$ theo xác suất, thì $X_n^2 \Rightarrow \chi^2_{m - 1 - k}$ và $G_n^2 - X_n^2 = o_P(1)$.
2. Mỗi điểm đạt giá trị lớn nhất $\hat\theta$ là vững, nếu với mọi dãy trong $\Theta$, $\pi(\theta_j) \to \pi(\theta_0)$ kéo theo $\theta_j \to \theta_0$.
:::

::: proof
*Phần 1.* Một quan sát là số thứ tự của một ô. Đặt $\pi = \pi(\theta_0)$, gọi $\dot\pi$ là đạo hàm cỡ $m \times k$ tại $\theta_0$, gọi $D$ là ma trận đường chéo của các $\pi_j$, và đặt $A = D^{-1/2} \dot\pi$. Hàm điểm tại $\theta_0$ đối với ô $j$ là hàng $j$ của $\dot\pi$ chia cho $\pi_j$, nên thông tin là $A^{\mathsf T} A$. Ma trận này khả nghịch, vì $A$ có hạng $k$. Có hữu hạn ô, với các xác suất dương gần $\theta_0$, nên mọi cận trong các điều kiện của @cor:mzes-mle đều đúng. Đặt $Y_n = D^{-1/2} (N - n \pi)/\sqrt n$, và gọi $u$ là vectơ có các phần tử $\sqrt{\pi_j}$. Định lý giới hạn trung tâm áp dụng cho $m$ hàm chỉ thị cho ta $Y_n \Rightarrow N(0, \mathbf{1}_m - u u^{\mathsf T})$. Các xác suất có tổng $1$, nên các cột của $\dot\pi$ có tổng $0$. Do đó $A^{\mathsf T} u = 0$ và $G_n s_{\theta_0} = A^{\mathsf T} Y_n$. Gọi $\Pi = A (A^{\mathsf T} A)^{-1} A^{\mathsf T}$ là phép chiếu lên không gian cột của $A$. Ước lượng $\hat\theta$ là vững, nên với xác suất tiến tới $1$ nó là một điểm trong, và tại đó trung bình của hàm điểm bằng $0$. Theo @eq:mzes-mle-law và @thm:dlth-delta, $\sqrt n \, D^{-1/2} ( \pi(\hat\theta) - \pi ) = \Pi Y_n + o_P(1)$. Ta lấy $Y_n$ trừ đi đại lượng này:
$$ \tfrac{1}{\sqrt n} D^{-1/2} \big( N - n \pi(\hat\theta) \big) = (\mathbf{1}_m - \Pi) Y_n + o_P(1) . $$ {#eq:dlth-residuals}
Trong $X_n^2$, các mẫu số có $\pi_j(\hat\theta) \to \pi_j$. Vậy $X_n^2 = \lvert (\mathbf{1}_m - \Pi) Y_n \rvert^2 + o_P(1)$. Phân phối giới hạn của $Y_n$ là phân phối của $(\mathbf{1}_m - u u^{\mathsf T}) Z$ với $Z$ chuẩn tắc. Vì $\Pi u = 0$, ta có $(\mathbf{1}_m - \Pi)(\mathbf{1}_m - u u^{\mathsf T}) = \mathbf{1}_m - \Pi - u u^{\mathsf T}$. Ma trận này đối xứng và lũy đẳng, có hạng $m - k - 1$. Vậy @thm:nlm-idempotent-chi-squared cho phân phối giới hạn.

Đặt $E_j = n \pi_j(\hat\theta)$ và viết $N_j = E_j (1 + \delta_j)$. Theo @eq:dlth-residuals, $\delta_j = O_P(1/\sqrt n)$. Mặt khác, $(1 + \delta) \ln(1 + \delta) = \delta + \frac12 \delta^2 + O(\delta^3)$ và $\sum_j E_j \delta_j = 0$. Vậy $G_n^2 = \sum_j E_j \delta_j^2 + o_P(1) = X_n^2 + o_P(1)$.

*Phần 2.* Với các vectơ xác suất $p$ và $q$, bất đẳng thức $- \ln x \ge 2 (1 - \sqrt x)$ cho
$$ \sum_j p_j \ln \frac{p_j}{q_j} \ge 2 - 2 \sum_j \sqrt{p_j q_j} = \sum_j \big( \sqrt{p_j} - \sqrt{q_j} \big)^2 . $$
Đặt $p = N/n$, nên $p \to \pi$ theo xác suất. Tại một điểm đạt giá trị lớn nhất $\hat\theta$, vế trái với $q = \pi(\hat\theta)$ không vượt quá vế trái với $q = \pi(\theta_0)$, và vế trái với $q = \pi(\theta_0)$ tiến tới $0$. Vậy $\pi(\hat\theta) \to \pi(\theta_0)$ theo xác suất, và $\hat\theta \to \theta_0$ theo giả thiết.
:::

Định lý này chứng minh @prop:hyt-pearson-df, với các điều kiện của nó. R. A. Fisher đưa bậc tự do vào thống kê học năm 1922, trong một bài báo về các bảng tiếp liên [@fisher1922b].

*Tính độc lập.* Cho một bảng có $a$ hàng và $b$ cột, và cho $\pi_{ij} = \alpha_i \beta_j$ với các $\alpha_i$ dương có tổng $1$ và các $\beta_j$ dương có tổng $1$. Có $k = (a - 1) + (b - 1)$ tham số tự do. Từ các tổng hàng và tổng cột của $\pi$, ta tìm lại được các tham số này. Vậy đạo hàm có hạng $k$, và điều kiện trong phần 2 đúng. Số bậc tự do là $ab - 1 - k = (a - 1)(b - 1)$, như trong @prop:hyt-independence-test. Với một bảng $2 \times 2$, số này là $1$ (@fig:dlth-pearson-df).

::: figure fig:dlth-pearson-df {fig=p7-dlth-pearson-df width=0.85}
Hàm phân phối chính xác của $X^2$ (các bậc thang) với hai nhóm, mỗi nhóm có cỡ $20$, với cùng xác suất thành công $0.4$, và các hàm phân phối của $\chi^2_1$ (nét liền) và của $\chi^2_3$ (nét đứt). Với $3$ bậc tự do, kiểm định sẽ hầu như không bao giờ bác bỏ.
:::

::: example ex:dlth-horse (Chết vì ngựa đá)
Bortkiewicz đếm số người chết vì ngựa đá trong $10$ quân đoàn qua $20$ năm [@bortkiewicz1898]. Ta có $200$ báo cáo, mỗi báo cáo cho một quân đoàn và một năm. Có $109$, $65$, $22$ và $4$ báo cáo với $0$, $1$, $2$ và ít nhất $3$ người chết (@ex:hyt-horse-fit). Trong mô hình Poisson, hàm hợp lý của bốn ô này đạt giá trị lớn nhất tại $\hat\lambda = 0.608$. Từ đó $X^2 = 0.324$ với $4 - 1 - 1 = 2$ bậc tự do, và giá trị p là $0.850$. Trung bình của dữ liệu đầy đủ là $0.61$, và ở đây $X^2$ cũng là $0.324$. Nhưng @thm:dlth-pearson không áp dụng được cho ước lượng thứ hai này.
:::

Đối với ước lượng hợp lý cực đại từ dữ liệu đầy đủ, Chernoff và Lehmann đã tìm ra rằng, dưới các điều kiện chính quy, phân phối giới hạn là phân phối của
$$ \chi^2_{m - 1 - k} + \sum_{j=1}^k \lambda_j Z_j^2 , \qquad 0 \le \lambda_j < 1 , $$ {#eq:dlth-chernoff-lehmann}
với các số hạng độc lập và các số $\lambda_j$ có thể phụ thuộc vào $\theta_0$ [@chernofflehmann1954]. Ta phát biểu kết quả này mà không chứng minh. Vậy giới hạn nằm giữa $\chi^2_{m - 1 - k}$ và $\chi^2_{m - 1}$. Giá trị tới hạn của phân phối thứ nhất làm cho kiểm định bác bỏ quá thường xuyên, còn giá trị tới hạn của phân phối thứ hai làm cho kiểm định bác bỏ quá ít. Với các vụ ngựa đá, giá trị p nằm giữa $0.851$ và $0.956$, nên sự khác biệt này không quan trọng.

::: check chk:dlth-pearson
1. Kiểm định một phân phối chuẩn với kỳ vọng và phương sai chưa biết, dùng $8$ ô, có bao nhiêu bậc tự do, nếu các ước lượng được tính từ các ô?
2. Vì sao đạo hàm của $\pi$ phải có hạng $k$? Hãy nghĩ đến một $\pi$ chỉ phụ thuộc vào $\theta_1 + \theta_2$.
3. Vì sao $\hat\lambda = 0.608$ hơi khác $0.61$?
:::

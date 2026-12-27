---
title: "Định lý Huber"
source: content/P7-mathematical-statistics/05-m-estimators/09-mzes-huber.md
source_hash: "5c5c4895"
translator: agent
reviewed_by: ""
---

Phương trình nào là tốt nhất nếu một tỉ lệ $\varepsilon$ của dữ liệu là sai? Peter Huber đã trả lời câu hỏi này năm 1964 [@huber1964].

## Trò chơi

Cho $X_i = \theta_0 + Y_i$, trong đó các $Y_i$ độc lập và có phân phối $F$. Tham số tỉ lệ đã biết. **Lân cận nhiễm bẩn** (contamination neighbourhood) của phân phối chuẩn với tỉ lệ $\varepsilon \in (0, 1)$ là
$$ \mathcal{P}_\varepsilon = \{ (1 - \varepsilon) \Phi + \varepsilon G : G \text{ là một phân phối trên } \mathbb{R}, \text{ đối xứng quanh } 0 \} . $$ {#eq:mzes-neighbourhood}
Ta cũng viết $\Phi$ cho phân phối $N(0, 1)$. Nhà thống kê chọn một hàm lẻ đo được $\psi$ và giải $\sum_i \psi(X_i - \theta) = 0$. Sau đó thiên nhiên chọn $G$. Với $\lambda_F(s) = E_F \, \psi(Y - s)$, chi phí là
$$ v(\psi, F) = \frac{E_F \, \psi(Y)^2}{\lambda_F'(0)^2} , $$ {#eq:mzes-price}
và $v(\psi, F) = \infty$ nếu $E_F \psi^2 = \infty$, hoặc nếu $\lambda_F'(0)$ không tồn tại hoặc bằng $0$. Đây là phương sai của phân phối giới hạn mỗi khi @thm:mzes-asymptotic-normal hoặc phần 2 của @thm:mzes-convex-normal áp dụng được.

::: theorem thm:mzes-huber-minimax (Huber) {lean="none: Mathlib không có lý thuyết tiệm cận của ước lượng"}
Đặt $\psi_k(y) = \max(-k, \min(k, y))$, trong đó $k > 0$ là nghiệm duy nhất của
$$ \frac{2 \varphi_0(k)}{k} - 2 \Phi(-k) = \frac{\varepsilon}{1 - \varepsilon} . $$ {#eq:mzes-huber-k}
Đặt $I_0 = (1 - \varepsilon)(2 \Phi(k) - 1)$. Khi đó có một phân phối $F_0 \in \mathcal{P}_\varepsilon$ sao cho với mọi hàm lẻ đo được $\psi$ và mọi $F \in \mathcal{P}_\varepsilon$
$$ v(\psi_k, F) \le v(\psi_k, F_0) = \frac{1}{I_0} \le v(\psi, F_0) . $$ {#eq:mzes-saddle}
Vậy trong mọi hàm lẻ $\psi$, hàm $\psi_k$ có chi phí lớn nhất $\sup_F v(\psi, F)$ là nhỏ nhất. Phân phối $F_0$ có mật độ
$$ f_0(y) = \begin{cases} (1 - \varepsilon) \varphi_0(y) , & \lvert y \rvert \le k , \\ (1 - \varepsilon) \varphi_0(k) \, e^{-k (\lvert y \rvert - k)} , & \lvert y \rvert > k . \end{cases} $$ {#eq:mzes-least-favorable}
:::

Đây là **định lý minimax của Huber**, và @fig:mzes-least-favorable cho thấy $f_0$. Chứng minh có bốn bước:

1. Phương trình của $k$ làm cho $f_0$ là một mật độ, và $F_0$ thuộc lân cận này.
2. Hàm điểm của $F_0$ là $\psi_k$, với mômen cấp hai $I_0$.
3. Tại $F_0$, không có hàm $\psi$ nào tốt hơn hàm điểm này, theo bất đẳng thức Cauchy-Schwarz.
4. Đối với $\psi_k$, không có phân phối nào của lân cận xấu hơn $F_0$.

::: proof
*Bước 1.* Vế trái của @eq:mzes-huber-k có đạo hàm $-2 \varphi_0(k)/k^2 < 0$, và nó giảm từ $\infty$ về $0$. Vậy có đúng một nghiệm. Tích phân của $f_0$ là $(1 - \varepsilon) \big( 2 \Phi(k) - 1 + 2 \varphi_0(k)/k \big)$, và tích phân này bằng $1$ theo @eq:mzes-huber-k. Với $\lvert y \rvert > k$, tỉ số của $f_0$ và $(1 - \varepsilon) \varphi_0$ là $\exp(\frac12 (\lvert y \rvert - k)^2) \ge 1$. Vậy $f_0 = (1 - \varepsilon) \varphi_0 + \varepsilon g_0$, trong đó $g_0 \ge 0$ đối xứng, có tích phân $1$, và bằng $0$ trên $[-k, k]$.

*Bước 2.* Ta có $-(\ln f_0)' = \psi_k$ với $\lvert y \rvert \ne k$. Tích phân từng phần cho $E \min(Z^2, k^2) = 2 \Phi(k) - 1 - 2 k \varphi_0(k) + 2 k^2 \Phi(-k)$ với $Z$ chuẩn tắc. Vậy $E_{F_0} \psi_k^2 = (1 - \varepsilon) E \min(Z^2, k^2) + \varepsilon k^2 = I_0$, vì các số hạng chứa $k^2$ triệt tiêu nhau: đẳng thức $(1 - \varepsilon) (2 k \varphi_0(k) - 2 k^2 \Phi(-k)) = \varepsilon k^2$ lại chính là @eq:mzes-huber-k.

*Bước 3.* Giả sử $E_{F_0} \psi^2 < \infty$, vì nếu kỳ vọng này vô hạn thì chi phí là $\infty$. Ta có $\lambda_{F_0}(s) = \int \psi(y) f_0(y + s) \, dy$. Hàm $\ln f_0$ có các độ dốc nằm giữa $-k$ và $k$, nên $\lvert f_0(y + s) - f_0(y) \rvert \le (e^{k \lvert s \rvert} - 1) f_0(y)$. Theo định lý hội tụ trội, $\lambda_{F_0}'(0) = \int \psi f_0' \, dy = - E_{F_0} (\psi \psi_k)$. Theo bất đẳng thức Cauchy-Schwarz, $\lambda_{F_0}'(0)^2 \le E_{F_0} \psi^2 \cdot I_0$. Vậy $v(\psi, F_0) \ge 1/I_0$, với dấu bằng khi $\psi = \psi_k$.

*Bước 4.* Cho $F = (1 - \varepsilon) \Phi + \varepsilon G$. Hàm $\psi_k$ có các điểm gãy tại $\pm k$. Nếu $F$ có khối lượng tại đó, đạo hàm phải và đạo hàm trái của $\lambda_F$ tại $0$ là $-F((-k, k])$ và $-F([-k, k))$. Do tính đối xứng, hai đạo hàm này bằng nhau, nên $-\lambda_F'(0) \ge F((-k, k)) \ge (1 - \varepsilon)(2 \Phi(k) - 1) = I_0$. Ngoài ra $E_F \psi_k^2 \le (1 - \varepsilon) E \min(Z^2, k^2) + \varepsilon k^2 = I_0$. Do đó $v(\psi_k, F) \le I_0 / I_0^2 = 1/I_0$.

*Kết luận.* Với mỗi $\psi$, ta được $\sup_F v(\psi, F) \ge v(\psi, F_0) \ge 1/I_0 = \sup_F v(\psi_k, F)$.
:::

Trong bước 4, cả hai cận đều đạt được nếu $G([-k, k]) = 0$. Vậy mọi sự nhiễm bẩn ở ngoài $[-k, k]$ đều xấu như nhau đối với ước lượng Huber, dù ở gần hay ở xa.

::: figure fig:mzes-least-favorable {fig=p7-mzes-least-favorable width=0.8}
Mật độ bất lợi nhất $f_0$ với $\varepsilon = 0.1$ (nét liền) và mật độ của $N(0, 1)$ (nét đứt), theo thang lôgarit. Giữa các vạch tại $\pm k = \pm 1.140$, đường nét liền bằng $0.9$ lần đường nét đứt. Ở phía ngoài, đường này là một đường thẳng trong thang đó.
:::

::: example ex:mzes-huber-table (Chi phí của sự bảo vệ)
Bảng dưới đây cho $k$ và phương sai lớn nhất $1/I_0$. Chi phí của trung vị là $1/(4 f(0)^2)$ nếu $F$ có một mật độ $f$ liên tục tại $0$, và chi phí này nhiều nhất là $\frac{\pi}{2 (1 - \varepsilon)^2}$. Cột cuối là cận trên đúng, chỉ lấy trên các $F$ này.

| $\varepsilon$ | $k$ | Huber | Trung vị |
| --- | --- | --- | --- |
| $0.01$ | $1.945$ | $1.065$ | $1.603$ |
| $0.05$ | $1.398$ | $1.256$ | $1.740$ |
| $0.1$ | $1.140$ | $1.490$ | $1.939$ |
| $0.2$ | $0.862$ | $2.046$ | $2.454$ |

Với trung bình, phương sai lớn nhất là $\infty$. Ngưỡng thường dùng $k = 1.345$ có phương sai $1/0.950 = 1.053$ tại phân phối chuẩn. Với $\varepsilon = 0.1$, phương sai lớn nhất của ngưỡng này là $1.501$, gần với giá trị nhỏ nhất có thể là $1.490$.
:::

::: pitfall pit:mzes-symmetric (Định lý cần tính đối xứng)
Nếu các giá trị sai nằm ở một phía thì bản thân đích bị dịch chuyển, và với $n$ lớn, độ chệch này tệ hơn mọi phương sai. Xét lân cận với $G$ tùy ý. Trong mọi ước lượng dịch chuyển cùng với dữ liệu, trung vị là ước lượng làm cho độ chệch lớn nhất trở thành nhỏ nhất. Với $\varepsilon = 0.1$, độ chệch lớn nhất của trung vị là $0.140$ (@exr:mzes-median-bias).
:::

::: check chk:mzes-huber
1. Điều gì xảy ra với $k$ và với $\psi_k / k$ khi $\varepsilon \to 0$ và khi $\varepsilon \to 1$?
2. Vì sao $f_0$ phải nằm trên hoặc bằng $(1 - \varepsilon) \varphi_0$ ở mọi điểm?
3. Cho $\varepsilon = 0.1$, và cho $G$ có khối lượng $\frac12$ tại mỗi điểm trong hai điểm $\pm 100$. Chi phí của $\psi_k$ và của trung bình là bao nhiêu?
:::

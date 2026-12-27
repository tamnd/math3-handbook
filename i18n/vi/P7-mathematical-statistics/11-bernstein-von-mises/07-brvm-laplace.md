---
title: "Phương pháp Laplace và so sánh mô hình"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/07-brvm-laplace.md
source_hash: "d5d1321a"
translator: agent
reviewed_by: ""
---

Số $\int L_n \, d\pi$ ở mẫu số của @eq:brvm-posterior là *bằng chứng* của mô hình cùng với tiên nghiệm của nó. Một hệ số Bayes (@def:conj-bayes-factor) là thương của hai số như vậy. Ta viết $\ell_n = \ln L_n$ và $J_n(\theta) = - P_n \dot s_\theta$, nên $-n J_n(\theta)$ là ma trận các đạo hàm cấp hai của $\ell_n$.

::: theorem thm:brvm-laplace (Phương pháp Laplace cho bằng chứng) {lean="none: không có trong Mathlib"}
Cho dữ liệu đến từ $P_{\theta_0}$, và giả sử:

1. hàm điểm $s_\theta = \nabla_\theta \ln p_\theta$ thỏa mãn các điều kiện cổ điển tại $\theta_0$ (@def:mzes-classical), với $V = I = I(\theta_0)$;
2. trên một hình cầu nào đó quanh $\theta_0$, tiên nghiệm có một mật độ liên tục tại $\theta_0$ với $\pi(\theta_0) > 0$;
3. với xác suất tiến tới $1$, hàm $\ell_n$ đạt giá trị lớn nhất tại một điểm đo được $\hat\theta_n$. Với mỗi $\delta > 0$ nhỏ có $\eta > 0$ sao cho, cũng với xác suất tiến tới $1$,
$$ \ell_n(\theta) \le \ell_n(\hat\theta_n) - n \eta \qquad \text{nếu } \lvert \theta - \theta_0 \rvert \ge \delta . $$ {#eq:brvm-peak}

Khi đó
$$ \int_\Theta L_n \, d\pi = \Big( \frac{2\pi}{n} \Big)^{k/2} \, \frac{L_n(\hat\theta_n) \, \pi(\hat\theta_n)}{\sqrt{\det I}} \, ( 1 + o_P(1) ) . $$ {#eq:brvm-laplace}
:::

Vế phải khi bỏ đi thừa số cuối cùng là **xấp xỉ Laplace của bằng chứng** (@fig:brvm-laplace). Trong thực hành, $J_n(\hat\theta_n)$ thay cho $I$, và theo @eq:brvm-curvature ta được phép làm như vậy.

::: proof
Theo điều kiện 3, $\hat\theta_n \to \theta_0$ theo xác suất. Cho $0 < \tau < \frac12$. Với các ma trận đối xứng, ta viết $A \le B$ nếu $B - A$ không có trị riêng âm.

*Ở gần $\theta_0$.* Gọi $q_\delta$ là cận trên đúng của $\lvert \dot s_\theta - \dot s_{\theta_0} \rvert$ trên $\lvert \theta - \theta_0 \rvert \le \delta$. Theo định lý hội tụ trội, $E q_\delta \to 0$ khi $\delta \to 0$, và $\lvert J_n(\theta) - J_n(\theta_0) \rvert \le P_n q_\delta$ trên hình cầu này. Theo luật số lớn, có $\delta$ sao cho với xác suất tiến tới $1$
$$ (1 - \tau) I \le J_n(\theta) \le (1 + \tau) I \qquad \text{với mọi } \lvert \theta - \theta_0 \rvert \le \delta . $$ {#eq:brvm-curvature}
Ta chọn $\delta$ đủ nhỏ để cũng có $\lvert \pi(\theta) - \pi(\theta_0) \rvert \le \tau \pi(\theta_0)$ trên hình cầu. Giả sử $\hat\theta_n$ thuộc hình cầu cùng tâm có bán kính bằng một nửa. Tại đó gradient của $\ell_n$ bằng $0$. Vậy công thức Taylor cho ta, với mọi $\theta$ trong hình cầu,
$$ \begin{gathered} \ell_n(\theta) = \ell_n(\hat\theta_n) - \frac n2 (\theta - \hat\theta_n)^{\mathsf T} \tilde J \, (\theta - \hat\theta_n) , \\ (1 - \tau) I \le \tilde J \le (1 + \tau) I . \end{gathered} $$ {#eq:brvm-taylor}
Ở đây $\tilde J$ là một trung bình có trọng số của các ma trận $J_n$ trên đoạn thẳng từ $\hat\theta_n$ đến $\theta$.

*Hai cận.* Đặt $c_n = (2\pi/n)^{k/2} (\det I)^{-1/2} = \int e^{-\frac n2 u^{\mathsf T} I u} \, du$. Theo @eq:brvm-taylor và @eq:brvm-peak,
$$ \frac{1}{L_n(\hat\theta_n)} \int_\Theta L_n \, d\pi \le (1 + \tau) \, \pi(\theta_0) \, (1 - \tau)^{-k/2} c_n + e^{-n\eta} . $$
Hình cầu chứa mọi $\theta$ với $\lvert \theta - \hat\theta_n \rvert \le \frac\delta2$. Vậy vế trái ít nhất bằng
$$ (1 - \tau) \, \pi(\theta_0) \int_{\lvert u \rvert \le \delta/2} e^{-\frac n2 (1 + \tau) u^{\mathsf T} I u} \, du = (1 - \tau) \, \pi(\theta_0) \, (1 + \tau)^{-k/2} c_n \, (1 + o(1)) . $$
Vì $e^{-n\eta}/c_n \to 0$ và $\tau$ nhỏ tùy ý, vế trái chia cho $\pi(\theta_0) c_n$ tiến tới $1$ theo xác suất. Ngoài ra, $\pi(\hat\theta_n) \to \pi(\theta_0)$.
:::

*Điều kiện 3.* Cho $\Theta$ lồi và $\ell_n$ lõm, như trong một họ mũ với tham số tự nhiên của nó. Theo @prop:mzes-roots, có một không điểm $\hat\theta_n$ của hàm điểm hội tụ tới $\theta_0$. Theo @eq:brvm-taylor, trên mặt cầu $\lvert \theta - \hat\theta_n \rvert = \frac\delta2$, hàm $\ell_n$ thấp hơn đỉnh của nó ít nhất $\frac n4 \lambda (\frac\delta2)^2$, với $\lambda$ là trị riêng nhỏ nhất của $I$. Ở ngoài mặt cầu, một hàm lõm còn giảm thêm. Vậy @eq:brvm-peak đúng với $\eta = \lambda \delta^2/16$. Với $\Theta$ compact và một mô hình có tham số hóa đơn ánh, lập luận phủ trong chứng minh của @thm:mzes-wald cho ta điều kiện này, nếu $\ln (p_\theta/p_{\theta_0})$ thỏa mãn các điều kiện ở đó.

::: figure fig:brvm-laplace {fig=p7-brvm-laplace width=0.98 panels=2}
Hàm hợp lý của một đồng xu chia cho giá trị lớn nhất của nó (nét liền), và đường cong chuẩn của phương pháp Laplace (nét đứt). (a) $3$ mặt ngửa trong $10$ lần tung. Diện tích dưới đường nét đứt bằng $1.066$ lần diện tích dưới đường nét liền. (b) $36$ mặt ngửa trong $100$ lần tung. Ở đây tỉ số hai diện tích là $1.007$.
:::

## Cái giá của một tham số

Cho $M_0$ và $M_1$ là các mô hình với các tiên nghiệm và với các tập tham số $\Theta_j \subseteq \mathbb{R}^{k_j}$, $k_0 < k_1$. Mô hình $M_0$ được *lồng* trong $M_1$ nếu mật độ của nó tại $\beta$ là mật độ của $M_1$ tại $g(\beta)$, với một ánh xạ $g \colon \Theta_0 \to \Theta_1$. Gọi $\hat\ell_j$ là cận trên đúng của $\ell_n$ trên $M_j$, và gọi $B_{10}$ là bằng chứng của $M_1$ chia cho bằng chứng của $M_0$. Với $k_0 = 0$, mô hình $M_0$ là một phân phối $P_{\theta_1}$ với $\theta_1 \in \Theta_1$ và có bằng chứng $L_n(\theta_1)$, và $g(\Theta_0) = \{ \theta_1 \}$.

::: corollary cor:brvm-bic (Tiêu chuẩn Schwarz) {lean="none: dựa trên thm:brvm-laplace"}
Cho $M_0$ được lồng trong $M_1$, và cho $M_1$ thỏa mãn các điều kiện của @thm:brvm-laplace tại tham số đúng $\theta_0 \in \Theta_1$.

1. Giả sử $\theta_0 = g(\beta_0)$ với một điểm $\beta_0$ mà tại đó $M_0$ thỏa mãn các điều kiện này, hoặc giả sử $k_0 = 0$ và $\theta_1 = \theta_0$. Khi đó $\hat\ell_1 - \hat\ell_0 = O_P(1)$ và
$$ \ln B_{10} = \hat\ell_1 - \hat\ell_0 - \frac{k_1 - k_0}{2} \ln n + O_P(1) . $$ {#eq:brvm-bic}
Vậy $B_{10} \to 0$ theo xác suất.
2. Giả sử khoảng cách từ $\theta_0$ đến tập $g(\Theta_0)$ là dương. Khi đó có $\eta > 0$ sao cho $\ln B_{10} \ge \frac{n \eta}{2}$ và $\hat\ell_1 - \hat\ell_0 \ge n\eta$ với xác suất tiến tới $1$.
:::

::: proof
Theo @eq:brvm-laplace, lôgarit của bằng chứng của $M_1$ là $\hat\ell_1 - \frac{k_1}{2} \ln n + O_P(1)$.

*Phần 1.* Điều tương tự đúng với $M_0$, và hiệu của hai lôgarit là @eq:brvm-bic. Ta có $\hat\ell_1 \ge \hat\ell_0 \ge \ell_n(\theta_0)$. Theo @eq:brvm-taylor với $\theta = \theta_0$, hiệu $\hat\ell_1 - \ell_n(\theta_0)$ không vượt quá $n (\hat\theta_n - \theta_0)^{\mathsf T} I (\hat\theta_n - \theta_0)$ với xác suất tiến tới $1$. Biểu thức này là $O_P(1)$ theo @thm:mzes-asymptotic-normal.

*Phần 2.* Cho $\delta > 0$ không vượt quá khoảng cách đó và đủ nhỏ để điều kiện 3 đúng với $\delta$. Theo @eq:brvm-peak, $\hat\ell_0 \le \hat\ell_1 - n \eta$ với xác suất tiến tới $1$. Bằng chứng của $M_0$ không vượt quá $e^{\hat\ell_0}$, nên $\ln B_{10} \ge n \eta - \frac{k_1}{2} \ln n + O_P(1)$.
:::

*Tiêu chuẩn Schwarz* chọn mô hình có $\hat\ell_j - \frac{k_j}{2} \ln n$ lớn nhất. Dưới các điều kiện của hệ quả, với xác suất tiến tới $1$, tiêu chuẩn này chọn mô hình đúng trong hai mô hình lồng nhau. Gideon Schwarz tìm ra nó như là phần chính của lời giải Bayes [@schwarz1978].

::: example ex:brvm-coin-evidence ($36$ mặt ngửa trong $100$ lần tung)
Cho $M_0$ là đồng xu cân đối, và cho $M_1$ có tiên nghiệm đều. Bằng chứng của $M_1$ là $\int_0^1 \theta^{36} (1 - \theta)^{64} \, d\theta$, một giá trị của hàm beta. Từ đó $\ln B_{10} = 1.8481$. Phương pháp Laplace với $J_n(\hat\theta_n) = \frac{1}{0.36 \cdot 0.64}$ thay cho $I$ cho ta $1.8553$. Tiêu chuẩn Schwarz cho ta $1.6703$, vì nó bỏ hằng số $\frac12 \ln \frac{2\pi}{J_n}$.

Với các xác suất tiên nghiệm $\frac12$, xác suất hậu nghiệm của đồng xu cân đối là $1/(1 + e^{1.8481}) = 0.1361$. Giá trị p hai phía chính xác là $0.0066$.
:::

::: check chk:brvm-laplace
1. Vì sao thừa số $n^{-k/2}$ xuất hiện trong @eq:brvm-laplace?
2. Mật độ tiên nghiệm của $M_1$ giảm đi mười lần ở gần $\hat\theta_n$. Khi đó $\ln B_{10}$ thay đổi thế nào, và tiêu chuẩn Schwarz có thấy sự thay đổi này không?
:::

---
title: "Hỗn hợp hữu hạn"
source: content/C5-data-analysis/08-mixture-models/02-gmm-mixtures.md
source_hash: "cf7aba61"
translator: agent
reviewed_by: ""
---

## Hỗn hợp và biến ẩn

::: definition def:gmm-mixture (Hỗn hợp hữu hạn)
Cho $f_1, \dots, f_k$ là các mật độ trên $\mathbb{R}^p$, và cho $\pi_1, \dots, \pi_k \ge 0$ với $\pi_1 + \dots + \pi_k = 1$. Mật độ
$$ f(x) = \sum_{j=1}^{k} \pi_j f_j(x) $$ {#eq:gmm-mixture}
là một **hỗn hợp hữu hạn** với các thành phần $f_j$ và các trọng số $\pi_j$. Một **mô hình hỗn hợp** là một họ các mật độ như vậy trong đó mỗi $f_j$ chạy qua một họ có tham số.
:::

::: lean def:gmm-mixture
:::

Một hỗn hợp là phân phối của một phép thử hai giai đoạn. Trước hết rút một nhãn $z \in \{1, \dots, k\}$ với $P(z = j) = \pi_j$. Sau đó rút $x$ từ $f_z$. Cặp $(x, z)$ có mật độ đồng thời $\pi_z f_z(x)$, và lấy tổng theo $z$ cho @eq:gmm-mixture dưới dạng [[marginal-distribution|mật độ biên]] của $x$. Nhãn là một **biến ẩn**: nó là một phần của mô hình, và nó không được quan sát.

::: definition def:gmm-gaussian-mixture (Hỗn hợp Gauss)
Một **hỗn hợp Gauss** với $k$ thành phần trên $\mathbb{R}^p$ có mật độ
$$ f(x; \theta) = \sum_{j=1}^{k} \pi_j \, f(x; \mu_j, \Sigma_j) , \qquad f(x; \mu, \Sigma) = \frac{\exp\big( -\tfrac12 (x - \mu)^{\mathsf T} \Sigma^{-1} (x - \mu) \big)}{(2\pi)^{p/2} \det(\Sigma)^{1/2}} , $$ {#eq:gmm-density}
với tham số $\theta = (\pi_1, \dots, \pi_k, \mu_1, \dots, \mu_k, \Sigma_1, \dots, \Sigma_k)$, trong đó mỗi $\mu_j \in \mathbb{R}^p$ và mỗi $\Sigma_j$ là đối xứng và [[positive-definite|xác định dương]]. Họ các mật độ này là **mô hình hỗn hợp Gauss**.
:::

::: lean def:gmm-gaussian-mixture
:::

Số mũ trong @eq:gmm-density bằng $-\frac12$ nhân với bình phương [[mahalanobis-distance|khoảng cách Mahalanobis]] từ $x$ đến $\mu_j$ ứng với $\Sigma_j$, như trong @def:dmx-mahalanobis. Các tập mức của mỗi thành phần là các ellipsoid. Mô hình có
$$ d = (k - 1) + kp + k \, \frac{p(p+1)}{2} $$ {#eq:gmm-params}
tham số tự do: $k - 1$ trọng số, $k$ trung bình và $k$ ma trận đối xứng. Với $p = 2$ và $k = 2$, số này là $d = 11$.

Cho một mẫu $x_1, \dots, x_n$, hàm log hợp lý là
$$ \ell(\theta) = \sum_{i=1}^{n} \log \sum_{j=1}^{k} \pi_j \, f(x_i; \mu_j, \Sigma_j) . $$ {#eq:gmm-loglik}
Lôgarit của một tổng không tách ra được, và các phương trình điểm tới hạn ràng buộc mọi tham số với nhau, không có nghiệm dạng đóng.

## Hoán đổi nhãn

Thứ tự của các thành phần là tùy ý. Với một hoán vị $\sigma$ của $\{1, \dots, k\}$, viết $\theta^\sigma$ cho tham số có các trọng số $\pi_{\sigma(j)}$, các trung bình $\mu_{\sigma(j)}$ và các ma trận hiệp phương sai $\Sigma_{\sigma(j)}$.

::: proposition prop:gmm-label-switching (Hoán đổi nhãn)
Với mọi hoán vị $\sigma$, $f(x; \theta^\sigma) = f(x; \theta)$ với mọi $x$, nên $\ell(\theta^\sigma) = \ell(\theta)$. Nếu các cặp $(\mu_j, \Sigma_j)$ đôi một khác nhau, thì $k!$ tham số $\theta^\sigma$ đôi một khác nhau. Vì vậy mỗi điểm cực đại của $\ell$ có các thành phần khác nhau là một trong ít nhất $k!$ điểm cực đại.
:::

::: proof
Tổng trong @eq:gmm-density không phụ thuộc vào thứ tự các số hạng của nó, nên mật độ là như nhau. Hàm log hợp lý là một hàm của mật độ tại các điểm mẫu, nên nó cũng như nhau. Nếu $\sigma \ne \tau$, thì có một $j$ với $\sigma(j) \ne \tau(j)$, và khi đó thành phần thứ $j$ của $\theta^\sigma$ khác thành phần tương ứng của $\theta^\tau$, vì các cặp đôi một khác nhau.
:::

::: lean prop:gmm-label-switching
:::

Đây là **hoán đổi nhãn**. Nó không gây hại cho một phép khớp riêng lẻ. Nó có ảnh hưởng khi ta so sánh các phép khớp hoặc lấy trung bình trên chúng: thành phần 1 của một lần chạy có thể là thành phần 2 của một lần chạy khác.

Một thành phần có trọng số 0, hoặc hai thành phần bằng nhau, cũng cho các mật độ bằng nhau. Một định lý của Yakowitz và Spragins nói rằng không có trường hợp nào khác [@yakowitz1968]. Hai hỗn hợp Gauss với các trọng số dương, các thành phần đôi một khác nhau và cùng một mật độ thì có cùng các thành phần và các trọng số, sai khác thứ tự [@mclachlan2000]. Vì vậy mô hình là [[identifiable-model|khả định]] sai khác thứ tự của các thành phần.

## Hàm hợp lý không bị chặn

::: theorem thm:gmm-unbounded (Hàm hợp lý của một hỗn hợp Gauss không bị chặn)
Cho $k \ge 2$ và cho $x_1, \dots, x_n \in \mathbb{R}^p$.

1. Hàm log hợp lý @eq:gmm-loglik không có cận trên trên tập các tham số của @def:gmm-gaussian-mixture.
2. Cho $\varepsilon > 0$. Trên tập các tham số mà mọi [[eigenvalue|trị riêng]] của mọi $\Sigma_j$ đều ít nhất là $\varepsilon$, ta có $\ell(\theta) \le -\frac{np}{2} \log(2\pi\varepsilon)$.
:::

::: proof
Với phần 1, cố định một $\mu_1$ bất kỳ và một $\Sigma_1$ xác định dương bất kỳ, đặt $\pi_1 = \pi_2 = \frac12$ và $\pi_j = 0$ với $j > 2$, và lấy $\mu_2 = x_1$ và $\Sigma_2 = s^2 I$ với $s > 0$. Mọi số hạng của tổng bên trong ở @eq:gmm-loglik đều ít nhất là 0. Với $i \ge 2$, giữ số hạng thứ nhất: $f(x_i; \theta) \ge \frac12 f(x_i; \mu_1, \Sigma_1)$. Với $i = 1$, giữ số hạng thứ hai, nơi số mũ bằng 0:
$$ f(x_1; \theta) \ge \tfrac12 \, (2\pi s^2)^{-p/2} . $$
Vì vậy $\ell(\theta) \ge c - p \log s$, trong đó $c$ không phụ thuộc vào $s$. Khi $s \to 0$, vế phải tiến tới $+\infty$.

Với phần 2, cho $\Sigma$ có mọi trị riêng đều ít nhất là $\varepsilon$. Khi đó $\det \Sigma \ge \varepsilon^p$, vì định thức là tích của các trị riêng, và số mũ trong @eq:gmm-density nhiều nhất là 0, vì $\Sigma^{-1}$ xác định dương. Vì vậy $f(x; \mu, \Sigma) \le (2\pi\varepsilon)^{-p/2}$. Mật độ hỗn hợp là một trung bình của các giá trị như vậy với các trọng số $\pi_j$, nên nó có cùng cận đó. Lấy lôgarit và cộng trên $n$ điểm.
:::

::: lean thm:gmm-unbounded
:::

@fig:gmm-unbounded cho thấy phần 1 trên các thời gian chờ. Thời gian chờ đầu tiên là 80 phút, và 13 thời gian chờ đúng bằng 80, vì các thời gian chờ được ghi theo số phút nguyên. Mỗi điểm trong 13 điểm đó được thêm $-\log s$, nên đường cong tăng $13 \log 10 \approx 29.93$ cho mỗi lần $s$ giảm 10 lần.

::: figure fig:gmm-unbounded {fig=c5-gmm-unbounded width=0.85}
Hàm log hợp lý của các thời gian chờ cho hỗn hợp $\frac12 \mathcal{N}(72.31, 13.87^2) + \frac12 \mathcal{N}(80, s^2)$ theo $s$ trên thang lôgarit. Nó nhỏ nhất, bằng $-1362.98$, gần $s = 0.26$, và sau đó tăng không bị chặn khi $s \to 0$. Đường nét đứt là log hợp lý $-1157.54$ của phép khớp ở @sec:gmm-opening, và đường cong vượt qua nó tại $s = 3.3 \cdot 10^{-8}$.
:::

Một gai nhọn trên một điểm là một mô hình tồi cho dữ liệu đã làm tròn đến số phút nguyên. Ta có thể chặn dưới các trị riêng, như trong phần 2, thêm một tiên nghiệm phạt các phương sai nhỏ, hoặc khởi động EM ở xa các gai nhọn. Chương này làm cách thứ nhất và cách thứ ba. Mọi phép khớp đều đặt một ngưỡng sàn $\varepsilon = 10^{-6}$ lên các trị riêng. Trong các phép khớp mà chương này giữ lại, ngưỡng này không có hiệu lực. @exr:gmm-waits-bic cho thấy một phép khớp mà ở đó ngưỡng có hiệu lực, và @sec:gmm-convergence loại bỏ các phép khớp như vậy.

## Độ trách nhiệm

::: definition def:gmm-responsibility (Độ trách nhiệm)
Với một hỗn hợp @eq:gmm-mixture và một điểm $x$ có $f(x) > 0$, **độ trách nhiệm** của thành phần $j$ đối với $x$ là
$$ \gamma_j(x) = P(z = j \mid x) = \frac{\pi_j f_j(x)}{\sum_{l=1}^{k} \pi_l f_l(x)} . $$ {#eq:gmm-responsibility}
Với một mẫu, ta viết $\gamma_{ij} = \gamma_j(x_i)$, và $N_j = \sum_{i=1}^n \gamma_{ij}$ cho số đếm mềm của thành phần $j$.
:::

::: lean def:gmm-responsibility
:::

Các độ trách nhiệm của một điểm đều ít nhất là 0 và có tổng bằng 1, nên chúng là một nhãn mềm. Nhãn có độ trách nhiệm lớn nhất là một cụm cứng. Trong 299 thời gian chờ, có 19 thời gian chờ có cả hai độ trách nhiệm nằm giữa 0.1 và 0.9.

::: check chk:gmm-mixtures
1. Một hỗn hợp Gauss với $k = 3$ thành phần trong $p = 2$ chiều có bao nhiêu tham số tự do?
2. Trong chứng minh của @thm:gmm-unbounded, vì sao ta được bỏ đi mọi số hạng trừ một của tổng bên trong?
3. Một thành phần có trọng số 0.5 và ma trận hiệp phương sai $\varepsilon I$ trong $p = 2$ chiều. Giá trị lớn nhất mà phần $\pi_j f(x; \mu_j, \Sigma_j)$ của nó có thể nhận là bao nhiêu?
:::

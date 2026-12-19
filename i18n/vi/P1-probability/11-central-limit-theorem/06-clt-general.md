---
title: Định lý trong trường hợp tổng quát
source: content/P1-probability/11-central-limit-theorem/06-clt-general.md
source_hash: "ef491c14"
translator: agent
reviewed_by: ""
---

Chứng minh bằng hàm sinh mômen bao gồm xúc xắc, đồng xu, các biến mũ và Poisson, và mọi biến bị chặn. Nó không bao gồm một phân phối có phương sai hữu hạn và đuôi nặng, chẳng hạn phân phối Pareto của @pit:clt-mgf-exists. Định lý cũng đúng với các phân phối này. Mục này phát biểu nó, giải thích các thay đổi trong chứng minh, và mô tả hai mở rộng: các số hạng có phân phối khác nhau, và các số hạng có phương sai vô hạn.

## Phương sai hữu hạn là đủ

::: theorem thm:clt (Định lý giới hạn trung tâm)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2$, trong đó $0 < \sigma^2 < \infty$. Đặt $S_n = X_1 + \cdots + X_n$. Khi đó
$$ \frac{S_n - n\mu}{\sigma\sqrt n} \xrightarrow{d} Z , $$
trong đó $Z$ chuẩn tắc. Sự hội tụ của các hàm phân phối là đều trên $\mathbb{R}$.
:::

::: lean thm:clt
:::

Chứng minh là chứng minh của @thm:clt-mgf với hàm đặc trưng
$$ \psi_Y(t) = \mathbb{E}\big[e^{itY}\big] = \mathbb{E}[\cos tY] + i \, \mathbb{E}[\sin tY] $$
thay cho hàm sinh mômen. Bốn bước thay đổi như sau.

1. Hàm $\psi_Y$ tồn tại với mọi phân phối và mọi số thực $t$, vì $|e^{itY}| = 1$. Không cần điều kiện nào về các đuôi.
2. Với các $Y_i$ độc lập, hàm đặc trưng của tổng là tích, theo cùng lập luận như với hàm sinh mômen.
3. Nếu $\mathbb{E}[Y] = 0$ và $\mathbb{E}[Y^2] = 1$, thì $\psi_Y(s) = 1 - \frac{s^2}{2} + o(s^2)$. Chứng minh dùng cận $|e^{ix} - 1 - ix + \frac{x^2}{2}| \le \min(\frac{|x|^3}{6}, x^2)$ và định lý hội tụ bị trội, và nó chỉ cần mômen bậc hai.
4. Phân phối chuẩn tắc có $\psi_Z(t) = e^{-t^2/2}$. Định lý liên tục Lévy nói rằng $\psi_{Z_n}(t) \to \psi_Z(t)$ với mọi số thực $t$ kéo theo $Z_n \xrightarrow{d} Z$.

@lem:clt-exp-limit đúng với $c_n$ phức, với cùng chứng minh, và bước 3 cho $\psi_{Z_n}(t) = \psi_Y(\frac{t}{\sqrt n})^n \to e^{-t^2/2}$. Giải tích của kỳ vọng phức và chứng minh định lý Lévy nằm trong Tập P3. Sách của Billingsley có cả hai [@billingsley1995].

Chứng minh đầy đủ có trong thư viện Lean Mathlib. Ở đó định lý là `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, với cùng các điều kiện: độc lập, cùng một phân phối và mômen bậc hai hữu hạn. Chứng minh của nó theo bốn bước trên, với hàm đặc trưng và định lý liên tục Lévy. Phát biểu chỉ chia cho $\sqrt n$, nên giới hạn của nó là chuẩn với phương sai $\sigma^2$; @prop:clt-affine biến nó thành @thm:clt. @exr:clt-lean dùng nó, và phần ghi chú cho các tên liên quan.

## Vì sao là phân phối chuẩn

Giới hạn không phụ thuộc vào phân phối của $X_1$. Một lập luận ngắn cho thấy rằng, nếu có giới hạn, nó phải là chuẩn. Cho $Z_n$ là tổng chuẩn hóa của $X_1, \ldots, X_n$, và cho $Z_n'$ là tổng chuẩn hóa của $X_{n+1}, \ldots, X_{2n}$. Hai biến này độc lập và có cùng phân phối, và
$$ Z_{2n} = \frac{Z_n + Z_n'}{\sqrt 2} . $$
Nếu $Z_n$ hội tụ theo phân phối đến $W$, hai vế tiến về $W$ và về $\frac{W + W'}{\sqrt2}$, với $W'$ là một bản sao độc lập của $W$. Vậy giới hạn có tính chất là $W$ và $\frac{W + W'}{\sqrt 2}$ có cùng phân phối. Phân phối chuẩn tắc có tính chất này: theo @thm:mgf-sum-independent và @prop:mgf-normal, hàm sinh mômen của $\frac{W + W'}{\sqrt2}$ là $(e^{t^2/4})^2 = e^{t^2/2}$. Trong các phân phối có kỳ vọng 0 và phương sai 1, nó là phân phối duy nhất như vậy, và @exr:clt-fixed-point chứng minh điều này cho các phân phối có hàm sinh mômen. Vậy phân phối chuẩn là điểm bất động duy nhất của phép toán “cộng hai bản sao rồi đổi thang”, và định lý giới hạn trung tâm nói rằng phép toán này đưa mọi phân phối có phương sai hữu hạn về nó.

## Các số hạng có phân phối khác nhau

Tổng các sai số đo, các thu nhập và chiều cao của cây hiếm khi có cùng một phân phối cho mỗi số hạng. Định lý vẫn đúng khi không có số hạng nào là một phần lớn của tổng. Cho $X_1, X_2, \ldots$ độc lập với các kỳ vọng $\mu_k$ và các phương sai hữu hạn $\sigma_k^2$, và đặt
$$ s_n^2 = \sigma_1^2 + \cdots + \sigma_n^2 = \operatorname{Var}(S_n) . $$
Năm 1922, Lindeberg chứng minh định lý sau [@lindeberg1922]. Giả sử với mọi $\varepsilon > 0$,
$$ \frac{1}{s_n^2} \sum_{k=1}^n \mathbb{E}\big[(X_k - \mu_k)^2 \, \mathbf{1}\{|X_k - \mu_k| > \varepsilon s_n\}\big] \to 0 . $$ {#eq:clt-lindeberg}
Khi đó $\frac{S_n - \mathbb{E}[S_n]}{s_n} \xrightarrow{d} Z$. Điều kiện nói rằng các số hạng lớn so với $s_n$ chỉ mang một phần nhỏ của phương sai. Với các biến i.i.d. nó đúng, vì tổng bằng $\frac{1}{\sigma^2}\mathbb{E}[(X_1 - \mu)^2; |X_1 - \mu| > \varepsilon\sigma\sqrt n]$, tiến về 0. Nếu mọi $|X_k - \mu_k|$ không vượt quá một hằng $C$ và $s_n \to \infty$, thì mỗi hàm chỉ thị bằng 0 khi $\varepsilon s_n > C$, và điều kiện đúng. Điều kiện Lyapunov năm 1901 dễ kiểm tra hơn, và nó kéo theo điều kiện Lindeberg: với một $\delta > 0$ nào đó,
$$ \frac{1}{s_n^{2+\delta}} \sum_{k=1}^n \mathbb{E}\big[|X_k - \mu_k|^{2+\delta}\big] \to 0 . $$
@exr:clt-lindeberg chứng minh phép kéo theo này.

::: example ex:clt-records (Các kỷ lục trong một thứ tự ngẫu nhiên)
Xếp các số $1, \ldots, n$ theo một thứ tự ngẫu nhiên đều. Vị trí $k$ là một kỷ lục khi số của nó lớn hơn mọi số đứng trước nó. Cho $I_k$ là hàm chỉ thị của biến cố này. Số lớn nhất trong $k$ số đầu tiên có khả năng như nhau ở mỗi vị trí trong $k$ vị trí, nên $\mathbb{P}(I_k = 1) = \frac1k$. Các $I_k$ độc lập. Số kỷ lục $R_n = I_1 + \cdots + I_n$ có
$$ \mathbb{E}[R_n] = \sum_{k=1}^n \frac1k \approx \ln n + 0.58 , \qquad s_n^2 = \sum_{k=1}^n \frac1k\Big(1 - \frac1k\Big) \approx \ln n - 1.07 . $$
Các $I_k$ có phân phối khác nhau, nhưng chúng bị chặn và $s_n \to \infty$. Theo định lý Lindeberg, $\frac{R_n - \ln n}{\sqrt{\ln n}}$ xấp xỉ chuẩn tắc. Việc đổi từ $\mathbb{E}[R_n]$ và $s_n$ sang $\ln n$ và $\sqrt{\ln n}$ được phép theo @prop:clt-affine, vì các hiệu bị chặn. Với $n = 10^6$, kỳ vọng là $14.4$ và độ lệch chuẩn là $3.6$: một triệu số ngẫu nhiên có ít kỷ lục.
:::

## Phương sai vô hạn

Các điều kiện của @thm:clt gần như là cần thiết. Nếu phương sai vô hạn, phép chuẩn hóa không tồn tại, và các tổng hành xử theo một cách khác.

::: pitfall pit:clt-infinite-variance (Đuôi nặng phá vỡ định lý)
Cho $X_1, X_2, \ldots$ là i.i.d. với phân phối Cauchy chuẩn tắc (@def:cauchy-law), với mật độ $\frac{1}{\pi(1 + x^2)}$. Nó không có kỳ vọng. Hàm đặc trưng của nó là $e^{-|t|}$, nên trung bình $\overline{X}_n$ có hàm đặc trưng $(e^{-|t|/n})^n = e^{-|t|}$. Do đó $\overline{X}_n$ có phân phối Cauchy chuẩn tắc với mọi $n$. Trung bình của một triệu biến Cauchy phân tán rộng như một biến duy nhất. Không có phép định tâm và đổi thang với $\sqrt n$ nào làm $S_n$ thành chuẩn. Với một phân phối Pareto có mật độ $\alpha x^{-\alpha-1}$ trên $[1, \infty)$ và $1 < \alpha < 2$, kỳ vọng hữu hạn nhưng phương sai vô hạn. Khi đó $S_n - n\mu$ tăng như $n^{1/\alpha}$, nhanh hơn $\sqrt n$, và giới hạn là một phân phối lệch với đuôi nặng. Với dữ liệu có đuôi nặng, chẳng hạn kích thước các thành phố hay các khoản bồi thường bảo hiểm, xấp xỉ chuẩn có thể sai rất nhiều.
:::

Các giới hạn có thể có của $\frac{S_n - b_n}{a_n}$ với các số hạng i.i.d. là các phân phối ổn định. Phân phối chuẩn là phân phối ổn định với chỉ số 2; phân phối Cauchy có chỉ số 1. Paul Lévy và Aleksandr Khinchin mô tả tất cả chúng trong những năm 1930, và Tập P3 quay lại với chúng.

::: check chk:clt-general
1. @thm:clt có áp dụng được cho phân phối Pareto với mật độ $3x^{-4}$ trên $[1, \infty)$ không? @thm:clt-mgf có áp dụng được không?
2. Cho các $X_k$ độc lập, với $X_k = \pm k$ với các xác suất $\frac12$. Tính $s_n^2$, và kiểm tra điều kiện Lyapunov với $\delta = 1$.
3. Cho $X_1$ chuẩn với phương sai 1 và $X_k = 0$ với $k \ge 2$. Điều kiện Lindeberg có đúng không? $\frac{S_n}{s_n}$ có chuẩn không?
:::

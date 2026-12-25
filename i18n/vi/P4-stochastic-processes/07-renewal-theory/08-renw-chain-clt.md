---
title: Định lý giới hạn trung tâm cho xích
source: content/P4-stochastic-processes/07-renewal-theory/08-renw-chain-clt.md
source_hash: "9dd4c433"
translator: agent
reviewed_by: ""
---

Một mùa đông ở Los Angeles có khoảng 18 ngày mưa trong 90 ngày. Nếu các ngày độc lập thì số đếm này sẽ có độ lệch chuẩn khoảng $3.8$. Nhưng ngày mưa đến thành từng đợt, và điều này làm số đếm kém ổn định hơn. P1 đã phát biểu một định lý giới hạn trung tâm cho xích hữu hạn mà không chứng minh (@sec:markov-ergodic). Sự tái sinh chứng minh được nó, cho cả xích đếm được.

## Định lý

Bây giờ cho $(X_k)$ là một xích Markov trên một tập đếm được $S$, tối giản và hồi quy dương với phân phối dừng $\pi$. Cho $f : S \to \mathbb{R}$ thỏa $\pi(|f|) < \infty$, và đặt $\bar f = f - \pi(f)$. Theo @thm:cmc-ergodic, trung bình của các $\bar f(X_k)$ tiến tới $0$. Sai số lớn đến mức nào?

::: theorem thm:renw-chain-clt (Định lý giới hạn trung tâm cho xích Markov) {lean="none: chứng minh dựa vào sự kiện các chuyến đi của một xích độc lập cùng phân phối, mà Lean chưa có"}
Giả sử với một trạng thái $x$ nào đó
$$ s^2 = \mathbb{E}_x\Big[ \Big( \sum_{k=0}^{\tau_x^+ - 1} \bar f(X_k) \Big)^2 \Big] < \infty . $$ {#eq:renw-block-variance}
Khi đó với mỗi phân phối ban đầu, khi $n \to \infty$,
$$ \frac{1}{\sqrt n} \sum_{k=0}^{n-1} \bar f(X_k) \to N(0, \sigma^2) \quad \text{theo phân phối, với} \quad \sigma^2 = \frac{s^2}{\mathbb{E}_x[\tau_x^+]} . $$ {#eq:renw-chain-clt}
Đây là **định lý giới hạn trung tâm cho xích Markov**. Khi $\sigma = 0$, giới hạn là hằng số $0$.
:::

::: proof
Đặt $m = \mathbb{E}_x[\tau_x^+] < \infty$ và $T_n = \sum_{k<n} \bar f(X_k)$. Trước hết cho xích xuất phát từ $x$. Gọi $Y_j$ là tổng của $\bar f$ trên chuyến đi thứ $j$ từ $x$. Theo @prop:cmc-excursions-iid, các $Y_j$ là i.i.d., và các độ dài cũng vậy. Trung bình là $\mathbb{E}_x[Y_1] = m \, \pi(\bar f) = 0$ theo @eq:cmc-excursion-measure và @eq:cmc-kac, còn phương sai là $s^2$. Gọi $N_n$ là số lần quay lại $x$ tới thời điểm $n$. Các thời điểm đổi mới là các thời điểm quay lại, và
$$ T_n = \sum_{j=1}^{N_n} Y_j + r_n , \qquad r_n = \sum_{k = n - A_n}^{n-1} \bar f(X_k) , $$ {#eq:renw-clt-split}
trong đó $A_n$ là thời gian kể từ lần thăm $x$ gần nhất.

*Bước 1: chuyến đi cuối cùng.* Đặt $h_i = \sum_{k<i} \bar f(X_k)$, và cho $\varepsilon > 0$. Ta tách theo thời điểm $n - i$ của lần thăm cuối cùng và dùng tính chất Markov tại đó:
$$ \mathbb{P}_x\big(|r_n| > \varepsilon \sqrt n\big) = \sum_{i=0}^{n} \mathbb{P}_x(X_{n-i} = x) \, \mathbb{P}_x\big(\tau_x^+ > i, \ |h_i| > \varepsilon \sqrt n\big) \le \sum_{i=0}^{\infty} \mathbb{P}_x\big(\tau_x^+ > i, \ |h_i| > \varepsilon \sqrt n\big) . $$
Với mỗi $i$, số hạng tiến tới $0$ khi $n \to \infty$, và nó không vượt quá $\mathbb{P}_x(\tau_x^+ > i)$. Tổng các cận này là $m < \infty$. Theo định lý hội tụ bị trội, $r_n / \sqrt n \to 0$ theo xác suất.

*Bước 2: số đếm ngẫu nhiên.* Đặt $\ell = \lfloor n / m \rfloor$ và $\Sigma_j = Y_1 + \cdots + Y_j$. Ta so sánh $\Sigma_{N_n}$ với $\Sigma_\ell$. Cố định $\varepsilon, \delta > 0$. Nếu $|N_n - \ell| \le \delta n$ thì $|\Sigma_{N_n} - \Sigma_\ell|$ không vượt quá giá trị lớn nhất của $|\Sigma_j - \Sigma_\ell|$ với $|j - \ell| \le \delta n$. Bất đẳng thức cực đại Kolmogorov (@thm:slaw-maximal) áp dụng ở mỗi phía của $\ell$ cho
$$ \mathbb{P}_x\big( |\Sigma_{N_n} - \Sigma_\ell| > \varepsilon \sqrt n \big) \le \mathbb{P}_x\big( |N_n - \ell| > \delta n \big) + 2 \, \frac{\delta n s^2}{\varepsilon^2 n} . $$
Số hạng thứ nhất tiến tới $0$, vì $N_n / n \to 1/m$ hầu chắc chắn theo @eq:renw-rate. Số hạng thứ hai bằng $2 \delta s^2 / \varepsilon^2$, và $\delta$ là tùy ý. Vậy $(\Sigma_{N_n} - \Sigma_\ell)/\sqrt n \to 0$ theo xác suất.

*Bước 3: giới hạn.* Khi $s = 0$, mọi $Y_j$ đều bằng $0$ hầu chắc chắn, nên $\Sigma_\ell = 0$. Khi $s > 0$, định lý giới hạn trung tâm (@thm:clt) cho $\Sigma_\ell / \sqrt \ell \to N(0, s^2)$ theo phân phối. Ngoài ra $\ell / n \to 1/m$. Vậy $\Sigma_\ell / \sqrt n \to N(0, s^2 / m)$. Theo Bước 1, Bước 2 và định lý Slutsky (@thm:wconv-slutsky), $T_n / \sqrt n$ có cùng giới hạn.

*Bước 4: các điểm xuất phát khác.* Cho xích xuất phát từ một phân phối ban đầu bất kỳ, và viết $\mathbb{P}$ cho xác suất tương ứng. Thời điểm chạm $\tau_x$ hữu hạn hầu chắc chắn (@prop:cmc-recurrent-closed). Với điều kiện $\tau_x = i$, quỹ đạo sau $i$ là một xích xuất phát từ $x$, và với $n > i$, $T_n$ là tổng hữu hạn $h_i$ cộng với một bản sao của $T_{n-i}$ xuất phát từ $x$. Vậy với điều kiện $\tau_x = i$, $T_n / \sqrt n$ có giới hạn $N(0, \sigma^2)$ theo Bước 1 đến Bước 3. Các hàm phân phối hội tụ tại mỗi điểm mà hàm phân phối của giới hạn liên tục. Lấy trung bình theo $i$ với các trọng số $\mathbb{P}(\tau_x = i)$, theo định lý hội tụ bị trội.
:::

Chứng minh không dùng định lý hội tụ, nên xích có thể tuần hoàn. Điều kiện @eq:renw-block-variance đúng với mỗi $f$ trên một tập hữu hạn, vì ở đó các thời điểm quay lại có đuôi hình học. Trên một tập vô hạn, nó có thể sai (@exr:renw-clt-infinite).

## Số ngày mưa trong một mùa đông

Bây giờ cho xích có hai trạng thái 0 và 1, với $P(0, 1) = a$ và $P(1, 0) = b$, và cho $f = \mathbf{1}_{\{1\}}$ đếm số lần thăm 1. Cho $a, b \in (0, 1]$ và $\lambda = 1 - a - b$.

::: example ex:renw-two-state (Phương sai cho hai trạng thái)
Ở đây $\pi_0 = \pi(0) = \frac{b}{a + b}$ và $\pi_1 = \pi(1) = \frac{a}{a + b}$. Lấy $x = 0$. Một chuyến đi từ $0$ là một ngày khô duy nhất với xác suất $1 - a$. Trong trường hợp còn lại, nó có $H$ ngày mưa sau ngày khô, với $H$ có phân phối hình học tham số $b$. Vậy tổng khối là $Y = I H - \pi_1 (1 + I H) = \pi_0 \, I H - \pi_1$ với $\mathbb{P}(I = 1) = a$ và $I$ độc lập với $H$. Phương sai của nó là $s^2 = \pi_0^2 \operatorname{Var}(I H)$. Với $\mathbb{E}[H] = \frac1b$ và $\mathbb{E}[H^2] = \frac{2 - b}{b^2}$ ta được $\operatorname{Var}(I H) = \frac{a (2 - b) - a^2}{b^2} = \frac{a (1 + \lambda)}{b^2}$. Thời gian quay lại trung bình là $1/\pi_0$, nên $\sigma^2 = \pi_0^3 \, a (1 + \lambda) / b^2$. Lại có $a \pi_0 = b \pi_1$ và $b = \pi_0 (a + b) = \pi_0 (1 - \lambda)$, nên ta được
$$ \sigma^2 = \pi_0 \pi_1 \, \frac{1 + \lambda}{1 - \lambda} . $$ {#eq:renw-two-state-variance}
Với các ngày độc lập, $\lambda = 0$, và $\sigma^2 = \pi_0 \pi_1$ là phương sai của một ngày.
:::

Với xích mưa (@eq:cmc-rain-chain), $a = \frac{269}{2148}$ và $b = \frac12$. Vậy $\pi_1 = 0.2003$ và $\lambda = 0.3748$, và $\sigma^2 \approx 0.1602 \cdot 2.199 \approx 0.3522$. Trong một mùa đông $90$ ngày, xích dự đoán một số đếm (@fig:renw-clt) có trung bình $18.0$ và độ lệch chuẩn $\sqrt{90 \cdot 0.3522} = 5.63$.

::: figure fig:renw-clt {fig=p4-renw-clt width=1.0 panels=2}
Số ngày mưa trong một mùa đông. (a) Biểu đồ tần suất của số đếm chuẩn hóa $(\text{số đếm} - 90 \pi_1)/\sqrt{90 \sigma^2}$ cho $20000$ mùa đông mô phỏng của xích mưa, cùng hàm mật độ chuẩn. (b) Số đếm của $30$ mùa đông trong chuỗi số liệu, vẽ bằng các chấm, cùng các dải $18.0 \pm 5.63$ và $18.0 \pm 2 \cdot 5.63$ của xích.
:::

Mỗi mùa đông trong $30$ mùa đông của chuỗi số liệu [@noaaghcnd2026] có từ $5$ đến $32$ ngày mưa. Trung bình của chúng là $17.9$, nhưng con số này không nói lên nhiều, vì xích được khớp với chính các ngày đó. Tuy vậy, phép khớp không dùng tổng số của các mùa đông. Độ lệch chuẩn của $30$ tổng số là $7.07$, trong khi xích dự đoán $5.63$. Phương sai của số liệu gấp $1.6$ lần phương sai dự đoán. Trong một mô phỏng $20000$ bản ghi của xích (hạt giống 5), chỉ $2.5$ phần trăm có phương sai lớn như vậy. Vậy có vẻ các mùa đông khác nhau nhiều hơn mức mà một xích chung cho mọi mùa đông cho phép.

::: check chk:renw-chain-clt
1. Cho $a + b = 1$. Hãy chứng tỏ rằng khi đó các ngày là độc lập, và kiểm tra @eq:renw-two-state-variance.
2. Một xích có $a = b = 0.01$. Cần khoảng bao nhiêu bước để có cùng độ chính xác cho $\pi_1$ như 100 lần rút độc lập?
3. Cho $a = b = 1$, tức là xích đổi trạng thái ở mỗi bước. Khi đó $\sigma^2$ bằng bao nhiêu, và $T_n$ lớn đến mức nào?
:::

---
title: "Chi phí và hiệu quả"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/05-mcin-cost.md
source_hash: "ced36ead"
translator: agent
reviewed_by: ""
---

Hai ước lượng không chệch của cùng một $\theta$ có thể khác nhau theo hai cách. Một ước lượng có thể có phương sai nhỏ hơn trên mỗi mẫu, còn ước lượng kia có thể rẻ hơn trên mỗi mẫu. Phép so sánh đúng phải kết hợp hai con số này.

::: definition def:mcin-work-normalized-variance (Phương sai nhân chi phí) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho một ước lượng là trung bình của các bản lặp độc lập $V_1, V_2, \dots$ có cùng một phân phối, kỳ vọng $\theta$ và phương sai $\sigma_V^2 < \infty$. Giả sử mỗi bản lặp tốn một lượng công việc cố định $c > 0$, đếm bằng số lần gọi $f$, bằng số các số ngẫu nhiên đều, hoặc bằng giây. **Phương sai nhân chi phí** của ước lượng là $c \, \sigma_V^2$.
:::

Với ước lượng thô, $V_i = f(X_i)$ và $\sigma_V^2 = \sigma^2$. Các chương sau xây dựng những bản lặp $V$ khác có cùng kỳ vọng, và chính con số này quyết định chúng có giúp ích hay không.

::: proposition prop:mcin-efficiency (Phương sai nhân chi phí nhỏ hơn thì thắng) {lean="none: elementary limit of a floor function; not stated in Mathlib"}
Cho một ước lượng như trong @def:mcin-work-normalized-variance. Với một ngân sách công việc $T > c$, đặt $n(T) = \lfloor T/c \rfloor$, và gọi $\hat{\theta}_T$ là trung bình của $V_1, \dots, V_{n(T)}$. Khi đó

$$ T \cdot \mathbb{E}(\hat{\theta}_T - \theta)^2 \to c \, \sigma_V^2 \qquad (T \to \infty) . $$

Vậy nếu hai ước lượng như vậy của $\theta$ có $c_1 \sigma_1^2 < c_2 \sigma_2^2$, thì ước lượng thứ nhất có sai số bình phương trung bình nhỏ hơn với mọi ngân sách $T$ đủ lớn.
:::

::: proof
Áp dụng @prop:mcin-consistency cho các $V_i$, ta có $\mathbb{E}(\hat{\theta}_T - \theta)^2 = \sigma_V^2/n(T)$. Từ $T/c - 1 < n(T) \le T/c$ ta được $c \le T/n(T) < cT/(T - c)$, và vế phải tiến tới $c$. Vậy $T/n(T) \to c$, và $T \sigma_V^2/n(T) \to c \sigma_V^2$.

Với hai ước lượng, tỉ số của các sai số bình phương trung bình tại ngân sách $T$ là $\frac{T \cdot \text{sai số}_1}{T \cdot \text{sai số}_2} \to \frac{c_1 \sigma_1^2}{c_2 \sigma_2^2} < 1$. Vậy tỉ số này nhỏ hơn 1 với mọi $T$ lớn.
:::

Cùng con số đó quyết định độ dài của khoảng. Theo @thm:mcin-clt-interval, ngân sách $T$ cho một khoảng 95% có nửa độ rộng xấp xỉ $1.96 \sqrt{c \sigma_V^2/T}$. Để giảm nửa độ rộng đi một nửa, bạn cần ngân sách gấp bốn lần, hoặc một bản lặp có phương sai nhân chi phí bằng một phần tư.

## Biến cố hiếm

Cho $A$ là một biến cố có xác suất nhỏ $p = \pi(A)$, và cho $f = 1_A$. Khi đó $\sigma^2 = p(1 - p)$. Một sai số tuyệt đối $10^{-3}$ là vô dụng khi $p = 10^{-7}$, nên ta đo sai số tương đối:

$$ \frac{\sqrt{\mathbb{E}(\hat{\theta}_n - p)^2}}{p} = \sqrt{\frac{1 - p}{n p}} . $$ {#eq:mcin-relative-error}

Để có sai số tương đối $\varepsilon$, ta cần $n = (1 - p)/(p \varepsilon^2)$, khoảng $1/(p \varepsilon^2)$ mẫu. Số mẫu tăng như $1/p$.

Lấy đuôi $p = \mathbb{P}(Z > a) = 1 - \Phi(a)$ của một biến chuẩn tắc $Z$, với ước lượng thô từ $n = 10^6$ lần rút $Z$. Chương trình tính $p$ từ hàm sai số bù, và @eq:mcin-relative-error cho các sai số tương đối sau.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $p$ | $0.159$ | $0.0228$ | $1.35 \cdot 10^{-3}$ | $3.17 \cdot 10^{-5}$ | $2.87 \cdot 10^{-7}$ | $9.87 \cdot 10^{-10}$ |
| sai số tương đối | $0.0023$ | $0.0066$ | $0.027$ | $0.18$ | $1.87$ | $31.8$ |

Với $a = 5$, $p = 2.86651572 \cdot 10^{-7}$, và sai số tương đối $0.1$ cần $n = 3.49 \cdot 10^8$ lần rút. Với $n = 10^6$ lần rút, kết quả dễ xảy ra nhất là không có lần trúng nào: xác suất không trúng lần nào là $(1 - p)^{10^6} \approx e^{-0.287} = 0.75$. Khi đó ước lượng bằng 0, phương sai mẫu của nó cũng bằng 0, nên khoảng của @sec:mcin-clt có độ dài 0. @fig:mcin-rare-event vẽ sai số tương đối theo $a$.

::: figure fig:mcin-rare-event {fig=c13-mcin-rare-event width=0.85}
Căn sai số bình phương trung bình tương đối $\sqrt{(1 - p)/(np)}$ của ước lượng thô cho $p = \mathbb{P}(Z > a)$, trên thang lôgarit, theo $a$ từ 0 đến 6, với $n = 10^4$, $10^6$ và $10^8$. Đường nét đứt là sai số tương đối $0.1$. Mỗi lần $n$ tăng gấp mười, đường cong dịch xuống một thừa số $\sqrt{10}$, trong khi đường cong đi lên nhanh hơn mọi lũy thừa của $a$.
:::

::: pitfall pit:mcin-zero-hits (Không trúng lần nào không phải là sai số nhỏ)
Một lần chạy không có lần trúng nào cho ước lượng 0 với sai số chuẩn 0. Ít nhất hãy báo cáo số lần trúng. Với không lần trúng nào trong $n$ phép thử, tất cả những gì bạn biết là $p$ có lẽ nhỏ hơn vài lần $1/n$.
:::

Biến cố hiếm cần một ước lượng khác, chứ không cần thêm mẫu. Chương 4 đổi phân phối của các mẫu để biến cố trở nên thường gặp, rồi hiệu chỉnh bằng một trọng số.

::: check chk:mcin-cost

1. Phương pháp 1 có $\sigma_1^2 = 4$ và tốn 1 giây cho mỗi mẫu. Phương pháp 2 có $\sigma_2^2 = 1$ và tốn 3 giây cho mỗi mẫu. Với một lần chạy dài, bạn chọn phương pháp nào?
2. Bao nhiêu mẫu cho sai số tương đối $0.1$ với $p = 10^{-3}$?
3. Vì sao khoảng của @thm:mcin-clt-interval vô dụng sau một lần chạy không có lần trúng nào?
:::

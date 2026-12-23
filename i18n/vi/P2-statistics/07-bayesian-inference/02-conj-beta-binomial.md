---
title: "Beta và nhị thức"
source: content/P2-statistics/07-bayesian-inference/02-conj-beta-binomial.md
source_hash: "84879d3b"
translator: agent
reviewed_by: ""
---

Với một xác suất $p$, các phân phối beta của @def:beta-law là một họ tiên nghiệm linh hoạt trên $[0, 1]$. Ta viết $\operatorname{Beta}(a, b)$ với $a, b > 0$, để dành $\alpha$ cho các mức. Phân phối này có kỳ vọng $\frac{a}{a+b}$ và phương sai $\frac{ab}{(a+b)^2(a+b+1)}$. Với một tiên nghiệm beta và dữ liệu nhị thức, hậu nghiệm lại là một phân phối beta.

::: theorem thm:conj-beta-binomial (Tiên nghiệm beta, dữ liệu nhị thức)
Cho $p \sim \operatorname{Beta}(a, b)$, và cho $K$ khi biết $p$ có phân phối $\operatorname{Bin}(n, p)$. Khi biết $K = k$, phân phối hậu nghiệm của $p$ là $\operatorname{Beta}(a + k, b + n - k)$. Điều này cũng đúng với $n$ phép thử Bernoulli($p$) độc lập có $k$ lần thành công, theo thứ tự bất kỳ.
:::

::: proof
Theo @eq:conj-proportional, với $0 < p < 1$,
$$ \pi(p \mid k) \propto p^{a-1}(1-p)^{b-1} \cdot \binom{n}{k} p^k (1-p)^{n-k} \propto p^{a+k-1}(1-p)^{b+n-k-1} . $$
Vế phải là mật độ beta với các tham số $a + k$ và $b + n - k$, sai khác một hằng số. Hai mật độ tỉ lệ với nhau thì bằng nhau, vì tích phân của cả hai đều bằng 1. Một dãy phép thử Bernoulli có $k$ lần thành công có hàm hợp lý $p^k(1-p)^{n-k}$, khác hàm hợp lý nhị thức một thừa số $\binom nk$.
:::

::: lean thm:conj-beta-binomial
:::

Phép cập nhật cộng số lần thành công vào $a$ và số lần thất bại vào $b$. Vậy $a$ và $b$ đóng vai trò số lần thành công và thất bại trước đó, và $a + b$ là trọng lượng của tiên nghiệm tính theo đơn vị quan sát. Tiên nghiệm $\operatorname{Beta}(1, 1)$ là phân phối đều, và nó được tính như hai quan sát, mỗi loại một quan sát.

::: example ex:conj-seeds (Các hạt giống của Minh)
Tiên nghiệm của Minh là $\operatorname{Beta}(2, 2)$, với kỳ vọng $\frac12$. Anh nghĩ rằng một tỉ lệ gần $\frac12$ có khả năng hơn một tỉ lệ gần 0 hay 1. Sau khi 14 trong 20 hạt nảy mầm, hậu nghiệm là $\operatorname{Beta}(16, 8)$ (@fig:conj-opening). Kỳ vọng của nó là $\frac{16}{24} = 0.667$, mốt của nó là $\frac{15}{22} = 0.682$, và độ lệch chuẩn của nó là $0.094$. Độ lệch chuẩn tiên nghiệm là $0.224$.
:::

::: proposition prop:conj-posterior-mean-weights (Kỳ vọng hậu nghiệm là một trung bình có trọng số)
Trong @thm:conj-beta-binomial, kỳ vọng hậu nghiệm là
$$ E(p \mid k) = \frac{a + k}{a + b + n} = w_n \frac{k}{n} + (1 - w_n) \frac{a}{a + b} , \qquad w_n = \frac{n}{a + b + n} . $$
:::

::: proof
Viết $a + k = n \cdot \frac{k}{n} + (a + b) \cdot \frac{a}{a+b}$ rồi chia cho $a + b + n$.
:::

::: lean prop:conj-posterior-mean-weights
:::

Kỳ vọng hậu nghiệm nằm giữa giá trị ước lượng hợp lý cực đại $\frac kn$ và kỳ vọng tiên nghiệm, và dữ liệu nhận trọng số $w_n$. Trong @ex:conj-seeds, $w_{20} = \frac{20}{24}$ và $0.667 = \frac{5}{6} \cdot 0.7 + \frac16 \cdot 0.5$. Khi $n$ tăng, $w_n \to 1$, và tiên nghiệm ngày càng ít quan trọng (@fig:conj-weights). Phương sai hậu nghiệm không vượt quá $\frac{1}{4(a + b + n + 1)}$, nên nó dần về 0. @sec:conj-large-samples biến hai sự kiện này thành một chứng minh rằng hậu nghiệm tập trung tại giá trị thật của $p$.

::: figure fig:conj-weights {fig=p2-conj-weights width=0.8}
Các lần tung mô phỏng với $p = 0.3$ thật và tiên nghiệm $\operatorname{Beta}(10, 10)$. Kỳ vọng hậu nghiệm (nét liền) bắt đầu tại kỳ vọng tiên nghiệm 0.5 và dịch dần về tỉ lệ tích lũy $\frac kn$ (các chấm). Trọng số $w_n = \frac{n}{n + 20}$ của dữ liệu là $\frac12$ tại $n = 20$ và $0.91$ tại $n = 200$. Dải màu cho thấy kỳ vọng hậu nghiệm cộng trừ hai độ lệch chuẩn hậu nghiệm.
:::

## Cập nhật từng quan sát một

Giả sử dữ liệu đến thành hai phần, $x$ rồi $y$, độc lập khi biết $\theta$. Ta có thể tìm hậu nghiệm từ toàn bộ dữ liệu một lần. Ta cũng có thể tìm $\pi(\theta \mid x)$ trước, rồi dùng nó làm tiên nghiệm cho $y$.

::: proposition prop:conj-sequential (Cập nhật tuần tự)
Nếu $X$ và $Y$ độc lập khi biết $\theta$, thì
$$ \pi(\theta \mid x, y) \propto \pi(\theta \mid x) \, f(y \mid \theta) . $$
Vậy hậu nghiệm sau $y$, với tiên nghiệm $\pi(\cdot \mid x)$, chính là hậu nghiệm sau $(x, y)$ với tiên nghiệm $\pi$.
:::

::: proof
Do tính độc lập, $f(x, y \mid \theta) = f(x \mid \theta) f(y \mid \theta)$. Vậy $\pi(\theta \mid x, y) \propto \pi(\theta) f(x \mid \theta) f(y \mid \theta) \propto \pi(\theta \mid x) f(y \mid \theta)$, vì $\pi(\theta \mid x)$ là $\pi(\theta) f(x \mid \theta)$ chia cho một hằng số.
:::

::: lean prop:conj-sequential
:::

Với tiên nghiệm beta, mỗi lần thành công cộng 1 vào $a$, và mỗi lần thất bại cộng 1 vào $b$. Sau tất cả các phép thử, thứ tự không quan trọng. Hậu nghiệm của hôm qua là tiên nghiệm của hôm nay, và một người học cập nhật mỗi ngày đi đến cùng niềm tin với một người chờ đủ toàn bộ dữ liệu. @fig:conj-sequential cho thấy hậu nghiệm sau 0, 1, 5, 20 và 100 lần tung.

::: figure fig:conj-sequential {fig=p2-conj-sequential width=0.8}
Hậu nghiệm của xác suất $p$ ra mặt ngửa của một đồng xu mô phỏng với $p = 0.6$ thật, từ tiên nghiệm đều. Sau 0, 1, 5, 20 và 100 lần tung, hậu nghiệm là $\operatorname{Beta}(1, 1)$, $\operatorname{Beta}(2, 1)$, $\operatorname{Beta}(4, 3)$, $\operatorname{Beta}(13, 9)$ và $\operatorname{Beta}(61, 41)$. Mỗi đường cong hẹp hơn đường trước, và đường cuối cùng có độ lệch chuẩn 0.048.
:::

## Quy tắc kế tiếp

Xác suất để phép thử tiếp theo thành công là bao nhiêu? Khi biết $p$, nó bằng $p$. Khi biết dữ liệu, ta lấy trung bình theo hậu nghiệm: $P(\text{thành công} \mid k) = E(p \mid k)$, theo công thức xác suất toàn phần.

::: proposition prop:conj-rule-of-succession (Quy tắc kế tiếp của Laplace)
Với tiên nghiệm đều, sau $k$ lần thành công trong $n$ phép thử độc lập, xác suất để phép thử thứ $n + 1$ thành công là $\frac{k + 1}{n + 2}$.
:::

::: proof
Hậu nghiệm là $\operatorname{Beta}(k + 1, n - k + 1)$, với kỳ vọng $\frac{k+1}{n+2}$. Khi biết $p$ và dữ liệu, phép thử thứ $n + 1$ thành công với xác suất $p$, nên xác suất dự báo là $\int_0^1 p \, \pi(p \mid k) \, dp = E(p \mid k)$.
:::

::: lean prop:conj-rule-of-succession
:::

Sau khi 14 trong 20 hạt nảy mầm, quy tắc cho $\frac{15}{22} = 0.682$. Sau $n$ lần thành công trong $n$ phép thử, nó cho $\frac{n+1}{n+2}$, chứ không phải 1. Bài viết năm 1774 của Laplace giải bài toán này cho các phiếu rút từ một chiếc bình với một tỉ lệ phiếu trắng chưa biết [@laplace1774; @stigler1986, Chapter 3]. Quy tắc này giả định một tiên nghiệm đều, và nó chỉ tốt bằng giả định đó.

::: pitfall pit:conj-succession-zero (Không lần thành công nào không có nghĩa là xác suất bằng không)
Một loại thuốc mới không gây tác dụng phụ nào ở 30 bệnh nhân. Giá trị ước lượng $\hat p = 0$ nói rằng rủi ro bằng 0. Quy tắc kế tiếp cho $\frac{1}{32}$, và hậu nghiệm $\operatorname{Beta}(1, 31)$ cho $P(p > 0.05 \mid \text{dữ liệu}) = 0.95^{31} = 0.20$. Ba mươi kết quả sạch không chứng tỏ rằng rủi ro nhỏ.
:::

::: check chk:conj-beta-binomial
1. Một tiên nghiệm $\operatorname{Beta}(3, 7)$ gặp 8 lần thành công trong 10 phép thử. Hãy cho biết hậu nghiệm, kỳ vọng của nó và trọng số $w_n$.
2. Vì sao thứ tự của các lần thành công và thất bại không làm thay đổi hậu nghiệm?
:::

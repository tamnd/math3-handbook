---
title: "Cỡ mẫu hiệu dụng"
source: content/C13-monte-carlo-methods/04-importance-sampling/05-imps-ess.md
source_hash: "ac3146bc"
translator: agent
reviewed_by: ""
---

Sau một lần chạy, ta muốn có một con số cho biết các trọng số đã làm ta mất bao nhiêu. Nếu một vài trọng số chiếm phần lớn tổng, lần chạy chỉ có giá trị bằng một vài mẫu. Cỡ mẫu hiệu dụng làm cho ý này thành chính xác, và mục này chứng minh giới hạn của nó. Mục này cũng cho thấy những gì con số đó không thể nhìn thấy.

## Định nghĩa

::: definition def:imps-effective-sample-size (Cỡ mẫu hiệu dụng) {lean="none: Mathlib has no name for this quantity"}
Cho $w_1, \dots, w_n \ge 0$ là các trọng số, không phải tất cả đều bằng 0. **Cỡ mẫu hiệu dụng** của chúng là

$$ \mathrm{ESS} = \frac{\big( \sum_{i=1}^{n} w_i \big)^2}{\sum_{i=1}^{n} w_i^2} . $$
:::

ESS không đổi khi ta nhân mọi trọng số với cùng một hằng số, nên các trọng số chưa chuẩn hóa $w_u(X_i)$ cho cùng một giá trị. Theo bất đẳng thức Cauchy-Schwarz, $(\sum_i w_i)^2 \le n \sum_i w_i^2$, nên $1 \le \mathrm{ESS} \le n$. ESS bằng $n$ khi mọi trọng số bằng nhau, và bằng 1 khi một trọng số dương và các trọng số khác bằng 0.

Đây là một lý do cho cái tên đó. Cố định các trọng số đã chuẩn hóa $\bar{w}_i = w_i/\sum_j w_j$, và cho $f_1, \dots, f_n$ độc lập với phương sai $\sigma^2$. Khi đó $\operatorname{Var}\sum_i \bar{w}_i f_i = \sigma^2 \sum_i \bar{w}_i^2 = \sigma^2/\mathrm{ESS}$. Đây là phương sai của trung bình thông thường của $\mathrm{ESS}$ giá trị. Trong lấy mẫu quan trọng, các trọng số và các giá trị $f(X_i)$ không độc lập, nên đây là một chỉ dẫn chứ không phải một định lý. Kong, Liu và Wong đã đưa ra quy tắc này cho phép điền khuyết tuần tự [@kong1994; @liu1996, p. 922].

## Giới hạn

Để tìm giới hạn, ta cần thêm một đại lượng. Cho $w = \pi/q$ là trọng số đã chuẩn hóa, sao cho $\mathbb{E}_q w = 1$ khi $q > 0$ ở mọi nơi mà $\pi > 0$. *Khoảng cách khi bình phương* của $\pi$ tới $q$ là $\chi^2(\pi \| q) = \mathbb{E}_q w^2 - 1 = \operatorname{Var}_q w$.

::: proposition prop:imps-ess-limit (Giới hạn của cỡ mẫu hiệu dụng) {lean="none: the strong law is ProbabilityTheory.strong_law_ae; the statement is not in Mathlib"}
Giả sử $q > 0$ ở mọi nơi mà $\pi > 0$, cho $X_1, X_2, \dots$ độc lập với mật độ $q$, và cho $\mathrm{ESS}_n$ là cỡ mẫu hiệu dụng của $w_u(X_1), \dots, w_u(X_n)$. Khi đó, hầu chắc chắn,

$$ \frac{\mathrm{ESS}_n}{n} \to \frac{(\mathbb{E}_q w)^2}{\mathbb{E}_q w^2} = \frac{1}{1 + \chi^2(\pi \| q)} , $$

trong đó vế phải bằng 0 khi $\mathbb{E}_q w^2 = \infty$.
:::

::: proof
Vì $\mathrm{ESS}_n$ không phụ thuộc vào thang đo, ta lấy $w_u = w$. Đặt $W_i = w(X_i)$. Khi đó

$$ \frac{\mathrm{ESS}_n}{n} = \frac{\big( \frac{1}{n}\sum_i W_i \big)^2}{\frac{1}{n}\sum_i W_i^2} . $$

Các $W_i$ độc lập, có cùng một phân phối và có kỳ vọng $\mathbb{E}_q w = \int \pi \, d\lambda = 1$, nên tử số dần tới 1 hầu chắc chắn theo luật mạnh số lớn (@prop:slaw-iid-truncation). Nếu $\mathbb{E}_q w^2 < \infty$, luật mạnh số lớn cũng cho $\frac{1}{n}\sum_i W_i^2 \to \mathbb{E}_q w^2 = 1 + \chi^2(\pi \| q)$, và khẳng định được suy ra.

Nếu $\mathbb{E}_q w^2 = \infty$, cố định $M > 0$. Luật mạnh số lớn cho các biến bị chặn $\min(W_i^2, M)$ cho

$$ \liminf_{n} \frac{1}{n} \sum_i W_i^2 \ge \lim_n \frac{1}{n} \sum_i \min(W_i^2, M) = \mathbb{E}_q \min(w^2, M) $$

hầu chắc chắn. Theo định lý hội tụ đơn điệu, $\mathbb{E}_q \min(w^2, M) \to \infty$ khi $M \to \infty$. Lấy $M = 1, 2, \dots$; hợp đếm được của các tập có độ đo không là một tập có độ đo không. Vậy mẫu số dần tới $\infty$ và $\mathrm{ESS}_n/n \to 0$ hầu chắc chắn.
:::

Với phân phối mục tiêu $\mathcal{N}(0, 1)$ và phân phối đề xuất $\mathcal{N}(0, s^2)$, ta có $\mathbb{E}_q w^2 = s^2/\sqrt{2s^2 - 1}$ khi $2s^2 > 1$, và $\infty$ trong trường hợp ngược lại (@exr:imps-normal-weights). Vậy $\mathcal{N}(0, 2)$ cho $\mathbb{E}_q w^2 = 1.154701$ và giới hạn $0.866025$. Phân phối đề xuất $\mathcal{N}(0, 0.4)$ cho giới hạn 0. Phân phối đề xuất dịch chuyển $\mathcal{N}(1.5, 1)$ cho $\chi^2 = e^{2.25} - 1 = 8.4877$ và giới hạn $e^{-2.25} = 0.105399$ (@exr:imps-chi-gauss). @fig:imps-ess cho thấy ba lần chạy.

::: figure fig:imps-ess {fig=c13-imps-ess width=0.85}
Tỉ số $\mathrm{ESS}_n/n$ theo $n$, với thang lôgarit cho $n$, cho phân phối mục tiêu $\mathcal{N}(0, 1)$ và ba phân phối đề xuất: $\mathcal{N}(0, 2)$, $\mathcal{N}(1.5, 1)$ và $\mathcal{N}(0, 0.4)$. Các đường nét đứt là các giới hạn $0.866$ và $0.105$ của @prop:imps-ess-limit. Với $\mathcal{N}(0, 0.4)$, tỉ số trôi dần xuống về phía 0 theo từng bước nhảy, mỗi bước nhảy tại một lần rút ở xa trong một đuôi.
:::

## Những gì cỡ mẫu hiệu dụng không thể nhìn thấy

ESS chỉ nhìn vào trọng số của những điểm đã được rút. Một vùng mà $q$ hầu như không bao giờ đến thì không để lại dấu vết nào trong một lần chạy. Cho phân phối mục tiêu là hỗn hợp $\frac{1}{2}\mathcal{N}(-5, 1) + \frac{1}{2}\mathcal{N}(5, 1)$, và phân phối đề xuất là $\mathcal{N}(5, 1)$. Khi đó

$$ w(x) = \frac{1}{2}\big( 1 + e^{-10x} \big) . $$

Gần 5, nơi các lần rút rơi vào, $e^{-10x}$ vào khoảng $e^{-50}$, nên mọi trọng số đều gần bằng $\frac{1}{2}$. Chương trình đã rút $n = 10^4$ điểm với hạt giống $(2026, 7)$. Nó tìm được $\mathrm{ESS} = 10\,000.00$, và tỉ số $\mathrm{ESS}/n$ bằng 1 tới sáu chữ số. Tuy vậy, giá trị ước lượng tự chuẩn hóa của $\pi(x < 0) = 0.5$ lại bằng 0, vì không lần rút nào rơi xuống dưới 0.

Ở đây mệnh đề không sai: $\chi^2(\pi \| q) = (e^{100} - 1)/4 = 6.7 \cdot 10^{42}$, nên giới hạn của $\mathrm{ESS}_n/n$ là $1.5 \cdot 10^{-43}$. Nhưng một lần chạy chỉ cho thấy điều này sau khi nó rút được một điểm dưới 0. Dưới $q$, một lần rút rơi xuống dưới 0 với xác suất $\mathbb{P}(Z > 5) = 2.9 \cdot 10^{-7}$ của @sec:imps-opening, nên một lần chạy gồm $10^4$ lần rút gặp một điểm như vậy với xác suất $0.003$. Tỉ số chỉ đến gần giới hạn của nó khi các lần rút lấp đầy mốt bên trái gần $-5$, và mật độ của $q$ ở đó có cấp $e^{-50}$.

::: pitfall pit:imps-ess-blind (Một cỡ mẫu hiệu dụng lớn không phải là một chứng minh)
Một ESS gần $n$ nói rằng các trọng số đã rút đều nhau. Nó không nói rằng $q$ phủ phân phối mục tiêu. Một mốt bị bỏ sót cho các trọng số đều nhau và một đáp số sai. Hãy kiểm tra giá và các mốt của $\pi$ so với $q$ bằng phân tích, hoặc chạy với nhiều phân phối đề xuất.
:::

::: check chk:imps-ess

1. Tính ESS của các trọng số $1, 1, 1, 1$ và của các trọng số $3, 0, 0, 0$.
2. Một lần chạy gồm $n = 1000$ lần rút có ESS bằng $12$. Điều này gợi ý gì về phân phối đề xuất?
3. Vì sao $\mathrm{ESS}_n/n \to 1/(1 + \chi^2)$ không phải là một phép kiểm tra có ích trong ví dụ về mốt bị bỏ sót?
:::

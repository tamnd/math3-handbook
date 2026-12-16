---
title: Định lý nói gì
source: content/P1-probability/11-central-limit-theorem/01-clt-statement.md
source_hash: "b3f20088"
translator: agent
reviewed_by: ""
---

Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2$, trong đó $0 < \sigma^2 < \infty$, và đặt $S_n = X_1 + \cdots + X_n$. Theo tính tuyến tính và theo quy tắc cho phương sai của tổng các biến độc lập (@thm:variance-of-sum),
$$ \mathbb{E}[S_n] = n\mu , \qquad \operatorname{Var}(S_n) = n\sigma^2 . $$
Phân phối của $S_n$ dịch sang phải như $n\mu$ và giãn rộng như $\sigma\sqrt n$. Để thấy hình dạng của nó, ta phải triệt tiêu cả hai hiệu ứng.

## Tổng chuẩn hóa

::: definition def:standardized-sum (Tổng chuẩn hóa)
Cho $X_1, X_2, \ldots$ là i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2 \in (0, \infty)$, và đặt $S_n = X_1 + \cdots + X_n$. **Tổng chuẩn hóa** là
$$ Z_n = \frac{S_n - n\mu}{\sigma \sqrt n} = \frac{\sqrt n \, (\overline{X}_n - \mu)}{\sigma} . $$ {#eq:clt-standardized}
:::

::: lean def:standardized-sum
:::

Hai dạng bằng nhau vì $S_n - n\mu = n(\overline{X}_n - \mu)$. Các quy tắc cho kỳ vọng và phương sai của $aX + b$ (@prop:variance-formula) cho
$$ \mathbb{E}[Z_n] = \frac{\mathbb{E}[S_n] - n\mu}{\sigma\sqrt n} = 0 , \qquad \operatorname{Var}(Z_n) = \frac{\operatorname{Var}(S_n)}{\sigma^2 n} = 1 . $$
Vậy mỗi $Z_n$ có kỳ vọng 0 và phương sai 1, giống phân phối chuẩn tắc. Định lý giới hạn trung tâm nói rằng toàn bộ phân phối của $Z_n$ tiến gần đến phân phối chuẩn tắc:
$$ \mathbb{P}(Z_n \le x) \to \Phi(x) \quad \text{với mọi số thực } x , $$ {#eq:clt-limit}
trong đó $\Phi$ là hàm phân phối chuẩn tắc (@def:standard-normal-cdf). Theo ngôn ngữ của Chương 10, $Z_n$ hội tụ theo phân phối đến một biến chuẩn tắc. @sec:clt-mgf-proof chứng minh điều này khi $X_1$ có hàm sinh mômen gần 0 (@thm:clt-mgf), và @sec:clt-general phát biểu nó chỉ với phương sai hữu hạn (@thm:clt).

Các điều kiện rất ít. Các biến phải độc lập, có cùng một phân phối, và có phương sai hữu hạn. Ngoài ra không điều gì khác về phân phối của $X_1$ có ảnh hưởng: nó có thể rời rạc hay liên tục, đối xứng hay lệch. Chỉ $\mu$ và $\sigma$ tham gia, qua phép chuẩn hóa.

## Xấp xỉ chuẩn

Trong thực hành, ta đọc @eq:clt-limit theo chiều ngược lại. Với $n$ lớn và các số $a < b$,
$$ \mathbb{P}(a < S_n \le b) = \mathbb{P}\Big(\frac{a - n\mu}{\sigma\sqrt n} < Z_n \le \frac{b - n\mu}{\sigma\sqrt n}\Big) \approx \Phi\Big(\frac{b - n\mu}{\sigma\sqrt n}\Big) - \Phi\Big(\frac{a - n\mu}{\sigma\sqrt n}\Big) . $$ {#eq:clt-approx}
Điều này biến một câu hỏi về tổng của $n$ biến, mà phân phối chính xác có thể khó tính, thành hai giá trị của $\Phi$. Ba giá trị đáng nhớ: $\Phi(1) - \Phi(-1) \approx 0.683$, $\Phi(1.96) - \Phi(-1.96) \approx 0.95$ và $\Phi(3) - \Phi(-3) \approx 0.997$. Một tổng nằm trong khoảng một độ lệch chuẩn quanh kỳ vọng của nó khoảng hai lần trong ba, và trong khoảng ba độ lệch chuẩn gần như luôn luôn.

::: example ex:clt-dice-600 (Ví dụ mẫu: 600 con xúc xắc)
Gieo 600 con xúc xắc cân đối. Một con có $\mu = 3.5$ và $\sigma^2 = \frac{35}{12}$, nên tổng có kỳ vọng 2100 và độ lệch chuẩn $\sqrt{600 \cdot 35/12} = \sqrt{1750} \approx 41.83$. Xác suất để tổng ít nhất là 2150 là bao nhiêu?

Giá trị 2150 cao hơn kỳ vọng $\frac{50}{41.83} \approx 1.195$ độ lệch chuẩn. Theo @eq:clt-approx,
$$ \mathbb{P}(S_{600} \ge 2150) \approx 1 - \Phi(1.195) \approx 0.116 . $$
Một phép tính chính xác, với phân phối của tổng tìm được bằng tích chập lặp lại, cho $0.1184$. Xấp xỉ có sai số khoảng $0.002$, và @sec:clt-uses chỉ ra cách làm nó nhỏ hơn.

So sánh với luật yếu. Trong @ex:lln-dice, bất đẳng thức Chebyshev cho $\mathbb{P}(|S_{600} - 2100| \ge 300) \le 0.019$. Giá trị 300 là $7.17$ độ lệch chuẩn, và xấp xỉ chuẩn cho $2(1 - \Phi(7.17)) \approx 7.4 \cdot 10^{-13}$. Giá trị chính xác là $6.5 \cdot 10^{-13}$. Cận Chebyshev đúng, nhưng nó lớn hơn sự thật một thừa số $10^{10}$.
:::

## Hình dạng và độ lệch

@fig:clt-dice cho thấy xúc xắc, có phân phối đối xứng quanh kỳ vọng. Một phân phối lệch cần lâu hơn. Cho $X_i$ có phân phối mũ với kỳ vọng 1 (@def:exponential-law), nên $\mu = \sigma = 1$. Tổng $S_n$ có mật độ gamma $\frac{x^{n-1} e^{-x}}{(n-1)!}$ với $x > 0$ (@def:gamma-law), và $Z_n = \frac{S_n - n}{\sqrt n}$ có mật độ $\sqrt n \, g_n(n + \sqrt n z)$, trong đó $g_n$ là mật độ gamma đó. @fig:clt-exponential vẽ nó. Đỉnh của $Z_n$ ở $z = -\frac{1}{\sqrt n}$, bên trái 0, và đuôi phải dài hơn đuôi trái. Cả hai khiếm khuyết mờ dần khi $n$ tăng, nhưng chậm.

::: figure fig:clt-exponential {fig=p1-clt-exponential width=1}
Mật độ của tổng chuẩn hóa $Z_n$ của $n$ biến mũ với kỳ vọng 1, với $n = 1, 3, 10, 50$, cùng mật độ chuẩn tắc $\varphi$ (nét đứt). Với $n = 1$, mật độ nhảy từ 0 lên 1 tại $z = -1$. Các đường cong khác lệch sang phải, với đỉnh tại $z = -\frac{1}{\sqrt n}$. Khoảng cách lớn nhất của chúng đến $\varphi$ là $0.161$, $0.070$ và $0.028$.
:::

Mômen bậc ba đo độ lệch. Đặt $Y_i = \frac{X_i - \mu}{\sigma}$ và $\gamma = \mathbb{E}[Y_1^3]$. Khi đó $Z_n = \frac{1}{\sqrt n}(Y_1 + \cdots + Y_n)$. Khai triển lập phương của tổng. Một số hạng $Y_i Y_j Y_k$ có một chỉ số chỉ xuất hiện một lần có kỳ vọng 0, vì các biến độc lập và mỗi biến có kỳ vọng 0 (@thm:expectation-product-independent). Chỉ còn lại $n$ số hạng $Y_i^3$, nên
$$ \mathbb{E}[Z_n^3] = \frac{n\gamma}{n^{3/2}} = \frac{\gamma}{\sqrt n} . $$
Phân phối chuẩn tắc có mômen bậc ba bằng 0. Với phân phối mũ $\gamma = 2$, và độ lệch của $Z_n$ là $\frac{2}{\sqrt n}$. Nó là $0.28$ với $n = 50$ và $0.02$ với $n = 10000$. Với một phân phối đối xứng $\gamma = 0$, và xấp xỉ tốt hơn ngay từ đầu. @sec:clt-berry-esseen biến điều này thành một cận cho sai số.

::: pitfall pit:clt-not-the-data (Định lý nói về tổng, không nói về dữ liệu)
Định lý giới hạn trung tâm không nói rằng dữ liệu trở nên chuẩn khi có nhiều dữ liệu. Một mẫu gồm 10000 thời gian chờ có phân phối mũ có biểu đồ tần suất trông giống phân phối mũ, không giống phân phối chuẩn. Định lý nói về một con số tính từ mẫu, tổng hay trung bình, qua nhiều lần lặp lại toàn bộ mẫu. Nó cũng không nói rằng $S_n$ hội tụ: $S_n$ giãn rộng như $\sqrt n$ và không có phân phối giới hạn. Chỉ $Z_n$ đã chuẩn hóa mới có.
:::

::: check chk:clt-statement
1. Cho $X_i$ bằng 1 hoặc 0 với các xác suất $p$ và $1 - p$. Viết $Z_n$ theo $S_n$, $n$ và $p$.
2. Thời gian chờ tại một quầy là i.i.d. với kỳ vọng 2 phút và độ lệch chuẩn 2 phút. Hãy xấp xỉ xác suất để 100 khách hàng chờ tổng cộng hơn 230 phút.
3. Vì sao định lý cần $\sigma^2 > 0$?
:::

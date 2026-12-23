---
title: Logic của một kiểm định
source: content/P2-statistics/06-hypothesis-tests/01-hyt-logic.md
source_hash: "92fa77fd"
translator: agent
reviewed_by: ""
---

Một kiểm định bắt đầu từ một [[statistical-model|mô hình thống kê]] $\{P_\theta : \theta \in \Theta\}$ cho dữ liệu $X$, như trong Chương 3. Một câu hỏi về dữ liệu trở thành một câu hỏi về $\theta$: nó nằm trong phần này của $\Theta$ hay trong phần kia?

::: definition def:hyt-hypotheses (Giả thuyết)
Một **giả thuyết thống kê** là một phát biểu rằng tham số thật nằm trong một tập con cho trước của $\Theta$. Một kiểm định so sánh hai giả thuyết trên hai tập rời nhau $\Theta_0$ và $\Theta_1$ với $\Theta_0 \cup \Theta_1 = \Theta$:
$$ H_0 : \theta \in \Theta_0 , \qquad H_1 : \theta \in \Theta_1 . $$
**Giả thuyết không** $H_0$ là giả thuyết mà kiểm định có thể bác bỏ. **Giả thuyết đối** $H_1$ là giả thuyết mà kiểm định chấp nhận khi nó bác bỏ $H_0$. Một giả thuyết là đơn khi tập của nó có một điểm, và là hợp trong trường hợp còn lại.
:::

::: lean def:hyt-hypotheses
:::

S22 đã gặp giả thuyết không và giả thuyết đối như các phát biểu về một tổng thể, cùng với thống kê kiểm định và mức ý nghĩa của một kiểm định ở trường phổ thông. Ở đây các giả thuyết là các tập giá trị tham số trong một mô hình, và mô hình có thể là một họ phân phối bất kỳ.

Hai giả thuyết không đóng vai trò ngang nhau. Giả thuyết không là phát biểu mà ta giữ lại trừ khi dữ liệu chống lại nó. Trong nghiên cứu giấc ngủ, $\Theta$ là tập các trung bình $\mu$ của mức tăng, và giả thuyết không là $\mu = 0$: thuốc thứ hai không thêm gì. Giả thuyết đối $\mu > 0$ là khẳng định mà một nhà nghiên cứu muốn ủng hộ.

::: definition def:hyt-test (Kiểm định)
Một **thống kê kiểm định** là một [[statistic|thống kê]] $T = T(X)$ được chọn để đo dữ liệu nằm xa $H_0$ đến mức nào. Một kiểm định bác bỏ $H_0$ khi $T$ rơi vào một tập $R$, **miền bác bỏ**, được cố định trước khi thấy dữ liệu. Khi các giá trị lớn của $T$ chống lại $H_0$, miền này có dạng $R = \{t : t > c\}$, và $c$ là giá trị tới hạn. Kiểm định là hàm $\phi(x) = 1$ nếu $T(x) \in R$ và $\phi(x) = 0$ trong trường hợp còn lại.
:::

::: lean def:hyt-test
:::

Kiểm định không “chấp nhận” $H_0$ theo nghĩa mạnh. Khi $T \notin R$, nó nói rằng dữ liệu không cho đủ lý do để bác bỏ $H_0$. @pit:hyt-accept quay lại điểm này.

::: example ex:hyt-tea (Người phụ nữ nếm trà)
R. A. Fisher mở đầu cuốn sách của ông về thí nghiệm bằng một người phụ nữ nói rằng bà có thể nếm ra sữa hay trà được rót vào tách trước [@fisher1935]. Thí nghiệm đưa cho bà tám tách, mỗi loại bốn tách, theo một thứ tự ngẫu nhiên, và bà phải chỉ ra bốn tách được rót sữa trước.

Gọi $T$ là số tách rót sữa trước trong bốn tách mà bà chỉ ra. Dưới $H_0$, bà không thể phân biệt hai loại. Khi đó việc bà chọn bốn tách trong tám tách là một lựa chọn ngẫu nhiên, và $T$ có [[hypergeometric-distribution|phân phối siêu bội]]:
$$ P_0(T = t) = \frac{\binom4t \binom4{4-t}}{\binom84} , \qquad t = 0, 1, 2, 3, 4 . $$
Các tử số là 1, 16, 36, 16 và 1, trên $\binom84 = 70$. Kiểm định chỉ bác bỏ $H_0$ khi $T = 4$ bác bỏ sai với xác suất $\frac1{70} = 0.0143$. Miền $\{3, 4\}$ sẽ bác bỏ với xác suất $\frac{17}{70} = 0.243$ dưới $H_0$, quá thường xuyên để là một bằng chứng thuyết phục về khả năng nếm.
:::

## Hai loại sai lầm

Một kiểm định có thể sai theo hai cách. Nó có thể bác bỏ $H_0$ khi $H_0$ đúng; S22 gọi đây là sai lầm loại I. Nó có thể không bác bỏ $H_0$ khi $H_1$ đúng; S22 gọi đây là sai lầm loại II. Jerzy Neyman và Egon Pearson đặt tên cho hai loại sai lầm năm 1933, là sai lầm loại thứ nhất và loại thứ hai [@neyman1933]. @fig:hyt-opening cho thấy xác suất của cả hai như các diện tích dưới hai mật độ.

::: definition def:hyt-size (Kích thước và mức)
**Kích thước của kiểm định** với miền bác bỏ $R$ là xác suất lớn nhất của một sai lầm loại I,
$$ \alpha^* = \sup_{\theta \in \Theta_0} P_\theta(T \in R) . $$
Một kiểm định có **mức ý nghĩa** $\alpha$ khi kích thước của nó không vượt quá $\alpha$.
:::

::: lean def:hyt-size
:::

Với một giả thuyết không đơn, kích thước là một số duy nhất $P_{\theta_0}(T \in R)$. Với một giả thuyết không hợp, kích thước là trường hợp xấu nhất trên $\Theta_0$. Các mức thông dụng là 0.05 và 0.01; chúng là thói quen, không phải quy luật tự nhiên.

::: definition def:hyt-power-function (Hàm lực)
**Hàm lực** của một kiểm định với miền bác bỏ $R$ là
$$ \beta(\theta) = P_\theta(T \in R) , \qquad \theta \in \Theta . $$
:::

::: lean def:hyt-power-function
:::

Hàm lực chứa cả hai loại sai lầm. Trên $\Theta_0$, nó là xác suất của một sai lầm loại I, và kích thước là cận trên đúng của nó ở đó. Trên $\Theta_1$, nó là lực của kiểm định tại $\theta$, xác suất của một bác bỏ đúng, và $1 - \beta(\theta)$ là xác suất của một sai lầm loại II. Một kiểm định tốt có $\beta$ nhỏ trên $\Theta_0$ và lớn trên $\Theta_1$.

## Kiểm định z

Trường hợp đơn giản nhất cho thấy sự đánh đổi giữa hai loại sai lầm.

::: proposition prop:hyt-power-normal (Lực của kiểm định z một phía)
Cho $X_1, \ldots, X_n$ là một [[iid-sample|mẫu độc lập cùng phân phối]] từ $\mathcal N(\mu, \sigma^2)$ với $\sigma$ đã biết. Kiểm định $H_0 : \mu \le \mu_0$ đối với $H_1 : \mu > \mu_0$ bác bỏ khi
$$ Z = \frac{\sqrt n (\bar X_n - \mu_0)}{\sigma} > z_\alpha $$
có hàm lực $\beta(\mu) = \Phi\bigl(\sqrt n\, d - z_\alpha\bigr)$, trong đó $d = \frac{\mu - \mu_0}{\sigma}$. Hàm $\beta$ tăng, và kiểm định có kích thước $\alpha$.
:::

::: proof
Dưới $P_\mu$, $\bar X_n \sim \mathcal N(\mu, \frac{\sigma^2}{n})$, nên $Z = \sqrt n\, d + W$ với $W \sim \mathcal N(0, 1)$. Khi đó
$$ \beta(\mu) = P(W > z_\alpha - \sqrt n\, d) = 1 - \Phi(z_\alpha - \sqrt n\, d) = \Phi(\sqrt n\, d - z_\alpha) , $$
theo tính đối xứng của $\Phi$. Vì $\Phi$ tăng nên $\beta$ cũng tăng theo $\mu$. Cận trên đúng của $\beta$ trên $\mu \le \mu_0$ là $\beta(\mu_0) = \Phi(-z_\alpha) = \alpha$.
:::

::: lean prop:hyt-power-normal
:::

Số $d$ là hiệu ứng tính theo đơn vị $\sigma$. Lực phụ thuộc vào $\mu$, $\mu_0$, $\sigma$ và $n$ chỉ qua $\sqrt n\, d$. @fig:hyt-power vẽ $\beta$ cho ba cỡ mẫu.

::: figure fig:hyt-power {fig=p2-hyt-power width=1}
Các hàm lực $\Phi(\sqrt n\, d - 1.645)$ của kiểm định z một phía có kích thước 0.05 với $n = 10$, 40 và 160, theo hiệu ứng $d$. Cả ba đi qua 0.05 tại $d = 0$. Mỗi lần $n$ tăng gấp bốn, hiệu ứng mà kiểm định phát hiện được với một lực cho trước giảm một nửa.
:::

Một $\alpha$ nhỏ hơn dời mỗi đường cong sang phải: một kiểm định ít bác bỏ sai hơn cũng ít phát hiện hơn. Khi $n$ cố định, hai loại sai lầm đánh đổi lẫn nhau. Chỉ có thêm dữ liệu mới giảm được cả hai.

Công thức cho cỡ mẫu ứng với một lực được chọn. Để có lực $1 - b$ tại hiệu ứng $d$, ta cần $\sqrt n\, d - z_\alpha \ge z_b$, nên
$$ n \ge \Bigl(\frac{z_\alpha + z_b}{d}\Bigr)^2 . $$
Với $\alpha = 0.05$, lực 0.9 và $d = 0.5$, điều này cho $n \ge \bigl(\frac{1.645 + 1.282}{0.5}\bigr)^2 = 34.3$, tức là 35 quan sát. Giảm $d$ một nửa thì $n$ tăng gấp bốn.

::: pitfall pit:hyt-accept (Không bác bỏ không phải là chứng minh giả thuyết không)
Một kiểm định không bác bỏ $H_0$ chưa chứng tỏ rằng $H_0$ đúng. Với $n = 10$ và hiệu ứng $d = 0.25$, kiểm định z có kích thước 0.05 có lực $\Phi(\sqrt{10} \cdot 0.25 - 1.645) = 0.196$, và nó bỏ lỡ hiệu ứng với xác suất 0.804. Một nghiên cứu quá nhỏ để phát hiện một hiệu ứng nói rất ít về việc hiệu ứng đó không có. Fisher nói như sau: giả thuyết không không bao giờ được chứng minh hay xác lập, nhưng có thể bị bác bỏ [@fisher1935; @miller2026h]. Hãy báo cáo lực của kiểm định, hoặc một khoảng tin cậy cho hiệu ứng, cùng với kết luận.
:::

::: check chk:hyt-logic
1. Trong thí nghiệm nếm trà, cho kích thước của kiểm định bác bỏ khi $T \ge 3$, và giải thích vì sao Fisher dùng miền $\{4\}$.
2. Với kiểm định z có $n = 25$, $\sigma = 2$ và $\alpha = 0.05$, cho lực tại $\mu = \mu_0 + 1$.
3. Kiểm định z có kích thước 0.01 cần bao nhiêu quan sát để có lực 0.9 tại $d = 0.5$? Dùng $z_{0.01} = 2.326$.
:::

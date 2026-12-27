---
title: "Các hiệu ứng ít và yếu"
source: content/P7-mathematical-statistics/09-multiple-testing/08-mltp-sparse.md
source_hash: "c156e7ac"
translator: agent
reviewed_by: ""
---

Trước khi hỏi *những* giả thuyết nào sai, ta có thể hỏi liệu có giả thuyết nào sai hay không.

## Một hiệu ứng tại một vị trí chưa biết

Cho $X_1, \ldots, X_m$ độc lập và có phân phối chuẩn với phương sai $1$. Dưới $H_0$, mọi kỳ vọng bằng $0$. Dưới $H_j$, kỳ vọng của $X_j$ là
$$ a = \sqrt{2 r \ln m} , \qquad r > 0 , $$ {#eq:mltp-signal}
và mọi kỳ vọng còn lại bằng $0$. Vị trí $j$ là chưa biết. Giá trị lớn nhất của $m$ biến chuẩn tắc gần với $\sqrt{2 \ln m}$. *Kiểm định theo giá trị lớn nhất* bác bỏ $H_0$ nếu $\max_i X_i \ge c_m$, trong đó $c_m$ được chọn để kiểm định có mức đúng bằng $\alpha$.

::: proposition prop:mltp-max-test (Một hiệu ứng: giá trị lớn nhất là đủ) {lean="none: không có trong Mathlib"}
Cho $0 < \alpha < 1$ và $m \to \infty$.

1. Nếu $r > 1$ thì lực của kiểm định theo giá trị lớn nhất tiến tới $1$ với mỗi vị trí $j$.
2. Nếu $r < 1$ thì tồn tại các số $\varepsilon_m \to 0$ sao cho mỗi kiểm định có mức $\alpha$ đều có lực trung bình trên $m$ vị trí không vượt quá $\alpha + \varepsilon_m$.
:::

::: proof
Đặt $x = \sqrt{2 \ln m}$, nên $a = \sqrt{r} \, x$ và $m = e^{x^2 / 2}$. Gọi $\varphi_0$ là mật độ của $N(0, 1)$, và giả sử $m \ge 2$.

*Phần 1.* Theo cận hợp, $\alpha \le m \, (1 - \Phi(c_m))$. Theo @prop:brown-gaussian-tail
$$ 1 - \Phi(x) \le \frac{\varphi_0(x)}{x} = \frac{1}{m \sqrt{2 \pi} \, x} , $$
và với $m$ lớn, giá trị này nhỏ hơn $\frac{\alpha}{m}$. Vậy $c_m \le x$ với $m$ lớn. Lực dưới $H_j$ ít nhất bằng $P(X_j \ge x) = \Phi(a - x) = \Phi((\sqrt r - 1) \, x) \to 1$.

*Phần 2.* Dưới $H_0$, tỉ số hợp lý của $H_j$ là $L_j = \exp(a X_j - \frac{a^2}{2})$. Đặt $L = \frac1m \sum_j L_j$, và cho $\phi$ là một kiểm định có $E_0 \phi \le \alpha$. Lực trung bình của nó là
$$ \frac1m \sum_j E_j \phi = E_0 [\phi L] \le \alpha + E_0 \lvert L - 1 \rvert . $$
Ta chứng minh rằng $E_0 \lvert L - 1 \rvert \to 0$. Phương sai của $L$ có thể lớn vì một biến cố hiếm, và ta cắt bỏ biến cố này. Đặt $\tilde L = \frac1m \sum_j L_j \, \mathbf{1}\{X_j \le x\}$. Một biến có mật độ $L_j \varphi_0$ có phân phối $N(a, 1)$. Vậy
$$ b_m = E_0 \tilde L = \Phi(x - a) = \Phi((1 - \sqrt r) \, x) \to 1 . $$
Vì $0 \le \tilde L \le L$ và $E_0 L = 1$, ta được
$$ E_0 \lvert L - 1 \rvert \le E_0 (L - \tilde L) + E_0 \lvert \tilde L - b_m \rvert + (1 - b_m) \le 2 (1 - b_m) + \sqrt{\operatorname{Var}_0 \tilde L} . $$
Các số hạng của $\tilde L$ độc lập, và $L_j^2 = e^{a^2} \exp(2 a X_j - 2 a^2)$. Do đó
$$ \operatorname{Var}_0 \tilde L \le \frac1m \, E_0 \big[ L_1^2 \, \mathbf{1}\{X_1 \le x\} \big] = \frac{e^{a^2}}{m} \, \Phi(x - 2a) . $$
Ở đây $\frac{e^{a^2}}{m} = m^{2 r - 1}$. Với $r \le \frac14$, cận này không vượt quá $m^{-1/2}$. Với $\frac14 < r < 1$, đặt $y = 2a - x = (2 \sqrt r - 1) \, x > 0$. Theo @prop:brown-gaussian-tail
$$ m^{2r - 1} \, \Phi(-y) \le \frac{m^{2r - 1} \, m^{-(2 \sqrt r - 1)^2}}{\sqrt{2 \pi} \, y} = \frac{m^{-2 (1 - \sqrt r)^2}}{\sqrt{2 \pi} \, y} \to 0 . $$
:::

Lực nhỏ nhất trên các vị trí không vượt quá lực trung bình. Vậy với $r < 1$, không có kiểm định nào có lực lớn hơn $\alpha + \varepsilon_m$ tại mọi vị trí.

Sự hội tụ này chậm. Với $\alpha = 0.05$ và $m = 10^6$, lực của kiểm định theo giá trị lớn nhất là $0.102$ khi $r = 0.5$ và $0.874$ khi $r = 1.5$.

## Nhiều hiệu ứng yếu

Bây giờ giả sử có khoảng $m^{1 - \beta}$ hiệu ứng, với số mũ $\frac12 < \beta < 1$. Dưới $H_0$, mọi $X_i$ độc lập và có phân phối $N(0, 1)$. Dưới $H_1$, các biến này độc lập, và mỗi biến có phân phối $(1 - m^{-\beta}) \, N(0, 1) + m^{-\beta} N(a, 1)$ với $a$ từ @eq:mltp-signal.

::: theorem thm:mltp-boundary (Biên phát hiện, phát biểu theo [@donohojin2004]) {lean="none: ở đây chỉ phát biểu, không chứng minh"}
Đặt
$$ \rho(\beta) = \begin{cases} \beta - \frac12 & \text{với } \frac12 < \beta \le \frac34 , \\ (1 - \sqrt{1 - \beta})^2 & \text{với } \frac34 < \beta < 1 . \end{cases} $$ {#eq:mltp-boundary}
Nếu $r > \rho(\beta)$ thì có những kiểm định mà tổng hai xác suất sai lầm của chúng tiến tới $0$. Nếu $r < \rho(\beta)$ thì tổng này tiến tới $1$ với mỗi dãy kiểm định.
:::

David Donoho và Jiashun Jin ghi nhận biên này là của Yuri Ingster [@donohojin2004]. Theo bài báo của họ, kiểm định theo giá trị lớn nhất chỉ dùng được khi $r > (1 - \sqrt{1 - \beta})^2$. Vậy với $\beta < \frac34$, kiểm định này bỏ sót một miền mà ở đó các kiểm định khác thành công (@fig:mltp-boundary).

::: figure fig:mltp-boundary {fig=p7-mltp-boundary width=0.75}
Biên phát hiện @eq:mltp-boundary (đường liền nét). Trong miền được tô màu nằm dưới biên, không kiểm định nào tìm ra các hiệu ứng. Giữa biên và đường đứt nét $(1 - \sqrt{1 - \beta})^2$, kiểm định theo giá trị lớn nhất thất bại, nhưng thống kê higher criticism thành công.
:::

**Thống kê higher criticism** thành công trong toàn bộ miền nằm trên biên và không cần biết $r$ hay $\beta$ [@donohojin2004]. Thống kê này so sánh số giá trị p nhỏ với kỳ vọng của số đó, tại mọi ngưỡng cùng lúc:
$$ \mathrm{HC}^* = \max_{i \, : \, 0 < p_{(i)} \le 1/2} \ \frac{\sqrt m \, \big( \frac{i}{m} - p_{(i)} \big)}{\sqrt{p_{(i)} (1 - p_{(i)})}} . $$ {#eq:mltp-criticism}
Các giá trị lớn là bằng chứng chống lại $H_0$. Với mười lăm giá trị p, $\mathrm{HC}^* = 25.8$. Đây là số hạng của giá trị p nhỏ nhất. Kiểm định của @exr:mltp-criticism bác bỏ khi thống kê lớn hơn $\ln m$, ở đây là $2.7$, và đạt đến biên phát hiện; kiểm định này cần các giá trị p độc lập. Nhưng biết rằng có hiệu ứng thì chưa phải là chỉ ra được đó là những hiệu ứng nào.

::: check chk:mltp-sparse
1. Tính $a$ với $m = 10^6$ và $r = 1$. Trong $10^6$ biến chuẩn tắc, trung bình có bao nhiêu biến vượt quá $a$?
2. Với $\beta = 0.6$, tìm các giá trị của $r$ mà thống kê higher criticism dùng được còn kiểm định theo giá trị lớn nhất thì không.
3. Trong $250$ kiểm định độc lập ở mức $0.05$, có $11$ kiểm định bác bỏ. Tính số hạng của @eq:mltp-criticism với $p_{(11)} = 0.05$. Số này nói lên điều gì?
:::

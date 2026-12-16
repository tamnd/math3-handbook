---
title: Lời giải
source: content/S22-statistics/10-significance-tests/solutions.md
source_hash: "566c3289"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tst-hypotheses
1. $H_0\colon \mu = 1000$ và $H_a\colon \mu < 1000$, trong đó $\mu$ là tuổi thọ trung bình của tất cả bóng đèn của nhà máy.
2. $\binom{6}{3} = 20$.
3. Chỉ có một tập 3 tách là đúng, nên xác suất là $\frac{1}{20} = 0.05$.
:::

::: answer chk:tst-pvalue
1. Nếu giả thuyết không đúng, một kết quả ít nhất cũng cực đoan như kết quả đã quan sát sẽ xuất hiện xấp xỉ 2 lần trong 1000.
2. Không. Giá trị p $\frac{1}{70} \approx 0.014$ không nhỏ hơn 0.01.
3. Giá trị p được tính với giả định rằng $H_0$ đúng. Nó không phải là xác suất của $H_0$ hay của $H_a$.
:::

::: answer chk:tst-proportion
1. $\hat{p} = 0.56$ và sai số chuẩn dưới $H_0$ là $\sqrt{0.25/400} = 0.025$, nên $z = \frac{0.06}{0.025} = 2.4$.
2. Một phía: $1 - \Phi(2.4) \approx 0.008$. Hai phía: xấp xỉ 0.016.
3. Giá trị p là một xác suất được tính như thể $H_0$ đúng. Dưới $H_0$, sai số chuẩn là $\sqrt{p_0(1 - p_0)/n}$.
:::

::: answer chk:tst-mean
1. $\operatorname{SE} = \frac{1.0}{10} = 0.1$ và $z = \frac{6.8 - 7}{0.1} = -2$. Giá trị p hai phía là $2\bigl(1 - \Phi(2)\bigr) \approx 0.046$, có ý nghĩa ở mức 5%.
2. Các giá trị 12 và 14.6 nằm ngoài khoảng, nên chúng bị bác bỏ. Giá trị 13 nằm trong khoảng, nên nó không bị bác bỏ.
3. Khoảng loại trừ các giá trị ở cả hai phía của $\bar{x}$. Một kiểm định một phía chỉ bác bỏ ở một phía, nên nó ứng với một cận một phía, không ứng với khoảng.
:::

::: answer chk:tst-errors
1. Một sai lầm loại I: ta kết luận rằng thuốc có tác dụng trong khi nó không có tác dụng. Một sai lầm loại II: ta kết luận rằng thuốc không có tác dụng trong khi nó có tác dụng.
2. Sai số chuẩn tại $p = 0.65$ là $\sqrt{0.65 \cdot 0.35/100} \approx 0.0477$. Lực là $1 - \Phi\left(\frac{0.582 - 0.65}{0.0477}\right) = 1 - \Phi(-1.42) \approx 0.92$.
3. Chỉ có một $n$ lớn hơn. Một $\alpha$ nhỏ hơn đẩy ngưỡng cắt ra xa, và một $p$ gần 0.5 hơn đẩy đường cong về phía ngưỡng cắt; cả hai đều làm giảm lực.
:::

::: answer chk:tst-important
1. Nó có ý nghĩa, vì $0.001 < 0.05$. Nó không quan trọng: 0.3 điểm trên 100 là một khác biệt rất nhỏ. Mẫu lớn làm cho một khác biệt nhỏ trở nên có ý nghĩa.
2. $1 - 0.95^{10} \approx 0.40$.
3. Một khoảng cho thấy độ lớn của hiệu ứng và độ bất định về nó. Một giá trị p chỉ cho thấy bằng chứng chống lại $H_0$ mạnh đến đâu.
:::

## Bài tập

::: solution exr:tst-state
(a) $H_0\colon p = \frac16$, $H_a\colon p > \frac16$, một phía. (b) $H_0\colon \mu = 165$, $H_a\colon \mu \neq 165$, hai phía. (c) $H_0\colon p = 0.5$, $H_a\colon p < 0.5$, một phía.
:::

::: solution exr:tst-read-p
(a) Đúng: đây là cách hiểu của một giá trị p. (b) Sai: giá trị p không phải là xác suất của $H_0$. (c) Sai, vì $0.08 > 0.05$. (d) Đúng, vì $0.08 < 0.10$.
:::

::: solution exr:tst-z-compute
$\hat{p} = \frac{315}{900} = 0.35$, và sai số chuẩn dưới $H_0$ là $\sqrt{0.4 \cdot 0.6/900} \approx 0.0163$. Vậy $z = \frac{0.35 - 0.40}{0.0163} \approx -3.06$.
:::

::: solution exr:tst-sides-p
Một phía: $1 - \Phi(1.5) \approx 0.067$. Hai phía: xấp xỉ 0.134. Không giá trị nào nhỏ hơn 0.05.
:::

::: solution exr:tst-level-decide
Ở mức 0.05: 0.003 và 0.04. Ở mức 0.01: chỉ có 0.003.
:::

::: solution exr:tst-errors-name
Một sai lầm loại I là báo động khi không có cháy. Một sai lầm loại II là im lặng khi đang cháy. Sai lầm loại II tệ hơn, vì nó có thể làm mất mạng người, nên thiết bị báo khói được làm để dễ kêu.
:::

::: solution exr:tst-tea-six
Các số đếm là $\binom{3}{k}\binom{3}{3 - k}$ = 1, 9, 9, 1 trên 20, nên các xác suất là 0.05, 0.45, 0.45 và 0.05. Kết quả tốt nhất, tìm được cả 3 tách, có giá trị p $\frac{1}{20} = 0.05$, không nhỏ hơn 0.05. Vậy cách bố trí này không bao giờ cho một kết quả có ý nghĩa ở mức 5%.
:::

::: solution exr:tst-dice
$\hat{p} = 0.2$, và sai số chuẩn dưới $H_0$ là $\sqrt{\frac16 \cdot \frac56/600} \approx 0.0152$. Vậy $z = \frac{0.2 - 0.1667}{0.0152} \approx 2.19$, và giá trị p là $1 - \Phi(2.19) \approx 0.014$. Con xúc xắc ra quá nhiều mặt sáu so với một con xúc xắc cân đối, ở mức 0.05.
:::

::: solution exr:tst-mean-test
$\operatorname{SE} = \frac{8}{10} = 0.8$ và $z = \frac{52.1 - 50}{0.8} \approx 2.63$. Giá trị p hai phía là $2\bigl(1 - \Phi(2.63)\bigr) \approx 0.009$. Dữ liệu bác bỏ khẳng định $\mu = 50$ ở mức 5% và ở mức 1%; pin dùng được lâu hơn mức được khẳng định.
:::

::: solution exr:tst-interval-test
Các giá trị 3.0 và 5.0 nằm ngoài khoảng và bị bác bỏ. Các giá trị 3.5 và 4.0 nằm trong khoảng và không bị bác bỏ.
:::

::: solution exr:tst-restate
Đây là một cách viết. Nếu $H_0$ đúng, giá trị p là tần suất ta thấy dữ liệu ít nhất cũng xa $H_0$ như dữ liệu của ta. (a) Giá trị p giả định rằng chỉ có ngẫu nhiên tác động; nó không phải là xác suất của giả định đó. (b) Một giá trị p lớn chỉ cho thấy dữ liệu khớp với $H_0$; các giá trị khác của tham số cũng có thể khớp.
:::

::: solution exr:tst-power-200
Sai số chuẩn dưới $H_0$ là $\sqrt{0.25/200} \approx 0.0354$, nên ngưỡng cắt là $0.5 + 1.645 \cdot 0.0354 \approx 0.558$. Tại $p = 0.6$, sai số chuẩn là $\sqrt{0.24/200} \approx 0.0346$. Lực là $1 - \Phi\left(\frac{0.558 - 0.6}{0.0346}\right) = 1 - \Phi(-1.21) \approx 0.89$, như trong hình.
:::

::: solution exr:tst-many-10
$1 - 0.95^{10} \approx 0.40$. Với mức 0.005 cho mỗi phép kiểm định, $1 - 0.995^{10} \approx 0.049$.
:::

::: solution exr:tst-big-n
Với 100 lần tung, sai số chuẩn là 0.05, nên $z = 0.2$ và giá trị p xấp xỉ 0.84. Với 10 000 lần tung, sai số chuẩn là 0.005, nên $z = 2$ và giá trị p xấp xỉ 0.046. Cùng một hiệu 0.01 là do ngẫu nhiên trong một mẫu nhỏ và có ý nghĩa trong một mẫu lớn, vì sai số chuẩn co lại như $\frac{1}{\sqrt{n}}$.
:::

::: solution exr:tst-t-small
$\bar{x} = 498$, và các độ lệch $0, 4, -1, -3, 0$ cho $s = \sqrt{26/4} \approx 2.55$. Vậy $\operatorname{SE} \approx 1.14$ và $t = \frac{498 - 500}{1.14} \approx -1.75$. Vì $|t| < 2.776$, phép kiểm định không có ý nghĩa ở mức 5%.
:::

::: hint exr:tst-duality-level
Hãy làm theo chứng minh của @thm:tst-duality. Phép kiểm định có ý nghĩa khi $2\bigl(1 - \Phi(|z|)\bigr) < 1 - C$, tức là khi $\Phi(|z|) > \frac{1 + C}{2} = \Phi(z^{*})$.
:::

::: hint exr:tst-half
Với $z > 0$, giá trị p hai phía là $2\bigl(1 - \Phi(z)\bigr)$ theo @prop:tst-two-sided. Với $z < 0$, giá trị p một phía $1 - \Phi(z)$ lớn hơn $\frac12$.
:::

::: hint exr:tst-tea-general
Mỗi tập trong $\binom{2m}{m}$ tập $m$ tách có cùng xác suất, và chỉ có một tập đúng. Rồi $\binom{8}{4} = 70$ và $\binom{10}{5} = 252$.
:::

::: hint exr:tst-bonferroni
Gọi $A_i$ là biến cố phép kiểm định thứ $i$ có ý nghĩa. Hãy chứng minh $P(A_1 \text{ hoặc } \cdots \text{ hoặc } A_k) \le P(A_1) + \cdots + P(A_k)$ bằng quy nạp theo $k$.
:::

::: hint exr:tst-power-grow
Phép kiểm định bác bỏ khi $\hat{p} > 0.5 + 1.645\sqrt{0.25/n}$. Hãy chuẩn hóa với tâm 0.6 và sai số chuẩn $\sqrt{0.24/n}$. Lưu ý rằng $1.645 \cdot 0.5 = 0.8225$, và rằng $\Phi(w)$ tiến về 0 khi $w$ tiến về $-\infty$.
:::

---
title: Quy tắc 70
source: content/S18-exponentials-and-logarithms/10-half-lives/03-hlf-rule-of-70.md
source_hash: "0685172f"
translator: agent
reviewed_by: ""
---

Những người làm việc với tiền tìm thời gian nhân đôi mà không cần máy tính: họ chia 70 cho lãi suất tính theo phần trăm. Với 5 % một năm, $\frac{70}{5} = 14$ năm, và giá trị chính xác là 14,21 năm. Ta tìm hiểu vì sao quy tắc này đúng và sai số của nó có thể lớn đến đâu.

## Số 70 từ đâu ra

Cho một đại lượng tăng $p$ % trong mỗi kỳ, để hệ số tăng của nó là $b = 1 + r$ với $r = \frac{p}{100}$. Theo @thm:hlf-doubling, thời gian nhân đôi của nó tính theo số kỳ là
$$ T = \frac{\ln 2}{\ln(1 + r)}, $$
với [[natural-log|lôgarit tự nhiên]] $\ln$. Hai sự kiện làm cho số này gần với $\frac{70}{p}$. Thứ nhất, $\ln 2 \approx 0.693$. Thứ hai, $\ln(1 + r) \approx r$ khi $r$ nhỏ. Khi đó $T \approx \frac{0.693}{r} = \frac{69.3}{p}$, và 70 là một số tròn gần 69,3. Với sự kiện thứ hai ta cần một bất đẳng thức về $e^x$.

::: remark rem:hlf-tangent (Đồ thị của e mũ x nằm trên tiếp tuyến của nó)
Với mọi số thực $x \ne 0$, $e^x > 1 + x$. Chương 6 đã chứng minh điều này với $x = \pm\frac1k$, $k$ là một số nguyên dương (@prop:enum-above). N1 Giải tích chứng minh nó với mọi $x$, và ta lấy kết quả từ đó.
:::

::: proposition prop:hlf-ln-bounds (Các chặn của lôgarit của 1 + r)
Cho $r > -1$ với $r \ne 0$. Khi đó
$$ \frac{r}{1 + r} < \ln(1 + r) < r. $$
:::

::: proof
Đặt $x = \ln(1 + r)$, để $e^x = 1 + r$. Vì $r \ne 0$, $1 + r \ne 1$, nên $x \ne 0$. Theo @rem:hlf-tangent, $e^x > 1 + x$, tức là $1 + r > 1 + \ln(1 + r)$. Vậy $\ln(1 + r) < r$. Tiếp theo, dùng @rem:hlf-tangent với $-x$: $e^{-x} > 1 - x$. Ở đây $e^{-x} = \frac{1}{1 + r}$, nên $\frac{1}{1 + r} > 1 - \ln(1 + r)$, và
$$ \ln(1 + r) > 1 - \frac{1}{1 + r} = \frac{r}{1 + r}. $$
:::

@fig:hlf-ln-bounds cho thấy ba đồ thị.

::: figure fig:hlf-ln-bounds {fig=s18-hlf-ln-bounds width=0.65}
Đồ thị của $y = \ln(1 + r)$ (nét liền) nằm giữa đường thẳng $y = r$ ở phía trên và đường cong $y = \frac{r}{1 + r}$ ở phía dưới. Cả ba đều đi qua $(0, 0)$ với hệ số góc 1.
:::

## Quy tắc và sai số của nó

::: theorem thm:hlf-seventy-bounds (Các chặn của thời gian nhân đôi)
Cho một đại lượng tăng $p$ % trong mỗi kỳ, với $p > 0$. Thời gian nhân đôi $T$ của nó, tính theo số kỳ, thỏa mãn
$$ \frac{100 \ln 2}{p} < T < \frac{100 \ln 2}{p} + \ln 2. $$
:::

::: proof
Đặt $r = \frac{p}{100} > 0$. Theo @prop:hlf-ln-bounds, $\frac{r}{1 + r} < \ln(1 + r) < r$, và cả ba số đều dương. Nghịch đảo của các số dương có thứ tự ngược lại:
$$ \frac1r < \frac{1}{\ln(1 + r)} < \frac{1 + r}{r} = \frac1r + 1. $$
Nhân với $\ln 2 > 0$. Số hạng ở giữa trở thành $T$, và $\frac{\ln 2}{r} = \frac{100 \ln 2}{p}$.
:::

::: definition def:hlf-rule-of-70 (Quy tắc 70)
**Quy tắc 70** nói rằng: một đại lượng tăng $p$ % trong mỗi kỳ thì nhân đôi sau khoảng $\frac{70}{p}$ kỳ.
:::

::: proposition prop:hlf-seventy-error (Sai số của quy tắc 70)
Cho một đại lượng tăng $p$ % trong mỗi kỳ, với $p \ge 1$. Khi đó thời gian nhân đôi $T$ của nó khác $\frac{70}{p}$ chưa đến 0,7 kỳ.
:::

::: proof
Đặt $L = \frac{100 \ln 2}{p}$. Theo @thm:hlf-seventy-bounds, $T$ nằm giữa $L$ và $L + \ln 2$. Vì $100 \ln 2 < 69.32$, ta có $\frac{70}{p} - L > \frac{0.68}{p} > 0$, và vì $100 \ln 2 > 69.31$, ta có $\frac{70}{p} - L < \frac{0.69}{p} \le 0.69 < \ln 2$ khi $p \ge 1$. Vậy $\frac{70}{p}$ cũng nằm giữa $L$ và $L + \ln 2$. Hai số trong một khoảng có độ dài $\ln 2 < 0.7$ khác nhau chưa đến 0,7.
:::

::: example ex:hlf-prices (Giá cả tăng lên)
Giá cả tăng 3 % một năm. Khi nào giá cao gấp đôi? Và với 10 % một năm thì sao?

Với 3 %, quy tắc cho $\frac{70}{3} \approx 23.3$ năm, và giá trị chính xác là $\frac{\ln 2}{\ln 1.03} \approx 23.45$ năm. Với 10 %, quy tắc cho 7 năm, và giá trị chính xác là $\frac{\ln 2}{\ln 1.1} \approx 7.27$ năm. Cả hai sai số đều nhỏ hơn 0,7 năm, như @prop:hlf-seventy-error khẳng định.
:::

@fig:hlf-rule-error so sánh các quy tắc với thời gian nhân đôi chính xác cho các tỉ lệ từ 2 % đến 20 %.

::: figure fig:hlf-rule-error {fig=s18-hlf-rule-error width=0.75}
(a) Thời gian nhân đôi chính xác $T$ (các chấm) và các ước lượng $\frac{70}{p}$ và $\frac{72}{p}$ với các tỉ lệ $p = 2, 3, \ldots, 20$ %. (b) Các sai số $\frac{70}{p} - T$ và $\frac{72}{p} - T$ tính theo số kỳ. Quy tắc 72 tốt nhất ở gần 8 %, và quy tắc 70 tốt nhất ở gần 2 %.
:::

Điểm giữa của khoảng là $\frac{69.3}{p} + 0.35$, và tại $p = 8$ nó là $\frac{72}{8} = 9$. Vì lý do này các nhân viên ngân hàng thường dùng quy tắc 72, và 72 có nhiều ước. Quy tắc 72 có trong một cuốn sách số học mà Luca Pacioli in ở Venice năm 1494 [@vacca1915].

## Tăng và giảm liên tục

Với [[continuous-compounding|ghép lãi liên tục]] theo lãi suất $r$, số tiền là $P e^{rt}$, và $e^{rT} = 2$ cho đúng $T = \frac{\ln 2}{r}$. Vậy với sự tăng trưởng liên tục, quy tắc 69,3 không có sai số (so sánh với @exr:enum-doubling-time).

Một sự giảm $p$ % trong mỗi kỳ có hệ số $1 - s$ với $s = \frac{p}{100}$. Dùng @prop:hlf-ln-bounds với $r = -s$, và nhân với $-1$: $s < -\ln(1 - s) < \frac{s}{1 - s}$. Như trong chứng minh của @thm:hlf-seventy-bounds, điều này cho
$$ \frac{100 \ln 2}{p} - \ln 2 < H < \frac{100 \ln 2}{p}. $$
Vậy quy tắc 70 cũng ước lượng được chu kỳ bán rã, nhưng nó cho một giá trị hơi quá lớn.

::: pitfall pit:hlf-large-rates (Quy tắc với các tỉ lệ lớn)
Quy tắc 70 dành cho các tỉ lệ nhỏ. Loại thuốc của @sec:hlf-half-life mất 30 % mỗi giờ. Quy tắc cho $\frac{70}{30} \approx 2.33$ giờ, nhưng chu kỳ bán rã là 1,94 giờ, sai số 20 %.
:::

::: check chk:hlf-rule-of-70
1. Dùng quy tắc 70 để ước lượng thời gian nhân đôi với 2 %, 7 % và 14 % một năm. Rồi tính các giá trị chính xác.
2. Một quốc gia có dân số tăng 1,2 % mỗi năm. Sau khoảng bao nhiêu năm dân số tăng gấp đôi, nếu sự tăng trưởng tiếp tục?
3. Theo quy tắc 70, lãi suất bao nhiêu phần trăm làm một khoản tiền tăng gấp đôi trong 10 năm? Theo công thức chính xác thì sao?
4. Dùng @thm:hlf-seventy-bounds để cho một khoảng chứa thời gian nhân đôi với 35 %.
:::

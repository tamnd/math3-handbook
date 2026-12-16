---
title: "Lời giải"
source: content/S18-exponentials-and-logarithms/01-doubling/solutions.md
source_hash: "1d344419"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dbl-chessboard
1. Ô 10 chứa $2^9 = 512$ hạt. Các ô từ 1 đến 10 chứa $2^{10} - 1 = 1023$ hạt.
2. $1024 = 2^{10}$, nên tổng là $1 + 2 + \dots + 2^{10} = 2^{11} - 1 = 2047$.
3. $2^{30} = \left(2^{10}\right)^3 \approx 10^9$. Giá trị đúng $1\,073\,741\,824$ lớn hơn, vì $1024 > 1000$.
4. Sau $n$ ngày bạn ấy có $2^n - 1$ đồng xu. Vì $2^9 - 1 = 511$ và $2^{10} - 1 = 1023$, tổng số xu lần đầu vượt quá 1000 vào ngày 10.
:::

::: answer chk:dbl-growth-factor
1. $7 \cdot 2^n$, và $7 \cdot 2^5 = 224$.
2. Các tỉ số là $\frac64 = \frac96 = \frac{13.5}{9} = 1.5$. Vậy là có: $Q_n = 4 \cdot 1.5^n$.
3. $1.08$, và $2$.
4. $1.05^2 = 1.1025$, nên giá tiền đã tăng 10.25 %.
:::

::: answer chk:dbl-halving
1. Hệ số giảm là $0.85$, nên giá trị là $12\,000 \cdot 0.85^n$.
2. Các tỉ số là $\frac{54}{81} = \frac{36}{54} = \frac{24}{36} = \frac23$. Vậy $Q_n = 81 \cdot \left(\frac23\right)^n$.
3. Ta cần $2^n > 1000$. Vì $2^9 = 512$ và $2^{10} = 1024$, cần mười lần chia đôi.
4. Hệ số $0.5$ được hoàn tác bằng hệ số $2$, một mức tăng 100 %.
:::

::: answer chk:dbl-linear
1. Ta so sánh $1000 + 50n$ với $3^n$. Tại $n = 6$: $1300 > 729$. Tại $n = 7$: $1350 < 2187$. Dãy thứ hai vượt qua dãy thứ nhất ở bước 7.
2. $1.5^4 = 5.0625$ và $1 + 4 \cdot 0.5 = 3$. Khoảng cách là $2.0625$.
3. $(1 - 4)^3 = -27$ và $1 + 3 \cdot (-4) = -11$. Vì $-27 < -11$, bất đẳng thức sai với $r = -4$.
4. Có. Ở đây $\frac{1}{0.9} = 1 + \frac19$, nên $r = \frac19$, và chứng minh đòi hỏi $n > \frac{1}{r\varepsilon} = 9000$. Vậy $n = 9001$ thỏa mãn. Thật ra $n = 66$ đã đủ.
:::

::: answer chk:dbl-back-in-time
1. $640 \cdot 2^{-4} = 40$.
2. $\left(\frac13\right)^{-2} = 9$ và $3^{-2} = \frac19$.
3. $1.02^{12} \approx 1.268$.
4. Hai giờ là 4 bước 30 phút, nên hệ số là $3^4 = 81$. Với 15 phút ta cần $c^2 = 3$, nên $c = \sqrt3 \approx 1.732$.
:::

## Bài tập

::: solution exr:dbl-squares
Ô $n$ chứa $2^{n-1}$ hạt: 16 hạt trên ô 5, $2^{11} = 2048$ hạt trên ô 12, và $2^{19} = 524\,288$ hạt trên ô 20. Các ô từ 1 đến 20 chứa $2^{20} - 1 = 1\,048\,575$ hạt.
:::

::: solution exr:dbl-tables
(a) Các tỉ số bằng 5: $Q_n = 2 \cdot 5^n$, một sự tăng. (b) Các tỉ số bằng $\frac34$: $Q_n = 64 \cdot 0.75^n$, một sự giảm. (c) Các tỉ số là 4, rồi $\frac94$: không có hệ số cố định. (d) Các tỉ số là $0.7$, rồi $\frac47$: không có hệ số cố định. Các hiệu đều bằng $-3$, nên dãy này là bậc nhất.
:::

::: solution exr:dbl-factors
(a) $1.12$, tăng. (b) $0.88$, giảm. (c) $3$, tăng. (d) $0.975$, giảm.
:::

::: solution exr:dbl-values
$P_0 = 3$, $P_4 = 48$, $P_{10} = 3072$. $R_0 = 50$, $R_1 = 40$, $R_3 = 50 \cdot 0.512 = 25.6$.
:::

::: solution exr:dbl-past
$Q(-1) = 24$, $Q(-3) = 6$ và $Q(-4) = 3$. Chúng là độ lớn của đại lượng cách đây 1, 3 và 4 năm.
:::

::: solution exr:dbl-fold-metre
Sau 7 lần gấp, chồng giấy dày $128 \cdot 0.1 = 12.8$ mm. Ta cần $2^n \cdot 0.1 > 1000$, tức là $2^n > 10\,000$. Vì $2^{13} = 8192$ và $2^{14} = 16\,384$, câu trả lời là 14 lần gấp.
:::

::: solution exr:dbl-half-sum
Chia đẳng thức $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ cho $2^n$. Các số hạng ở vế trái trở thành $\frac{1}{2^n}, \frac{1}{2^{n-1}}, \dots, \frac12$, và vế phải trở thành $1 - \frac{1}{2^n}$.
:::

::: solution exr:dbl-triple-sum
(a) Đặt $S = 1 + 3 + \dots + 3^{n-1}$. Khi đó $3S = 3 + 9 + \dots + 3^n$, và $3S - S = 3^n - 1$. Vậy $2S = 3^n - 1$. (b) Tương tự, $bS - S = b^n - 1$, nên $(b - 1)S = b^n - 1$. Chia cho $b - 1 \ne 0$.
:::

::: solution exr:dbl-two-values
$ab^2 = 18$ và $ab^5 = 486$. Chia hai đẳng thức cho nhau được $b^3 = 27$, nên $b = 3$, và khi đó $a = \frac{18}{9} = 2$.
:::

::: solution exr:dbl-offers
Trong năm $n + 1$, công việc A trả $2000 + 100n$ và công việc B trả $2000 \cdot 1.04^n$. Với $n = 11$: $3100$ và khoảng $3079$. Với $n = 12$: $3200$ và khoảng $3202$. Công việc B lần đầu trả nhiều hơn vào năm 13.
:::

::: solution exr:dbl-up-down
Cả hai đều kết thúc ở $1.1 \cdot 0.9 = 0.9 \cdot 1.1 = 0.99$ lần giá lúc đầu, thấp hơn nó 1 %. Tổng quát, với $q = \frac{p}{100}$, hệ số là $(1 + q)(1 - q) = 1 - q^2 < 1$, vì $q \ne 0$.
:::

::: solution exr:dbl-bernoulli-two
Với $n = 0$ cả hai vế đều bằng 1. Giả sử cận đúng với $n$. Nhân với $1 + r \ge 1 > 0$:
$$ (1 + r)^{n+1} \ge \left(1 + nr + \tfrac{n(n-1)}{2} r^2\right)(1 + r) = 1 + (n + 1)r + \left(\tfrac{n(n-1)}{2} + n\right) r^2 + \tfrac{n(n-1)}{2} r^3. $$
Ở đây $\frac{n(n-1)}{2} + n = \frac{(n+1)n}{2}$, và số hạng cuối cùng không âm. Vậy cận đúng với $n + 1$.
:::

::: solution exr:dbl-medicine-tenth
Ta cần $0.7^n < 0.1$. Vì $0.7^6 \approx 0.118$ và $0.7^7 \approx 0.082$, câu trả lời là 7 giờ. Nó không phụ thuộc vào liều, vì liều $a$ triệt tiêu trong $a \cdot 0.7^n < 0.1a$.
:::

::: solution exr:dbl-century
Một thế kỷ là 4 bước 25 năm, nên hệ số là $2^4 = 16$. Năm 2000: 16 triệu người. Năm 1850, lùi hai bước: $10^6 \cdot 2^{-2} = 250\,000$.
:::

::: hint exr:dbl-rows
Gợi ý. (a) Dùng @prop:dbl-sum cho các ô từ 1 đến $8k$ và cho các ô từ 1 đến $8k - 8$, rồi trừ. (b) Hàng cuối cùng chứa $2^{64} - 2^{56}$ hạt. Hãy so sánh với $2^{64} - 1$.
:::

::: hint exr:dbl-hanoi
Gợi ý. Để giải phóng đĩa lớn nhất, $n$ đĩa còn lại phải nằm hết trên một cọc khác. Việc này cần ít nhất $M_n$ nước đi, rồi một nước đi cho đĩa lớn nhất, rồi ít nhất $M_n$ nước đi để đưa các đĩa kia lên trên nó. Sau đó hãy dùng phương pháp của @prop:dbl-sum, hoặc chỉ ra rằng $M_n + 1$ nhân đôi ở mỗi bước.
:::

::: hint exr:dbl-equality
Gợi ý. Hãy nhìn vào số hạng $nr^2$ mà chứng minh của @prop:dbl-bernoulli bỏ đi. Hãy thử $n = 0$, $n = 1$ và $r = 0$ trước.
:::

::: hint exr:dbl-slow-factor
Gợi ý. Lấy $b = 1.01$, $c = 0$ và $d = 1000$. Chứng minh bỏ đi các số hạng chứa $r^3, r^4, \dots$, và với $r = 0.01$ chúng chỉ có ý nghĩa khi $n$ lớn.
:::

::: hint exr:dbl-squaring
Gợi ý. (a) $\left(2^{k-1}\right)^2 = 2^{2k-2}$. (b) Chuỗi là 2, 3, 5, 9, 17, 33, và một phép bình phương nữa cho $2^{64}$. (c) Hãy đếm năm phép bình phương, rồi đếm các phép nhân để nhân sáu thừa số với nhau.
:::

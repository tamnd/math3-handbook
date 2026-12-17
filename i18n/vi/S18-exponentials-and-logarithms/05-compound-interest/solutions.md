---
title: Lời giải
source: content/S18-exponentials-and-logarithms/05-compound-interest/solutions.md
source_hash: "5dcd436a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmpd-yearly
1. $2500 \cdot 1.03^8 \approx 3166.93$.
2. $20\,000 \cdot 1.05^{-6} \approx 14\,924.31$.
3. $(1 + r)^5 = \frac{5000}{4000} = 1.25$, nên $1 + r = 1.25^{1/5} \approx 1.0456$, và lãi suất khoảng 4,56 %.
4. Mỗi năm tài khoản lãi kép nhận $r$ lần số tiền của nó, và theo @prop:cmpd-beats-simple số tiền này lớn hơn số tiền của tài khoản lãi đơn, mà số tiền đó ít nhất là $P$. Tài khoản lãi đơn chỉ nhận $rP$. Vậy tài khoản lãi kép nhận nhiều hơn trong mỗi năm, và khoảng chênh lệch tăng lên.
:::

::: answer chk:cmpd-periods
1. $8000 \cdot 1.005^{24} \approx 9017.28$.
2. Lãi suất cho một kỳ là 2,5 %, và 4 năm có 8 kỳ.
3. Lấy $r = 0.12$, $n = 6$ và $k = 2$ trong @prop:cmpd-split: $1.01^{12} > 1.02^6$. Máy tính cho $1.01^{12} \approx 1.12683$ và $1.02^6 \approx 1.12616$.
4. Với $s$ nhỏ, bình phương $s^2$ nhỏ hơn $s$ rất nhiều. Chẳng hạn, $s = 0.01$ cho $\frac{s^2}{4} = 0.000025$, nhỏ hơn $s$ 400 lần.
:::

::: answer chk:cmpd-effective
1. $1.02^4 - 1 \approx 0.0824$, tức là 8,24 %.
2. $\left(1 + \frac{0.049}{12}\right)^{12} \approx 1.05012$. Vậy 4,9 % cộng hằng tháng tốt hơn, chênh lệch một chút.
3. $1.015^{12} - 1 \approx 0.1956$, tức là 19,56 %.
4. 9 tháng là $\frac34$ năm: $2000 \cdot 1.06^{3/4} \approx 2089.34$.
:::

::: answer chk:cmpd-saving
1. $\frac{3^8 - 1}{3 - 1} = \frac{6560}{2} = 3280$.
2. $500 \cdot \frac{1.03^6 - 1}{0.03} \approx 3234.20$.
3. $R = \frac{4000 \cdot 0.06 \cdot 1.06^3}{1.06^3 - 1} \approx 1496.44$.
4. Tiền lãi của mỗi năm bằng $r$ lần số nợ. Số nợ giảm, nên tiền lãi giảm, và một phần lớn hơn của cùng khoản trả được dùng để trả nợ.
:::

::: answer chk:cmpd-depreciation
1. $600 \cdot 0.75^3 = 253.125 \approx 253.13$.
2. $0.88^5 \approx 0.5277$, tức là khoảng 52,77 %.
3. $1000 \cdot 1.02^{-10} \approx 820.35$.
4. $1.1^{10} \approx 2.5937$. Có, nó nằm giữa $2.4414$ và $2.6130$. Lưu ý rằng @prop:cmpd-split không chứng minh điều này, vì 10 không phải là bội của 4 và 12 không phải là bội của 10.
:::

## Bài tập

::: solution exr:cmpd-amounts
(a) $3000 \cdot 1.04^6 \approx 3795.96$. (b) $3000 \cdot 1.01^{24} \approx 3809.20$. (c) $3000 \cdot \left(1 + \frac{0.04}{12}\right)^{72} \approx 3812.23$.
:::

::: solution exr:cmpd-present-values
Với 3 %: $15\,000 \cdot 1.03^{-10} \approx 11\,161.41$. Với 6 %: $15\,000 \cdot 1.06^{-10} \approx 8375.92$. Với lãi suất cao hơn, một khoản gửi nhỏ hơn cũng tăng thành cùng 15 000.
:::

::: solution exr:cmpd-effective-rates
(a) $\left(1 + \frac{0.09}{12}\right)^{12} - 1 \approx 9.381$ %. (b) $1.045^2 - 1 = 9.2025$ %. (c) $1.025^4 - 1 \approx 10.381$ %.
:::

::: solution exr:cmpd-sums
(a) $\frac{1.1^5 - 1}{0.1} = 6.1051$. (b) Với $m = \frac12$ và $n = 10$: $\frac{(1/2)^{10} - 1}{1/2 - 1} = 2 - \frac{1}{2^9} = 1.998046875$.
:::

::: solution exr:cmpd-laptop
Các giá trị sau 1 đến 4 năm là 1050; 735; 514,50 và 360,15. Sau 5 năm giá trị khoảng 252,10, nên lần đầu tiên nó dưới 300 là sau 5 năm.
:::

::: solution exr:cmpd-simple-compound
Lãi đơn: $5000 \cdot 1.7 = 8500$. Lãi kép: $5000 \cdot 1.07^{10} \approx 9835.76$. Tiền lãi sinh ra từ tiền lãi khoảng 1335,76.
:::

::: solution exr:cmpd-double-rate
$(1 + r)^8 = 2$ cho $1 + r = 2^{1/8} \approx 1.0905$, khoảng 9,05 %. $(1 + r)^{20} = 3$ cho $1 + r = 3^{1/20} \approx 1.0565$, khoảng 5,65 %.
:::

::: solution exr:cmpd-not-multiple
(a) Hằng tháng: $1000 \cdot 1.01^{12} \approx 1126.83$. Hằng ngày: $1000 \cdot \left(1 + \frac{0.12}{365}\right)^{365} \approx 1127.47$. (b) Mệnh đề so sánh $n$ với $kn$ với $k$ là một số tự nhiên. Nhưng 365 không phải là bội của 12, nên không có $k$ nào phù hợp. (c) Lấy $n = 12$, $k = 2$, rồi $n = 365$, $k = 2$. Các giá trị khoảng 1127,16 và 1127,49.
:::

::: solution exr:cmpd-three-offers
A: 7 %. B: $\left(1 + \frac{0.068}{12}\right)^{12} - 1 \approx 7.016$ %. C: $\left(1 + \frac{0.0685}{365}\right)^{365} - 1 \approx 7.089$ %. Vậy C tốt nhất và A kém nhất, mặc dù A có lãi suất danh nghĩa cao nhất.
:::

::: solution exr:cmpd-monthly-plan
Dùng @prop:cmpd-savings với các kỳ là các tháng: $D = 100$, lãi suất $0.005$, và $n = 60$. Khi đó $S = 100 \cdot \frac{1.005^{60} - 1}{0.005} \approx 6977.00$. Các khoản gửi là 6000, nên tiền lãi khoảng 977,00.
:::

::: solution exr:cmpd-car-loan
Với các kỳ là các tháng, $m = 1.005$ và $n = 36$: $R = \frac{15\,000 \cdot 0.005 \cdot 1.005^{36}}{1.005^{36} - 1} \approx 456.33$. Tổng các khoản trả khoảng $36 \cdot 456.33 = 16\,427.88$, nên tiền lãi khoảng 1428.
:::

::: solution exr:cmpd-real-growth
Trong một năm tiền tiết kiệm tăng theo hệ số 1,04, và giá cả tăng theo hệ số 1,025. Vậy giá trị thực tăng theo hệ số $\frac{1.04}{1.025} \approx 1.0146$, khoảng 1,46 % một năm. Sau 10 năm: $10\,000 \cdot \left(\frac{1.04}{1.025}\right)^{10} \approx 11\,563.64$.
:::

::: solution exr:cmpd-half-value
$0.85^4 \approx 0.522$ và $0.85^5 \approx 0.444$, nên lần đầu tiên giá trị dưới một nửa là sau 5 năm. Để có đúng 4 năm, ta cần $(1 - d)^4 = \frac12$, nên $1 - d = \left(\frac12\right)^{1/4} \approx 0.8409$ và $d \approx 15.91$ %.
:::

::: solution exr:cmpd-start-of-year
Đặt $m = 1 + r$. Khoản gửi ở đầu năm $k$ được hưởng lãi trong $n - k + 1$ năm, nên nó tăng thành $D m^{n-k+1}$. Tổng là $D(m + m^2 + \dots + m^n) = D m (1 + m + \dots + m^{n-1}) = D(1 + r) \cdot \frac{(1 + r)^n - 1}{r}$ theo @prop:cmpd-sum. Mỗi khoản gửi sớm hơn một năm so với trong @prop:cmpd-savings, nên tổng lớn hơn $1 + r$ lần.
:::

::: solution exr:cmpd-two-accounts
B có $6000 \cdot 1.06^t$ và A có $10\,000 \cdot 1.03^t$. Tỉ số của chúng là $0.6 \cdot \left(\frac{1.06}{1.03}\right)^t$, và hệ số $\frac{1.06}{1.03} > 1$ làm nó tăng vượt mọi giới hạn, nên nó vượt qua 1. Sau 17 năm B có khoảng 16 156,64 và A khoảng 16 528,48. Sau 18 năm B có khoảng 17 126,03 và A khoảng 17 024,33. Vậy năm đầu tiên B có nhiều hơn là năm 18.
:::

::: hint exr:cmpd-loan-present
Gợi ý. Đưa thừa số $\frac{R}{m}$ ra ngoài và dùng @prop:cmpd-sum với hệ số $\frac1m$. Rồi so sánh với công thức của $R$ trong @prop:cmpd-loan.
:::

::: hint exr:cmpd-forever
Gợi ý. Viết $B_k = \left(L - \frac{R}{r}\right) m^k + \frac{R}{r}$. Dấu của $L - \frac{R}{r}$ quyết định ba trường hợp, và $m^k \ge 1 + kr$ theo @prop:dbl-bernoulli. Quỹ giải thưởng cần $\frac{5000}{0.04} = 125\,000$.
:::

::: hint exr:cmpd-ceiling
Gợi ý. Trước hết chứng tỏ $\left(1 + \frac{r}{n}\right)\left(1 - \frac{r}{n}\right) < 1$, rồi nâng lên lũy thừa $n$. Sau đó dùng @prop:dbl-bernoulli: $\left(1 - \frac{r}{n}\right)^n \ge 1 - r$. Với $r = 0.12$, cận là $\frac{1}{0.88} \approx 1.13636$.
:::

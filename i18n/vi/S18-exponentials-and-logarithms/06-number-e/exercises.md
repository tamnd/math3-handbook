---
title: "Bài tập"
source: content/S18-exponentials-and-logarithms/06-number-e/exercises.md
source_hash: "f76ef715"
translator: agent
reviewed_by: ""
---

::: exercise exr:enum-table {level=1}
Tính $a_5$, $b_5$, $a_6$ và $b_6$ tới ba chữ số thập phân. Chúng cho khoảng nào chứa $e$? Khoảng nào trong hai khoảng ngắn hơn?
:::

::: exercise exr:enum-daily {level=1}
Ngân hàng ở đầu chương trả lãi 100 % một năm, và cộng tiền lãi mỗi ngày. Sau một năm 1 trở thành bao nhiêu? Số tiền này cách $e$ bao xa?
:::

::: exercise exr:enum-three-banks {level=1}
Bạn gửi 2500 vào một ngân hàng với lãi suất 8 % một năm trong 3 năm. Tính số tiền nếu ngân hàng cộng tiền lãi mỗi quý, mỗi tháng và liên tục.
:::

::: exercise exr:enum-powers {level=1}
Dùng máy tính để tính $2^{1.5}$, $e^{1.5}$ và $3^{1.5}$, rồi $2^{-2}$, $e^{-2}$ và $3^{-2}$. Ba số trong mỗi hàng theo thứ tự nào? Giải thích hai thứ tự đó bằng @prop:rexp-base-order.
:::

::: exercise exr:enum-factorials {level=1}
Tính $7!$ và $s_7 = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{7!}$. Dùng @thm:enum-series để cho một khoảng chứa $e$ có độ dài $\frac{1}{7! \cdot 7}$.
:::

::: exercise exr:enum-present {level=1}
Hôm nay bạn phải gửi vào ngân hàng bao nhiêu để có 5000 sau 6 năm, với lãi suất 3 % một năm ghép lãi liên tục?
:::

::: exercise exr:enum-offers {level=1}
Ba ngân hàng đưa ra lời mời cho một năm: 7 % trả một lần, 6.8 % ghép lãi liên tục, và 6.9 % ghép lãi hằng tháng. Hãy cho mức tăng thực tế của mỗi lời mời. Lời mời nào tốt nhất?
:::

::: exercise exr:enum-chord-bounds {level=1}
Dùng @prop:enum-chord để cho một khoảng chứa $e^{0.5}$, một khoảng chứa $e^{0.25}$ và một khoảng chứa $e^{0.1}$. So sánh với các giá trị của máy tính.
:::

::: exercise exr:enum-any-rate {level=2}
Cho $r > 0$ và $c_n = \left(1 + \frac{r}{n}\right)^n$. Chứng minh rằng $c_{n-1} < c_n$ với $n \ge 2$. Hãy làm theo chứng minh của @prop:enum-rise, và trước hết chỉ ra rằng
$$\frac{1 + \frac{r}{n}}{1 + \frac{r}{n-1}} = 1 - \frac{r}{n(n - 1 + r)}.$$
:::

::: exercise exr:enum-ratio-one {level=2}
Cho $r > 0$, và cho $k$ là một số tự nhiên với $k \ge r$. Cho $m$ là một số tự nhiên với $m \ge k$.

(a) Giải thích vì sao $\left(1 + \frac1m\right)^r \le \left(1 + \frac1m\right)^k$.

(b) Dùng $1 + \frac1m = \frac{1}{1 - \frac{1}{m+1}}$ và bất đẳng thức Bernoulli để chỉ ra $\left(1 + \frac1m\right)^k \le \frac{m + 1}{m + 1 - k}$.

(c) Vì sao điều này chỉ ra rằng $\left(1 + \frac1m\right)^r$ đến gần 1 khi $m$ lớn dần? Với $r = 0.05$, giá trị $m$ nào làm tỉ số nhỏ hơn $1.0001$?
:::

::: exercise exr:enum-left-chords {level=2}
Đặt $h = \frac1k$ với $k \ge 2$. Dây cung của $y = e^x$ từ $(-h, e^{-h})$ tới $(0, 1)$ có hệ số góc $\frac{1 - e^{-h}}{h}$. Dùng @prop:enum-chord để chứng minh rằng hệ số góc này nằm giữa $\frac{1}{1+h}$ và $1$.
:::

::: exercise exr:enum-minus {level=2}
(a) Tính $\left(1 - \frac1n\right)^n$ với $n = 2$, $10$ và $100$, và so sánh với $\frac1e \approx 0.3679$.

(b) Chỉ ra rằng $\left(1 - \frac1n\right)^n = \frac{1}{b_{n-1}}$ với $n \ge 2$. Dùng @prop:enum-fall để giải thích vì sao các số này tăng về phía $\frac1e$.
:::

::: exercise exr:enum-e-squared {level=2}
(a) Chỉ ra rằng $\left(1 + \frac{2}{2m}\right)^{2m} = a_m^2$. Vì sao số này nhỏ hơn $e^2$?

(b) Tính $\left(1 + \frac{2}{1000}\right)^{1000}$ và tổng $1 + 2 + \frac{2^2}{2!} + \dots + \frac{2^{10}}{10!}$. So sánh cả hai với $e^2$ trên máy tính.
:::

::: exercise exr:enum-doubling-time {level=2}
Tiền tăng 5 % một năm, ghép lãi liên tục. Tính $e^{0.65}$ và $e^{0.7}$, và chỉ ra rằng số tiền tăng gấp đôi trong khoảng giữa năm thứ 13 và năm thứ 14. Với lãi suất $p$ %, vì sao số tiền tăng gấp đôi sau khoảng $\frac{70}{p}$ năm?
:::

::: exercise exr:enum-not-fraction {level=3}
Chứng minh rằng $e$ không phải là một phân số. Giả sử $e = \frac{p}{q}$ với các số tự nhiên $p$ và $q \ge 2$. Dùng @thm:enum-series với $j = q$, và nhân với $q!$.
:::

::: exercise exr:enum-factorial-bounds {level=3}
(a) Chỉ ra rằng $a_1 a_2 \cdots a_{n-1} = \frac{n^n}{n!}$ và $b_1 b_2 \cdots b_{n-1} = \frac{n^n}{(n-1)!}$.

(b) Dùng @prop:enum-between để chứng minh rằng $e \left(\frac{n}{e}\right)^n < n! < e\,n \left(\frac{n}{e}\right)^n$ với $n \ge 2$. Kiểm tra các cận với $n = 5$ và $n = 10$.
:::

::: exercise exr:enum-pi {level=3}
Số nào lớn hơn, $e^\pi$ hay $\pi^e$? Hãy thừa nhận rằng $e^x > 1 + x$ với mọi số thực $x \ne 0$, một sự kiện mà N1 Giải tích chứng minh. Dùng $x = \frac{\pi}{e} - 1$.
:::

## Cùng trao đổi

1. Các ngân hàng công bố hai lãi suất: lãi suất họ niêm yết và lãi suất thực tế hằng năm. Vì sao cả hai đều tồn tại? Hãy tìm hai lời mời thật và so sánh chúng.
2. Phần mở đầu cho thấy trả lãi nhiều lần hơn cho nhiều tiền hơn, nhưng không phải là không có giới hạn. Hãy giải thích lý do cho một người bạn mà không dùng công thức.
3. Vì sao các nhà toán học gọi $e$ là tự nhiên, trong khi 10 là cơ số của hệ đếm của chúng ta? Hãy dùng các hệ số góc của @sec:enum-natural-exp trong câu trả lời.
4. Dự án: trên một bảng tính, tính $a_n$, $b_n$ và $s_j$ trong ba cột với $n, j = 1, \dots, 30$. Mỗi cột cho bao nhiêu chữ số thập phân của $e$? Cột nào nhanh nhất, và vì sao?

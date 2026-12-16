---
title: Lời giải
source: content/S20-sequences-and-series/11-infinite-geometric-series/solutions.md
source_hash: "e84bbe4c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:igs-formula
1. $a = 6$ và $r = \frac13$, nên tổng là $\frac{6}{2/3} = 9$.
2. $a = 5$ và $r = -\frac14$, nên tổng là $\frac{5}{5/4} = 4$.
3. Không. Công bội là $-1.1$ và $|r| > 1$, nên theo @prop:igs-no-sum, chuỗi không có tổng.
4. $S = \frac32$ và $S - S_n = \frac32 \cdot \frac{1}{3^n} = \frac{1}{2 \cdot 3^{n-1}}$. Khoảng cách này nhỏ hơn $0.001$ khi $3^{n-1} > 500$. Vì $3^5 = 243$ và $3^6 = 729$, $n$ đầu tiên là 7.
:::

::: answer chk:igs-decimals
1. $0.\overline{7} = \frac79$ và $0.\overline{27} = \frac{27}{99} = \frac{3}{11}$.
2. $0.8\overline{3} = \frac{8}{10} + \frac{3/100}{9/10} = \frac{8}{10} + \frac{1}{30} = \frac{25}{30} = \frac56$.
3. $1.2\overline{9} = 1.2 + \frac{9/100}{9/10} = 1.2 + 0.1 = 1.3$.
:::

::: answer chk:igs-pictures
1. Các quãng đường đuổi là $120$, $12$ và $1.2$ m, và cứ thế, nên quãng đường là $\frac{120}{0.9} = 133\frac13$ m và thời gian là $13\frac13$ s. Kiểm tra: $10t = 120 + t$ cho $t = \frac{40}{3}$.
2. $\frac{(4 - 1)^3}{6} = \frac{27}{6} = 4.5$.
3. Sau hai bước, diện tích là $A_0\left(1 + 3 \cdot \frac19 + 12 \cdot \frac{1}{81}\right) = A_0\left(1 + \frac13 + \frac{4}{27}\right) = \frac{40}{27}A_0$.
:::

::: answer chk:igs-bounce
1. $3 + 2 \cdot \frac{1.8}{1 - 0.6} = 3 + 9 = 12$ m.
2. Theo @prop:igs-dose, sau một liều, các lượng thuốc tiến tới $\frac{50}{0.3} \approx 166.7$ mg, và trước một liều, chúng tiến tới $0.7 \cdot 166.7 \approx 116.7$ mg.
:::

::: answer chk:igs-money
1. $\frac{250}{0.04} = 6250$.
2. $P = 5000 \cdot 0.06 = 300$ mỗi năm.
3. $k = \frac{1}{0.25} = 4$, và tổng là $4 \cdot 40\,000 = 160\,000$.
:::

## Bài tập

::: solution exr:igs-sums
(a) $\frac{12}{2/3} = 18$. (b) $\frac{1}{4/3} = \frac34$. (c) $\frac{0.5}{0.9} = \frac59$. (d) Công bội là $-1.5$, nên theo @prop:igs-no-sum, chuỗi không có tổng.
:::

::: solution exr:igs-find-ratio
$\frac{6}{1 - r} = 10$ cho $r = 0.4$. Các số hạng là $6$, $2.4$, $0.96$.
:::

::: solution exr:igs-decimals
(a) $\frac49$. (b) $\frac{36}{99} = \frac{4}{11}$. (c) $\frac{142857}{999999} = \frac17$, vì $7 \cdot 142857 = 999999$. (d) $2 + \frac{1}{10} + \frac{5/100}{9/10} = 2 + \frac{1}{10} + \frac{1}{18} = 2 + \frac{7}{45} = \frac{97}{45}$.
:::

::: solution exr:igs-two-forms
$0.24\overline{9} = 0.24 + \frac{9/1000}{9/10} = 0.24 + 0.01 = 0.25$. Ngoài ra, $3.7 = 3.6\overline{9}$ và $0.006 = 0.005\overline{9}$.
:::

::: solution exr:igs-ball-short
Quả bóng rơi 1,8 m, rồi lên và rơi $1.2, 0.8, \dots$ m. Quãng đường là $1.8 + 2 \cdot \frac{1.2}{1/3} = 1.8 + 7.2 = 9$ m.
:::

::: solution exr:igs-perpetuity
$\frac{1200}{0.03} = 40\,000$ và $\frac{1200}{0.06} = 20\,000$. Khi lãi suất tăng gấp đôi, giá trị giảm một nửa.
:::

::: solution exr:igs-dose
Ở đây $D = 200$ và $f = 0.3$. Theo @prop:igs-dose, sau một liều, các lượng thuốc tiến tới $\frac{200}{0.7} \approx 285.7$ mg, và trước một liều, chúng tiến tới $0.3 \cdot 285.7 \approx 85.7$ mg.
:::

::: solution exr:igs-nested
Các diện tích $1, \frac12, \frac14, \dots$ cộng lại bằng 2. Các cạnh là $1, \frac{1}{\sqrt2}, \frac12, \dots$, nên các chu vi cộng lại bằng $\frac{4}{1 - 1/\sqrt2} = \frac{4\sqrt2}{\sqrt2 - 1} = 4\sqrt2\left(\sqrt2 + 1\right) = 8 + 4\sqrt2 \approx 13.66$.
:::

::: solution exr:igs-odd-even
Cả hai chuỗi đều có công bội $r^2$, và $r^2 < 1$. Vậy các tổng là $\frac{1}{1 - r^2}$ và $\frac{r}{1 - r^2}$. Chúng cộng lại bằng $\frac{1 + r}{(1 - r)(1 + r)} = \frac{1}{1 - r}$.
:::

::: solution exr:igs-which-x
Công bội là $2x$. Theo @thm:igs-sum và @prop:igs-no-sum, chuỗi có tổng khi và chỉ khi $|2x| < 1$, tức là $-\frac12 < x < \frac12$, và tổng là $\frac{1}{1 - 2x}$. Tổng bằng 3 cho $1 - 2x = \frac13$, nên $x = \frac13$, và số này nằm trong khoảng đó.
:::

::: solution exr:igs-achilles
Lượt đuổi thứ nhất dài 75 m và mất $\frac{75}{8}$ s. Trong thời gian đó, em trai đi được $\frac{75}{16}$ m, nên mỗi lượt đuổi bằng $\frac{1}{16}$ lượt trước. Quãng đường là $\frac{75}{15/16} = 80$ m, và thời gian là $\frac{80}{8} = 10$ s. Kiểm tra: @ex:igs-race cho $\frac{75}{8 - 0.5} = 10$ s.
:::

::: solution exr:igs-ball-time
Các độ cao sau lần rơi là $0.8, 0.512, \dots$ m, nên quãng đường là $1.25 + 2 \cdot \frac{0.8}{0.36} \approx 5.69$ m. Lần rơi đầu tiên mất $t_0 = \sqrt{2.5/9.8} \approx 0.505$ s, và các thời gian giảm theo hệ số $q = \sqrt{0.64} = 0.8$. Tổng thời gian là $t_0\left(1 + \frac{1.6}{0.2}\right) = 9t_0 \approx 4.55$ s.
:::

::: solution exr:igs-growing
Khoản trả vào cuối kỳ $k$ là $P(1 + g)^{k-1}$, với giá trị hiện tại $\frac{P}{1 + i}\left(\frac{1 + g}{1 + i}\right)^{k-1}$. Công bội $\frac{1 + g}{1 + i}$ nằm giữa 0 và 1, nên theo @thm:igs-sum, tổng là $\frac{P/(1 + i)}{1 - \frac{1 + g}{1 + i}} = \frac{P}{i - g}$. Với ví dụ, $\frac{3}{0.05} = 60$.
:::

::: solution exr:igs-later
Vào cuối năm 9, các khoản trả là một niên kim vĩnh viễn có giá trị $\frac{1000}{0.05} = 20\,000$. Chín năm trước đó, số này có giá trị $20\,000 \cdot 1.05^{-9} \approx 12\,892$.
:::

::: solution exr:igs-rounds
Tổng là $\frac{50\,000}{0.4} = 125\,000$. Sau $n$ vòng, chi tiêu là $125\,000\left(1 - 0.6^n\right)$, nên ta cần $0.6^n \le 0.01$. Vì $0.6^9 \approx 0.0101$ và $0.6^{10} \approx 0.0060$, cần 10 vòng.
:::

::: solution exr:igs-holes
Bước 1 cắt bỏ $\frac14$. Bước $k$ cắt bỏ một phần tư của mỗi tam giác trong $3^{k-1}$ tam giác có diện tích $\frac{1}{4^{k-1}}$, nên nó cắt bỏ $\frac{3^{k-1}}{4^k}$. Tổng là $\frac{1/4}{1 - 3/4} = 1$. Sau $n$ bước, diện tích còn lại là $\left(\frac34\right)^n$, và số này trở nên nhỏ hơn mọi số dương, nên không còn lại diện tích nào.
:::

::: solution exr:igs-dice
Sara thắng ở lần gieo thứ $k$ của bạn ấy nếu $2(k - 1)$ lần gieo đầu tiên đều không ra 6 và lần gieo của bạn ấy ra 6. Điều này có khả năng $\left(\frac56\right)^{2(k-1)}\frac16$. Tổng là $\frac{1/6}{1 - 25/36} = \frac{6}{11}$.
:::

::: hint exr:igs-weighted
Gợi ý. Theo @exr:gsm-weighted-sum, các tổng riêng là $\frac{1 - (n + 1)r^n + nr^{n+1}}{(1 - r)^2}$. Nếu $r = 0$, chuỗi là $1 + 0 + 0 + \dots = 1$. Nếu $r \ne 0$, viết $\frac{1}{|r|} = 1 + h$ với $h > 0$. Với $n \ge 2$, khai triển nhị thức cho $(1 + h)^n \ge \frac{n(n - 1)}{2}h^2$, nên $n|r|^n \le \frac{2}{(n - 1)h^2}$.
:::

::: hint exr:igs-not-fraction
Gợi ý. Số thập phân này không kết thúc, vì nó có vô hạn chữ số 1. Giả sử rằng kể từ một vị trí nào đó trở đi, mỗi chữ số bằng chữ số đứng sau nó $k$ vị trí. Lấy một chữ số 1 sau vị trí đó mà theo sau là hơn $k$ chữ số 0. Sau đó dùng @prop:rep-repeat.
:::

---
title: "Các hàm của khoảng cách"
source: content/N24-integral-equations/04-abel-radon/06-abeq-radial.md
source_hash: "a958967b"
translator: agent
reviewed_by: ""
---

Hãy nhìn từ bên cạnh một khối khí phát sáng trong một ống dài. Mỗi đường ngắm cộng ánh sáng của mọi điểm mà nó gặp. Nếu khí sáng hơn ở gần trục, thì làm sao tìm được ánh sáng của từng điểm riêng lẻ từ các tổng này?

Trong một mặt cắt của ống, ta có một hàm $f$ trên mặt phẳng và các tích phân của hàm này trên các đường thẳng. Với một góc $\varphi$, đặt $\theta = (\cos \varphi, \sin \varphi)$ và $\theta^\perp = (-\sin \varphi, \cos \varphi)$. Đường thẳng gồm các điểm $p\theta + t\theta^\perp$, $t \in \mathbb{R}$, vuông góc với $\theta$ và cách điểm 0 một khoảng $|p|$. Ta viết
$$ Rf(\varphi, p) = \int_{-\infty}^\infty f(p\theta + t\theta^\perp) \, dt $$ {#eq:abeq-line-integral}
mỗi khi tích phân hội tụ tuyệt đối. Đây là biến đổi Radon của $f$. C6, Mục 8.8 xét biến đổi này để dựng lại các bức ảnh, với cùng một góc và với chữ $s$ thay cho $p$ của ta. Ta không cần gì từ mục đó. Các cặp $(\varphi, p)$ và $(\varphi + \pi, -p)$ ứng với cùng một đường thẳng, nên
$$ Rf(\varphi + \pi, -p) = Rf(\varphi, p) . $$ {#eq:abeq-even}

Mục này xét trường hợp của cái ống, trong đó $f$ chỉ phụ thuộc vào khoảng cách đến trục (@fig:abeq-radial). Khi đó $Rf$ không phụ thuộc vào $\varphi$. Trên đường thẳng ở khoảng cách $p \ge 0$, điểm $t$ cách điểm 0 một khoảng $r = \sqrt{p^2 + t^2}$. Với $t > 0$, ta có $dt = \frac{r \, dr}{\sqrt{r^2 - p^2}}$, và hai nửa của đường thẳng cho cùng một giá trị.

::: definition def:abeq-radial-transform (Biến đổi theo đường thẳng của hàm xuyên tâm) {lean="none: Mathlib không có biến đổi Radon"}
Cho $f$ là một hàm Borel trên $[0, \infty)$. **Biến đổi theo đường thẳng của hàm xuyên tâm** $f(|x|)$ là
$$ F(p) = 2 \int_p^\infty \frac{f(r) \, r}{\sqrt{r^2 - p^2}} \, dr = 2 \int_0^\infty f \big( \sqrt{p^2 + t^2} \big) \, dt , \qquad p \ge 0 , $$ {#eq:abeq-radial-transform}
với mọi $p$ mà tích phân hội tụ tuyệt đối.
:::

::: figure fig:abeq-radial {fig=n24-abeq-radial width=0.9}
(a) Một hàm xuyên tâm và một đường thẳng ở khoảng cách $p$ đến tâm. Chỗ tối hơn có giá trị lớn hơn. (b) Hàm $f(r) = (1 - r^2)^2 (1 + 4r^2)$ của hình này. (c) Biến đổi theo đường thẳng $F(p)$ của hàm đó. Dấu chấm ứng với đường thẳng trong (a), với $p = 0.45$.
:::

Nhân ở đây là nhân của Abel, nếu ta đếm từ phía ngoài vào. Nếu $f(r) = 0$ với $r \ge b$, đặt
$$ s = b^2 - r^2 , \quad t = b^2 - p^2 , \quad u(s) = f \big( \sqrt{b^2 - s} \big) , \quad G(t) = F \big( \sqrt{b^2 - t} \big) . $$ {#eq:abeq-outside}
Khi đó $r \, dr = -\frac12 ds$ và $r^2 - p^2 = t - s$, và @eq:abeq-radial-transform trở thành $G(t) = \int_0^t \frac{u(s)}{\sqrt{t - s}} \, ds$ với $0 \le t \le b^2$.

::: theorem thm:abeq-radial-inversion (Phép nghịch đảo cho các hàm xuyên tâm) {lean="none: Mathlib không có phương trình Abel"}
Cho $f \in C^1[0, \infty)$ với $f(r) = 0$ khi $r \ge b$, và gọi $F$ là biến đổi theo đường thẳng của $f$.

1. Ta có $F \in C^1[0, \infty)$, và với $p > 0$,
$$ F'(p) = 2p \int_p^\infty \frac{f'(r)}{\sqrt{r^2 - p^2}} \, dr . $$ {#eq:abeq-radial-derivative}
Ngoài ra $|F'(p)| \le 2 M p \operatorname{arcosh} \frac bp$ với $0 < p \le b$, trong đó $M = \max |f'|$, và $F'(0) = 0$.
2. Với mọi $r \ge 0$,
$$ f(r) = - \frac1\pi \int_r^\infty \frac{F'(p)}{\sqrt{p^2 - r^2}} \, dp . $$ {#eq:abeq-radial-inversion}
Với $r = 0$, công thức này là
$$ f(0) = - \frac1\pi \int_0^\infty \frac{F'(p)}{p} \, dp . $$ {#eq:abeq-center}
:::

::: proof
*Phần 1.* Trong dạng thứ hai của @eq:abeq-radial-transform, hàm dưới dấu tích phân bằng 0 với $t > b$. Đạo hàm của hàm này theo $p$ là $f'(\sqrt{p^2 + t^2}) \, \frac{p}{\sqrt{p^2 + t^2}}$, và đạo hàm này có độ lớn không vượt quá $M$. Vậy $F$ liên tục trên $[0, \infty)$, và với $p > 0$ ta được phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative):
$$ F'(p) = 2p \int_0^\infty \frac{f' \big( \sqrt{p^2 + t^2} \big)}{\sqrt{p^2 + t^2}} \, dt . $$
Hàm này liên tục theo $p > 0$ nhờ định lý hội tụ bị trội, và phép thế $r = \sqrt{p^2 + t^2}$ cho @eq:abeq-radial-derivative. Cận suy ra từ $\int_p^b \frac{dr}{\sqrt{r^2 - p^2}} = \operatorname{arcosh} \frac bp$. Số này chỉ tăng như $\log \frac{2b}{p}$ khi $p \to 0$, nên $F'(p) \to 0$. Theo định lý giá trị trung bình, $F'(0)$ tồn tại và bằng 0, và $F'$ liên tục tại 0.

*Phần 2.* Ta dùng các hàm của @eq:abeq-outside. Với $0 \le t < b^2$, quy tắc dây chuyền cho $G'(t) = - \frac{F'(p)}{2p}$ với $p = \sqrt{b^2 - t}$. Theo phần 1, $\int_0^{b^2} |G'(t)| \, dt = \int_0^b |F'(p)| \, dp < \infty$. Ngoài ra $G(0) = F(b) = 0$, và $G$ liên tục trên $[0, b^2]$. Vậy $G$ liên tục tuyệt đối. Theo @cor:abeq-smooth-data với $\alpha = \frac12$,
$$ u(t) = \frac1\pi \int_0^t \frac{G'(s)}{\sqrt{t - s}} \, ds \qquad \text{với hầu khắp } t \in (0, b^2) . $$
Thế $s = b^2 - p^2$ và $t = b^2 - r^2$. Khi đó $G'(s) \, ds = F'(p) \, dp$, và $p$ chạy từ $b$ xuống $r$. Đây là @eq:abeq-radial-inversion với hầu khắp $r \in (0, b)$. Với $r \ge b$, cả hai vế bằng 0.

Vế trái liên tục theo $r$. Với vế phải, đặt $p = \sqrt{r^2 + q^2}$, nên $\frac{dp}{\sqrt{p^2 - r^2}} = \frac{dq}{p}$. Vế phải là $-\frac1\pi \int_0^\infty \frac{F'(p)}{p} \, dq$ với $p = \sqrt{r^2 + q^2}$. Với $q < b$, hàm dưới dấu tích phân có độ lớn không vượt quá $2M \operatorname{arcosh} \frac bq$, và với $q \ge b$ hàm này bằng 0. Cận này khả tích và không phụ thuộc vào $r$. Với mỗi $q > 0$, hàm dưới dấu tích phân là một hàm liên tục của $r \ge 0$. Vậy vế phải liên tục với $r \ge 0$ (@thm:mct-parameter-continuity), và hai vế bằng nhau với mọi $r$, kể cả với $r = 0$.
:::

::: pitfall pit:abeq-far-lines (Tâm cần mọi đường thẳng)
Một đường thẳng ở khoảng cách $p$ không gặp các điểm có $|x| < p$. Tuy vậy, theo @eq:abeq-radial-inversion, giá trị $f(r)$ phụ thuộc vào mọi $F(p)$ với $p \ge r$. Các đường thẳng đi qua tâm không đủ để tìm $f(0)$, vì chúng còn mang theo tổng của mọi thứ ở phía ngoài. Các đường thẳng khác cho biết phải trừ đi bao nhiêu.
:::

Với hình tròn, $f = 1$ khi $r < 1$ và $f = 0$ khi $r > 1$, nên $f$ không thuộc $C^1$. Nhưng chứng minh cũng cho một kết quả đối với hàm này. Cho $f$ là một hàm Borel với $\int_0^b |f(r)| \, r \, dr < \infty$ và $f(r) = 0$ khi $r \ge b$. Giả sử $F$ liên tục tuyệt đối trên $[a, b]$ với mỗi $a > 0$, và $F(b) = 0$. Khi đó @eq:abeq-radial-inversion đúng với hầu khắp $r > 0$. Thật vậy, $u$ thuộc $L^1$ và thỏa mãn phương trình Abel, và $G$ liên tục tuyệt đối trên mỗi đoạn $[0, b^2 - a^2]$ với $G(0) = 0$. Vậy @cor:abeq-smooth-data áp dụng được ở đó.

::: example ex:abeq-radial-table (Bốn hàm)
*Hình tròn.* Đường thẳng ở khoảng cách $p < 1$ cắt hình tròn theo một dây cung có độ dài $F(p) = 2\sqrt{1 - p^2}$. Để kiểm tra phép nghịch đảo, đặt $w = p^2$:
$$ - \frac1\pi \int_r^1 \frac{F'(p) \, dp}{\sqrt{p^2 - r^2}} = \frac1\pi \int_r^1 \frac{2p \, dp}{\sqrt{(1 - p^2)(p^2 - r^2)}} = \frac1\pi \int_{r^2}^1 \frac{dw}{\sqrt{(1 - w)(w - r^2)}} = 1 . $$

*Lũy thừa.* Cho $f(r) = (1 - r^2)^m$ với $r \le 1$ và bằng 0 ở ngoài, với số nguyên $m \ge 0$. Với $c = \sqrt{1 - p^2}$, ta được
$$ F(p) = \int_{-c}^c (c^2 - t^2)^m \, dt = B \big( \tfrac12, m + 1 \big) \, (1 - p^2)^{m + \frac12} . $$ {#eq:abeq-radial-powers}
Với $m = 1, 2, 3$, thừa số là $\frac43, \frac{16}{15}, \frac{32}{35}$. Vậy hàm $1 - r^2$ có $F(p) = \frac43 (1 - p^2)^{3/2}$.

*Hàm Gauss.* Với $f(r) = e^{-\pi r^2}$, ta có $F(p) = e^{-\pi p^2} \int e^{-\pi t^2} \, dt = e^{-\pi p^2}$. Hàm này là biến đổi theo đường thẳng của chính nó. Hàm này không có giá compact, nhưng @eq:abeq-radial-inversion đúng với nó theo @exr:abeq-decay.

*Một cột khí.* Hàm của @fig:abeq-radial là $f = (1 - r^2)^2 (1 + 4r^2) = 5(1 - r^2)^2 - 4(1 - r^2)^3$. Giá trị lớn nhất của hàm này, khoảng $1.157$, không ở tâm mà ở $r = \frac{1}{\sqrt6}$. Theo @eq:abeq-radial-powers, $F(p) = \frac{16}{3} (1 - p^2)^{5/2} - \frac{128}{35} (1 - p^2)^{7/2}$.

| $p$ | 0 | 0.25 | 0.5 | 0.75 |
| --- | --- | --- | --- | --- |
| hình tròn | 2 | 1.9365 | 1.7321 | 1.3229 |
| $1 - r^2$ | 1.3333 | 1.2103 | 0.8660 | 0.3858 |
| $e^{-\pi r^2}$ | 1 | 0.8217 | 0.4559 | 0.1708 |
| cột khí | 1.6762 | 1.6209 | 1.2619 | 0.4727 |

Chỗ lõm của hàm cuối cùng ở tâm không thể nhìn thấy trong $F$, vì $F$ giảm từ 0 đến 1.
:::

## Một chương trình, và dữ kiện có sai số

Giả sử ta biết $F$ tại các khoảng cách $p_i = ih$ với $i = 0, \dots, n - 1$, trong đó $h = \frac bn$. Ta lấy $f$ là hằng số trên mỗi vành $jh \le r < (j + 1)h$. Đường thẳng ở khoảng cách $p_i$ không gặp các vành có $j < i$. Vậy vành ngoài cùng suy ra từ đường thẳng cuối cùng, vành kế tiếp suy ra từ đường thẳng ngay trước đó, và cứ thế cho đến tâm. Những người dùng phương pháp này gọi nó là bóc củ hành [@cormack1979].

::: algorithm alg:abeq-rings (Một hàm xuyên tâm từ ngoài vào tâm)
Đầu vào: `F[i]`, các tích phân trên những đường thẳng ở các khoảng cách $\frac{ib}{n}$ với $i = 0, \dots, n - 1$, và bán kính $b$ mà ở ngoài bán kính này $f$ bằng 0. Chương trình gọi bán kính này là `R`. Đầu ra: `f[j]`, giá trị trên vành nằm giữa $\frac{jb}{n}$ và $\frac{(j + 1)b}{n}$. Đường thẳng $i$ cắt hình tròn bán kính $jh$ theo một dây cung có độ dài $2h\sqrt{j^2 - i^2}$. Đó là hàm `Rings` của `examples/N24/abel`.

```go file=examples/N24/abel/abel.go region=rings
n := len(F)
h := R / float64(n)
chord := func(i, j int) float64 { // the part of the line i inside the radius jh
    return 2 * h * math.Sqrt(float64(j*j-i*i))
}
f := make([]float64, n)
for i := n - 1; i >= 0; i-- { // from the outer ring to the center
    rest := F[i]
    for j := i + 1; j < n; j++ {
        rest -= f[j] * (chord(i, j+1) - chord(i, j))
    }
    f[i] = rest / chord(i, i+1)
}
return f
```
:::

::: example ex:abeq-plasma (Một cột khí nhìn từ bên cạnh)
Các nhà vật lý tìm ánh sáng của một cột plasma theo cách này [@bockasten1961]. Ta lấy cột khí của @ex:abeq-radial-table và tính $F$ tại $n$ khoảng cách. Trong lần chạy thứ hai, ta cộng một sai số vào mỗi giá trị. Các sai số là những số giả ngẫu nhiên nằm giữa $-0.01 \, F(0)$ và $0.01 \, F(0)$. Chúng có được từ quy tắc $z \leftarrow 48271 z \bmod (2^{31} - 1)$ với giá trị đầu $z = 1$, và số $z$ cho sai số $\big( \frac{2z}{2^{31} - 1} - 1 \big) \cdot 0.01 \, F(0)$. Bảng cho thấy căn của sai số bình phương trung bình của $n$ giá trị của $f$, mỗi giá trị được so sánh với $f$ tại điểm giữa của vành tương ứng.

| $n$ | 10 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- |
| dữ kiện chính xác | 0.0242 | 0.0092 | 0.0034 | 0.0012 | 0.0004 | 0.0002 |
| dữ kiện có sai số | 0.0355 | 0.0430 | 0.0619 | 0.0909 | 0.1346 | 0.1994 |

Với dữ kiện chính xác, nhiều đường thẳng hơn thì tốt hơn. Với dữ kiện có sai số, nhiều đường thẳng hơn thì xấu hơn: số đường thẳng gấp bốn cho sai số khoảng gấp đôi. Đây là thừa số $n^{1/2}$ của @sec:abeq-loss. @fig:abeq-noise cho thấy trường hợp $n = 80$, khi đó sai số lớn nhất là $0.43$. Số đường thẳng tốt nhất trong bảng là số nhỏ nhất. Chương trình chia cho dây cung $2h\sqrt{2i + 1}$ của đường thẳng $i$ trong vành của chính nó, và dây cung này dài hơn ở các vành có bán kính lớn. Dây cung ngắn nhất ở gần tâm, nên các sai số lớn nhất nằm ở đó. @sec:hske-tikhonov tìm sự dung hòa tốt nhất trong trường hợp tổng quát.
:::

::: figure fig:abeq-noise {fig=n24-abeq-noise width=0.9}
Cột khí từ 80 đường thẳng. Đường cong là $f$, và các chấm là các giá trị của @alg:abeq-rings. (a) Dữ kiện chính xác. (b) Dữ kiện có sai số không vượt quá 1 phần trăm của $F(0)$.
:::

::: check chk:abeq-radial
1. Cho $f(r) = r^2$ với $r \le 1$ và bằng 0 ở ngoài. Tính $F(p)$ từ bảng các ví dụ, không tính tích phân.
2. Cho $f_a(r) = f(\frac ra)$ với $a > 0$. Biến đổi theo đường thẳng của $f_a$ là gì?
3. Bạn phải biết $F(p)$ với những $p$ nào, nếu bạn chỉ cần $f(r)$ với $r \ge \frac12$?
:::

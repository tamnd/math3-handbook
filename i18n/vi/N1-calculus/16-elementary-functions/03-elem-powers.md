---
title: Lũy thừa với số mũ thực
source: content/N1-calculus/16-elementary-functions/03-elem-powers.md
source_hash: "68b292f7"
translator: agent
reviewed_by: ""
---

$2^{\sqrt 2}$ là gì? Ở phổ thông, $2^n$, $2^{-n} = 1/2^n$ và $2^{p/q} = \sqrt[q]{2^p}$ đều có nghĩa, nhưng lũy thừa với số mũ vô tỉ thì không. Ta có thể lấy các số hữu tỉ $r_n \to \sqrt 2$ và hy vọng rằng $2^{r_n}$ hội tụ. Với $\exp$ và $\ln$, có một cách ngắn hơn. Với một số nguyên $n$, $2^n = (\exp \ln 2)^n = \exp(n \ln 2)$, và vế phải có nghĩa với mọi số mũ thực.

::: definition def:real-power (Lũy thừa với số mũ thực)
Cho $a > 0$ và $x \in \mathbb{R}$. **Lũy thừa với số mũ thực** $a^x$ là
$$ a^x = \exp(x \ln a) . $$ {#eq:elem-real-power}
:::

::: lean def:real-power
:::

Vậy $2^{\sqrt 2} = \exp(\sqrt 2 \cdot 0.693147\dots) = 2.665144\dots$. Định nghĩa này trùng với định nghĩa cũ ở những chỗ mà định nghĩa cũ áp dụng được. Với một số nguyên $n$, phần 4 của @prop:elem-exp-positive cho $\exp(n \ln a) = (\exp \ln a)^n = a^n$. Với một số hữu tỉ $p/q$ có $q \ge 1$, $(\exp(\tfrac pq \ln a))^q = \exp(p \ln a) = a^p$, nên $\exp(\tfrac pq \ln a)$ là căn bậc $q$ dương của $a^p$. Với $a = e$, $\ln e = 1$ cho $e^x = \exp x$, như ở Mục 1.

::: proposition prop:power-rules (Các tính chất của lũy thừa)
Cho $a, b > 0$ và $x, y \in \mathbb{R}$. Khi đó

1. $a^{x+y} = a^x a^y$ và $a^{-x} = 1/a^x$;
2. $\ln(a^x) = x \ln a$;
3. $(a^x)^y = a^{xy}$;
4. $(ab)^x = a^x b^x$.
:::

::: proof
1. $a^{x+y} = \exp(x \ln a + y \ln a) = \exp(x \ln a) \exp(y \ln a)$ theo @thm:exp-add. Khi đó $a^x a^{-x} = a^0 = 1$.
2. $\ln(a^x) = \ln \exp(x \ln a) = x \ln a$ theo @eq:elem-log-inverse.
3. $(a^x)^y = \exp(y \ln(a^x)) = \exp(y x \ln a) = a^{xy}$, theo phần 2.
4. $(ab)^x = \exp(x \ln a + x \ln b) = a^x b^x$, theo @prop:log-rules và @thm:exp-add.
:::

::: lean prop:power-rules
:::

@fig:elem-power-family cho thấy đồ thị của $a^x$ với năm cơ số. Mỗi đồ thị đều đi qua $(0, 1)$. Với $a > 1$, $\ln a > 0$ và $a^x$ tăng ngặt; với $0 < a < 1$, $\ln a < 0$ và $a^x$ giảm ngặt; với $a = 1$, nó là hằng số 1. Vì $(1/a)^x = a^{-x}$, đồ thị của $2^x$ và $(\tfrac12)^x$ đối xứng với nhau qua trục $y$.

::: figure fig:elem-power-family {fig=n1-power-family width=0.8}
Các hàm $a^x = \exp(x \ln a)$ với $a = \tfrac12, 1, 2, e, 10$, trong đó $e^x$ được tô màu. Tất cả đều đi qua $(0, 1)$. Bên phải trục $y$, cơ số càng lớn thì đường cong càng dốc; bên trái trục $y$, cơ số càng lớn thì đường cong càng thấp.
:::

Đạo hàm suy ra từ quy tắc dây chuyền. Với $a > 0$ cố định,
$$ (a^x)' = (\exp(x \ln a))' = \ln a \cdot a^x . $$ {#eq:elem-power-derivative}
Vậy $e$ là cơ số duy nhất mà đạo hàm của $a^x$ bằng chính $a^x$; với $a = 2$, thừa số là $\ln 2 = 0.693$, và với $a = 10$, nó là $\ln 10 = 2.303$. Với một số mũ cố định $r$ và $x > 0$,
$$ (x^r)' = (\exp(r \ln x))' = \exp(r \ln x) \cdot \frac{r}{x} = r x^{r-1} . $$ {#eq:elem-xr-derivative}
Điều này mở rộng @prop:power-rule từ số mũ nguyên sang mọi số mũ thực $r$. Chẳng hạn $(\sqrt x)' = (x^{1/2})' = \tfrac12 x^{-1/2}$, và $(x^{\sqrt 2})' = \sqrt 2 \, x^{\sqrt 2 - 1}$.

Với $a > 0$ và $a \ne 1$, hàm $a^x$ đơn điệu ngặt với ảnh $(0, \infty)$, và hàm ngược của nó là lôgarit cơ số $a$. Vì $a^x = y$ nghĩa là $x \ln a = \ln y$,
$$ \log_a y = \frac{\ln y}{\ln a} . $$
Chẳng hạn $\log_2 10 = 2.302585/0.693147 = 3.321928$, nên $2^{3.321928} = 10$.

::: pitfall pit:elem-negative-base
Ở đây $a^x$ chỉ được định nghĩa với $a > 0$. Với cơ số âm, các quy tắc không còn đúng. Căn bậc ba thực của $-8$ là $-2$, nhưng phần 3 của @prop:power-rules sẽ cho $(-8)^{1/3} = (-8)^{2/6} = ((-8)^2)^{1/6} = 64^{1/6} = 2$. Với cơ số âm, hãy viết rõ căn mà bạn muốn nói, như $\sqrt[3]{-8}$, và đừng dùng các tính chất của lũy thừa.
:::

## Tính hàm mũ

Máy tính tìm $\exp x$ như thế nào? Chuỗi hội tụ với mọi $x$, nhưng khi $|x|$ lớn nó cần nhiều số hạng, và khi $x$ âm các số hạng triệt tiêu lẫn nhau. Khi cộng trực tiếp bằng `float64`, chuỗi với $x = -20$ cho $6.14756 \times 10^{-9}$; các phép kiểm thử của ví dụ dưới đây kiểm tra điều này. Giá trị đúng là $\exp(-20) = 2.06115 \times 10^{-9}$. Số hạng lớn nhất của chuỗi là $20^{20}/20! \approx 4.3 \times 10^7$, và một số `float64` giữ được khoảng 16 chữ số, nên mỗi số hạng lớn mang một sai số cỡ $4.3 \times 10^7 \times 10^{-16} \approx 5 \times 10^{-9}$. Sai số này lớn hơn cả đáp số.

Cách chữa là phép rút gọn đối số. Viết $x = k \ln 2 + r$ với $k$ nguyên và $|r| \le \tfrac12 \ln 2 = 0.3466$. Khi đó
$$ \exp x = \exp(k \ln 2) \exp r = 2^k \exp r . $$
Phép nhân với $2^k$ là chính xác trong hệ dấu phẩy động nhị phân, và chuỗi của $\exp r$ có các số hạng nhỏ, cùng dấu khi $r > 0$ và giảm nhanh.

::: algorithm alg:exp-series (Tính exp bằng rút gọn đối số và chuỗi)
1. đầu vào: một số thực $x$
2. đặt $k$ = số nguyên gần $x / \ln 2$ nhất, và $r = x - k \ln 2$, sao cho $|r| \le \tfrac12 \ln 2$
3. tính các số hạng $t_0 = 1$, $t_n = t_{n-1} \cdot r/n$ cho đến khi $|t_n| < 2^{-60}$
4. cộng các số hạng từ số hạng cuối về số hạng đầu, và gọi tổng là $s$
5. trả về $2^k s$
:::

::: lean alg:exp-series
:::

Tổng các số hạng bị bỏ đi nhỏ hơn $|t_n| < 2^{-60}$, vì mỗi số hạng không vượt quá $\tfrac12$ số hạng đứng trước: thừa số là $|r|/(j + 1) < \tfrac12$. Lượng này nhỏ hơn một đơn vị ở chữ số cuối của $s$, mà $s$ ít nhất là $0.7$. Với $|r| \le 0.3466$, bước 3 dừng sau không quá 16 số hạng. Bước $r = x - k \ln 2$ cần cẩn thận: $\ln 2$ được lưu thành tổng của hai số `float64`, `ln2Hi + ln2Lo`, trong đó `ln2Hi` chỉ có 32 bit có nghĩa, để `k*ln2Hi` là chính xác. Các số hạng được cộng từ nhỏ nhất đến lớn nhất, cách này mất ít độ chính xác do làm tròn hơn thứ tự ngược lại.

```go file=examples/N1/elementary/elementary.go region=exp
k := math.Round(x / math.Ln2) // x = k ln 2 + r with |r| <= (ln 2)/2
r := (x - k*ln2Hi) - k*ln2Lo
s, _ := ExpSeries(r)
return math.Ldexp(s, int(k)) // s * 2^k
```

Các phép kiểm thử của ví dụ so sánh `Exp` với hàm `math.Exp` của thư viện Go tại 140001 điểm của $[-700, 700]$; độ lệch lớn nhất là 2 đơn vị ở chữ số cuối. Một vài giá trị, từ một lần chạy trên một máy chủ Linux với Go 1.26:

| $x$ | $k$ | $r$ | số hạng | `Exp(x)` | số đơn vị lệch so với `math.Exp` |
| ------ | ------ | ---------- | ------ | -------------------------------- | -------------- |
| $-20$ | $-29$ | $0.101268$ | 12 | $2.0611536224385579 \times 10^{-9}$ | 0 |
| $-1$ | $-1$ | $-0.306853$ | 15 | $0.36787944117144233$ | 0 |
| $1$ | $1$ | $0.306853$ | 15 | $2.7182818284590455$ | 1 |
| $10$ | $14$ | $0.295939$ | 15 | $22026.465794806718$ | 0 |
| $100$ | $144$ | $0.186806$ | 14 | $2.6881171418161356 \times 10^{43}$ | 0 |

Hàm `Log` của cùng ví dụ tính $\ln x$ theo cùng tinh thần. Nó viết $x = 2^k m$ với $m$ trong $[1/\sqrt 2, \sqrt 2)$, để $\ln x = k \ln 2 + \ln m$, và tính $\ln m$ bằng một chuỗi của @exr:elem-ln2-series. Sai số lớn nhất của nó trên $[e^{-600}, e^{600}]$ là 2 đơn vị ở chữ số cuối.

::: check chk:elem-powers
1. Tính $\log_2 1024$, $\log_{10} 0.001$ và $\log_3 2$ đến bốn chữ số thập phân.
2. Tìm đạo hàm của $x^x = \exp(x \ln x)$ với $x > 0$.
3. Với $x = 5$, tìm $k$ và $r$ của @alg:exp-series.
:::

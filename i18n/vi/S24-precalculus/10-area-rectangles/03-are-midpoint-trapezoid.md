---
title: "Những tổng tốt hơn: điểm giữa và hình thang"
source: content/S24-precalculus/10-area-rectangles/03-are-midpoint-trapezoid.md
source_hash: "4f31bfd3"
translator: agent
reviewed_by: ""
---

Tổng trái và tổng phải có sai số cỡ $\frac1n$. Để có ba chữ số thập phân đúng, chúng cần khoảng một nghìn dải. Hai thay đổi nhỏ cho kết quả tốt hơn nhiều. Lấy chiều cao của mỗi hình chữ nhật tại điểm giữa của dải, hoặc thay mỗi hình chữ nhật bằng một hình thang nằm dưới một dây cung.

## Hai tổng mới

Giữ ký hiệu của @sec:are-rectangles: $n$ dải có độ rộng $\Delta x = \frac{b - a}{n}$ và các điểm $x_k = a + k\,\Delta x$. Điểm giữa của mảnh thứ $k$, $[x_{k-1}, x_k]$, là $m_k = \frac{x_{k-1} + x_k}{2}$.

::: definition def:are-better-sums (Tổng điểm giữa và tổng hình thang)
**Tổng điểm giữa** của $f$ trên $[a, b]$ với $n$ dải là
$$ M_n = \Delta x \big(f(m_1) + f(m_2) + \dots + f(m_n)\big) = \Delta x \sum_{k=1}^{n} f(m_k). $$
**Tổng hình thang** thay mỗi dải bằng hình thang nằm dưới dây cung từ $(x_{k-1}, f(x_{k-1}))$ đến $(x_k, f(x_k))$:
$$ T_n = \sum_{k=1}^{n} \frac{f(x_{k-1}) + f(x_k)}{2}\,\Delta x. $$
:::

@fig:are-midpoint thể hiện tổng điểm giữa, và @fig:are-trapezoid thể hiện tổng hình thang. Trong tổng điểm giữa, phần nhô ra ở một bên điểm giữa gần như lấp đầy chỗ hụt ở bên kia. Trong tổng hình thang, các dây cung ôm sát đường cong hơn nhiều so với các cạnh trên phẳng của hình chữ nhật.

::: figure fig:are-midpoint {fig=s24-are-midpoint width=0.42}
Tổng điểm giữa của $x^2$ trên $[0, 1]$ với bốn dải. Chiều cao của mỗi hình chữ nhật là độ cao của đường cong tại chấm ở giữa dải. Bên trái mỗi chấm, hình chữ nhật nhô lên trên đường cong, và bên phải nó để lại một chỗ hụt.
:::

::: figure fig:are-trapezoid {fig=s24-are-trapezoid width=0.42}
Tổng hình thang của $x^2$ trên $[0, 1]$ với bốn dải. Các dây cung nối các điểm của đường cong tại $0, \frac14, \frac12, \frac34, 1$, và miền dưới các dây cung được cắt thành bốn hình thang.
:::

Diện tích của một hình thang là trung bình cộng của hai cạnh song song nhân với độ rộng, và điều đó cho các số hạng của $T_n$. Mỗi giá trị đầu mút $f(x_k)$ với $0 < k < n$ thuộc về hai hình thang kề nhau, còn $f(a)$ và $f(b)$ mỗi giá trị chỉ thuộc về một hình thang. Gom các số hạng lại,
$$ T_n = \Delta x\left(\tfrac12 f(x_0) + f(x_1) + f(x_2) + \dots + f(x_{n-1}) + \tfrac12 f(x_n)\right) = \frac{L_n + R_n}{2}. $$
Dạng cuối nói rằng tổng hình thang là trung bình cộng của tổng trái và tổng phải. Khi đã có $L_n$ và $R_n$, ta có $T_n$ mà không tốn công.

::: pitfall pit:are-trapezoid-ends (Hai đầu chỉ tính một nửa)
Trong tổng hình thang, hai giá trị đầu mút $f(a)$ và $f(b)$ có trọng số $\frac12$, còn mọi giá trị khác có trọng số 1. Nếu cả hai đầu cũng lấy trọng số 1 thì tổng lớn quá $\frac{f(a) + f(b)}{2}\,\Delta x$. Ngoài ra, $M_n$ không phải là trung bình cộng của $L_n$ và $R_n$: nó dùng các giá trị tại các điểm giữa, mà không tổng nào trong hai tổng kia dùng.
:::

::: example ex:are-four-sums (Cả bốn tổng của parabol)
Với $x^2$ trên $[0, 1]$ và $n = 4$, các điểm giữa là $\frac18, \frac38, \frac58, \frac78$, nên
$$ M_4 = \frac14 \cdot \frac{1 + 9 + 25 + 49}{64} = \frac{84}{256} = \frac{21}{64} = 0.328\,125, \qquad T_4 = \frac{L_4 + R_4}{2} = \frac{22}{64} = 0.343\,75. $$
Diện tích là $\frac13 = 0.333\,33\ldots$. Sai số là $0.115$ với $L_4$, $0.135$ với $R_4$, $0.0104$ với $T_4$ và $0.0052$ với $M_4$. Các tổng mới dùng bốn giá trị của hàm số, như các tổng cũ, và chúng chính xác hơn mười lần.
:::

## Sai số chính xác với parabol

Với $x^2$ trên $[0, 1]$, ta tính được cả hai tổng mới với mọi $n$, và thấy sai số co lại ra sao.

::: proposition prop:are-parabola-errors (Sai số với parabol)
Với $f(x) = x^2$ trên $[0, 1]$ và với mọi $n$,
$$ T_n = \frac13 + \frac{1}{6n^2} \qquad \text{và} \qquad M_n = \frac13 - \frac{1}{12n^2}. $$
:::

::: proof
Từ chứng minh của @thm:are-powers với $b = 1$, $L_n = \frac{(n - 1)(2n - 1)}{6n^2}$ và $R_n = \frac{(n + 1)(2n + 1)}{6n^2}$. Vậy
$$ T_n = \frac{L_n + R_n}{2} = \frac{(2n^2 - 3n + 1) + (2n^2 + 3n + 1)}{12n^2} = \frac{4n^2 + 2}{12n^2} = \frac13 + \frac{1}{6n^2}. $$
Các điểm giữa là $m_k = \frac{2k - 1}{2n}$, nên $M_n = \frac{1}{n} \sum_{k=1}^{n} \frac{(2k - 1)^2}{4n^2}$. Tổng bình phương của $n$ số lẻ đầu tiên bằng tổng mọi bình phương đến $(2n)^2$ trừ đi các bình phương chẵn $4 \cdot 1^2, 4 \cdot 2^2, \dots, 4n^2$. Theo @thm:sqc-squares,
$$ \sum_{k=1}^{n} (2k - 1)^2 = \frac{2n(2n + 1)(4n + 1)}{6} - 4 \cdot \frac{n(n + 1)(2n + 1)}{6} = \frac{2n(2n + 1)(2n - 1)}{6} = \frac{4n^3 - n}{3}. $$
Vậy $M_n = \frac{4n^3 - n}{12n^3} = \frac13 - \frac{1}{12n^2}$.
:::

Sai số của các tổng mới co lại như $\frac{1}{n^2}$, chứ không như $\frac1n$. Gấp đôi số dải thì sai số giảm còn một phần tư. Gấp mười lần thì sai số giảm một trăm lần. Để sai số dưới $0.001$, tổng hình thang cần $\frac{1}{6n^2} < 0.001$, nên $n \ge 13$, còn tổng điểm giữa cần $n \ge 10$. Tổng trái có sai số $\frac{1}{2n} - \frac{1}{6n^2}$, nên nó cần $n \ge 500$.

Các công thức còn cho thêm. Sai số hình thang gấp đôi sai số điểm giữa, với dấu ngược lại. Vậy tổ hợp $\frac{2M_n + T_n}{3}$ có sai số $\frac{2}{3}\left(-\frac{1}{12n^2}\right) + \frac13 \cdot \frac{1}{6n^2} = 0$: nó cho đúng $\frac13$, với mọi $n$. Tổ hợp này được gọi là *công thức Simpson*, và @exr:are-simpson chỉ ra rằng nó chính xác với mọi đa thức bậc ba.

## Đường thẳng và đường cong uốn

Vì sao các tổng mới tốt đến vậy? Trên một đoạn đồ thị thẳng, chúng không có sai số nào cả.

::: proposition prop:are-lines (Không có sai số với một đường thẳng)
Cho $f(x) = px + q$, với $f \ge 0$ trên $[a, b]$. Khi đó $M_n = T_n = A$ với mọi $n$.
:::

::: proof
Dưới một đường thẳng, mỗi dải là một hình thang, nên diện tích của nó là số hạng $\frac{f(x_{k-1}) + f(x_k)}{2}\,\Delta x$ của $T_n$. Cộng lại ta được $T_n = A$. Với một đường thẳng, độ cao tại điểm giữa là trung bình cộng của các độ cao ở hai đầu: $f(m_k) = p \cdot \frac{x_{k-1} + x_k}{2} + q = \frac{f(x_{k-1}) + f(x_k)}{2}$. Vậy mỗi số hạng của $M_n$ bằng số hạng tương ứng của $T_n$, và $M_n = T_n$.
:::

Một đồ thị trơn trông gần như thẳng trên một đoạn ngắn, nên các tổng mới chỉ mắc một sai số nhỏ trên mỗi dải. Tổng trái và tổng phải mắc sai số ngay cả với một đường thẳng. Trên mỗi dải, sai số của chúng là một tam giác có đáy $\Delta x$ và chiều cao $f(x_k) - f(x_{k-1})$, và các chiều cao này cộng lại bằng $f(b) - f(a)$. Vậy tổng sai số vào khoảng $\frac12\big(f(b) - f(a)\big)\Delta x$, co lại như $\frac1n$. Sai số của $M_n$ và $T_n$ chỉ đến từ độ uốn của đồ thị, và chúng nhỏ hơn thêm một thừa số $\Delta x$.

Độ uốn cũng quyết định dấu. Đồ thị của $x^2$ và $\frac1x$ uốn lên trên, như một cái bát. Khi đó các dây cung nằm trên đồ thị, và $T_n$ quá lớn. Còn $M_n$ quá nhỏ: hình chữ nhật điểm giữa có cùng diện tích với hình thang nằm dưới đường thẳng tiếp xúc với đồ thị tại điểm giữa, và đường thẳng này nằm dưới một cái bát. Vậy với những đồ thị như thế, $M_n \le A \le T_n$. Với một đồ thị uốn xuống dưới, như $\sqrt x$, thứ tự đảo ngược lại.

::: example ex:are-ln-errors (Những tổng tốt hơn cho ln 2)
Với $\frac1x$ trên $[1, 2]$ và $n = 4$, sai số là $0.066$ với tổng trái, $0.0039$ với tổng hình thang và $0.0019$ với tổng điểm giữa. Với $n = 8$, chúng là $0.032$, $0.000\,98$ và $0.000\,49$. Sai số trái giảm một nửa, còn hai sai số kia giảm còn một phần tư. Tổng $M_{10} = 0.692\,835$ cho $\ln 2$ đúng đến ba chữ số thập phân, điều mà tổng trái chưa đạt được trước $n = 500$.
:::

@fig:are-errors vẽ ba sai số với $n = 1, \dots, 12$. Các tổng trái bò chậm xuống phía trục, còn hai tổng kia chạm tới trục chỉ sau vài bước.

::: figure fig:are-errors {fig=s24-are-errors width=0.8}
Sai số của tổng trái, tổng hình thang và tổng điểm giữa với diện tích $\ln 2$ dưới $\frac1x$ từ 1 đến 2, theo số dải $n$. Sai số trái co lại như $\frac{1}{4n}$, còn hai sai số kia như $\frac{1}{16n^2}$ và $\frac{1}{32n^2}$.
:::

::: check chk:are-midpoint-trapezoid
1. Tính $M_2$ và $T_2$ của $f(x) = x^3$ trên $[0, 2]$, và so sánh với diện tích 4.
2. Một bảng cho $f(0) = 3$, $f(1) = 5$, $f(2) = 6$, $f(3) = 6$, $f(4) = 4$. Tính $T_4$ trên $[0, 4]$.
3. Dùng @prop:are-parabola-errors để tìm $n$ nhỏ nhất sao cho $M_n$ của $x^2$ trên $[0, 1]$ cách $\frac13$ không quá $10^{-6}$.
4. Vì sao tổng điểm giữa của $f(x) = 2x + 1$ trên $[0, 5]$ với một dải đã là diện tích chính xác? Tính nó.
:::

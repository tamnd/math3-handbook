---
title: "Diện tích chính xác từ các tổng"
source: content/S24-precalculus/10-area-rectangles/02-are-sums.md
source_hash: "32ea1c4f"
translator: agent
reviewed_by: ""
---

Bảng của @sec:are-rectangles gợi ý rằng diện tích dưới $x^2$ từ 0 đến 1 là $\frac13$. Một bảng không chứng minh được điều đó, như Chương 8 đã cảnh báo. Nhưng các tổng $L_n$ và $R_n$ của $x^2$ có dạng đóng, nhờ tổng các bình phương của S20, và rồi các giới hạn của Chương 8 làm nốt phần việc.

## Diện tích dưới một lũy thừa

Tổng của $n$ số nguyên dương đầu tiên, của các bình phương và của các lập phương của chúng là, theo @prop:gau-first-n, @thm:sqc-squares và @thm:sqc-cubes,
$$ \sum_{k=1}^{n} k = \frac{n(n + 1)}{2}, \qquad \sum_{k=1}^{n} k^2 = \frac{n(n + 1)(2n + 1)}{6}, \qquad \sum_{k=1}^{n} k^3 = \left(\frac{n(n + 1)}{2}\right)^2. $$

::: theorem thm:are-powers (Diện tích dưới x, x bình phương và x lập phương)
Cho $b > 0$. Diện tích dưới $x$, $x^2$ và $x^3$ từ 0 đến $b$ là
$$ \frac{b^2}{2}, \qquad \frac{b^3}{3} \qquad \text{và} \qquad \frac{b^4}{4}. $$
:::

::: proof
Ta chứng minh trường hợp ở giữa. Cho $A$ là diện tích dưới $x^2$ từ 0 đến $b$. Với $n$ dải, $\Delta x = \frac{b}{n}$ và $x_k = \frac{kb}{n}$. Tổng phải là
$$ R_n = \frac{b}{n} \sum_{k=1}^{n} \frac{k^2 b^2}{n^2} = \frac{b^3}{n^3} \cdot \frac{n(n + 1)(2n + 1)}{6} = \frac{b^3}{6}\left(1 + \frac1n\right)\left(2 + \frac1n\right). $$
Tổng trái có các số hạng ứng với $k = 0, \dots, n - 1$. Số hạng đầu của nó là $f(0)\,\Delta x = 0$, nên nó là tổng phải bỏ đi số hạng cuối $\frac{b}{n} \cdot b^2$:
$$ L_n = R_n - \frac{b^3}{n} = \frac{b^3}{6}\left(1 - \frac1n\right)\left(2 - \frac1n\right). $$
Bước cuối là một phép tính ngắn: cả hai vế bằng $\frac{b^3}{6}\left(2 - \frac3n + \frac{1}{n^2}\right)$. Vì $\frac1n \to 0$, các quy tắc của @thm:sql-rules cho
$$ L_n \to \frac{b^3}{6} \cdot 1 \cdot 2 = \frac{b^3}{3} \qquad \text{và} \qquad R_n \to \frac{b^3}{3}. $$
Theo @prop:are-between, $L_n \le A \le R_n$ với mọi $n$. Dãy hằng $A, A, A, \dots$ bị kẹp giữa hai dãy có giới hạn $\frac{b^3}{3}$, nên theo @thm:sql-squeeze giới hạn của nó, tức là $A$, bằng $\frac{b^3}{3}$.

Với $x^3$, cũng các bước ấy cho $R_n = \frac{b^4}{n^4} \cdot \frac{n^2(n + 1)^2}{4} = \frac{b^4}{4}\left(1 + \frac1n\right)^2 \to \frac{b^4}{4}$, và $L_n = R_n - \frac{b^4}{n} \to \frac{b^4}{4}$. Với $x$, miền là một tam giác có đáy $b$ và chiều cao $b$, và các tổng cho cùng đáp số $\frac{b^2}{2}$ (@exr:are-line).
:::

Vậy diện tích phần tô đậm của @fig:are-opening đúng bằng $\frac13$: parabol chiếm một phần ba hình vuông đơn vị, và miền phía trên nó chiếm hai phần ba. Quy luật của định lý thì rõ: diện tích dưới $x^m$ từ 0 đến $b$ là $\frac{b^{m+1}}{m + 1}$ với $m = 1, 2, 3$. Nó đúng với mọi số tự nhiên $m$, và @exr:are-fourth chứng minh nó với $m = 4$.

Diện tích trên các đoạn khác suy ra từ quy tắc rằng diện tích các mảnh cộng lại được. Miền dưới $x^2$ từ 0 đến 2 gồm miền từ 0 đến 1 và miền từ 1 đến 2. Vậy diện tích từ 1 đến 2 là $\frac83 - \frac13 = \frac73$. Cũng như thế, với $0 \le a < b$,
$$ \text{diện tích dưới } x^2 \text{ từ } a \text{ đến } b \text{ là } \frac{b^3 - a^3}{3}. $$
Parabol đối xứng qua trục $y$, nên diện tích dưới $x^2$ từ $-1$ đến $0$ bằng diện tích từ 0 đến 1, tức là $\frac13$. Nhờ đó, công thức $\frac{b^3 - a^3}{3}$ đúng với mọi $a < b$, cả khi $a$ âm (@exr:are-negative).

## Hình viên phân parabol của Archimedes

Một đường thẳng cắt một parabol tại hai điểm thì cắt ra một *hình viên phân parabol*: miền nằm giữa dây cung và cung parabol. Archimedes tìm ra diện tích của nó bằng một lập luận dài với các tam giác. Với công thức tính diện tích dưới $x^2$, ta có được nó trong vài dòng.

::: proposition prop:are-archimedes (Định lý của Archimedes)
Cho $a < b$, và cho dây cung từ $(a, a^2)$ đến $(b, b^2)$ cắt ra một hình viên phân của parabol $y = x^2$. Khi đó hình viên phân có diện tích $\frac{(b - a)^3}{6}$. Tam giác có các đỉnh là hai đầu dây cung và điểm của parabol tại $m = \frac{a + b}{2}$ có diện tích $\frac{(b - a)^3}{8}$. Vậy hình viên phân bằng $\frac43$ tam giác.
:::

::: proof
Miền dưới dây cung từ $a$ đến $b$ là một hình thang có hai cạnh song song $a^2$ và $b^2$ và độ rộng $b - a$. Hình viên phân là hình thang này bỏ đi miền dưới parabol. Vậy diện tích của nó là
$$ \frac{(b - a)(a^2 + b^2)}{2} - \frac{b^3 - a^3}{3} = (b - a)\left(\frac{a^2 + b^2}{2} - \frac{a^2 + ab + b^2}{3}\right) = (b - a) \cdot \frac{a^2 - 2ab + b^2}{6} = \frac{(b - a)^3}{6}, $$
trong đó ta đã dùng $b^3 - a^3 = (b - a)(a^2 + ab + b^2)$. Với tam giác, đường thẳng đứng $x = m$ gặp dây cung ở độ cao $\frac{a^2 + b^2}{2}$, trung bình cộng của hai độ cao ở hai đầu, và gặp parabol ở độ cao $m^2 = \frac{(a + b)^2}{4}$. Đoạn thẳng đứng giữa hai điểm đó có độ dài
$$ \frac{a^2 + b^2}{2} - \frac{(a + b)^2}{4} = \frac{2a^2 + 2b^2 - a^2 - 2ab - b^2}{4} = \frac{(b - a)^2}{4}. $$
Nó cắt tam giác thành hai tam giác có chung cạnh này. Chiều cao của chúng, đo theo phương ngang, là $m - a$ và $b - m$, cộng lại bằng $b - a$. Vậy tam giác có diện tích $\frac12 \cdot \frac{(b - a)^2}{4} \cdot (b - a) = \frac{(b - a)^3}{8}$. Cuối cùng $\frac{(b - a)^3}{6} = \frac43 \cdot \frac{(b - a)^3}{8}$.
:::

@fig:are-parabola thể hiện trường hợp $a = -1$ và $b = 2$. Hình thang dưới dây cung có diện tích $\frac{3(1 + 4)}{2} = \frac{15}{2}$, miền dưới parabol có diện tích $\frac{8 - (-1)}{3} = 3$, và hình viên phân có diện tích $\frac{15}{2} - 3 = \frac92 = \frac{3^3}{6}$. Diện tích của hình viên phân chỉ phụ thuộc vào độ rộng $b - a$ và không gì khác. Một dây cung có độ rộng 3 cắt ra diện tích $\frac92$ dù nó nằm ở đâu trên parabol.

::: figure fig:are-parabola {fig=s24-are-parabola width=0.45}
Hình viên phân parabol được dây cung từ $(-1, 1)$ đến $(2, 4)$ cắt ra từ $y = x^2$. Tam giác nét đứt có đỉnh thứ ba trên parabol tại $x = \frac12$. Hình viên phân có diện tích $\frac92$, tam giác có diện tích $\frac{27}{8}$, và $\frac92 = \frac43 \cdot \frac{27}{8}$.
:::

## Diện tích dưới 1/x

Các tổng lũy thừa đã cho những công thức chính xác. Với $f(x) = \frac1x$ trên $[1, 2]$ thì không có công thức như thế cho $\sum \frac{1}{1 + k/n}$, nhưng các tổng vẫn ghim chặt được diện tích. Hàm số nghịch biến, nên theo @prop:are-between, $R_n \le A \le L_n$, và theo cùng lập luận như @prop:are-gap, khoảng cách là $\frac{(1 - \frac12) \cdot 1}{n} = \frac{1}{2n}$. @fig:are-one-over-x thể hiện các tổng với $n = 5$.

::: figure fig:are-one-over-x {fig=s24-are-one-over-x width=0.5}
Miền dưới $y = \frac1x$ từ 1 đến 2 với năm dải. Các hình chữ nhật tô đậm tạo thành tổng phải $R_5 = 0.6456$, và các hình chỉ vẽ viền tạo thành tổng trái $L_5 = 0.7456$.
:::

Một bảng tính cho thêm:

| $n$ | $R_n$ | $L_n$ |
|---:|---:|---:|
| 5 | 0.645\,635 | 0.745\,635 |
| 10 | 0.668\,771 | 0.718\,771 |
| 100 | 0.690\,653 | 0.695\,653 |
| 1000 | 0.692\,897 | 0.693\,397 |

Vậy diện tích nằm giữa $0.6928$ và $0.6934$. Máy tính cho $\ln 2 = 0.693\,147\ldots$, lôgarit tự nhiên của S18. Đây không phải là ngẫu nhiên.

::: proposition prop:are-stretch (Kéo giãn miền dưới 1/x)
Cho $c > 0$ và $t > 1$. Diện tích dưới $\frac1x$ từ $c$ đến $ct$ bằng diện tích dưới $\frac1x$ từ 1 đến $t$.
:::

::: proof
Lấy tổng phải của cả hai miền với $n$ dải. Với miền từ 1 đến $t$, độ rộng là $\Delta x = \frac{t - 1}{n}$ và các điểm là $x_k = 1 + k\,\Delta x$. Với miền từ $c$ đến $ct$, độ rộng là $c\,\Delta x$ và các điểm là $c x_k$. Hình chữ nhật thứ $k$ của tổng thứ hai có diện tích
$$ \frac{1}{c x_k} \cdot c\,\Delta x = \frac{1}{x_k}\,\Delta x, $$
bằng diện tích hình chữ nhật thứ $k$ của tổng thứ nhất. Vậy hai tổng phải bằng nhau với mọi $n$, và hai tổng trái cũng thế. Cả hai diện tích nằm giữa cùng hai số, có khoảng cách $\frac{(1 - 1/t)(t - 1)}{n}$ dần tới 0. Vậy hai diện tích bằng nhau.
:::

Phép kéo giãn thấy rõ trên hình: nhân mọi độ rộng với $c$ và mọi độ cao với $\frac1c$, thì không diện tích nào thay đổi. Bây giờ viết $F(t)$ cho diện tích dưới $\frac1x$ từ 1 đến $t$. Miền từ 1 đến $st$ gồm miền từ 1 đến $s$ và miền từ $s$ đến $st$, và theo @prop:are-stretch miền thứ hai có diện tích $F(t)$. Vậy
$$ F(st) = F(s) + F(t). $$
Đây chính là quy tắc @thm:logl-product của lôgarit cho một tích. Chẳng hạn $F(4) = 2F(2) = 1.386$, và quả thật $\ln 4 = 1.386\,29\ldots$. Trong N1 ta chứng minh rằng $F(t) = \ln t$ với mọi $t > 1$: diện tích dưới $\frac1x$ từ 1 đến $e$ đúng bằng 1. Ở đây ta chấp nhận nó dựa trên bằng chứng của các bảng, và ta dùng nó trong @sec:are-area-function.

::: check chk:are-sums
1. Tìm diện tích dưới $x^2$ từ 0 đến 3, và từ 2 đến 3.
2. Tìm diện tích dưới $x^3$ từ 1 đến 2.
3. Tìm diện tích của hình viên phân được đường thẳng $y = 2x + 3$ cắt ra từ $y = x^2$. (Trước hết tìm chỗ đường thẳng gặp parabol.)
4. Dùng @prop:are-stretch để chứng tỏ rằng diện tích dưới $\frac1x$ từ 3 đến 6 bằng diện tích từ 1 đến 2.
:::

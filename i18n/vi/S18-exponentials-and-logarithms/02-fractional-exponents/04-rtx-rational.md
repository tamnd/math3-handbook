---
title: "Số mũ hữu tỉ"
source: content/S18-exponentials-and-logarithms/02-fractional-exponents/04-rtx-rational.md
source_hash: "4d2f844e"
translator: agent
reviewed_by: ""
---

Ta đã biết $a^{1/n}$. Vậy $8^{2/3}$ nên bằng bao nhiêu? Số mũ $\frac{2}{3}$ là $2 \cdot \frac{1}{3}$, nên quy tắc $\left(a^m\right)^n = a^{mn}$ gợi ý $8^{2/3} = \left(8^{1/3}\right)^2 = 2^2 = 4$. Nó cũng gợi ý $8^{2/3} = \left(8^2\right)^{1/3} = \sqrt[3]{64} = 4$. Cả hai cách đều cho 4, và @prop:rtx-power-root của Mục 2 nói rằng chúng luôn bằng nhau.

## Định nghĩa

::: definition def:rtx-rational-exponent (Số mũ hữu tỉ)
Cho $a > 0$. Cho $m$ là một số nguyên và $n \ge 1$ là một số tự nhiên. Lũy thừa của $a$ với **số mũ hữu tỉ** $\frac{m}{n}$ là

$$a^{m/n} = \left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}.$$
:::

Với $n = 1$, đây là lũy thừa $a^m$ của S15, và với $m = 1$, nó là $a^{1/n}$ của Mục 3. Hai dạng trong định nghĩa bằng nhau theo @prop:rtx-power-root. Mọi lũy thừa $a^{m/n}$ đều dương.

::: example ex:rtx-compute
Tính (a) $8^{2/3}$, (b) $27^{-4/3}$, (c) $\left(\frac{1}{16}\right)^{3/4}$ và (d) $32^{0.4}$.

(a) $8^{2/3} = \left(\sqrt[3]{8}\right)^2 = 2^2 = 4$.

(b) $27^{-4/3} = \left(\sqrt[3]{27}\right)^{-4} = 3^{-4} = \frac{1}{81}$.

(c) $\left(\frac{1}{16}\right)^{3/4} = \left(\frac{1}{2}\right)^3 = \frac{1}{8}$.

(d) $0.4 = \frac{2}{5}$, nên $32^{0.4} = \left(\sqrt[5]{32}\right)^2 = 2^2 = 4$.
:::

## Một phân số, nhiều cách viết

Phân số $\frac{2}{3}$ cũng là $\frac{4}{6}$ và $\frac{-6}{-9}$. Một định nghĩa dùng $m$ và $n$ phải cho cùng một lũy thừa với mọi cách viết của phân số. Nếu không, $8^{2/3}$ sẽ có hai giá trị.

::: proposition prop:rtx-well-defined (Lũy thừa không phụ thuộc vào cách viết phân số)
Cho $a > 0$. Nếu $\frac{m}{n} = \frac{p}{q}$, với các số tự nhiên $n, q \ge 1$, thì $a^{m/n} = a^{p/q}$.
:::

::: proof
Đặt $x = a^{m/n}$ và $y = a^{p/q}$. Theo định nghĩa, $x > 0$ và $x^n = a^m$, và cũng như vậy $y > 0$ và $y^q = a^p$. Khi đó $x^{nq} = \left(x^n\right)^q = a^{mq}$ và $y^{nq} = \left(y^q\right)^n = a^{pn}$. Từ $\frac{m}{n} = \frac{p}{q}$ ta được $mq = pn$. Vậy $x^{nq} = y^{nq}$, và $x$ và $y$ đều dương. Theo @prop:rtx-power-order, $x = y$.
:::

## Các quy tắc cho số mũ hữu tỉ

::: theorem thm:rtx-laws (Các quy tắc về số mũ cho số mũ hữu tỉ)
Cho $a > 0$ và $b > 0$, và cho $r$ và $s$ là các số hữu tỉ. Khi đó

1. $a^r \cdot a^s = a^{r+s}$;
2. $\dfrac{a^r}{a^s} = a^{r-s}$;
3. $\left(a^r\right)^s = a^{rs}$;
4. $(ab)^r = a^r b^r$;
5. $\left(\dfrac{a}{b}\right)^r = \dfrac{a^r}{b^r}$.
:::

::: proof
Ý tưởng là viết mọi lũy thừa thành một lũy thừa với số mũ nguyên của một căn, rồi dùng các quy tắc cho số mũ nguyên (@thm:exp-laws-integers).

1 và 2. Viết $r = \frac{m}{n}$ và $s = \frac{p}{n}$ với cùng một mẫu số $n$, và đặt $u = \sqrt[n]{a}$. Theo định nghĩa, $a^r = u^m$ và $a^s = u^p$. Vậy $a^r a^s = u^{m+p} = a^{(m+p)/n} = a^{r+s}$, và $\frac{a^r}{a^s} = u^{m-p} = a^{r-s}$.

3. Viết $r = \frac{m}{n}$ và $s = \frac{p}{q}$, và đặt $u = \sqrt[nq]{a}$, nên $u^{nq} = a$. Khi đó $a^r = a^{mq/(nq)} = u^{mq}$ theo @prop:rtx-well-defined. Đặt $v = \left(a^r\right)^{1/q}$. Nó dương và $v^q = a^r = u^{mq} = \left(u^m\right)^q$, nên $v = u^m$ theo @prop:rtx-power-order. Vậy $\left(a^r\right)^s = v^p = u^{mp} = a^{mp/(nq)} = a^{rs}$.

4. Viết $r = \frac{m}{n}$. Theo @prop:rtx-product, $\sqrt[n]{ab} = \sqrt[n]{a} \cdot \sqrt[n]{b}$. Nâng cả hai vế lên lũy thừa $m$, và dùng $(uv)^m = u^m v^m$.

5. Chứng minh tương tự, với @prop:rtx-quotient.
:::

Vậy mọi quy tắc của S15 vẫn đúng. Ta dùng chúng để rút gọn các biểu thức có căn.

::: example ex:rtx-laws
Rút gọn, với $x > 0$: (a) $\sqrt{x} \cdot \sqrt[3]{x}$, (b) $\dfrac{x^{3/4}}{x^{1/4}}$, (c) $\left(x^{2/3}\right)^{9}$ và (d) $\sqrt[3]{x\sqrt{x}}$.

(a) $x^{1/2} \cdot x^{1/3} = x^{1/2 + 1/3} = x^{5/6} = \sqrt[6]{x^5}$.

(b) $x^{3/4 - 1/4} = x^{1/2} = \sqrt{x}$.

(c) $x^{(2/3) \cdot 9} = x^6$.

(d) $x\sqrt{x} = x^{1} \cdot x^{1/2} = x^{3/2}$, nên $\sqrt[3]{x\sqrt{x}} = \left(x^{3/2}\right)^{1/3} = x^{1/2} = \sqrt{x}$.
:::

## Khổ giấy

Một tờ giấy A4 có kích thước khoảng 210 mm nhân 297 mm. Các khổ A0, A1, A2 và các khổ tiếp theo tuân theo hai quy tắc. Khổ A0 có diện tích $1 \text{ m}^2$. Cắt một tờ giấy thành hai nửa bằng nhau, bằng một đường cắt qua trung điểm của cạnh dài, thì được khổ tiếp theo, và hai nửa có cùng hình dạng với tờ giấy. @fig:rtx-paper cho thấy các đường cắt.

::: figure fig:rtx-paper {fig=s18-rtx-paper width=0.75}
Một tờ A0 được cắt thành A1, A2, A3, A4 và A5. Mỗi đường cắt chia đôi diện tích và giữ nguyên hình dạng: cạnh dài bằng $\sqrt{2}$ lần cạnh ngắn.
:::

::: example ex:rtx-paper
Tìm các cạnh của khổ A0 và của khổ A4.

Gọi các cạnh của một tờ giấy là $x$ và $y$, với $y > x$. Nửa tờ giấy có các cạnh $\frac{y}{2}$ và $x$, và cùng hình dạng có nghĩa là $\frac{y}{x} = \frac{x}{y/2}$. Vậy $y^2 = 2x^2$ và $y = 2^{1/2} x$. Với khổ A0, $xy = 2^{1/2}x^2 = 1$, nên $x^2 = 2^{-1/2}$ và

$$x = 2^{-1/4} \approx 0.841 \text{ m}, \qquad y = 2^{1/2} \cdot 2^{-1/4} = 2^{1/4} \approx 1.189 \text{ m}.$$

Khổ A4 có được sau 4 lần cắt, và hai lần cắt chia đôi mỗi cạnh. Vậy khổ A4 có các cạnh $2^{-1/4} \cdot 2^{-2} = 2^{-9/4} \approx 0.210$ m và $2^{1/4} \cdot 2^{-2} = 2^{-7/4} \approx 0.297$ m, chính là 210 mm nhân 297 mm của tờ giấy.
:::

## Vì sao cơ số phải dương

::: pitfall pit:rtx-negative-base ($(-8)^{1/3}$ bằng bao nhiêu?)
Rất dễ muốn viết $(-8)^{1/3} = \sqrt[3]{-8} = -2$. Nhưng $\frac{1}{3} = \frac{2}{6}$, và định nghĩa với $\frac{2}{6}$ sẽ cho $(-8)^{2/6} = \sqrt[6]{(-8)^2} = \sqrt[6]{64} = 2$. Một lũy thừa không thể có hai giá trị $-2$ và 2. Với một cơ số âm, @prop:rtx-well-defined không còn đúng, và các quy tắc cũng vậy: $\left((-8)^2\right)^{1/2} = 8$, chứ không phải $-8$. Vì thế cuốn sách chỉ dùng số mũ hữu tỉ cho một cơ số dương. Với căn bậc ba của một số âm, hãy viết $\sqrt[3]{-8}$ với dấu căn.
:::

@fig:rtx-negative-base cho thấy hai con đường từ $-8$ kết thúc ở hai số khác nhau.

::: figure fig:rtx-negative-base {fig=s18-rtx-negative-base width=0.9}
Hai con đường từ $-8$. Ở trên, căn bậc ba cho $-2$. Ở dưới, bình phương cho 64 và căn bậc sáu cho 2. Các số mũ $\frac{1}{3}$ và $\frac{2}{6}$ bằng nhau, nhưng hai con đường kết thúc ở hai số khác nhau.
:::

Nhiều máy tính cầm tay báo lỗi với $(-8)^{1/3}$, và một số máy cho một số phức, loại số mà bạn sẽ gặp trong S23. Cả hai câu trả lời đều tôn trọng quy tắc của mục này.

## Các điểm trên một đường cong

Với cơ số 2, bây giờ ta biết $2^x$ tại mọi $x$ hữu tỉ. @fig:rtx-points cho thấy các điểm $(x, 2^x)$ với $x$ đi theo những bước $\frac{1}{4}$. Chúng nằm trên một đường cong trơn đi lên. Giữa chúng có những khoảng trống, tại các số vô tỉ như $x = \sqrt{2}$. Chương 3 lấp các khoảng trống đó.

::: figure fig:rtx-points {fig=s18-rtx-points width=0.8}
Các điểm $\left(x, 2^x\right)$ với $x = -2, -\frac{7}{4}, \ldots, 3$, theo những bước $\frac{1}{4}$. Các chấm lớn có số mũ nguyên. Tại $x = \sqrt{2}$, giữa hai chấm, $2^x$ bằng bao nhiêu?
:::

::: check chk:rtx-rational
1. Tính $9^{3/2}$, $16^{-3/4}$, $\left(\frac{27}{8}\right)^{2/3}$ và $100^{0.5}$.
2. Viết thành một lũy thừa của $x$, với $x > 0$: $\sqrt[4]{x^3}$, $\dfrac{1}{\sqrt[3]{x}}$ và $x^2\sqrt{x}$.
3. Rút gọn $\left(a^{1/2} b^{1/3}\right)^6$ với $a, b > 0$.
4. Trong các số $2^{2/3}$, $4^{1/3}$ và $8^{2/9}$, những số nào bằng nhau? Hãy nêu lý do.
:::

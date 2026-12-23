---
title: Lời giải
source: content/T1-elementary-number-theory/07-continued-fractions/solutions.md
source_hash: "93668c5a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cfr-finite
1. $43/19 = [2; 3, 1, 4]$ và $19/43 = [0; 2, 3, 1, 4]$. Vì $19/43 = 0 + 1/(43/19)$, khai triển thứ hai là khai triển thứ nhất với một số 0 thêm vào đầu.
2. $[3; 4] = \frac{13}{4}$, nên $[2; 3, 4] = 2 + \frac{4}{13} = \frac{30}{13}$ và $[1; 2, 3, 4] = 1 + \frac{13}{30} = \frac{43}{30}$.
3. $5/3 = [1; 1, 2] = [1; 1, 1, 1]$.
:::

::: answer chk:cfr-convergents
1. Với $a_n = 2, 3, 1, 4$, bảng cho $p_n = 2, 7, 9, 43$ và $q_n = 1, 3, 4, 19$. Tại $n = 3$, $p_3 q_2 - p_2 q_3 = 43 \cdot 4 - 9 \cdot 19 = 172 - 171 = 1 = (-1)^2$.
2. $x = 4$, $y = 9$ là một nghiệm. Như trong @sec:cfr-convergents, mọi nghiệm là $x = 4 + 19t$, $y = 9 + 43t$ với $t \in \mathbb{Z}$.
3. Với $n \geq 1$, $q_n = a_n q_{n-1} + q_{n-2} \geq q_{n-1}$, vì $a_n \geq 1$ và $q_{n-2} \geq 0$. Với $n \geq 2$, $q_{n-2} \geq 1$, nên bất đẳng thức là ngặt.
:::

::: answer chk:cfr-infinite
1. $\sqrt 2 - 1 = [0; 2, 2, 2, \dots]$, và $1/\sqrt 2 = [0; 1, 2, 2, 2, \dots]$, vì $1/x = [0; a_0, a_1, \dots]$ với $x > 1$.
2. $41/29 = p_4/q_4$, và $q_5 = 70$. Vậy $1/(29 \cdot 99) < |\sqrt 2 - 41/29| < 1/(29 \cdot 70)$, tức là sai số nằm giữa $1/2871$ và $1/2030$. Giá trị thực vào khoảng $1/2378$.
3. Các phân số hội tụ lẻ $\frac32$ và $\frac{17}{12}$ lớn hơn $\sqrt 2$. Các phân số hội tụ chẵn, $1$ và $\frac75$, nhỏ hơn.
:::

::: answer chk:cfr-best
1. $\frac75 = p_2/q_2$ là một phân số hội tụ với $n \geq 1$, nên nó là một xấp xỉ tốt nhất. $\frac43$ thì không: $|2\sqrt 2 - 3| \approx 0.172$ nhỏ hơn $|3\sqrt 2 - 4| \approx 0.243$, với mẫu số nhỏ hơn là 2.
2. $|\pi - 22/7| \approx 0.00126$ và $1/(2 \cdot 7^2) \approx 0.0102$. Tiêu chuẩn được thỏa mãn, và thật vậy $\frac{22}{7} = p_1/q_1$.
3. Các phân số hội tụ là $\frac11, \frac32, \frac75$, và mẫu số tiếp theo 12 vượt quá 10. Vậy $t = \lfloor (10 - 2)/5 \rfloor = 1$, và phân số trung gian là $\frac{3 + 7}{2 + 5} = \frac{10}{7}$. Vì $|\sqrt 2 - \frac75| \approx 0.01421$ và $|\sqrt 2 - \frac{10}{7}| \approx 0.01436$, đáp án là $\frac75$.
:::

::: answer chk:cfr-periodic
1. $y = [\overline{2; 1}]$ thỏa mãn $y = 2 + 1/(1 + 1/y) = 2 + y/(y + 1)$, nên $y^2 - 2y - 2 = 0$ và $y = 1 + \sqrt 3$, với $P = Q = 1$ và $d = 3$.
2. Các bộ ba $(P_k, Q_k, a_k)$ là $(0, 1, 3)$, $(3, 5, 1)$, $(2, 2, 2)$, $(2, 5, 1)$, $(3, 1, 6)$, rồi lại đến $(3, 5, 1)$. Vậy $\sqrt{14} = [3; \overline{1, 2, 1, 6}]$.
3. Không: liên hợp của nó, $(1 - \sqrt{13})/2 \approx -1.30$, nhỏ hơn $-1$. Vậy khai triển không tuần hoàn thuần túy. Thực ra $(1 + \sqrt{13})/2 = [2; \overline{3}]$, và $x_1 = (3 + \sqrt{13})/2$ là rút gọn.
:::

::: answer chk:cfr-famous
1. Với $a_n = 2, 1, 2, 1, 1, 4$, hệ thức truy hồi cho $p_n = 2, 3, 8, 11, 19, 87$ và $q_n = 1, 1, 3, 4, 7, 32$.
2. Khai triển là vô hạn, nên $e$ là số vô tỉ, và $A \neq 0$. Một nghiệm của phương trình như vậy với $A \neq 0$ sẽ là một số vô tỉ bậc hai, có khai triển tuần hoàn theo @thm:cfr-lagrange-periodic. Một khai triển tuần hoàn chỉ nhận hữu hạn giá trị, nhưng các thương riêng $2k$ của $e$ không bị chặn.
3. $\log_2 \frac43 + \log_2 \frac98 + \log_2 \frac{16}{15} = \log_2 \frac{4 \cdot 9 \cdot 16}{3 \cdot 8 \cdot 15} = \log_2 \frac{576}{360} = \log_2 \frac85$.
:::

## Bài tập

::: solution exr:cfr-expand-rationals
$355/113 = [3; 7, 16]$, với các phân số hội tụ $3, \frac{22}{7}, \frac{355}{113}$. Tiếp theo, $89/55 = [1; 1, 1, 1, 1, 1, 1, 1, 2]$, với các phân số hội tụ $1, 2, \frac32, \frac53, \frac85, \frac{13}{8}, \frac{21}{13}, \frac{34}{21}, \frac{89}{55}$, là thương của các số Fibonacci. Cuối cùng, $-17/5 = -4 + \frac35$, nên $-17/5 = [-4; 1, 1, 2]$, với các phân số hội tụ $-4, -3, -\frac72, -\frac{17}{5}$.
:::

::: solution exr:cfr-sqrt-small
Với $\sqrt 3$, các bộ ba $(P_k, Q_k, a_k)$ là $(0, 1, 1)$, $(1, 2, 1)$, $(1, 1, 2)$, nên $\sqrt 3 = [1; \overline{1, 2}]$. Các phân số hội tụ là $\frac11, \frac21, \frac53, \frac74, \frac{19}{11}, \frac{26}{15}, \frac{71}{41}$, và $p^2 - 3q^2$ nhận các giá trị $-2, 1, -2, 1, -2, 1, -2$.

Với $\sqrt 7$, các bộ ba là $(0, 1, 2)$, $(2, 3, 1)$, $(1, 2, 1)$, $(1, 3, 1)$, $(2, 1, 4)$, nên $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$. Các phân số hội tụ là $\frac21, \frac31, \frac52, \frac83, \frac{37}{14}, \frac{45}{17}, \frac{82}{31}, \frac{127}{48}$, và $p^2 - 7q^2$ nhận các giá trị $-3, 2, -3, 1, -3, 2, -3, 1$. Trong cả hai trường hợp, giá trị 1 xuất hiện ở cuối mỗi chu kỳ.
:::

::: solution exr:cfr-linear
$43/19 = [2; 3, 1, 4]$ có $p_2/q_2 = 9/4$, và $43 \cdot 4 - 19 \cdot 9 = 1$. Nhân với 5: $x = 20$, $y = 45$ là một nghiệm của $43x - 19y = 5$. Như trong @sec:cfr-convergents, bổ đề Euclid cho mọi nghiệm $x = 20 + 19t$, $y = 45 + 43t$ với $t \in \mathbb{Z}$.

Với $89/55$, phân số hội tụ áp chót là $34/21$, và $89 \cdot 21 - 34 \cdot 55 = -1$. Vậy $89 \cdot (-21) + 55 \cdot 34 = 1$, và mọi nghiệm là $x = -21 + 55t$, $y = 34 - 89t$ với $t \in \mathbb{Z}$.
:::

::: solution exr:cfr-value
Đặt $y = [\overline{2; 3}]$. Khi đó $y = 2 + 1/(3 + 1/y) = 2 + y/(3y + 1)$, nên $3y^2 - 6y - 2 = 0$ và $y = 1 + \sqrt{15}/3$, nghiệm dương. Do đó
$$
[1; \overline{2, 3}] = 1 + \frac1y = 1 + \frac{3}{3 + \sqrt{15}} = 1 + \frac{3(\sqrt{15} - 3)}{6} = \frac{-1 + \sqrt{15}}{2} .
$$
Để kiểm tra, $(\sqrt{15} - 1)/2 \approx 1.4365$, và khai triển bắt đầu bằng $1, 2, 3, 2, 3$.
:::

::: solution exr:cfr-constant
Giá trị $x = [a; a, a, \dots]$ thỏa mãn $x = a + 1/x$, vì khai triển của $x_1$ chính là khai triển của $x$. Vậy $x^2 - ax - 1 = 0$, và $x > 0$ cho $x = \bigl(a + \sqrt{a^2 + 4}\bigr)/2$. Với $a = 1$ đây là $\varphi = (1 + \sqrt 5)/2$, và với $a = 2$ đây là $(2 + \sqrt 8)/2 = 1 + \sqrt 2$.
:::

::: solution exr:cfr-sqrt-families
Vì $a^2 < a^2 + 1 < (a + 1)^2$, phần nguyên của $\sqrt{a^2 + 1}$ là $a$. Khi đó $x_1 = 1/(\sqrt{a^2 + 1} - a) = \sqrt{a^2 + 1} + a$, có phần nguyên $2a$, và $x_1 - 2a = \sqrt{a^2 + 1} - a = 1/x_1$. Vậy $x_2 = x_1$, và $\sqrt{a^2 + 1} = [a; \overline{2a}]$.

Vì $a^2 < a^2 + 2 < (a + 1)^2$ với $a \geq 1$, ta lại có $a_0 = a$. Bây giờ $x_1 = 1/(\sqrt{a^2 + 2} - a) = (\sqrt{a^2 + 2} + a)/2$. Tử số nằm giữa $2a$ và $2a + 2$, nên $a_1 = a$, và $x_1 - a = (\sqrt{a^2 + 2} - a)/2$. Khi đó $x_2 = 2/(\sqrt{a^2 + 2} - a) = \sqrt{a^2 + 2} + a$, nên $a_2 = 2a$ và $x_3 = 1/(\sqrt{a^2 + 2} - a) = x_1$. Vậy $\sqrt{a^2 + 2} = [a; \overline{a, 2a}]$.

Với $a \geq 2$, các bước tương tự cho $\sqrt{a^2 - 1} = [a - 1; \overline{1, 2a - 2}]$. Ở đây $x_1 = (\sqrt{a^2 - 1} + a - 1)/(2a - 2)$ có phần nguyên 1, và $x_2 = \sqrt{a^2 - 1} + a - 1$. Với $a = 2$ đây là $\sqrt 3 = [1; \overline{1, 2}]$.
:::

::: solution exr:cfr-between
Viết $\delta = p_{n+1} q_n - p_n q_{n+1} = \pm 1$. Định thức bằng $\pm 1$, nên có các số nguyên $u$ và $v$ với $p = u p_n + v p_{n+1}$ và $q = u q_n + v q_{n+1}$. Khi đó
$$
p q_n - p_n q = v \delta, \qquad p_{n+1} q - p q_{n+1} = u \delta .
$$
Vì $p/q$ nằm thực sự giữa hai phân số hội tụ, cả $p/q - p_n/q_n$ và $p_{n+1}/q_{n+1} - p/q$ đều cùng dấu với $\delta$. Vậy $u \geq 1$ và $v \geq 1$, và $q = u q_n + v q_{n+1} \geq q_n + q_{n+1} > q_{n+1}$. Mẫu số nhỏ nhất ứng với $u = v = 1$, tức là phân số $(p_n + p_{n+1})/(q_n + q_{n+1})$.
:::

::: solution exr:cfr-reverse
Với $n = 0$, $p_0/p_{-1} = a_0 = [a_0]$. Với $n \geq 1$, hệ thức truy hồi cho
$$
\frac{p_n}{p_{n-1}} = a_n + \frac{p_{n-2}}{p_{n-1}} = a_n + \frac{1}{p_{n-1}/p_{n-2}} ,
$$
và quy nạp theo $n$ cho khẳng định. Ở đây $a_0 \geq 1$ đảm bảo mọi $p_n \geq 1$. Lập luận tương tự áp dụng cho $q_n/q_{n-1}$, bắt đầu từ $q_1/q_0 = a_1$. Với $67/29 = [2; 3, 4, 2]$, ta có $p_3/p_2 = 67/30 = [2; 4, 3, 2]$ và $q_3/q_2 = 29/13 = [2; 4, 3]$.
:::

::: solution exr:cfr-periods
Một vòng lặp theo $d$ dùng `Sqrt` chạy dưới một giây. Trong các số không chính phương $d \leq 10^5$, có 11486 chu kỳ có độ dài lẻ. Chu kỳ dài nhất có độ dài 750, tại $d = 95131$. Với $d \leq 200$, chu kỳ dài nhất có độ dài 22, tại $d = 166$, như trong @fig:cfr-sqrt-periods.
:::

::: solution exr:cfr-best-converse
Cho $p/q$ là một xấp xỉ tốt nhất. Vì $q \geq 1 = q_0$ và $q_n \to \infty$, có một chỉ số $n$ lớn nhất với $q_n \leq q$, và khi đó $q < q_{n+1}$. Giả sử $p/q \neq p_n/q_n$. Khi đó @thm:cfr-best-approximation cho $|qx - p| > |q_n x - p_n|$. Nhưng $q_n \leq q$, nên điều này mâu thuẫn với định nghĩa của xấp xỉ tốt nhất. Vậy $p/q = p_n/q_n$.

Phân số hội tụ $p_0/q_0 = a_0$ không phải lúc nào cũng là một xấp xỉ tốt nhất. Với $x = \varphi \approx 1.618$, $|1 \cdot x - 2| \approx 0.382$ nhỏ hơn $|1 \cdot x - 1| \approx 0.618$. Tổng quát, $a_0$ không là xấp xỉ tốt nhất khi và chỉ khi $a_1 = 1$.
:::

::: solution exr:cfr-two-consecutive
Theo @prop:cfr-alternating, $x$ nằm thực sự giữa hai phân số hội tụ, nên theo @prop:cfr-determinant
$$
\left| x - \frac{p_n}{q_n} \right| + \left| x - \frac{p_{n+1}}{q_{n+1}} \right| = \left| \frac{p_{n+1}}{q_{n+1}} - \frac{p_n}{q_n} \right| = \frac{1}{q_n q_{n+1}} .
$$
Giả sử cả hai sai số đều ít nhất bằng $1/(2q^2)$, với $q$ là mẫu số tương ứng. Khi đó $1/(q_n q_{n+1}) \geq 1/(2q_n^2) + 1/(2q_{n+1}^2)$. Nhưng $1/(2q_n^2) + 1/(2q_{n+1}^2) \geq 1/(q_n q_{n+1})$, vì hiệu của chúng bằng $(1/q_n - 1/q_{n+1})^2/2$. Vậy mọi dấu bằng đều xảy ra, và $|x - p_n/q_n| = 1/(2q_n^2)$. Điều này khiến $x$ là số hữu tỉ, mâu thuẫn.
:::

::: solution exr:cfr-gauss-measure
Phần lẻ $y$ của $1/x$ không vượt quá $t$ khi và chỉ khi $1/(k + t) \leq x < 1/k$ với một số nguyên $k \geq 1$ nào đó. Các biến cố này rời nhau, nên, với $G(s) = \log_2(1 + s)$,
$$
P(y \leq t) = \sum_{k \geq 1} \Bigl( G\bigl(\tfrac1k\bigr) - G\bigl(\tfrac{1}{k + t}\bigr) \Bigr) = \sum_{k \geq 1} \Bigl( \log_2 \frac{k + 1}{k} - \log_2 \frac{k + 1 + t}{k + t} \Bigr) .
$$
Tổng theo $k \leq K$ là tổng lồng nhau, bằng $\log_2(K + 1) - \log_2 \frac{K + 1 + t}{1 + t}$, và biểu thức này dần tới $\log_2(1 + t)$. Tương tự, $\lfloor 1/x \rfloor = k$ khi và chỉ khi $1/(k + 1) < x \leq 1/k$, với xác suất
$$
\log_2 \frac{k + 1}{k} - \log_2 \frac{k + 2}{k + 1} = \log_2 \frac{(k + 1)^2}{k(k + 2)} = \log_2 \Bigl( 1 + \frac{1}{k(k + 2)} \Bigr) .
$$
Vậy nếu $x = [0; a_1, a_2, \dots]$ có phân phối này, thì mọi thương đầy đủ của nó trừ đi phần nguyên của chúng cũng vậy, và mỗi $a_n$ tuân theo chính xác luật Gauss-Kuzmin. Định lý Kuzmin nói rằng phân phối của $x_n - a_n$ dần tới phân phối này với mọi phân phối ban đầu hợp lý, chẳng hạn phân phối đều.
:::

::: solution exr:cfr-hurwitz-proof
Giả sử $|x - p_k/q_k| \geq 1/(\sqrt 5\, q_k^2)$ với $k = n$ và $k = n + 1$. Như trong @exr:cfr-two-consecutive,
$$
\frac{1}{q_n q_{n+1}} = \left| x - \frac{p_n}{q_n} \right| + \left| x - \frac{p_{n+1}}{q_{n+1}} \right| \geq \frac{1}{\sqrt 5} \left( \frac{1}{q_n^2} + \frac{1}{q_{n+1}^2} \right) .
$$
Nhân với $\sqrt 5\, q_n q_{n+1}$ ta được $\lambda + 1/\lambda \leq \sqrt 5$ với $\lambda = q_{n+1}/q_n$. Vậy $\lambda^2 - \sqrt 5 \lambda + 1 \leq 0$, và $\lambda$ nằm giữa hai nghiệm $1/\varphi$ và $\varphi$. Vì $\lambda$ hữu tỉ, $\lambda < \varphi$.

Nếu cận cũng không được thỏa mãn với $k = n + 2$, cùng lập luận đó sẽ cho $\mu = q_{n+2}/q_{n+1} < \varphi$. Nhưng $\mu = a_{n+2} + q_n/q_{n+1} \geq 1 + 1/\lambda > 1 + 1/\varphi = \varphi$. Vậy trong mỗi ba phân số hội tụ liên tiếp có một phân số thỏa mãn cận, và có vô hạn phân số như vậy.
:::

::: solution exr:cfr-galois
Bước 1. Cho $x$ rút gọn, với $a_0 = \lfloor x \rfloor \geq 1$. Khi đó $x_1 = 1/(x - a_0) > 1$, và lấy liên hợp ta được $x_1' = 1/(x' - a_0)$. Vì $x' < 0$, ta có $x' - a_0 < -1$, nên $-1 < x_1' < 0$. Vậy $x_1$ rút gọn, và bằng quy nạp mỗi $x_k$ cũng vậy.

Bước 2. Từ $x' = a_0 + 1/x_1'$ ta có $-1/x_1' = a_0 - x'$, số này nằm giữa $a_0$ và $a_0 + 1$, vì $-1 < x' < 0$. Vậy $a_0 = \lfloor -1/x_1' \rfloor$ và $x = a_0 + 1/x_1$ được xác định bởi $x_1$.

Bước 3. Theo @thm:cfr-lagrange-periodic, $x_j = x_{j+l}$ với một $j \geq 0$ và một $l \geq 1$ nào đó. Nếu $j \geq 1$, thì $x_{j-1}$ và $x_{j-1+l}$ rút gọn theo bước 1, và bước 2 cho $x_{j-1} = x_{j-1+l}$. Lùi dần xuống, $x_0 = x_l$, nên khai triển của $x$ tuần hoàn thuần túy.

Bước 4. Cho $x = [\overline{a_0; \dots, a_{k-1}}]$. Khi đó $a_0 = a_k \geq 1$, nên $x > 1$. Ngoài ra $x = [a_0; \dots, a_{k-1}, x]$, nên theo @thm:cfr-recurrence, $x$ là một nghiệm của $f(t) = q_{k-1} t^2 + (q_{k-2} - p_{k-1}) t - p_{k-2}$. Nghiệm còn lại là $x'$. Ta có $f(0) = -p_{k-2} < 0$, và $f(-1) = (q_{k-1} - q_{k-2}) + (p_{k-1} - p_{k-2}) > 0$, vì $a_0 \geq 1$. Vậy $f$ có một nghiệm trong $(-1, 0)$, và đó là $x'$, vì $x > 1$. Vậy $x$ rút gọn.

Với chu kỳ đảo ngược, tích ma trận của @sec:cfr-convergents cho
$$
\begin{pmatrix} p_{k-1} & p_{k-2} \\ q_{k-1} & q_{k-2} \end{pmatrix} = \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix} \cdots \begin{pmatrix} a_{k-1} & 1 \\ 1 & 0 \end{pmatrix} .
$$
Mỗi thừa số đều đối xứng, nên chuyển vị là tích theo thứ tự ngược lại. Vậy $z = [\overline{a_{k-1}; \dots, a_0}]$ thỏa mãn $z = (p_{k-1} z + q_{k-1})/(p_{k-2} z + q_{k-2})$, tức là $p_{k-2} z^2 + (q_{k-2} - p_{k-1}) z - q_{k-1} = 0$. Đặt $z = -1/t$ và nhân với $-t^2$: ta được $f(t) = 0$. Các nghiệm của $f$ là $x$ và $x'$, nên $-1/z$ là $x$ hoặc $x'$. Vì $z > 1$, $-1/z$ nằm trong $(-1, 0)$, nên $-1/z = x'$ và $z = -1/x'$.
:::

::: solution exr:cfr-niven
Khai triển $(a - bx)^n$: $f(x) = \frac{1}{n!} \sum_{j=n}^{2n} c_j x^j$ với các số nguyên $c_j$. Vậy $f^{(j)}(0) = 0$ với $j < n$ và với $j > 2n$, còn $f^{(j)}(0) = j!\, c_j/n!$ là số nguyên với $n \leq j \leq 2n$. Ngoài ra $f(\pi - x) = f(x)$, vì $a - b(a/b - x) = bx$. Vậy $f^{(j)}(\pi) = (-1)^j f^{(j)}(0)$ cũng là số nguyên, và $F(0)$ cùng $F(\pi)$ cũng vậy.

Vì $f^{(2n+2)} = 0$, ta có $F'' + F = f$. Vậy
$$
\frac{d}{dx} \bigl( F'(x) \sin x - F(x) \cos x \bigr) = F''(x) \sin x + F(x) \sin x = f(x) \sin x ,
$$
và $\int_0^\pi f(x) \sin x \, dx = F(\pi) + F(0)$, một số nguyên.

Với $0 < x < \pi$, ta có $x^n < \pi^n$ và $0 < a - bx < a$, nên $0 < f(x) \sin x < \pi^n a^n/n!$. Vậy tích phân nằm thực sự giữa 0 và $\pi (\pi a)^n/n!$, và số này nhỏ hơn 1 khi $n$ lớn. Không có số nguyên nào nằm thực sự giữa 0 và 1, nên $\pi$ là số vô tỉ.
:::

---
title: "Số hạng ở giữa"
source: content/S20-sequences-and-series/04-geometric-sequences/04-gsq-middle.md
source_hash: "8293a24d"
translator: agent
reviewed_by: ""
---

Trong một cấp số cộng, mỗi số hạng là trung bình cộng của hai số hạng kề nó. Trong một cấp số nhân, [[mean|số trung bình cộng]] được thay bằng một dạng khác.

## Trung bình nhân

::: proposition prop:gsq-middle (Bình phương của số hạng ở giữa)
Cho $a$, $b$, $c$ là các số khác 0. Khi đó $a, b, c$ là ba số hạng liên tiếp của một cấp số nhân khi và chỉ khi $b^2 = ac$. Nếu $a$, $b$, $c$ dương thì điều này nói rằng $b = \sqrt{ac}$.
:::

::: proof
Nếu $a, b, c$ là các số hạng liên tiếp với công bội $r$ thì $b = ar$ và $c = ar^2$, nên $b^2 = a^2 r^2 = a \cdot ar^2 = ac$. Ngược lại, cho $b^2 = ac$, và đặt $r = \frac{b}{a}$. Khi đó $ar = b$, và $br = \frac{b^2}{a} = \frac{ac}{a} = c$. Vậy $a, b, c$ là ba số hạng liên tiếp với công bội $r$. Với các số dương, $b^2 = ac$ và $b > 0$ cho $b = \sqrt{ac}$.
:::

Số $\sqrt{ac}$ là [[geometric-mean|trung bình nhân]] của $a$ và $c$ trong S17. Vậy trong một cấp số nhân có các số hạng dương, mỗi số hạng là trung bình nhân của hai số hạng kề nó, và điều này giải thích tên gọi. Nó là cạnh của một hình vuông có cùng diện tích với một hình chữ nhật $a$ nhân $c$: một hình chữ nhật 4 nhân 9 và một hình vuông 6 nhân 6 đều có diện tích 36.

Quyển VIII của bộ *Cơ sở* của Euclid chứng minh rằng giữa hai số chính phương có một số trung bình tỉ lệ [@joyce1996viii11]. Nói theo cách của ta: với các số tự nhiên $c$ và $d$, các số $c^2$, $cd$, $d^2$ lập thành một cấp số nhân với công bội $\frac{d}{c}$.

::: pitfall pit:gsq-opposite (Hai dấu, không có trung bình nhân)
Không có cấp số nhân $-2, b, 8$. Nó sẽ cần $b^2 = -16$. Khi hai số hạng ở ngoài cùng dấu, có hai số hạng ở giữa: với $2, b, 8$, cả $b = 4$ và $b = -4$ đều được.
:::

Mệnh đề này có một phiên bản cho các số hạng cách xa nhau hơn, giống @prop:ari-pairs của Chương 2.

::: proposition prop:gsq-pairs (Các tích bằng nhau)
Cho $a_n$ là một cấp số nhân. Nếu $k + l = m + n$ thì $a_k a_l = a_m a_n$.
:::

::: proof
Theo @thm:gsq-nth, $a_k a_l = a_1 r^{k-1} \cdot a_1 r^{l-1} = a_1^2 r^{k + l - 2}$. Tương tự, $a_m a_n = a_1^2 r^{m + n - 2}$. Các số mũ bằng nhau vì $k + l = m + n$.
:::

Chẳng hạn, trong $2, 6, 18, 54, 162$, ta có $a_1 a_5 = a_2 a_4 = a_3^2 = 324$.

## Đặt các trung bình nhân vào giữa

Chương 2 đặt các số với các bước bằng nhau vào giữa hai số. Ở đây ta dùng các thừa số bằng nhau.

::: proposition prop:gsq-insert (Đặt các trung bình nhân vào giữa)
Cho $a > 0$ và $b > 0$, và cho $k \ge 1$ là một số tự nhiên. Với $r = \left(\frac{b}{a}\right)^{1/(k+1)}$, các số
$$ a, \; ar, \; ar^2, \; \dots, \; ar^k, \; b $$
lập thành một cấp số nhân. Nó có $k$ số hạng ở giữa $a$ và $b$, và nó là dãy số duy nhất như vậy có các số hạng dương.
:::

::: proof
Danh sách có tỉ số $r$ ở mỗi bước cho tới $ar^k$, và $ar^k \cdot r = ar^{k+1} = a \cdot \frac{b}{a} = b$. Vậy bước cuối cùng cũng có tỉ số $r$. Nếu một cấp số nhân khác có các số hạng dương đi từ $a$ tới $b$ trong $k + 1$ bước, thì công bội $s > 0$ của nó thỏa mãn $as^{k+1} = b$. Khi đó $s^{k+1} = r^{k+1}$, và $s = r$, vì hàm số $x \mapsto x^{k+1}$ đồng biến với $x > 0$.
:::

::: example ex:gsq-insert (Ba trung bình nhân)
Đặt ba số vào giữa 2 và 162 để được một cấp số nhân.

Ta cần 4 bước, nên $r^4 = \frac{162}{2} = 81$ và $r = 3$. Các số là 6, 18 và 54. Với một công bội âm, $r = -3$ cho đáp số thứ hai là $-6$, 18 và $-54$. @fig:gsq-insert so sánh chúng với ba trung bình cộng 42, 82 và 122.
:::

::: figure fig:gsq-insert {fig=s20-gsq-insert width=1}
Ba số ở giữa 2 và 162. Phía trên đường thẳng: các trung bình cộng 42, 82, 122, với các khoảng cách bằng nhau. Phía dưới đường thẳng: các trung bình nhân 6, 18, 54, với các khoảng cách lớn dần theo thừa số 3.
:::

## So sánh hai số trung bình

Trung bình cộng của hai số dương lớn hơn hoặc bằng trung bình nhân của chúng, theo @prop:mm-mean của S15: $\frac{a + c}{2} \ge \sqrt{ac}$, dấu bằng xảy ra khi và chỉ khi $a = c$. @fig:gsq-semicircle cho thấy một hình vẽ cổ của tính chất này.

::: figure fig:gsq-semicircle {fig=s20-gsq-semicircle width=0.55}
Một nửa đường tròn dựng trên một đường kính có độ dài $a + c$, ở đây với $a = 4$ và $c = 9$. Bán kính là trung bình cộng $\frac{a + c}{2} = 6.5$. Nửa dây cung tại điểm chia đường kính thành $a$ và $c$ có độ dài $\sqrt{ac} = 6$. Nó không bao giờ dài hơn một bán kính.
:::

Vì sao nửa dây cung bằng $\sqrt{ac}$? Tam giác có một cạnh là đường kính và một đỉnh trên nửa đường tròn có một góc vuông tại đỉnh đó (@cor:cir-semicircle của S16). Nửa dây cung là đường cao của tam giác vuông này ứng với cạnh huyền, nên bình phương của nó bằng $ac$ theo @thm:pyt-altitude của S16.

Với một cấp số nhân, bất đẳng thức này nói rằng một số hạng ở giữa không lớn hơn trung bình cộng của hai số hạng kề nó.

::: proposition prop:gsq-below-mean (Không lớn hơn trung bình cộng của hai số hạng kề)
Cho $a_n$ là một cấp số nhân có các số hạng dương. Khi đó $a_n \le \frac{a_{n-1} + a_{n+1}}{2}$ với mọi $n \ge 2$, dấu bằng chỉ xảy ra khi công bội bằng 1.
:::

::: proof
Theo @prop:gsq-middle, $a_n = \sqrt{a_{n-1} a_{n+1}}$. Theo @prop:mm-mean, số này không lớn hơn $\frac{a_{n-1} + a_{n+1}}{2}$, dấu bằng xảy ra khi và chỉ khi $a_{n-1} = a_{n+1}$. Với các số hạng dương, điều này nghĩa là $r^2 = 1$, nên $r = 1$.
:::

Vậy các điểm $(n, a_n)$ của một cấp số nhân dương cong lên trên: mỗi điểm nằm trên hoặc dưới đoạn thẳng nối hai điểm kề nó.

::: check chk:gsq-middle
1. Tìm số dương $x$ sao cho $3, x, 27$ là một cấp số nhân.
2. Có cấp số nhân $5, x, -20$ không? Có cấp số nhân $-5, x, -20$ không?
3. Trong một cấp số nhân, $a_2 a_9 = 50$. Tìm $a_4 a_7$ và $a_1 a_{10}$.
4. Đặt hai số vào giữa 5 và 40 để được một cấp số nhân có các số hạng dương.
:::

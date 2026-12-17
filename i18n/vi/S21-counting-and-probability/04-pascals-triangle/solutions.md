---
title: Lời giải
source: content/S21-counting-and-probability/04-pascals-triangle/solutions.md
source_hash: "69cadbd2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pas-rows
1. $\binom{6}{0} = 1$, $\binom{6}{1} = 6$, $\binom{6}{2} = \frac{6 \cdot 5}{2} = 15$, $\binom{6}{3} = \frac{6 \cdot 5 \cdot 4}{6} = 20$, và theo tính đối xứng hàng 6 là $1, 6, 15, 20, 15, 6, 1$.
2. Số thứ hai của hàng $n$ là $\binom{n}{1} = n$, nên đó là hàng 12. Ba số đầu tiên của hàng này là $1, 12, \binom{12}{2} = 66$.
3. $2^9 = 512$.
4. Ở các vị trí 2 và 5, vì $\binom{7}{2} = \binom{7}{5} = 21$.
:::

::: answer chk:pas-rule
1. $\binom{12}{5} = 330 + 462 = 792$.
2. Hàng 11 là $1, 11, 55, 165, 330, 462, 462, 330, 165, 55, 11, 1$.
3. Có Bo: $\binom{14}{5} = 2002$ đội. Không có Bo: $\binom{14}{6} = 3003$ đội. Tổng là $2002 + 3003 = 5005$.
:::

::: answer chk:pas-paths
1. $\binom{6}{3} = 20$.
2. Nó có 4 bước R và 3 bước U, nên kết thúc ở $(4, 3)$.
3. $\binom{7}{5} = \binom{7}{2} = 21$. Trên lưới, hàng $y = 1$ là $1, 2, 3, 4, 5, 6$, và hàng $y = 2$ là $1, 3, 6, 10, 15, 21$.
4. Từ $(0, 0)$ đến $(1, 3)$ có $\binom{4}{1} = 4$ đường đi. Từ $(1, 3)$ đến $(4, 4)$ có 3 bước R và 1 bước U, nên có $\binom{4}{1} = 4$ đường đi. Tổng cộng có $4 \cdot 4 = 16$ đường đi.
:::

::: answer chk:pas-patterns
1. Các số là $\binom{3}{3}, \binom{4}{3}, \dots, \binom{7}{3}$, nên tổng là $\binom{8}{4} = 70$.
2. $\binom{1}{1} + \dots + \binom{30}{1} = \binom{31}{2} = \frac{31 \cdot 30}{2} = 465$.
3. Tổng từ $\binom{2}{2}$ đến $\binom{9}{2}$ là $\binom{10}{3} = 120$. Phần bị thiếu là $\binom{2}{2} + \binom{3}{2} + \binom{4}{2} = \binom{5}{3} = 10$. Vậy đáp số là $120 - 10 = 110$.
4. $\binom{2}{0} + \binom{3}{1} + \binom{4}{2} + \binom{5}{3} = 1 + 3 + 6 + 10 = 20 = \binom{6}{3}$.
:::

## Bài tập

::: solution exr:pas-rows-eight
Hàng 8 là $1, 8, 28, 56, 70, 56, 28, 8, 1$. Hàng 9 là $1, 9, 36, 84, 126, 126, 84, 36, 9, 1$.
:::

::: solution exr:pas-read
$\binom{7}{3} = 35$, $\binom{8}{2} = 28$, $\binom{9}{8} = 9$ và $\binom{6}{6} = 1$.
:::

::: solution exr:pas-rule-use
Theo quy tắc Pascal, $\binom{16}{7} = \binom{15}{6} + \binom{15}{7} = 5005 + 6435 = 11\,440$. Theo tính đối xứng, $\binom{16}{9} = \binom{16}{7} = 11\,440$.
:::

::: solution exr:pas-small-grids
Có $\binom{7}{6} = 7$ đường đi đến $(6, 1)$: bước U duy nhất có thể ở bất kỳ vị trí nào trong 7 vị trí. Có $\binom{7}{3} = 35$ đường đi đến $(3, 4)$.
:::

::: solution exr:pas-sum-rows
$2^{10} = 1024$ và $2^{12} = 4096$.
:::

::: solution exr:pas-hockey-check
$1 + 5 + 15 + 35 = 56$, và 56 nằm ở vị trí 5 của hàng 8. Bốn số đó là $\binom{4}{4}, \binom{5}{4}, \binom{6}{4}, \binom{7}{4}$. Đây là @thm:pas-hockey với $k = 4$ và $n = 7$.
:::

::: solution exr:pas-through-point
Có $\binom{10}{6} = 210$ đường đi. Từ $(0, 0)$ đến $(3, 2)$ có $\binom{5}{3} = 10$ đường đi. Từ $(3, 2)$ đến $(6, 4)$ có 3 bước R và 2 bước U, nên có $\binom{5}{3} = 10$ đường đi. Vậy có $10 \cdot 10 = 100$ đường đi qua $(3, 2)$.
:::

::: solution exr:pas-avoid
Có tất cả $\binom{8}{4} = 70$ đường đi. Có $\binom{4}{2} \cdot \binom{4}{2} = 36$ đường đi qua $(2, 2)$. Vậy có $70 - 36 = 34$ đường đi không qua $(2, 2)$.
:::

::: solution exr:pas-find-n
$\frac{n (n - 1)}{2} = 45$ cho $n (n - 1) = 90 = 10 \cdot 9$, nên $n = 10$. Ngoài ra $n (n - 1) = 156 = 13 \cdot 12$, nên $n = 13$. Trong tam giác, 45 và 78 nằm ở vị trí 2 của các hàng 10 và 13.
:::

::: solution exr:pas-twice
Theo quy tắc Pascal, $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$. Áp dụng quy tắc một lần nữa cho mỗi số hạng. Điều này được phép, vì $1 \le k - 1 \le n - 2$ và $1 \le k \le n - 2$:
$$ \binom{n}{k} = \binom{n - 2}{k - 2} + \binom{n - 2}{k - 1} + \binom{n - 2}{k - 1} + \binom{n - 2}{k}. $$
Với $n = 6$ và $k = 3$: $\binom{4}{1} + 2 \binom{4}{2} + \binom{4}{3} = 4 + 12 + 4 = 20 = \binom{6}{3}$.
:::

::: solution exr:pas-fifty
$1 + \dots + 50 = \binom{51}{2} = \frac{51 \cdot 50}{2} = 1275$. Với $k = 3$ và $n = 10$, tổng thứ hai là $\binom{11}{4} = 330$.
:::

::: solution exr:pas-space
Một đường đi là một xâu gồm 6 chữ cái, với hai chữ X, hai chữ Y và hai chữ Z cho các bước theo ba hướng. Theo @thm:pmn-repeats, có $\frac{6!}{2! \, 2! \, 2!} = \frac{720}{8} = 90$ đường đi. Cũng có thể chọn các vị trí của chữ X theo $\binom{6}{2} = 15$ cách rồi các vị trí của chữ Y theo $\binom{4}{2} = 6$ cách: $15 \cdot 6 = 90$.
:::

::: hint exr:pas-oranges
Viết số cam ở mỗi lớp thành một hệ số nhị thức.
:::

::: solution exr:pas-oranges
Lớp $m$ có $\binom{m + 1}{2}$ quả cam, với $m = 1, \dots, 10$. Theo đẳng thức gậy khúc côn cầu với $k = 2$ và $n = 11$,
$$ \binom{2}{2} + \binom{3}{2} + \dots + \binom{11}{2} = \binom{12}{3} = \frac{12 \cdot 11 \cdot 10}{6} = 220. $$
:::

::: hint exr:pas-increase
Chia hai phân số của @thm:cmb-formula. Sau đó so sánh $n - k + 1$ với $k$.
:::

::: solution exr:pas-increase
Theo @thm:cmb-formula,
$$ \frac{\binom{n}{k}}{\binom{n}{k - 1}} = \frac{n!}{k! \, (n - k)!} \cdot \frac{(k - 1)! \, (n - k + 1)!}{n!} = \frac{(n - k + 1)!}{(n - k)!} \cdot \frac{(k - 1)!}{k!} = \frac{n - k + 1}{k}. $$
Thương lớn hơn 1 khi $n - k + 1 > k$, tức là khi $k < \frac{n + 1}{2}$. Khi đó $\binom{n}{k} > \binom{n}{k - 1}$, và hàng tăng. Khi $k > \frac{n + 1}{2}$, thương nhỏ hơn 1, và hàng giảm. Khi $n$ lẻ và $k = \frac{n + 1}{2}$, hai số ở giữa bằng nhau.
:::

::: hint exr:pas-squares
Ở (b), cộng các đẳng thức của (a) với $m = 2, \dots, n$, và xét riêng $1^2 = 1$.
:::

::: solution exr:pas-squares
(a) $2 \binom{m}{2} + \binom{m}{1} = m (m - 1) + m = m^2$.

(b) Cộng các đẳng thức của (a) với $m = 2, \dots, n$ và cộng thêm $1^2 = 1$:
$$ 1^2 + 2^2 + \dots + n^2 = 1 + 2 \Bigl(\binom{2}{2} + \dots + \binom{n}{2}\Bigr) + \Bigl(\binom{2}{1} + \dots + \binom{n}{1}\Bigr). $$
Theo đẳng thức gậy khúc côn cầu, tổng thứ nhất là $\binom{n + 1}{3}$. Ngoài ra $1 + \binom{2}{1} + \dots + \binom{n}{1} = \binom{n + 1}{2}$. Vậy tổng là $2 \binom{n + 1}{3} + \binom{n + 1}{2}$. Với công thức,
$$ 2 \cdot \frac{(n + 1) n (n - 1)}{6} + \frac{(n + 1) n}{2} = \frac{n (n + 1)}{6} \bigl(2 (n - 1) + 3\bigr) = \frac{n (n + 1) (2n + 1)}{6}. $$

(c) $2 \binom{11}{3} + \binom{11}{2} = 2 \cdot 165 + 55 = 385$.
:::

::: hint exr:pas-fibonacci
Ở (b), cho $\binom{m}{i} = 0$ khi $i < 0$ hoặc $i > m$. Kiểm tra rằng khi đó quy tắc Pascal đúng với mọi số nguyên $i$ và mọi $m \ge 1$. Áp dụng quy tắc cho mỗi số hạng của $f(n)$.
:::

::: solution exr:pas-fibonacci
(a) $f(0) = 1$, $f(1) = 1$, $f(2) = 1 + 1 = 2$, $f(3) = 1 + 2 = 3$, $f(4) = 5$, $f(5) = 1 + 4 + 3 = 8$, $f(6) = 1 + 5 + 6 + 1 = 13$.

(b) Cho $\binom{m}{i} = 0$ khi $i < 0$ hoặc $i > m$. Khi đó quy tắc Pascal $\binom{m}{i} = \binom{m - 1}{i - 1} + \binom{m - 1}{i}$ đúng với mọi số nguyên $i$ và $m \ge 1$: với $i = 0$ nó nói $1 = 0 + 1$, với $i = m$ nó nói $1 = 1 + 0$, và với $i < 0$ hoặc $i > m$ nó nói $0 = 0 + 0$. Với quy ước này, $f(n)$ là tổng của $\binom{n - j}{j}$ với $j = 0, 1, \dots, n - 1$, vì mỗi số hạng được thêm vào có $j > n - j$ và bằng 0. Áp dụng quy tắc cho mỗi số hạng:
$$ f(n) = \sum_{j = 0}^{n - 1} \binom{n - 1 - j}{j} + \sum_{j = 0}^{n - 1} \binom{n - 1 - j}{j - 1}. $$
Tổng thứ nhất là $f(n - 1)$. Trong tổng thứ hai, số hạng $j = 0$ bằng 0. Đặt $i = j - 1$: tổng thứ hai là tổng của $\binom{n - 2 - i}{i}$ với $i = 0, \dots, n - 2$, và đây là $f(n - 2)$. Vậy $f(n) = f(n - 1) + f(n - 2)$.
:::

::: hint exr:pas-squares-sum
Sau $n$ bước, một đường đi ở tại một điểm $(k, n - k)$. Đếm các đường đi qua điểm này bằng quy tắc nhân.
:::

::: solution exr:pas-squares-sum
Theo @thm:pas-paths, có $\binom{2n}{n}$ đường đi trên lưới từ $(0, 0)$ đến $(n, n)$. Mỗi đường đi có $2n$ bước. Sau $n$ bước đầu tiên, nó nằm trên đường thẳng $x + y = n$, tại đúng một điểm $(k, n - k)$ với $0 \le k \le n$. Vậy ta phân loại các đường đi theo $k$.

Từ $(0, 0)$ đến $(k, n - k)$ có $\binom{n}{k}$ đường đi. Từ $(k, n - k)$ đến $(n, n)$, một đường đi có $n - k$ bước R và $k$ bước U, nên có $\binom{n}{n - k} = \binom{n}{k}$ đường đi. Theo quy tắc nhân, có $\binom{n}{k}^2$ đường đi qua $(k, n - k)$. Theo quy tắc cộng, tổng của các số này với $k = 0, \dots, n$ là $\binom{2n}{n}$. Chẳng hạn, với $n = 3$: $1 + 9 + 9 + 1 = 20 = \binom{6}{3}$.
:::

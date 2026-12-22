---
title: Các tập số nguyên ngẫu nhiên
source: content/D4-probabilistic-method/09-janson/06-jsn-arithmetic.md
source_hash: "25a11157"
translator: agent
reviewed_by: ""
---

Khung cảnh Janson cần một tập con ngẫu nhiên của một tập hữu hạn, và tập đó không nhất thiết là tập cạnh của một đồ thị. Ở đây nó là một tập con ngẫu nhiên của $[n]$, và các biến cố là các cấp số cộng $3$ số hạng của nó. Bậc của số mũ thay đổi tại $p = n^{-1/2}$, giống như với các tam giác trong @prop:jsn-triangle-free.

## Các cấp số cộng độ dài 3

Một cấp số cộng $3$ số hạng trong $[n]$ là một tập $\{a, a + d, a + 2d\} \subseteq [n]$ với $d \ge 1$. Gọi $N_3$ là số các cấp số như vậy. Với $d$ cố định có $n - 2d$ cấp số, nên
$$ N_3 = \sum_{d \ge 1, \; 2d < n} (n - 2d) = \begin{cases} n(n - 2)/4 & \text{với số chẵn } n , \\ (n - 1)^2/4 & \text{với số lẻ } n , \end{cases} $$
và $n^2/8 \le N_3 \le n^2/4$ với $n \ge 4$. Gọi $R$ là tập con ngẫu nhiên của $[n]$ chứa mỗi số với xác suất $p$, một cách độc lập. Với mỗi cấp số $P$, gọi $A_P$ là biến cố $P \subseteq R$. Khi đó $\mu = N_3 \, p^3$.

Hai cấp số phụ thuộc nhau khi chúng có chung một hoặc hai số, và khi đó hợp của chúng có $5$ hoặc $4$ số. Một số $x$ nằm trong không quá $n - 1$ cấp số: không quá $(n - x)/2$ cấp số bắt đầu tại $x$, không quá $(x - 1)/2$ cấp số kết thúc tại $x$, và không quá $\min(x - 1, n - x)$ cấp số có $x$ ở giữa. Vậy một cấp số $P$ giao với không quá $3(n - 2)$ cấp số khác. Hai số $x < y$ nằm trong không quá ba cấp số, với số thứ ba là $2x - y$, $(x + y)/2$ hoặc $2y - x$. Vậy $P$ có chung hai số với không quá $6$ cấp số khác, và
$$ \Delta \le N_3 \big( 3(n - 2) p^5 + 6 p^4 \big) = \mu \big( 3(n - 2) p^2 + 6p \big) . $$ {#eq:jsn-ap-delta}

::: proposition prop:jsn-progressions (Không có cấp số cộng trong một tập ngẫu nhiên) {lean="none: rests on thm:jsn-janson"}
Gọi $X$ là số cấp số cộng $3$ số hạng trong $R$.

1. Nếu $n \ge 81$ và $0 \le p \le 1/(3 \sqrt{n})$ thì $e^{-p^3 n^2 / 2} \le \mathbb{P}(X = 0) \le e^{-p^3 n^2 / 16}$.
2. Nếu $n \ge 36$ và $1/(3 \sqrt{n}) \le p \le 1$ thì $(1 - p)^n \le \mathbb{P}(X = 0) \le e^{-np/144}$.
:::

::: proof
1. Ở đây $3(n - 2)p^2 + 6p \le 1/3 + 2/\sqrt{n} \le 5/9$, nên theo @eq:jsn-ap-delta ta có $\Delta \le 5\mu/9$. Vậy @thm:jsn-janson cho $\mathbb{P}(X = 0) \le e^{-\mu + 5\mu/18} = e^{-13\mu/18}$. Với $\mu \ge n^2 p^3 / 8$ và $13/144 \ge 1/16$, đại lượng này không quá $e^{-p^3 n^2/16}$. Với cận dưới, mỗi $\mathbb{P}(A_P) = p^3 \le 1/27$, nên @eq:jsn-harris cho $\mathbb{P}(X = 0) \ge e^{-\mu/(1 - p^3)} \ge e^{-2\mu}$, và $2\mu \le n^2 p^3 / 2$.
2. Tập rỗng không chứa cấp số nào, và điều này cho cận dưới. Với cận trên, $np \ge \sqrt{n}/3 \ge 2$, nên $3(n - 2)p + 6 \le 6np$. Theo @eq:jsn-ap-delta, $\mu^2/\Delta \ge N_3 p^2 / (6np) \ge np/48$. Ngoài ra $\mu \ge n^2 p^3 / 8 \ge np/72$, vì $9np^2 \ge 1$. Vậy @eq:jsn-combined cho $\mathbb{P}(X = 0) \le e^{-np/144}$.
:::

Vậy dưới $p = n^{-1/2}$, đại lượng $-\ln \mathbb{P}(X = 0)$ có bậc $n^2 p^3$. Trên mức đó, và với $p \le 1/2$, nó có bậc $np$, vì ở đó $(1 - p)^n \ge e^{-2np}$. Dưới ngưỡng, các cấp số hiếm và gần như độc lập. Trên ngưỡng, một cách rẻ để không có cấp số nào là để $R$ chứa ít số, và cách này tốn một thừa số $e^{-\Theta(np)}$.

## Các con số với n = 100

Với $n = 100$, chương trình của @fig:jsn-progressions liệt kê $N_3 = 2450$ cấp số, và đếm các cặp phụ thuộc. Nó tìm được
$$ \Delta = 537632 \, p^5 + 8034 \, p^4 , $$
nhỏ hơn cận $N_3 (294 p^5 + 6 p^4)$ của @eq:jsn-ap-delta. Hai tổng bằng nhau tại $p = 0.0604$. Tại $p = 0.04$, các cận là $0.8549$ và $0.8878$, và ước lượng là $0.874$.

::: figure fig:jsn-progressions {fig=d4-jsn-progressions width=1}
Xác suất để một tập con ngẫu nhiên của $[100]$ với mật độ $p$ không chứa cấp số cộng $3$ số hạng nào. Các chấm là các ước lượng từ $20000$ mẫu cho mỗi $p = 0.02, 0.04, \dots, 0.24$ (hạt giống 5): $0.874$ tại $p = 0.04$, $0.133$ tại $p = 0.12$ và $0.00015$ tại $p = 0.24$. Đường cong trên (xanh lam) là cận Janson, và là dạng mở rộng của nó sau đường nét đứt $\Delta = \mu$ tại $p = 0.0604$. Nó bằng $0.8878$, $0.5512$ và $0.2833$ tại cùng ba điểm đó. Đường cong dưới (xám) là số lớn hơn trong cận Harris và $(1 - p)^{100}$.
:::

Tại $n = 100$, cận trên cách xa các ước lượng khi $p$ lớn. Các hằng số của phần 2 yếu, nhưng bậc $np$ trong số mũ là đúng.

::: check chk:jsn-arithmetic
1. Hãy đếm các cấp số cộng $3$ số hạng trong $[6]$, và so sánh với $n(n - 2)/4$.
2. Những cấp số nào trong $[7]$ chứa cả $2$ và $4$?
3. Tại sao cận dưới của phần 2 không có bậc $e^{-n^2 p^3}$?
:::

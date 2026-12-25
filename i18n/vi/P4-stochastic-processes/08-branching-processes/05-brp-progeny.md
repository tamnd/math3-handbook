---
title: Tổng số con cháu
source: content/P4-stochastic-processes/08-branching-processes/05-brp-progeny.md
source_hash: "fe0ee930"
translator: agent
reviewed_by: ""
---

Một dòng tuyệt chủng có tổng cộng hữu hạn thành viên. Số này có một công thức, với mọi phân phối số con.

::: definition def:brp-progeny (Tổng số con cháu)
Ta gọi số sau là **tổng số con cháu** của một quá trình phân nhánh:
$$ N = Z_0 + Z_1 + Z_2 + \cdots \in \{1, 2, \ldots\} \cup \{\infty\} . $$
:::

::: lean def:brp-progeny
:::

Vì các $Z_n$ là số nguyên nên $N < \infty$ đúng khi và chỉ khi dòng tuyệt chủng, do đó $\mathbb{P}(N < \infty) = q$. Với $m < 1$, trung bình là $\mathbb{E}[N] = \sum_n m^n = \frac{1}{1 - m}$.

## Một bước ngẫu nhiên đếm các trường hợp còn mở

Ta không cần nhìn dòng theo từng thế hệ. Đặt cá thể gốc vào một danh sách. Ở mỗi bước, lấy một cá thể ra khỏi danh sách, đếm số con của nó, và thêm các con vào danh sách. Gọi $\xi_j$ là số con ở bước $j$. Các $\xi_j$ độc lập cùng phân phối với phân phối số con, vì mỗi cá thể được lấy ra một lần và các con của nó chưa được xem xét trước đó. Sau $j$ bước, danh sách có độ dài
$$ L_j = 1 + \sum_{i=1}^{j} (\xi_i - 1) = 1 + S_j - j , \qquad S_j = \xi_1 + \cdots + \xi_j . $$
Dòng kết thúc khi danh sách rỗng. Đến lúc đó mỗi thành viên đã được lấy ra một lần, nên
$$ N = \min \{ j \ge 1 : S_j - j = -1 \} , $$ {#eq:brp-hitting}
với $N = \infty$ nếu không có $j$ nào như vậy. Bước ngẫu nhiên $S_j - j$ đi xuống nhiều nhất 1 ở mỗi bước, nên nó không thể nhảy qua $-1$ (@fig:brp-progeny).

::: figure fig:brp-progeny {fig=p4-brp-progeny width=1.0 panels=2}
(a) Một cây gia đình với 9 thành viên, được đánh số theo thứ tự mà danh sách lấy họ ra. (b) Bước ngẫu nhiên $S_j - j$ của cùng gia đình đó. Mỗi bước cộng thêm số con trừ 1. Bước ngẫu nhiên chạm $-1$ lần đầu tại $j = 9$, tức tổng số con cháu.
:::

::: lemma lem:brp-cycle (Bổ đề vòng)
Cho $x_1, \ldots, x_n$ là các số nguyên với $x_i \ge -1$ và $x_1 + \cdots + x_n = -1$. Trong $n$ phép dịch vòng $(x_{r+1}, \ldots, x_n, x_1, \ldots, x_r)$, $0 \le r < n$, có đúng một phép có tính chất sau: các tổng riêng của nó đạt $-1$ lần đầu tại $n$.
:::

::: proof
Đặt $h_i = x_1 + \cdots + x_i$ với $0 \le i \le n$, và $h_{n + i} = h_i - 1$, sao cho các $h_i$ tiếp tục bước ngẫu nhiên thêm một vòng thứ hai. Phép dịch theo $r$ có các tổng riêng $h_{r + i} - h_r$ với $1 \le i \le n$. Nó có tính chất trên đúng khi $h_{r+i} \ge h_r$ với $1 \le i < n$. Với $r < r + i < n$, điều này nói rằng $h_r$ không vượt quá mọi giá trị về sau của vòng thứ nhất. Với $r + i = n + l$ và $0 \le l < r$, nó nói rằng $h_l - 1 \ge h_r$, nên $h_r$ nhỏ hơn mọi giá trị trước đó. Cả hai cùng đúng khi và chỉ khi $r$ là vị trí đầu tiên mà $h_0, \ldots, h_{n-1}$ đạt giá trị nhỏ nhất.
:::

::: lean lem:brp-cycle
:::

::: pitfall pit:brp-cycle-steps (Các bước đi xuống nhiều hơn một)
Điều kiện $x_i \ge -1$ là cần thiết. Các số $(-2, 1)$ có tổng $-1$. Cả hai phép dịch, $(-2, 1)$ và $(1, -2)$, đều đạt $-1$ lần đầu tại $n = 2$. Trong chứng minh, một bước $-2$ có thể nhảy qua $-1$, nên “chưa bao giờ ở $-1$ trước $n$” không giống với “chưa bao giờ ở dưới $0$ trước $n$”.
:::

::: proposition prop:brp-dwass (Công thức Dwass) {lean="none: chứng minh cần phép mã hóa cây bằng một bước đi, mà Lean chưa có"}
Với mọi phân phối số con và mọi $n \ge 1$,
$$ \mathbb{P}(N = n) = \frac1n \, \mathbb{P}(S_n = n - 1) . $$
:::

::: proof
Đặt $x_i = \xi_i - 1$. Theo @eq:brp-hitting, biến cố $N = n$ nói rằng các tổng riêng của $(x_1, \ldots, x_n)$ đạt $-1$ lần đầu tại $n$. Gọi $E_r$ là cùng biến cố đó cho phép dịch theo $r$. Các $\xi_i$ độc lập cùng phân phối, nên mọi $E_r$ có cùng xác suất $\mathbb{P}(E_0) = \mathbb{P}(N = n)$. Mỗi $E_r$ nằm trong biến cố $S_n - n = -1$. Theo @lem:brp-cycle, trên biến cố này có đúng một trong các $E_0, \ldots, E_{n-1}$ xảy ra. Vậy $\mathbb{P}(S_n = n - 1) = n \, \mathbb{P}(N = n)$.
:::

Công thức biến một câu hỏi về một thời điểm ngẫu nhiên thành một câu hỏi về tổng của $n$ biến độc lập. Với phân phối Lotka, nó cho $\mathbb{P}(N = 1) = 0.498$, $\mathbb{P}(N = 2) = 0.105$ và $\mathbb{P}(N = 3) = 0.054$. Xác suất để một dòng họ tổng cộng có nhiều nhất 100 người mang họ là $0.868$, và $q = 0.880$.

::: example ex:brp-binary-progeny (Không con hoặc hai con)
Cho $p_2 = p$ và $p_0 = 1 - p$ với $0 < p < 1$. Nếu $k$ thành viên có hai con thì tổng cộng dòng có $1 + 2k$ thành viên, nên $N$ là số lẻ. Với $n = 2k + 1$, tổng $S_n$ bằng $2k$ đúng khi $k$ trong $n$ cá thể có hai con. Vậy
$$ \mathbb{P}(N = 2k + 1) = \frac{1}{2k + 1} \binom{2k + 1}{k} p^k (1 - p)^{k + 1} , \qquad k = 0, 1, 2, \ldots $$
Thừa số $\frac{1}{2k + 1} \binom{2k + 1}{k} = 1, 1, 2, 5, 14, \ldots$ đếm các cây gia đình với $k$ cặp con, trong đó con lớn và con nhỏ được phân biệt. Mỗi cây như vậy có xác suất $p^k (1 - p)^{k+1}$. Với $p = \frac34$, bốn xác suất đầu tiên là $0.2500$, $0.0469$, $0.0176$ và $0.0082$. Tổng $0.3227$ của chúng đã gần $q = \frac13$: một dòng tuyệt chủng thì tuyệt chủng sớm.
:::

::: corollary cor:brp-borel (Phân phối Borel) {lean="none: chứng minh dựa vào công thức Dwass, mà Lean chưa có"}
Với số con có phân phối Poisson với trung bình $m > 0$,
$$ \mathbb{P}(N = n) = e^{-mn} \, \frac{(mn)^{n-1}}{n!} , \qquad n = 1, 2, \ldots $$
Tổng của các số này là $q$, bằng 1 với $m \le 1$. Với $m < 1$, trung bình của $N$ là $\frac{1}{1 - m}$.
:::

::: proof
Biến $S_n$ có phân phối Poisson với trung bình $mn$ (@thm:jd-poisson-sum), nên $\frac1n \mathbb{P}(S_n = n - 1) = \frac1n e^{-mn} \frac{(mn)^{n-1}}{(n-1)!}$. Các khẳng định còn lại đúng với tổng số con cháu nói chung.
:::

@fig:brp-borel so sánh phân phối này với các gia đình mô phỏng. Tại $m = 1$ đuôi là đuôi nặng. Công thức Stirling (@thm:stirling) cho $\mathbb{P}(N = n) \approx \frac{1}{\sqrt{2\pi}} n^{-3/2}$ với $n$ lớn. Vậy $N$ hữu hạn hầu chắc chắn, nhưng trung bình của nó vô hạn, và $\mathbb{P}(N > 1000) = 0.0252$.

::: figure fig:brp-borel {fig=p4-brp-borel width=1.0 panels=2}
Phân phối Borel. (a) Với $m = 0.5$: các xác suất của $N = 1, \ldots, 8$ (các thanh) và các tỉ lệ trong 10 000 gia đình mô phỏng (các chấm). (b) Các đuôi $\mathbb{P}(N > n)$ trên các thang lôgarit. Với $m = 0.5$ và $0.9$, các đường cong uốn xuống. Với $m = 1$, đường cong gần như là một đường thẳng có hệ số góc $-\frac12$. Với $m = 1.2$, nó nằm ngang tại $1 - q = 0.314$.
:::

::: check chk:brp-progeny
1. Hãy tính $\mathbb{P}(N = 3)$ với $p_0 = p_1 = p_2 = \frac13$, bằng công thức và bằng cách liệt kê các cây có ba thành viên.
2. Phép dịch nào của $(-1, 2, -1, -1, 0)$ có tính chất của bổ đề vòng?
3. Vì sao công thức cũng đúng với $m > 1$, khi $N$ có thể vô hạn?
:::

---
title: "Một chứng minh không dùng số phức"
source: content/T3-analytic-number-theory/03-prime-number-theorem/07-anpt-selberg.md
source_hash: "6d41c779"
translator: agent
reviewed_by: ""
---

Phát biểu $\psi(x) \sim x$ không chứa số phức nào. Trong năm mươi năm, mọi chứng minh đều dùng hàm zeta ở gần đường thẳng $\sigma = 1$. Năm 1949, Selberg và Erdős công bố các chứng minh không dùng hàm này [@selberg1949; @erdos1949]. Các chứng minh đó bắt đầu từ một công thức cho các số nguyên tố và các tích của hai số nguyên tố cùng một lúc.

## Một tổng ít dao động

Cho mỗi số nguyên tố $p$ trọng số $\log^2 p$, và cho mỗi tích $pq$ của hai số nguyên tố trọng số $\log p \log q$ với mỗi thứ tự của các thừa số. Vậy $6 = 2 \cdot 3 = 3 \cdot 2$ có trọng số $2 \log 2 \log 3$, và $4 = 2 \cdot 2$ có trọng số $\log^2 2$. Một chương trình tìm được các số sau.

| $x$ | $\sum_{p \le x} \log^2 p$ | $\sum_{pq \le x} \log p \log q$ | tổng | $2x \log x$ | $\frac1x \cdot$ hiệu |
| --- | --- | --- | --- | --- | --- |
| $10^2$ | 309.1 | 177.3 | 486.4 | 921.0 | $-4.3466$ |
| $10^4$ | 81 399.4 | 56 378.0 | 137 777.4 | 184 206.8 | $-4.6429$ |
| $10^6$ | 12 796 869.5 | 10 168 349.2 | 22 965 218.7 | 27 631 021.1 | $-4.6658$ |

Cột cuối vẫn bị chặn. Vậy tổng là $2x \log x$ với một sai số có độ lớn cỡ $x$. @fig:anpt-selberg cho thấy hai phần cộng lại như thế nào.

::: figure fig:anpt-selberg {fig=t3-anpt-selberg width=1}
Trái: trọng số $\log^2 p$ tại mỗi số nguyên tố (vạch nét liền) và trọng số tại mỗi tích của hai số nguyên tố (vạch nét đứt có dấu chấm), với $n \le 60$. Phải: tổng các trọng số tới $x$, chia cho $x$. Đường dày là tổng của tất cả các trọng số, đường mảnh ứng với các số nguyên tố và đường chấm chấm ứng với các tích. Đường nét đứt là $2 \log x$.
:::

::: theorem thm:anpt-selberg (Công thức đối xứng Selberg)
Với $x \ge 2$
$$ \sum_{p \le x} \log^2 p + \sum_{pq \le x} \log p \log q = 2x \log x + O(x) . $$ {#eq:anpt-selberg}
Tổng thứ hai chạy trên mọi cặp có thứ tự $(p, q)$ các số nguyên tố với $pq \le x$. Một cặp có $p = q$ được đếm một lần.
:::

Đây là **công thức đối xứng Selberg**. Chứng minh xét một hàm mà tổng của nó theo các ước là $\log^2$:
$$ \Lambda_2(n) = \Lambda(n) \log n + \sum_{ab = n} \Lambda(a) \Lambda(b) , \qquad \sum_{d \mid n} \Lambda_2(d) = \log^2 n . $$ {#eq:anpt-lambda-two}
Để thấy công thức thứ hai, nhân $\log n = \sum_{d \mid n} \Lambda(d)$ với $\log n = \log d + \log \frac nd$. Phần có $\log d$ là $\sum_{d \mid n} \Lambda(d) \log d$. Trong phần còn lại, $\log \frac nd = \sum_{e \mid n/d} \Lambda(e)$, nên phần này là tổng của $\Lambda(d) \Lambda(e)$ trên mọi $d, e$ với $de \mid n$.

Vậy $\Lambda_2 = \mu * \log^2$ theo phép nghịch đảo Möbius. Một tổng chứa $\mu(d)$ thì khó kiểm soát. Nhưng nếu ta trừ khỏi $\log^2$ một hàm $h$ có các tổng gần như bằng các tổng của $\log^2$, thì phần còn lại nhỏ đến mức cận tầm thường $\lvert \mu(d) \rvert \le 1$ là đủ. Ta chọn $h$ sao cho $\mu * h$ là một hàm đơn giản.

::: proof
*Bước 1. Hai hàm có cùng các tổng.* Với $y \ge 1$, ta so sánh $\sum_{n \le y} \log^2 n$ với một tích phân. Hàm $\log^2$ tăng, nên
$$ \sum_{n \le y} \log^2 n = y \log^2 y - 2y \log y + 2y + O(\log^2 2y) . $$ {#eq:anpt-log-squares}
Bây giờ đặt $h(n) = \tau(n) \log n - 2\gamma\, \tau(n) + 4\gamma^2$. Theo @thm:ands-divisor, $D(t) = \sum_{n \le t} \tau(n) = t \log t + (2\gamma - 1)\, t + O(\sqrt t)$. Phép lấy tổng từng phần cho ta
$$ \sum_{n \le y} \tau(n) \log n = D(y) \log y - \int_1^y \frac{D(t)}{t}\, dt = y \log^2 y + (2\gamma - 2)\, y \log y + (2 - 2\gamma)\, y + O(\sqrt y \log 2y) . $$
Ở đây $\int_1^y (\log t + 2\gamma - 1)\, dt = y \log y + (2\gamma - 2)\, y + O(1)$. Ta trừ $2\gamma D(y)$ và cộng $4\gamma^2 y$. Hệ số của $y \log y$ trở thành $2\gamma - 2 - 2\gamma = -2$. Hệ số của $y$ trở thành $2 - 2\gamma - 2\gamma(2\gamma - 1) + 4\gamma^2 = 2$. Vậy tổng của $h$ có cùng các số hạng chính như @eq:anpt-log-squares, và
$$ \Delta(y) = \sum_{n \le y} \big( \log^2 n - h(n) \big) = O(\sqrt y \log 2y) = O(y^{3/4}) \qquad (y \ge 1) . $$ {#eq:anpt-delta}

*Bước 2. Nghịch đảo Möbius.* Ta có $\tau(n) \log n = 2 \sum_{d \mid n} \log d$, vì các ước $d$ và $\frac nd$ tạo thành các cặp. Vậy $h = \mathbf{1} * k$ với $k(n) = 2 \log n - 2\gamma + 4\gamma^2 \varepsilon(n)$. Khi đó $\Lambda_2 - k = \mu * (\log^2 - h)$, và
$$ \Big\lvert \sum_{n \le x} (\Lambda_2(n) - k(n)) \Big\rvert = \Big\lvert \sum_{d \le x} \mu(d)\, \Delta\Big( \frac xd \Big) \Big\rvert \le C \sum_{d \le x} \Big( \frac xd \Big)^{3/4} \le 4C x , $$
vì $\sum_{d \le x} d^{-3/4} \le \int_0^x t^{-3/4}\, dt = 4 x^{1/4}$. Theo @eq:ands-log-factorial, $\sum_{n \le x} k(n) = 2x \log x + O(x)$ với $x \ge 2$. Vậy
$$ \sum_{n \le x} \Lambda(n) \log n + \sum_{ab \le x} \Lambda(a) \Lambda(b) = 2x \log x + O(x) . $$ {#eq:anpt-selberg-lambda}

*Bước 3. Bỏ các lũy thừa nguyên tố.* Trong tổng thứ nhất, các số hạng $n = p^j$ với $j \ge 2$ đóng góp không quá $(\psi(x) - \theta(x)) \log x \le 8 \sqrt x \log x = O(x)$, theo @eq:anpt-psi-theta. Trong tổng thứ hai, ta bỏ các cặp mà $a$ hoặc $b$ là một lũy thừa $p^j$ với $j \ge 2$. Với $\psi(y) \le 4y$ khi $y \ge 1$, các cặp này đóng góp không quá
$$ 2 \sum_p \sum_{j \ge 2} \log p\; \psi\Big( \frac{x}{p^j} \Big) \le 8x \sum_p \sum_{j \ge 2} \frac{\log p}{p^j} = 8x \sum_p \frac{\log p}{p(p - 1)} = O(x) . $$
Phần còn lại là @eq:anpt-selberg.
:::

Các cặp có $p = q$ chỉ đóng góp $O(\sqrt x \log x)$. Nhưng một cặp có $p \ne q$ phải được đếm hai lần, nếu không thì số hạng chính thay đổi.

::: remark rem:anpt-selberg-series
Vì sao công thức này dễ mà $\psi(x) \sim x$ lại khó? Chuỗi Dirichlet của $\Lambda_2$ là $\frac{\zeta''(s)}{\zeta(s)}$. Tại $s = 1$ hàm này có một cực điểm cấp hai, và cực điểm đó cho $2x \log x$. Một không điểm đơn của $\zeta(s)$ trên đường thẳng $\sigma = 1$ sẽ chỉ cho một cực điểm đơn, tức là một số hạng có độ lớn cỡ $x$. Sai số của công thức đủ lớn để chứa một số hạng như vậy, và vì thế chứng minh của nó không cần biết rằng không có không điểm nào như thế.
:::

## Chứng minh kết thúc như thế nào

Với riêng các số nguyên tố, công thức có dạng sau. Theo phép lấy tổng từng phần, $\sum_{p \le x} \log^2 p = \theta(x) \log x - \int_2^x \frac{\theta(t)}{t}\, dt = \theta(x) \log x + O(x)$. Vậy
$$ \theta(x) \log x + \sum_{p \le x} \log p\; \theta\Big( \frac xp \Big) = 2x \log x + O(x) . $$ {#eq:anpt-selberg-theta}
Nếu $\theta(x)$ quá lớn thì các giá trị $\theta(\frac xp)$ phải quá nhỏ tính trung bình, và ngược lại. Đây là tính đối xứng.

Gọi $\alpha$ và $\beta$ là giới hạn dưới và giới hạn trên của $\frac{\theta(x)}{x}$. Chia cho $x \log x$ và dùng $\sum_{p \le x} \frac{\log p}{p} = \log x + O(1)$ (@thm:ands-mertens). Một dãy các số $x \to \infty$ với $\frac{\theta(x)}{x} \to \beta$ cho ta $\beta + \alpha \le 2$, và một dãy với $\frac{\theta(x)}{x} \to \alpha$ cho ta $\alpha + \beta \ge 2$. Vậy $\alpha + \beta = 2$.

Nếu giới hạn tồn tại thì nó bằng 1. Chứng tỏ $\alpha = \beta$ là bước khó, và bước này cần nhiều hơn tính đối xứng. Trong phần mở đầu bài báo của mình, Selberg kể lại bước này được tìm ra như thế nào. Erdős dùng công thức để chứng minh rằng với mỗi $\delta > 0$ và $x$ lớn, có hơn $K(\delta) \frac{x}{\log x}$ số nguyên tố giữa $x$ và $x + \delta x$. Từ kết quả này Selberg suy ra $\alpha = \beta$. Vậy chứng minh đầu tiên dùng công sức của cả hai người. Sau đó bài báo đưa ra một cách thứ hai, không dùng kết quả của Erdős.

Cách thứ hai làm việc với $R(x) = \theta(x) - x$. Công thức chặn $\frac{\lvert R(x) \rvert}{x}$ bởi một trung bình của các giá trị $\big\lvert \frac nx R(\frac xn) \big\rvert$ với các trọng số $\frac{1}{n \log x}$, sai khác một sai số nhỏ. Hàm $\frac{R(x)}{x}$ thay đổi chậm, và các tích phân của nó theo $\frac{dx}{x}$ bị chặn. Vì thế hàm này không thể mãi giữ cùng một dấu và ở xa 0, và trung bình nhỏ hơn giá trị lớn nhất. Nếu $\limsup \frac{\lvert R(x) \rvert}{x}$ dương thì giới hạn trên này sẽ nhỏ hơn chính nó. Trong @exr:anpt-elementary bạn làm điều này đầy đủ, với $\psi$ thay cho $\theta$.

::: check chk:anpt-selberg
1. Tính $\Lambda_2(n)$ với $n = 1, 2, 4, 6, 30$, và kiểm tra @eq:anpt-lambda-two với $n = 6$.
2. Với những $n$ nào thì $\Lambda_2(n) \ne 0$?
3. Hàm $\log^2$ và hàm $h$ của chứng minh có các tổng gần như nhau. Hãy so sánh $h(1)$ và $h(2)$ với $\log^2 1$ và $\log^2 2$. Hai hàm có gần nhau tại mỗi $n$ không?
:::

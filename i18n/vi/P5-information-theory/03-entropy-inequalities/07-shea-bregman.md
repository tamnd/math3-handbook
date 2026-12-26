---
title: "Cặp ghép hoàn hảo"
source: content/P5-information-theory/03-entropy-inequalities/07-shea-bregman.md
source_hash: "fda918b6"
translator: agent
reviewed_by: ""
---

Năm người ngồi thành một hàng, và mỗi người chuyển đi không quá một ghế hoặc ngồi yên. Có bao nhiêu cách để họ ngồi lại, mỗi ghế một người? Mỗi người ở hai đầu có 2 lựa chọn, mỗi người còn lại có 3 lựa chọn. Tích $2 \cdot 3 \cdot 3 \cdot 3 \cdot 2 = 108$ đếm mọi cách lựa chọn, nhưng phần lớn các cách đó xếp hai người vào cùng một ghế. Một chương trình tìm được 8 cách.

Đây là một câu hỏi về một đồ thị hai phía. Ở một phía là những người, mà ta gọi là các *hàng*, và ở phía kia là các ghế, tức là các *cột*. Hàng $i$ được nối với $r_i$ cột mà hàng này được phép dùng. Các lời giải là các cặp ghép hoàn hảo của đồ thị (@def:perfect-matching). Một cặp ghép như vậy là một song ánh $\sigma$ từ các hàng đến các cột sao cho hàng $i$ và cột $\sigma(i)$ luôn kề nhau.

::: theorem thm:shea-bregman (Định lý Brègman) {lean="none: chưa có trong Mathlib; ở đó permanent của ma trận có tên Matrix.permanent"}
Cho $G$ là một đồ thị hai phía có $n$ hàng và $n$ cột, và gọi $r_1, \ldots, r_n \ge 1$ là các bậc của các hàng. Khi đó $G$ có nhiều nhất
$$ \prod_{i=1}^n (r_i!)^{1/r_i} $$
cặp ghép hoàn hảo.
:::

Đây là **định lý Brègman**. Trong ví dụ trên, cận là $2^{1/2} \cdot 6^{1/3} \cdot 6^{1/3} \cdot 6^{1/3} \cdot 2^{1/2} = 12$, nhỏ hơn 108 rất nhiều. Nếu một hàng có bậc 0, thì không có cặp ghép hoàn hảo nào, và công thức không có nghĩa.

Số cặp ghép hoàn hảo cũng là *permanent*, hay định thức không dấu, $\sum_\sigma \prod_i a_{i \sigma(i)}$ của ma trận có $a_{ij} = 1$ nếu hàng $i$ và cột $j$ kề nhau, và $a_{ij} = 0$ nếu chúng không kề nhau. Đó là công thức của định thức khi bỏ đi các dấu.

## Một thứ tự ngẫu nhiên của các hàng

Cho $\sigma$ là một cặp ghép hoàn hảo ngẫu nhiên có phân phối đều. Nếu $M$ là số các cặp ghép hoàn hảo, thì $\log M = H(\sigma)$. Quy tắc dây chuyền theo thứ tự tự nhiên cho $H(\sigma) \le \sum_i \log r_i$, và như vậy ta chỉ được tích của các số lựa chọn. Ta phải dùng việc một số cột của hàng $i$ đã bị chiếm khi đến lượt hàng này. Có bao nhiêu cột đã bị chiếm thì tùy thuộc vào thứ tự của các hàng. Ý tưởng của Radhakrishnan là chọn thứ tự một cách ngẫu nhiên [@radhakrishnan1997].

Cho $\tau$ là một thứ tự của các hàng, tức là hàng $i$ có lượt $\tau(i) \in \{1, \ldots, n\}$. Ta nói rằng một cột là *tự do* tại lượt của hàng $i$ nếu cột đó khác $\sigma(k)$ với mọi hàng $k$ có $\tau(k) < \tau(i)$. Gọi $N_i(\sigma, \tau)$ là số cột tự do kề với hàng $i$. Cột $\sigma(i)$ luôn là một trong số đó, nên $1 \le N_i(\sigma, \tau) \le r_i$. @fig:shea-bregman cho một ví dụ.

::: figure fig:shea-bregman {fig=p5-shea-bregman width=1.0 panels=2}
Bên trái: năm người và năm ghế với một cặp ghép hoàn hảo (các đường nét đậm). Bên phải: lượt của ba hàng chiếm các ghế kề với hàng 3 trong cặp ghép này, trong $3! = 6$ thứ tự có thể có. Số ghế tự do của hàng 3 là 3 nếu hàng 3 đến lượt đầu tiên, là 2 nếu hàng này đến lượt thứ hai và là 1 nếu hàng này đến lượt cuối cùng.
:::

::: proof
Nếu không có cặp ghép hoàn hảo nào, thì khẳng định đúng, vì tích là số dương. Giả sử $M \ge 1$.

*Một thứ tự cố định.* Cố định $\tau$. Cặp ghép $\sigma$ là danh sách các biến $\sigma(1), \ldots, \sigma(n)$. Ta khai triển $H(\sigma)$ bằng quy tắc dây chuyền theo thứ tự $\tau$. Số hạng của hàng $i$ là entropy của $\sigma(i)$ dưới điều kiện $W_i$, tức là danh sách các cột $\sigma(k)$ của các hàng $k$ có $\tau(k) < \tau(i)$. Mỗi giá trị của $W_i$ xác định các cột tự do, nên $N_i$ là một hàm của $W_i$. Khi biết giá trị này, $\sigma(i)$ là một trong $N_i$ cột tự do của hàng $i$, và entropy của $\sigma(i)$ không vượt quá $\log N_i$. Entropy có điều kiện là trung bình trên các giá trị của $W_i$. Vậy
$$ \log M = H(\sigma) \le \sum_{i=1}^n \mathbb{E}_\sigma \log N_i(\sigma, \tau) . $$ {#eq:shea-fixed-order}

*Trung bình trên các thứ tự.* Vế trái của @eq:shea-fixed-order không phụ thuộc vào $\tau$. Lấy trung bình trên tất cả $n!$ thứ tự. Mọi tổng đều hữu hạn, nên ta có thể đổi thứ tự lấy tổng:
$$ \log M \le \sum_{i=1}^n \frac1M \sum_\sigma \left( \frac1{n!} \sum_\tau \log N_i(\sigma, \tau) \right) . $$ {#eq:shea-mean-order}

*Một cặp ghép và một hàng.* Bây giờ cố định $\sigma$ và $i$, và xét biểu thức trong ngoặc. Mỗi cột trong $r_i$ cột kề với hàng $i$ thuộc về một hàng trong cặp ghép $\sigma$. Gọi $R$ là tập gồm $r_i$ hàng này. Tập $R$ chứa $i$. Một cột kề với hàng $i$ là tự do tại lượt của $i$ khi và chỉ khi hàng trong $R$ được ghép với cột đó không đứng trước $i$. Vậy $N_i(\sigma, \tau)$ là số hàng trong $R$ không đứng trước $i$, kể cả chính $i$. Trong một thứ tự ngẫu nhiên $\tau$, hàng $i$ là hàng thứ nhất của $R$, là hàng thứ hai của $R$, và cứ thế cho đến hàng cuối cùng, mỗi khả năng với xác suất $\frac1{r_i}$. Do đó $N_i(\sigma, \tau)$ nhận mỗi giá trị trong các giá trị $r_i, r_i - 1, \ldots, 1$ với xác suất $\frac1{r_i}$. Biểu thức trong ngoặc là
$$ \frac1{r_i} \sum_{k=1}^{r_i} \log k = \frac{\log(r_i!)}{r_i} . $$
Số này không phụ thuộc vào $\sigma$. Vậy việc lấy trung bình trên $\sigma$ trong @eq:shea-mean-order không thay đổi gì, và $\log M \le \sum_i \frac1{r_i} \log(r_i!)$.
:::

Thứ tự của các bước là quan trọng. Với một thứ tự cố định $\tau$ và $\sigma$ ngẫu nhiên, ta không biết phân phối của $N_i$. Phân phối đó phụ thuộc vào đồ thị. Với $\sigma$ cố định và một thứ tự ngẫu nhiên, phân phối của $N_i$ chỉ phụ thuộc vào $r_i$.

::: example ex:shea-blocks (Các khối)
Cho $G$ gồm hai bản sao rời nhau của $K_{3,3}$, nên $n = 6$ và mọi $r_i = 3$. Mỗi khối có $3! = 6$ cặp ghép hoàn hảo, và $G$ có 36. Cận là $6^{6/3} = 36$. Tổng quát, các bản sao rời nhau của $K_{r,r}$ cho đẳng thức. Chu trình có 6 đỉnh có 2 cặp ghép hoàn hảo, và khi đó cận là $2^{3/2} = 2.83$.

Nếu mọi bậc đều bằng $r$, thì cận nói rằng $M \le (r!)^{n/r}$. Theo công thức Stirling, $(r!)^{1/r}$ xấp xỉ $\frac re$ với $r$ lớn. Vậy tính trung bình mỗi hàng có $\frac re$ lựa chọn thay vì $r$. Đó là thừa số mà ta mất vì các hàng khác chiếm các cột.
:::

Ví dụ về năm người cho thấy một thứ tự cố định có thể làm được gì. Theo thứ tự tự nhiên, các hàng đứng trước hàng $i$ đã chiếm tất cả $i$ ghế đầu tiên trừ một ghế. Vậy mỗi hàng $i \le 4$ luôn có hai ghế tự do, một ghế trong $i$ ghế đầu tiên và ghế $i + 1$, còn hàng 5 có một ghế tự do. Khi đó @eq:shea-fixed-order cho $M \le 2^4 = 16$. Chương trình thử tất cả 120 thứ tự, và thứ tự tốt nhất cho 10.09. Thứ tự ngẫu nhiên cho 12 với đồ thị này và với mọi đồ thị khác có cùng các bậc.

::: check chk:shea-bregman
1. Tính cận cho đồ thị có $n = 3$, trong đó hàng 1 kề với mọi cột, hàng 2 kề với các cột 1 và 2, còn hàng 3 kề với cột 3. Có bao nhiêu cặp ghép hoàn hảo?
2. Vì sao $N_i(\sigma, \tau)$ không bao giờ bằng 0?
3. Chứng minh sẽ hỏng ở chỗ nào nếu ta cố định $\tau$ và khẳng định rằng $N_i$ có phân phối đều trên $\{1, \ldots, r_i\}$?
:::

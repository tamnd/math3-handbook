---
title: "Đếm các mạch"
source: content/D14-computational-complexity/06-circuits/04-ckts-counting.md
source_hash: "11c92d53"
translator: agent
reviewed_by: ""
---

Có $2^{2^n}$ hàm Boole của $n$ biến. Một mạch có ít cổng thì có một mô tả ngắn, nên số mạch như vậy ít hơn nhiều. Năm 1949, C. E. Shannon rút ra kết luận [@shannon1949a]: phần lớn các hàm cần nhiều cổng.

## Phần lớn các hàm là khó

::: theorem thm:ckts-shannon (Shannon) {lean="none: Mathlib chưa có mạch Boole; @exr:ckts-lean chứng minh phép đếm trừu tượng"}
Cho $n \geq 6$. Hơn một nửa số hàm Boole của $n$ biến có cỡ lớn hơn $\dfrac{2^n}{2n}$.
:::

::: proof
Đặt $S = \lfloor 2^n / (2n) \rfloor$, khi đó $S \geq 5$. Một hàm có cỡ không vượt quá $S$ cũng có một mạch với đúng $S$ cổng mà đầu ra là cổng cuối cùng. Để thấy điều đó, ta xóa mọi cổng đứng sau cổng đầu ra, rồi đặt thêm các cổng không dùng đến vào phía trước. Nếu đầu ra là một hằng hoặc một đầu vào, ta cho cổng cuối cùng sao chép nó.

Cổng thứ $i$ có $16$ loại có thể có, và mỗi nút trong hai nút của cổng đó là một trong $2 + n + (i - 1) = n + 1 + i$ nút. Vậy số hàm có cỡ không vượt quá $S$ nhiều nhất là
$$ N(n, S) = \prod_{i=1}^{S} 16 \, (n + 1 + i)^2 . $$ {#eq:ckts-count}
Với $n \geq 6$ ta có $n + 1 \leq \frac{7}{64} 2^n$ và $S \leq \frac{1}{12} 2^n$, nên $n + 1 + S < \frac15 2^n$. Mỗi thừa số của @eq:ckts-count nhỏ hơn $16 \cdot 2^{2n} / 25 < 2^{2n - 0.6}$. Vậy
$$ \log N(n, S) \leq \frac{2^n}{2n} (2n - 0.6) = 2^n - 0.3 \cdot \frac{2^n}{n} \leq 2^n - 3.2 , $$
vì $2^n / n \geq 64 / 6$. Vậy $N(n, S)$ nhỏ hơn một nửa của $2^{2^n}$.
:::

::: example ex:ckts-count (Sáu biến và một trăm biến)
Với $n = 6$, cận của định lý là $64 / 12$, nên $S = 5$. Khi đó $N(6, 5) = 9\,471\,369\,255\,321\,600 \approx 9.5 \cdot 10^{15}$. Số này là tích của $16^5$ với các bình phương của $8, 9, 10, 11, 12$. Có $2^{64} \approx 1.8 \cdot 10^{19}$ hàm. Vậy trong $1900$ hàm, tính trung bình có chưa đến một hàm có mạch với năm cổng. Với sáu cổng, phép đếm không cho gì cả, vì $N(6, 6) \approx 2.6 \cdot 10^{19}$ lớn hơn $2^{64}$.

Với $n = 100$, phần lớn các hàm cần nhiều hơn $2^{100} / 200 > 6 \cdot 10^{27}$ cổng. Số phần tử của một bảng tất cả các giá trị chỉ gấp $200$ lần số đó. @fig:ckts-count cho thấy hai số này với $n = 10$.
:::

::: figure fig:ckts-count {fig=d14-ckts-count width=0.8}
Số $\log N(10, s)$ với $s$ cổng, so với $\log 2^{2^{10}} = 1024$. Với $s = \lfloor 2^{10} / 20 \rfloor = 51$, số đếm nằm xa phía dưới đường nét đứt. Từ $s = 70$ trở đi, số đếm lớn hơn số hàm.
:::

## Mọi hàm đều có một mạch với cỡ gần như vậy

Một hàm là tuyển của không quá $2^n$ hội, mỗi hội ứng với một $x$ có $f(x) = 1$. Mạch này có tới khoảng $n 2^n$ cổng. Ta có thể tiết kiệm thừa số $n^2$.

::: proposition prop:ckts-upper (Một cận trên cho mọi hàm) {lean="none: Mathlib chưa có mạch Boole"}
Mỗi hàm Boole của $n \geq 1$ biến có cỡ không vượt quá $13 \cdot 2^n / n$.
:::

::: proof
Ý tưởng là tính một lần tất cả các hàm của một vài biến, rồi dùng chúng nhiều lần.

Với $n = 1$, một cổng là đủ, và với $n = 3$, bốn cổng là đủ (@sec:ckts-opening). Cho $n = 2$ hoặc $n \geq 4$, và gọi $k \geq 0$ là số nguyên với $\frac n4 < 2^k \leq \frac n2$.

*Tất cả các hàm của $x_1, \dots, x_k$.* Bắt đầu với các hằng và các biến, và thêm một cổng chừng nào cổng đó còn cho một hàm mới của $x_1, \dots, x_k$. Mỗi hàm đều có một mạch nào đó, nên quá trình chỉ dừng khi đã có đủ cả $2^{2^k}$ hàm. Phần này cần ít hơn $2^{2^k} \leq 2^{n/2}$ cổng.

*Phép chọn.* Với mỗi giá trị trong $2^{n-k}$ giá trị của $(x_{k+1}, \dots, x_n)$, hàm $f$ trở thành một hàm của $x_1, \dots, x_k$, và hàm này đã có sẵn. Biến $x_n$ chọn giữa hai giá trị $a$ và $b$ bằng $(x_n \wedge a) \vee (\neg x_n \wedge b)$, gồm ba cổng. Một cây nhị phân đầy đủ với $2^{n-k} - 1$ phép chọn như vậy cho $f(x)$. Phần này cần ít hơn $3 \cdot 2^{n-k} < 12 \cdot 2^n / n$ cổng.

Với $n = 2$ và với $n \geq 4$ ta có $n \leq 2^{n/2}$, nên $2^{n/2} \leq 2^n / n$. Tổng nhỏ hơn $13 \cdot 2^n / n$.
:::

O. B. Lupanov tìm ra hằng số tốt nhất [@lupanov1958].

::: theorem thm:ckts-lupanov (Lupanov) {lean="none: chỉ phát biểu; Mathlib chưa có mạch Boole"}
Có các số $\varepsilon_n$ với $\varepsilon_n \to 0$ sao cho mỗi hàm Boole của $n \geq 1$ biến có cỡ không vượt quá $(1 + \varepsilon_n) \, 2^n / n$.
:::

Chúng tôi chỉ mô tả ý tưởng. Viết các giá trị của $f$ thành một bảng có $2^k$ hàng cho $(x_1, \dots, x_k)$ và $2^{n-k}$ cột cho các biến còn lại, với $k = \lceil 3 \log n \rceil$. Cắt các hàng thành những dải gồm $s = \lceil n - 5 \log n \rceil$ hàng. Trong một dải, một cột chỉ có thể có một trong $2^s$ mẫu. Vậy với mỗi dải và mỗi mẫu, một mạch theo $x_1, \dots, x_k$ là đủ cho mọi cột có mẫu này. Các cổng còn lại cho biết cột nào có mẫu nào. Ở đây có một cổng $\vee$ cho mỗi dải và mỗi cột, tổng cộng khoảng $\frac{2^k}{s} \cdot 2^{n-k} \approx \frac{2^n}{n}$ cổng. Tất cả các phần khác chỉ cần $O(2^n / n^2)$ cổng.

::: example ex:ckts-lupanov (Các dải với bốn biến)
Cho $f$ là hàm có $f(x) = 1$ khi và chỉ khi $(2x_1 + x_2) + (2x_3 + x_4)$ là một số nguyên tố. Các hàng của bảng là $0011$, $0110$, $1101$ và $1010$ (@fig:ckts-lupanov). Lấy các dải gồm hai hàng. Trong dải dưới, các cột $01$ và $11$ có cùng một mẫu: $1$ ở trên $0$. Mẫu này ứng với hàng $x_1 = 1$, $x_2 = 0$, và hai cột đó hợp lại là điều kiện $x_4 = 1$. Vậy phần này của $f$ là $(x_1 \wedge \neg x_2) \wedge x_4$, và ta chỉ trả giá một lần cho hai cột.
:::

::: figure fig:ckts-lupanov {fig=d14-ckts-lupanov width=0.7}
Bảng của hàm trong @ex:ckts-lupanov, được cắt thành hai dải. Trong dải dưới có hai cột có cùng một mẫu.
:::

## Mọi cỡ đều xuất hiện

::: theorem thm:ckts-size-hierarchy (Phân cấp theo cỡ) {lean="none: Mathlib chưa có mạch Boole"}
Cho $n \geq 1$, và gọi $S_n$ là cỡ lớn nhất của một hàm Boole của $n$ biến. Với mỗi số nguyên $s$ có $0 \leq s < S_n$, có một hàm $f$ của $n$ biến với cỡ lớn hơn $s$ và không vượt quá $s + n$.
:::

::: proof
Gọi $h$ là một hàm có cỡ $S_n$. Bắt đầu với hằng $0$, có cỡ $0$, và đổi lần lượt từng giá trị từ $0$ thành $1$ cho đến khi ta được $h$. Nếu $f$ được đổi tại điểm $a$, thì hàm mới là $f \vee m$, trong đó $m$ chỉ bằng $1$ tại $a$. Hàm $m$ là hội của $n$ biểu thức, mỗi biểu thức là một biến hoặc phủ định của một biến. Các phép phủ định được gộp vào các cổng tiếp theo. Vậy $m$ và cổng $\vee$ cuối cùng hợp lại cần thêm không quá $n$ cổng so với $f$.

Vậy cỡ tăng không quá $n$ ở mỗi bước. Lấy hàm đầu tiên trong dãy này có cỡ lớn hơn $s$. Hàm ngay trước đó có cỡ không vượt quá $s$, nên hàm ta lấy có cỡ không vượt quá $s + n$.
:::

## Một hàm mà ta nêu được tên

Theo @thm:ckts-shannon, các hàm khó có ở khắp nơi, nhưng phép đếm không chỉ ra một hàm nào. Với một hàm phụ thuộc vào cả $n$ biến của nó, $n - 1$ cổng là cần thiết (@exr:ckts-all-variables). Một chứng minh của $\mathrm{P} \neq \mathrm{NP}$ dựa vào @cor:ckts-lower-bound cần một tập trong $\mathrm{NP}$ có cỡ tăng nhanh hơn mọi đa thức.

Năm 2022, J. Li và T. Yang chứng minh rằng một hàm cụ thể, tính được trong thời gian đa thức, cần $3.1 \, n - o(n)$ cổng [@liyang2022]. Con số này là một hằng số nhân với $n$, còn hệ quả cần một cận lớn hơn mọi đa thức. Trong một bản thảo ngày 25 tháng 10 năm 2026, OpenAI tuyên bố một thuật toán cho $\mathrm{3SAT}$ với $n$ biến trong thời gian $2^{o(n)}$ [@openai2026an]. Vào ngày 25 tháng 12 năm 2026, tuyên bố này chưa qua phản biện. Theo tuyên bố, kết quả này cho một tập trong lớp $\mathrm{E}$ với một lời sấm trong $\mathrm{NP}$, và tập này cần nhiều hơn $c \, n$ cổng, với mỗi hằng số $c$ và vô hạn số $n$.

::: check chk:ckts-counting
1. Chứng minh của @thm:ckts-shannon dùng việc đầu ra là cổng cuối cùng ở chỗ nào?
2. Chứng minh của @prop:ckts-upper lấy số nguyên $k$ nào với $n = 20$? So sánh $2^{2^k}$ với $2^{n-k}$.
3. Theo @sec:ckts-opening, $S_3 = 4$. @thm:ckts-size-hierarchy cho biết điều gì với $n = 3$ và $s = 3$?
:::

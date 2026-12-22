---
title: "Hàm ước lượng bi quan"
source: content/D4-probabilistic-method/11-derandomization/04-drnd-pessimistic.md
source_hash: "24ea34e7"
translator: agent
reviewed_by: ""
---

Ở mỗi bước, phương pháp cần xác suất có điều kiện của một biến cố xấu, và thường thì xác suất này khó tính. Các chứng minh cũng ít khi tính nó: chúng chặn nó, chẳng hạn bằng cận hợp và một mômen mũ. Năm 1988, P. Raghavan nhận ra rằng một cận như vậy có thể thay cho giá trị chính xác [@raghavan1988].

## Định nghĩa

Cho $a_1, \dots, a_n$ là các lựa chọn ngẫu nhiên độc lập, mỗi lựa chọn có hữu hạn giá trị, và cho $B$ là một biến cố xấu. Như trong @sec:drnd-conditional, $A(a_1, \dots, a_j)$ là biến cố $j$ lựa chọn đầu tiên có các giá trị đã cho. Một tiền tố $(a_1, \dots, a_j)$ là khả dĩ nếu biến cố này có xác suất dương.

::: definition def:drnd-pessimistic (Hàm ước lượng bi quan) {lean="none: conditional probabilities of prefixes in the method of conditional expectations, which is not modeled"}
Một **hàm ước lượng bi quan** cho $B$ là một họ các hàm $U_j(a_1, \dots, a_j)$, với $0 \le j \le n$, xác định trên các tiền tố khả dĩ, có hai tính chất.

1. Cận trên: $\mathbb{P}(B \mid A(a_1, \dots, a_j)) \le U_j(a_1, \dots, a_j)$ với mọi tiền tố khả dĩ.
2. Không tăng: với mọi tiền tố khả dĩ với $j < n$, có một giá trị $a$ của lựa chọn tiếp theo cho một tiền tố khả dĩ với $U_{j+1}(a_1, \dots, a_j, a) \le U_j(a_1, \dots, a_j)$.
:::

Xác suất có điều kiện $\mathbb{P}(B \mid A(a_1, \dots, a_j))$ là một hàm ước lượng bi quan, vì nó là một trung bình có trọng số của các giá trị tiếp theo của nó, như trong @eq:drnd-average. Một hàm ước lượng có ích nếu các giá trị của nó dễ tính.

::: proposition prop:drnd-estimator (Dùng một hàm ước lượng) {lean="none: rests on def:drnd-pessimistic"}
Cho $U$ là một hàm ước lượng bi quan cho $B$ với $U_0 < 1$. Lần lượt chọn $a_1, \dots, a_n$, mỗi lần một giá trị cho một tiền tố khả dĩ và không làm $U$ tăng. Khi đó kết quả $(a_1, \dots, a_n)$ không thuộc $B$.
:::

::: proof
Tính chất 2 cho một giá trị ở mỗi bước, nên các lựa chọn đi được đến cuối. Các giá trị của $U$ không tăng, nên $U_n(a_1, \dots, a_n) \le U_0 < 1$. Biến cố $A(a_1, \dots, a_n)$ cố định mọi lựa chọn, nên nó xảy ra đúng tại kết quả. Do đó $\mathbb{P}(B \mid A(a_1, \dots, a_n))$ bằng 1 nếu kết quả thuộc $B$ và bằng 0 nếu không. Theo tính chất 1, nó nhỏ hơn 1, nên nó bằng 0.
:::

Các hàm ước lượng của chương này là các trung bình có điều kiện $\mathbb{E}[Z \mid A(a_1, \dots, a_j)]$ của một biến ngẫu nhiên $Z \ge 0$ với $Z \ge 1$ trên $B$. Một trung bình như vậy chặn $\mathbb{P}(B \mid A(a_1, \dots, a_j))$ theo @thm:markov-inequality trong không gian có điều kiện, và nó là một trung bình có trọng số của các giá trị tiếp theo của nó. Hàm thế @eq:drnd-potential thuộc loại này.

## Cân bằng một hệ tập

Chương 10 tô màu ngẫu nhiên một hệ tập và nhận được một độ lệch nhỏ (@thm:dsc-random), nhờ bất đẳng thức Hoeffding và cận hợp. Hai bước này cho một hàm ước lượng bi quan.

::: theorem thm:drnd-set-balancing (Cân bằng hệ tập một cách tất định) {lean="none: the statement is about an algorithm and its operation count, which are not modeled"}
Cho $S_1, \dots, S_m$ là các tập con của $[n]$, với $n, m \ge 1$, và đặt $t = \sqrt{2 n \ln(2m)}$. Có một thuật toán tất định tìm một phép tô màu $\chi \colon [n] \to \{-1, 1\}$ với $\lvert \chi(S_i) \rvert < t$ với mọi $i$. Nó dùng $O(nm)$ phép toán trên số thực.
:::

::: proof
Cho $\chi(1), \dots, \chi(n)$ là các dấu đều độc lập, và gọi $B$ là biến cố $\lvert \chi(S_i) \rvert \ge t$ với một $i$ nào đó. Đặt $\lambda = t/n > 0$ và
$$ Z = \sum_{i=1}^{m} e^{-\lambda t} \left( e^{\lambda \chi(S_i)} + e^{-\lambda \chi(S_i)} \right) . $$
Các số hạng đều dương, và số hạng ứng với $i$ ít nhất bằng 1 nếu $\lvert \chi(S_i) \rvert \ge t$. Vậy $Z \ge 1$ trên $B$, và $U_j = \mathbb{E}[Z \mid A(\chi(1), \dots, \chi(j))]$ là một hàm ước lượng bi quan cho $B$.

Cố định $j$ dấu đầu tiên. Gọi $a_i$ là tổng các dấu đã cố định trong $S_i$, và $r_i$ là số điểm của $S_i$ thuộc $\{j+1, \dots, n\}$. Khi đó $e^{\lambda \chi(S_i)}$ bằng $e^{\lambda a_i}$ nhân với $r_i$ thừa số độc lập $e^{\pm \lambda}$ có trung bình $\cosh \lambda$. Theo @prop:jd-functions-independent và @thm:expectation-product-independent,
$$ U_j = \sum_{i=1}^{m} 2 e^{-\lambda t} \cosh(\lambda a_i) \, (\cosh \lambda)^{r_i} . $$ {#eq:drnd-balance-estimator}
Lúc bắt đầu $a_i = 0$ và $r_i \le n$. Các chuỗi của $\cosh x$ và $e^{x^2/2}$ có các số hạng $x^{2k}/(2k)!$ và $x^{2k}/(2^k k!)$, và $(2k)! > 2^k k!$ với $k \ge 2$, nên $\cosh x < e^{x^2/2}$ với $x \ne 0$. Do đó
$$ U_0 \le 2m \, e^{-\lambda t} (\cosh \lambda)^n < 2m \, e^{-\lambda t + \lambda^2 n/2} = 2m \, e^{-t^2/(2n)} = 1 . $$
Theo @prop:drnd-estimator, phép tô màu không bao giờ làm $U$ tăng có $\lvert \chi(S_i) \rvert < t$ với mọi $i$.

Với dấu tiếp theo, chỉ các tập chứa $j+1$ thay đổi: thừa số $\cosh(\lambda a_i) \cosh \lambda$ trở thành $\cosh(\lambda (a_i \pm 1))$. Theo $\cosh(u + v) - \cosh(u - v) = 2 \sinh u \sinh v$,
$$ U_{j+1}(+1) - U_{j+1}(-1) = 4 e^{-\lambda t} \sinh \lambda \sum_{i \colon j+1 \in S_i} (\cosh \lambda)^{r_i - 1} \sinh(\lambda a_i) . $$
Vậy $\chi(j+1) = -1$ nếu tổng dương, và $+1$ nếu không. Với các lũy thừa $(\cosh \lambda)^r$ lưu trong một bảng, mỗi bước dùng $O(m)$ phép toán.
:::

::: algorithm alg:drnd-balance (Cân bằng hệ tập)
1. đặt $\lambda = t/n$, và $a_i = 0$ và $r_i = \lvert S_i \rvert$ với mỗi $i$
2. với $j = 1, \dots, n$, tính $s = \sum_{i \colon j \in S_i} (\cosh \lambda)^{r_i - 1} \sinh(\lambda a_i)$
3. đặt $\chi(j) = -1$ nếu $s > 0$, và $\chi(j) = 1$ nếu không
4. với mỗi $i$ có $j \in S_i$, cộng $\chi(j)$ vào $a_i$ và trừ 1 khỏi $r_i$
:::

Nói cách khác, điểm $j$ nhận dấu đẩy các tổng bộ phận của các tập chứa nó về phía 0, và một tập có tổng bộ phận $a_i$ lớn được tính nhiều nhất. Cận $t$ là cận của phép tô màu ngẫu nhiên. Cận nhỏ hơn của Spencer (@thm:dsc-spencer) cần các công cụ khác (@sec:drnd-limits). @fig:drnd-pessimistic cho thấy một lần chạy.

::: figure fig:drnd-pessimistic {fig=d4-drnd-pessimistic width=1}
@alg:drnd-balance trên 8 tập con ngẫu nhiên của 16 điểm, mỗi điểm thuộc mỗi tập với xác suất 0.8 (hạt giống 2026), nên $t = \sqrt{32 \ln 16} \approx 9.42$. (a) Hàm ước lượng $U_j$ sau khi $j$ dấu đã cố định, từ $U_0 \approx 0.53$ giảm xuống $U_{16} \approx 0.086$, và xác suất chính xác của biến cố xấu khi biết cùng các dấu đó, từ khoảng 0.023 giảm xuống 0 tại $j = 8$. (b) Các tổng $\chi(S_i)$ ở cuối, tất cả nằm trong $[-2, 2]$, ở sâu bên trong $(-t, t)$.
:::

Trong @fig:drnd-pessimistic, hàm ước lượng luôn nằm cao hơn nhiều so với xác suất chính xác, đó là cái giá của cận hợp và mômen mũ. Thuật toán chỉ cần $U_0 < 1$.

## Làm tròn ngẫu nhiên

Raghavan dùng cùng hàm ước lượng này cho một bài toán tổng quát hơn [@raghavan1988]. Nhiều bài toán tối ưu trở thành quy hoạch tuyến tính nếu mỗi biến $x_j \in \{0, 1\}$ được phép nhận mọi giá trị trong $[0, 1]$. Phép làm tròn ngẫu nhiên biến một nghiệm phân số $p$ thành $q \in \{0, 1\}^n$, với $q_j = 1$ với xác suất $p_j$, một cách độc lập. Mỗi ràng buộc tuyến tính có trung bình không đổi, và bất đẳng thức Hoeffding chặn sai lệch của nó. Một hàm ước lượng bi quan làm cho phép làm tròn trở thành tất định (@exr:drnd-lattice); cân bằng hệ tập là trường hợp $p_j = 1/2$.

::: check chk:drnd-pessimistic
1. Tại sao chính xác suất có điều kiện của $B$ là một hàm ước lượng bi quan, và tại sao chương này không dùng nó cho bài toán cân bằng hệ tập?
2. Trong @alg:drnd-balance, điểm $j$ thuộc hai tập với $a_1 = 2$, $r_1 = 3$ và $a_2 = -1$, $r_2 = 1$. Nó nhận dấu nào?
3. Với $n = 16$ và $m = 8$, tính $t$ và $\lambda$.
:::

---
title: Tốc độ tăng mũ
source: content/D2-combinatorics/11-coefficient-asymptotics/01-acf-exponential-growth.md
source_hash: "99e5c640"
translator: agent
reviewed_by: ""
---

D1 đã so sánh các dãy bằng ký hiệu O lớn (@def:big-o). Chương này muốn nhiều hơn: một công thức $b_n$ với $a_n / b_n \to 1$. Trong trường hợp này ta viết $a_n \sim b_n$, và nói rằng $a_n$ [tương đương tiệm cận]{.idx} với $b_n$. Ví dụ, các số Fibonacci thỏa mãn $F_n \sim \varphi^n / \sqrt5$ với $\varphi = (1 + \sqrt5)/2$, và các số Catalan thỏa mãn $C_n \sim 4^n / (\sqrt\pi \, n^{3/2})$. Phần lớn các công thức của chương này có dạng
$$ a_n \sim C \, K^n n^{\beta} , $$ {#eq:acf-shape}
với ba phần có độ lớn khác nhau. Thừa số mũ $K^n$ là lớn nhất, thừa số $n^\beta$ tăng chậm hơn, và hằng số $C$ đến sau cùng. Mục này tìm $K$.

## Tốc độ tăng

::: definition def:acf-growth-rate (Tốc độ tăng mũ) {lean="none: thư viện này chỉ có định nghĩa cho dãy số thực và tốc độ tăng hữu hạn"}
Một dãy $(a_n)$ các số thực hoặc phức có **tốc độ tăng mũ** $K \ge 0$ khi với mỗi $\varepsilon > 0$:

1. $\lvert a_n \rvert \le (K + \varepsilon)^n$ với mọi $n$ đủ lớn, và
2. $\lvert a_n \rvert \ge (K - \varepsilon)^n$ với vô hạn $n$.

Nếu các số $\lvert a_n \rvert^{1/n}$ không bị chặn, tốc độ tăng là $\infty$.
:::

Mỗi dãy có đúng một tốc độ tăng: đó là giới hạn lớn nhất của một dãy con của $\lvert a_n \rvert^{1/n}$, tức là giới hạn trên của N1. Khi $\lvert a_n \rvert^{1/n}$ có giới hạn, tốc độ tăng là giới hạn này. Một thừa số làm thay đổi tốc độ tăng ít hơn mọi $(1 + \varepsilon)^n$ thì bị mất: $n^3 2^n$ và $2^n / n$ đều có tốc độ tăng 2, vì $n^{3/n} \to 1$. Vậy tốc độ tăng thấy $K$ trong @eq:acf-shape và không thấy gì hơn.

::: example ex:acf-catalan-growth (Các số Catalan)
Hệ số nhị thức trung tâm $\binom{2n}{n}$ là số lớn nhất trong $2n + 1$ số $\binom{2n}{k}$, mà tổng của chúng là $4^n$. Vậy $4^n / (2n + 1) \le \binom{2n}{n} \le 4^n$. Với $C_n = \binom{2n}{n} / (n + 1)$,
$$ \frac{4^n}{(n + 1)(2n + 1)} \le C_n \le 4^n , $$
và căn bậc $n$ của cả hai vế dần tới 4. Vậy các số Catalan có tốc độ tăng 4. Các giai thừa có tốc độ tăng $\infty$, vì $n! \ge (n/2)^{n/2}$. Các số Bell cũng tăng nhanh hơn mọi $K^n$, và các số $B_n / n!$ có tốc độ tăng 0, như @sec:acf-saddle-bound chỉ ra. Với các số đếm đối tượng có nhãn, hàm sinh mũ là hàm tự nhiên để nghiên cứu.
:::

## Tỉ số

Các thương $a_{n+1} / a_n$ dễ tính, và chúng thường tìm ra tốc độ tăng.

::: lemma lem:acf-ratio (Phép thử tỉ số cho tốc độ tăng)
Cho $a_n > 0$, và giả sử $a_{n+1} / a_n \to K$. Khi đó $a_n^{1/n} \to K$.
:::

::: proof
Cho $\varepsilon > 0$, và chọn $N$ với $K - \varepsilon \le a_{m+1}/a_m \le K + \varepsilon$ khi $m \ge N$. Nhân các cận này với $m = N, \dots, n - 1$:
$$ a_N (K - \varepsilon)^{n - N} \le a_n \le a_N (K + \varepsilon)^{n - N} . $$
Lấy căn bậc $n$. Vì $c^{1/n} \to 1$ với mỗi hằng số $c > 0$, căn bậc $n$ của hai vế dần tới $K - \varepsilon$ và $K + \varepsilon$. Vậy $K - 2\varepsilon \le a_n^{1/n} \le K + 2\varepsilon$ với mọi $n$ đủ lớn.
:::

::: lean lem:acf-ratio
:::

Chiều ngược lại không đúng. Dãy với $a_n = 2^n$ khi $n$ chẵn và $a_n = 2^{n+1}$ khi $n$ lẻ có $a_n^{1/n} \to 2$, nhưng các tỉ số của nó lần lượt là 4 và 1. @fig:acf-ratio cho thấy các tỉ số của ba dãy trong cuốn sách này. Các tỉ số của các số Fibonacci đạt tới $\varphi$ nhanh. Các tỉ số của các số Catalan là $C_{n+1}/C_n = 2(2n + 1)/(n + 2) = 4 - 6/(n + 2)$, và chúng tiến tới 4 chỉ như $1/n$.

::: figure fig:acf-ratio {fig=d2-acf-ratio width=0.9}
Các tỉ số $a_{n+1}/a_n$ của các số Catalan, các số Motzkin và các số Fibonacci, với $n$ tới 40, với các đường nét đứt tô màu tại các tốc độ tăng 4, 3 và $\varphi \approx 1.618$ của chúng. Các tỉ số Fibonacci trùng với $\varphi$ tới ba chữ số từ $n = 8$. Hai dãy kia tiến tới giới hạn của chúng từ phía dưới như $1/n$.
:::

Sự tiến tới chậm có một ý nghĩa. Nếu $a_n \sim C K^n n^\beta$ và các tỉ số có một khai triển theo $1/n$, thì
$$ \frac{a_{n+1}}{a_n} = K \Bigl( 1 + \frac{1}{n} \Bigr)^{\beta} \bigl( 1 + o(1/n) \bigr) = K \Bigl( 1 + \frac{\beta}{n} + o(1/n) \Bigr) . $$
Với các số Catalan, $4 - 6/(n + 2) = 4 (1 - \frac{3}{2n} + \dots)$, nên các tỉ số dự đoán $\beta = -3/2$. Các tỉ số của các số Fibonacci dần tới $\varphi$ nhanh theo cấp số nhân, và $\beta$ dự đoán là 0. Các tỉ số là một thí nghiệm nhanh để đoán @eq:acf-shape, và phần còn lại của chương chứng minh những dự đoán như vậy từ hàm sinh.

## Hàm sinh hữu tỉ

Chương 6 tìm tốc độ tăng của một dãy có hàm sinh hữu tỉ từ nghiệm của mẫu số có giá trị tuyệt đối nhỏ nhất (@eq:tfm-dominant). Mệnh đề sau là dạng tổng quát của quy tắc này cho tốc độ tăng.

::: proposition prop:acf-rational-growth (Tốc độ tăng của một hàm hữu tỉ) {lean="none: needs partial fractions over `ℂ`"}
Cho $A(x) = P(x)/Q(x)$, trong đó các đa thức $P$ và $Q$ không có nghiệm chung, $Q(0) \ne 0$, và $Q$ có nghiệm. Cho $\rho$ là giá trị tuyệt đối nhỏ nhất của một nghiệm phức của $Q$. Khi đó các hệ số $a_n$ của $A$ có tốc độ tăng mũ $1/\rho$.
:::

::: proof
Theo phân tích thành phân thức đơn giản (@rem:gf-partial-fractions), với $n$ lớn hơn $\deg P$,
$$ a_n = \sum_{i} q_i(n) \, \lambda_i^n , $$
trong đó các $1/\lambda_i$ là các nghiệm khác nhau của $Q$ và $q_i$ là một đa thức có bậc nhỏ hơn bội của nghiệm một đơn vị. Không $q_i$ nào bằng 0, vì $P$ và $Q$ không có nghiệm chung. Cận trên của @def:acf-growth-rate rõ ràng từ tổng này: $\lvert a_n \rvert \le c \, n^{d} \rho^{-n}$ với các hằng số $c$ và $d$.

Với cận dưới, cho $d$ là bậc lớn nhất của các $q_i$ với $\lvert \lambda_i \rvert = 1/\rho$, và cho $c_i$ là hệ số của $n^d$ trong các $q_i$ này. Nó bằng 0 với một số đa thức trong đó, và khác 0 với ít nhất một đa thức. Viết $\lambda_i = \omega_i / \rho$ với $\lvert \omega_i \rvert = 1$. Khi đó
$$ \frac{a_n \rho^n}{n^d} = S(n) + o(1), \qquad S(n) = \sum_i c_i \, \omega_i^n . $$
Trung bình của $\lvert S(n) \rvert^2$ trên $n = 0, \dots, N - 1$ là
$$ \sum_i \lvert c_i \rvert^2 + \sum_{i \ne j} c_i \bar c_j \, \frac1N \sum_{n=0}^{N-1} (\omega_i / \omega_j)^n . $$
Mỗi tổng bên trong là một tổng cấp số nhân với công bội $\omega_i/\omega_j \ne 1$ trên đường tròn đơn vị, nên nó bị chặn và phần thứ hai dần tới 0. Vậy trung bình dần tới $\sum \lvert c_i \rvert^2 > 0$, và $\lvert S(n) \rvert \ge \delta$ với một $\delta > 0$ nào đó và vô hạn $n$. Với các $n$ này và đủ lớn, $\lvert a_n \rvert \ge \tfrac{\delta}{2} n^d \rho^{-n}$, ít nhất là $(1/\rho - \varepsilon)^n$.
:::

Các nghiệm của $Q$ phải được xét trong tập số phức. Hàm $1/(1 + x^2)$ xác định và trơn trên toàn bộ trục thực, nhưng các hệ số của nó là $1, 0, -1, 0, 1, \dots$, với tốc độ tăng 1. Lý do là cặp nghiệm $\pm i$ của $1 + x^2$. Đây là nguyên lý thứ nhất của chương: các điểm của mặt phẳng phức nơi hàm sinh không còn xác định, tức là các [điểm kỳ dị]{.idx} của nó, cho tốc độ tăng, và các điểm gần nhất là quan trọng. Mục tiếp theo, một mục Liên kết tới N1, làm điều này chính xác cho mọi chuỗi lũy thừa, và @sec:acf-poles thêm thừa số $n^\beta$ cho các hàm hữu tỉ.

::: check chk:acf-exponential-growth
1. Tìm tốc độ tăng của $n^2 3^n$, của $\binom{3n}{n}$, và của dãy bằng $5^n$ khi $n$ chẵn và bằng 0 khi $n$ lẻ.
2. Các tỉ số của một dãy dương là $a_{n+1}/a_n = 3 - 15/(2n) + O(1/n^2)$. Chúng gợi ý $K$ và $\beta$ nào trong @eq:acf-shape?
3. Tìm tốc độ tăng của các hệ số của $1/(1 - x - 2x^2)$ và của $1/(4 + x^2)$.
:::

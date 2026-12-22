---
title: Bài tập
source: content/D1-discrete-mathematics/07-generating-functions/exercises.md
source_hash: "6965c2ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:gf-simple-series {level=1}
Viết hàm sinh thường của mỗi dãy $(a_n)_{n \ge 0}$ dưới dạng một phân thức của các đa thức.

1. $1, 0, 1, 0, 1, 0, \dots$
2. $a_n = 3^n$.
3. $a_n = n + 2$.
4. $0, 0, 1, 1, 1, \dots$
5. $a_n = (-1)^n (n + 1)$.
:::

::: exercise exr:gf-read-coefficients {level=1}
Tìm hệ số của $x^n$ trong mỗi chuỗi, với mỗi $n \ge 0$.

1. $\frac{1}{1 - 5x}$.
2. $\frac{x^3}{(1 - x)^2}$.
3. $\frac{(1 + x)^2}{1 - x}$.
4. $\frac{1}{1 - x^3}$.
:::

::: exercise exr:gf-small-catalan {level=1}
1. Tính $C_5$, $C_6$ và $C_7$ từ $C_0, \dots, C_4$ bằng quy tắc @eq:gf-catalan-rule.
2. Vẽ hai cây nhị phân có hai nút, và tìm các đường Dyck của chúng bằng ánh xạ $w$ của Mục 4.
3. Vẽ năm phép tam giác phân của một ngũ giác lồi.
:::

::: exercise exr:gf-small-partitions {level=1}
1. Liệt kê 11 phân hoạch của 6.
2. Đánh dấu các phân hoạch của 6 thành các phần phân biệt và các phân hoạch thành các phần lẻ, và kiểm tra @thm:odd-equals-distinct với $n = 6$.
3. Có bao nhiêu phân hoạch của 8 có mọi phần bằng 1 hoặc 2? Kiểm tra câu trả lời của bạn bằng công thức của Mục 3.
:::

::: exercise exr:gf-solve-recurrences {level=2}
Giải mỗi hệ thức truy hồi bằng hàm sinh và phân thức đơn giản.

1. $a_n = 5a_{n-1} - 6a_{n-2}$ với $n \ge 2$, với $a_0 = 0$ và $a_1 = 1$.
2. $a_n = 6a_{n-1} - 9a_{n-2}$ với $n \ge 2$, với $a_0 = 1$ và $a_1 = 6$.
3. $a_n = a_{n-1} + 2^n$ với $n \ge 1$, với $a_0 = 1$.
:::

::: exercise exr:gf-change {level=2}
1. Viết hàm sinh cho số $c_n$ các cách trả $n$ xu bằng các đồng 2 xu và 3 xu.
2. Tính $c_0, \dots, c_{12}$ từ tích của hai chuỗi.
3. Chứng minh rằng $c_n$ là số các số nguyên $e$ với $0 \le e \le n/3$ và $n - 3e$ chẵn.
4. Có bao nhiêu cách trả 20 xu bằng các đồng 1, 5 và 10 xu?
:::

::: exercise exr:gf-sum-of-squares {level=2}
Với một chuỗi $A(x)$, chuỗi $x A'(x)$ có các hệ số $n a_n$.

1. Dùng điều này hai lần, bắt đầu từ $\frac{1}{1 - x}$, để chứng minh rằng $\sum_{n \ge 0} n^2 x^n = \frac{x(1 + x)}{(1 - x)^3}$.
2. Chia cho $1 - x$ và dùng @eq:gf-negative-powers để chứng minh rằng $1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$.
:::

::: exercise exr:gf-egf-basics {level=2}
1. Tìm các hàm sinh mũ của các dãy $2^n$, $n$ và $(n + 1)!$.
2. Gọi $w_n$ là số các từ độ dài $n$ trên bảng chữ cái $\{a, b, c\}$ có một số chẵn chữ $a$. Giải thích vì sao hàm sinh mũ của $(w_n)$ là $\frac{E(x) + E(-x)}{2} \cdot E(2x)$, và suy ra $w_n = \frac{3^n + 1}{2}$.
:::

::: exercise exr:gf-partitions-compute {level=2 compute=true}
Viết một chương trình tính $p(0), \dots, p(1000)$ với số nguyên lớn theo hai cách: bằng @alg:partition-numbers, và bằng hệ thức truy hồi ngũ giác
$$ p(n) = \sum_{j \ge 1} (-1)^{j+1} \Bigl( p\bigl(n - \tfrac{j(3j - 1)}{2}\bigr) + p\bigl(n - \tfrac{j(3j + 1)}{2}\bigr) \Bigr) , $$
trong đó $p(m) = 0$ với $m < 0$. @exr:gf-pentagonal chứng minh hệ thức truy hồi này.

1. Kiểm tra rằng hai cách cho cùng kết quả, và so sánh thời gian chạy của chúng.
2. Tìm $n$ nhỏ nhất mà $p(n)$ không vừa trong một số nguyên có dấu 64 bit.
3. Ramanujan nhận thấy $p(5k + 4)$ chia hết cho 5. Kiểm tra điều này với $5k + 4 \le 1000$.
4. Tính số các phân hoạch của 100 thành các phần phân biệt, với các nhân tử của @eq:gf-distinct-product.
:::

::: exercise exr:gf-catalan-lean {level=2 lean=true}
Trong Mathlib, `catalan : ℕ → ℕ` được định nghĩa bằng quy tắc @eq:gf-catalan-rule, chính là định lý `catalan_succ`. Định lý `catalan_eq_centralBinom_div` nói rằng `catalan n = n.centralBinom / (n + 1)` với mỗi `n : ℕ`, trong đó `Nat.centralBinom n` là $\binom{2n}{n}$ và `/` là phép chia số tự nhiên.

1. Phát biểu @thm:catalan-formula cho mọi $n$ trong Lean, và chứng minh nó từ `catalan_eq_centralBinom_div`.
2. Chứng minh `catalan 4 = 14`.
3. Phép chia trong `/` làm tròn xuống. Dùng `succ_mul_catalan_eq_centralBinom`, định lý nói rằng `(n + 1) * catalan n = n.centralBinom`, để giải thích vì sao việc làm tròn không ảnh hưởng ở đây.
:::

::: lean exr:gf-catalan-lean
:::

::: exercise exr:gf-catalan-binomial {level=2}
(Liên kết tới N1, không bắt buộc.) Mục 7 viết $C_n = -\frac12 \binom{1/2}{n+1} (-4)^{n+1}$ với hệ số của chuỗi nhị thức (@def:ps-binomial-series). Tính $\binom{1/2}{m}$ với $m \ge 1$ dưới dạng một phân thức của các giai thừa, và chứng minh rằng công thức cho $\frac{1}{n+1}\binom{2n}{n}$.
:::

::: exercise exr:gf-central-binomial {level=3}
Đặt $B(x) = \sum_{n \ge 0} \binom{2n}{n} x^n$.

1. Chứng minh rằng $(1 - 4x) B'(x) = 2 B(x)$.
2. Chứng minh rằng đạo hàm của $(1 - 4x) B(x)^2$ bằng 0, và suy ra $B(x)^2 = \frac{1}{1 - 4x}$.
3. Suy ra $\sum_{k=0}^{n} \binom{2k}{k} \binom{2n - 2k}{n - k} = 4^n$ với mỗi $n \ge 0$.
:::

::: exercise exr:gf-motzkin {level=3}
Một đường Motzkin độ dài $n$ đi từ $(0, 0)$ tới $(n, 0)$ với các bước $(1, 1)$, $(1, -1)$ và $(1, 0)$ và không bao giờ xuống dưới trục. Gọi $M_n$ là số các đường như vậy, với $M_0 = 1$, và $M(x) = \sum M_n x^n$.

1. Cắt một đường tại bước đầu tiên của nó để chứng minh rằng $M(x) = 1 + x M(x) + x^2 M(x)^2$.
2. Đặt $D(x) = 1 - x - 2x^2 M(x)$. Chứng minh rằng $D(x)^2 = 1 - 2x - 3x^2$.
3. Làm theo chứng minh của @thm:catalan-formula để chứng minh rằng $(n + 2) M_n = (2n + 1) M_{n-1} + 3(n - 1) M_{n-2}$ với $n \ge 2$, và tính $M_0, \dots, M_6$.
:::

::: exercise exr:gf-glaisher-three {level=3}
Cho $n \ge 0$. Chứng minh rằng số các phân hoạch của $n$ không có phần nào chia hết cho 3 bằng số các phân hoạch của $n$ trong đó không phần nào xuất hiện từ ba lần trở lên.

1. Chứng minh điều này bằng hàm sinh, từ $1 + x^k + x^{2k} = \frac{1 - x^{3k}}{1 - x^k}$.
2. Chứng minh điều này bằng một song ánh theo kiểu chứng minh của Glaisher.
3. Liệt kê cả hai loại phân hoạch với $n = 6$.
:::

::: exercise exr:gf-involutions {level=3}
Một phép đối hợp của $[n]$ là một hoán vị $\sigma$ với $\sigma(\sigma(i)) = i$ với mỗi $i$. Gọi $t_n$ là số các phép đối hợp, với $t_0 = 1$, và gọi $\hat{T}(x)$ là hàm sinh mũ của $(t_n)$.

1. Xét ảnh của $n$ để chứng minh rằng $t_n = t_{n-1} + (n - 1) t_{n-2}$ với $n \ge 2$.
2. Suy ra $\hat{T}'(x) = (1 + x) \hat{T}(x)$.
3. Đặt $G(x) = E(x) \cdot \sum_{k \ge 0} \frac{x^{2k}}{2^k k!}$. Chứng minh rằng $G'(x) = (1 + x) G(x)$, và suy ra $\hat{T}(x) = G(x)$.
4. Suy ra $t_n = \sum_{k} \frac{n!}{k! \, 2^k (n - 2k)!}$, và giải thích tổng này bằng cách đếm các phép đối hợp có $k$ cặp.
:::

::: exercise exr:gf-sicherman {level=3}
Tìm hai con xúc xắc, mỗi con sáu mặt, khác với hai con xúc xắc thông thường, sao cho mỗi tổng từ 2 tới 12 xuất hiện theo số cách bằng với khi dùng hai con xúc xắc thông thường (@ex:gf-dice). Mỗi mặt hiện một số nguyên dương. Dùng phân tích nhân tử $x + x^2 + \dots + x^6 = x (1 + x)(1 + x + x^2)(1 - x + x^2)$.
:::

::: exercise exr:gf-bell-egf {level=3}
Gọi $B_n$ là số các phân hoạch của $[n]$ thành các khối khác rỗng, với $B_0 = 1$, và gọi $\hat{B}(x)$ là hàm sinh mũ của nó.

1. Dùng @eq:gf-stirling-egf để chứng minh rằng $\hat{B}(x) = \sum_{k \ge 0} \frac{(E(x) - 1)^k}{k!}$.
2. Chứng minh rằng $\hat{B}'(x) = E(x) \hat{B}(x)$.
3. Suy ra $B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k$, và tính $B_0, \dots, B_6$. Hãy cho thêm một chứng minh bằng đếm cho quy tắc này.
:::

::: exercise exr:gf-partition-radius {level=3}
(Liên kết tới N1, không bắt buộc.) Bài tập này chứng minh rằng chuỗi @eq:gf-euler-product có bán kính hội tụ 1.

1. Cho $0 < x < 1$ và $K \ge n$. Chứng minh rằng $p(n) x^n \le \prod_{k=1}^{K} \frac{1}{1 - x^k}$, trong đó vế phải giờ là một số.
2. Chứng minh rằng $-\ln(1 - t) \le \frac{t}{1 - t}$ với $0 \le t < 1$.
3. Suy ra $p(n) \le x^{-n} \exp\bigl( \frac{x}{(1 - x)^2} \bigr)$ với mỗi $0 < x < 1$.
4. Suy ra $\limsup p(n)^{1/n} \le 1$, và bán kính bằng 1.
:::

::: exercise exr:gf-pentagonal {level=4 source=franklin1881}
Bài tập này chứng minh định lý số ngũ giác của Euler bằng song ánh của F. Franklin [@franklin1881]:
$$ \prod_{k \ge 1} (1 - x^k) = 1 + \sum_{j \ge 1} (-1)^j \bigl( x^{j(3j-1)/2} + x^{j(3j+1)/2} \bigr) = 1 - x - x^2 + x^5 + x^7 - x^{12} - x^{15} + \dots . $$

1. Chứng minh rằng hệ số của $x^n$ ở vế trái là $q_e(n) - q_o(n)$, trong đó $q_e(n)$ và $q_o(n)$ đếm các phân hoạch của $n$ thành một số chẵn và một số lẻ các phần phân biệt.
2. Cho $\lambda$ là một phân hoạch thành các phần phân biệt. Gọi $s$ là phần nhỏ nhất của nó, và gọi $\sigma$ là số $r$ lớn nhất sao cho $\lambda_1, \dots, \lambda_r$ là $\lambda_1, \lambda_1 - 1, \dots, \lambda_1 - r + 1$. Nếu $s \le \sigma$, bỏ phần nhỏ nhất và cộng 1 vào mỗi phần trong $s$ phần lớn nhất. Nếu $s > \sigma$, trừ 1 khỏi mỗi phần trong $\sigma$ phần lớn nhất và thêm một phần nhỏ nhất mới là $\sigma$. Chứng minh rằng ánh xạ này thay đổi số phần đi một và là ngược của chính nó, trừ một vài $\lambda$ mà tại đó nó thất bại.
3. Chứng minh rằng ánh xạ chỉ thất bại khi $n = \frac{j(3j - 1)}{2}$ hoặc $n = \frac{j(3j + 1)}{2}$, tại một phân hoạch, có $j$ phần. Suy ra định lý.
4. Nhân định lý với @eq:gf-euler-product để chứng minh hệ thức truy hồi ngũ giác của @exr:gf-partitions-compute.
:::

## Cùng trao đổi

- Trong chương này $x$ là một ký hiệu và không bao giờ là một số, trừ ở Mục 7. Hãy thảo luận điều gì sẽ hỏng trong các chứng minh ở Mục 4 và Mục 5 nếu $x$ buộc phải là một số.
- Mục 5 có hai chứng minh của @thm:odd-equals-distinct. Chứng minh nào giải thích được nhiều hơn với bạn, và chứng minh nào dễ tìm hơn cho một đẳng thức mới?
- Ba họ ở Mục 4 tuân theo cùng quy tắc với các cây nhị phân. Cùng một người bạn, hãy tìm một họ thứ tư, và tìm cách cắt cho ra quy tắc đó.
- Khi nào bạn chọn hàm sinh thường và khi nào chọn hàm sinh mũ? Hãy thử quy tắc của bạn trên các từ của @exr:gf-egf-basics và trên bài đổi tiền của @exr:gf-change.
- Các số phân hoạch tăng nhanh hơn mọi lũy thừa của $n$ và chậm hơn mọi $c^n$ với $c > 1$. Hãy thảo luận tốc độ tăng như vậy có ý nghĩa gì với một chương trình liệt kê mọi phân hoạch của $n$.

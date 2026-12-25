---
title: Hàm sinh hữu tỉ
source: content/D2-combinatorics/06-transfer-matrix/01-tfm-rational.md
source_hash: "c9e76238"
translator: agent
reviewed_by: ""
---

Một hàm sinh là hữu tỉ khi nó là một thương $P(x)/Q(x)$ của hai đa thức với $Q(0) \ne 0$. D1 đã chứng minh rằng đây đúng là các hàm sinh của các dãy thỏa mãn một hệ thức truy hồi tuyến tính hệ số hằng kể từ một chỉ số nào đó. Mục này nhắc lại kết quả đó và nghiên cứu trường hợp các nghiệm của $Q$ là các căn của đơn vị. Khi đó các hệ số là các đa thức theo $n$ thay đổi theo số dư của $n$, như trong việc đếm các cách trả một số tiền bằng đồng xu.

## Hệ thức truy hồi và phân thức

Theo @thm:gf-rational, một dãy $(a_n)$ thỏa mãn $a_n = c_1 a_{n-1} + \dots + c_k a_{n-k}$ với $n \ge k$ đúng khi hàm sinh của nó là $P(x)/Q(x)$ với $Q(x) = 1 - c_1 x - \dots - c_k x^k$ và $\deg P < k$. Nếu quy tắc chỉ đúng với $n \ge k + d$, cùng chứng minh đó cho $\deg P < k + d$. Nhờ phân thức đơn giản (@rem:gf-partial-fractions), D1 khi đó đã viết $a_n$ thành tổng các số hạng $q_i(n) r_i^n$, mỗi số hạng ứng với một nghiệm $1/r_i$ của $Q$, trong đó $q_i$ là một đa thức bậc nhỏ hơn bội của nghiệm.

Hai điều suy ra từ đây, và ta dùng chúng suốt chương. Mẫu số $Q(x)$ cho hệ thức truy hồi, nên chỉ cần biết $Q$ và vài số hạng đầu. Và số hạng có $|r_i|$ lớn nhất quyết định tốc độ tăng của $a_n$. Phần còn lại của chương tìm $Q$ dưới dạng một định thức, mà không cần viết hệ thức truy hồi trước.

## Tựa đa thức

Một số số đếm là các đa thức theo $n$ phụ thuộc vào số dư của $n$. Số phân hoạch của $n$ thành nhiều nhất hai phần là $\lfloor n/2 \rfloor + 1$, tức là $n/2 + 1$ với $n$ chẵn và $n/2 + 1/2$ với $n$ lẻ.

::: definition def:tfm-quasipolynomial (Tựa đa thức)
Một hàm $f$ từ các số nguyên $n \ge 0$ vào các số phức là một **tựa đa thức** nếu có một số nguyên $N \ge 1$ và các đa thức $f_0, \dots, f_{N-1}$ với $f(n) = f_i(n)$ mỗi khi $n \equiv i \pmod N$. Số $N$ là một chu kỳ của $f$, và bậc lớn nhất của các $f_i$ là bậc của $f$.
:::

::: lean def:tfm-quasipolynomial
:::

Một hàm tuần hoàn, như $(-1)^n$ hay $\zeta^n$ với một căn của đơn vị $\zeta$, là một tựa đa thức bậc 0. Các tích của nó với các đa thức, như $n (-1)^n$, và các tổng của những tích như vậy cũng thế. Định lý tiếp theo nói rằng đó là tất cả các ví dụ mà một hàm hữu tỉ có thể cho.

::: theorem thm:tfm-quasipolynomial (Tựa đa thức và căn của đơn vị) {lean="none: partial fractions over roots of unity, long"}
Cho $A(x) = \sum_n a_n x^n = P(x)/Q(x)$, trong đó $\deg P < \deg Q$ và mỗi nghiệm của $Q$ là một căn của đơn vị. Khi đó $a_n$ là một tựa đa thức. Nếu $\zeta^N = 1$ với mỗi nghiệm $\zeta$ của $Q$, thì $N$ là một chu kỳ. Bậc nhỏ hơn bội lớn nhất của một nghiệm của $Q$.
:::

::: proof
Vì $Q(0) \ne 0$, mỗi nghiệm của $Q$ là một số $1/r$, và $1/r$ là một căn của đơn vị đúng khi $r$ là một căn của đơn vị. Theo @rem:gf-partial-fractions, $P/Q$ là tổng các số hạng $b/(1 - r x)^j$ với $j$ nhiều nhất bằng bội của nghiệm $1/r$. Theo @eq:gf-negative-powers,
$$ [x^n] \frac{b}{(1 - r x)^j} = b \binom{n + j - 1}{j - 1} r^n . $$
Ở đây $\binom{n + j - 1}{j - 1}$ là một đa thức theo $n$ bậc $j - 1$, và $r^n$ chỉ phụ thuộc vào $n$ modulo $N$, vì $r^N = 1$. Vậy mỗi số hạng, và do đó $a_n$, là một tựa đa thức chu kỳ $N$ và bậc nhỏ hơn $j$ lớn nhất.
:::

Chiều ngược lại cũng đúng: hàm sinh của một tựa đa thức chu kỳ $N$ và bậc $d$ là $P(x)/(1 - x^N)^{d+1}$ với $\deg P < N(d + 1)$. @exr:tfm-converse yêu cầu chứng minh điều này.

## Trả tiền bằng đồng xu

Theo @prop:gf-change, số cách trả $n$ bằng các đồng xu có mệnh giá $v_1, \dots, v_s$ là
$$ c(n) = [x^n] \frac{1}{(1 - x^{v_1}) (1 - x^{v_2}) \cdots (1 - x^{v_s})} . $$ {#eq:tfm-coins}
Mỗi thừa số $1 - x^{v}$ có các nghiệm $\zeta$ với $\zeta^v = 1$. Vậy các nghiệm của mẫu số là các căn của đơn vị, và $N = \operatorname{lcm}(v_1, \dots, v_s)$ là một chu kỳ theo @thm:tfm-quasipolynomial. Nghiệm 1 là nghiệm của mỗi thừa số, nên nó có bội $s$, và không nghiệm nào khác có bội lớn hơn.

::: proposition prop:tfm-coin-problem (Bài toán đồng xu) {lean="none: rests on the quasipolynomial theorem"}
Số cách $c(n)$ để trả $n$ bằng các đồng xu có mệnh giá $v_1, \dots, v_s$ là một tựa đa thức theo $n$ chu kỳ $\operatorname{lcm}(v_1, \dots, v_s)$ và bậc nhiều nhất $s - 1$. Nếu ước chung lớn nhất của các mệnh giá là 1, thì
$$ c(n) = \frac{n^{s-1}}{(s - 1)! \, v_1 v_2 \cdots v_s} + (\text{một tựa đa thức bậc nhiều nhất } s - 2) . $$ {#eq:tfm-coin-leading}
:::

::: proof
Khẳng định thứ nhất là @thm:tfm-quasipolynomial áp dụng cho @eq:tfm-coins. Giả sử các mệnh giá có ước chung lớn nhất 1, và gọi $\zeta \ne 1$ là một nghiệm của mẫu số. Nếu $\zeta^{v_i} = 1$ với mỗi $i$, thì $\zeta^g = 1$ với $g = \gcd(v_1, \dots, v_s) = 1$, vì $g$ là tổng các bội nguyên của các $v_i$, và $\zeta = 1$. Vậy có một thừa số không triệt tiêu tại $\zeta$, và $\zeta$ có bội nhiều nhất $s - 1$. Các số hạng của nó trong phân thức đơn giản có bậc nhiều nhất $s - 2$ theo $n$. Nghiệm 1 cho các số hạng $b_j/(1 - x)^j$ với $j \le s$. Nhân phân thức đơn giản với $(1 - x)^s$ và đặt $x = 1$: mọi số hạng trừ $b_s$ đều triệt tiêu. Vì $1 - x^v = (1 - x)(1 + x + \dots + x^{v-1})$,
$$ b_s = \prod_{i=1}^{s} \frac{1}{1 + x + \dots + x^{v_i - 1}} \bigg|_{x = 1} = \frac{1}{v_1 \cdots v_s} , $$
và $[x^n] (1 - x)^{-s} = \binom{n + s - 1}{s - 1} = n^{s-1}/(s - 1)! + (\text{các lũy thừa thấp hơn của } n)$.
:::

Với các đồng xu 1, 2 và 5, số hạng dẫn đầu là $n^2/20$. @fig:tfm-coins vẽ 10 cách trả 10 thành các điểm của mặt phẳng. Một cách trả được xác định bởi các số $e_2$ và $e_5$ đồng xu 2 và 5, với $2e_2 + 5e_5 \le n$, và phần còn lại được trả bằng các đồng xu 1. Vậy $c(n)$ đếm các điểm của lưới nguyên trong một tam giác diện tích $n^2/20$. Thực ra $c(n)$ là số nguyên gần $(n + 4)^2/20$ nhất với mỗi $n \ge 0$.

::: figure fig:tfm-coins {fig=d2-tfm-coins width=0.85}
Các cách trả 10 bằng các đồng xu 1, 2 và 5, dưới dạng các điểm $(e_2, e_5)$ với $2e_2 + 5e_5 \le 10$. 10 điểm được tô màu theo số đồng xu 1 mà chúng để lại, và đường thẳng $2e_2 + 5e_5 = 10$ giới hạn tam giác diện tích $10^2/20 = 5$.
:::

Khi các đồng xu có một ước chung $g > 1$, chỉ các bội của $g$ là trả được, và $c(n)$ bằng 0 với các số còn lại. Khi $\gcd = 1$, @eq:tfm-coin-leading cho thấy $c(n) > 0$ với mọi $n$ đủ lớn. Số tiền lớn nhất không trả được là số Frobenius của các đồng xu. Với hai đồng xu $a$ và $b$ có $\gcd(a, b) = 1$ nó là $ab - a - b$, nên với các đồng xu 3 và 5 mọi số tiền từ 8 trở đi đều trả được, còn 7 thì không. @exr:tfm-frobenius yêu cầu chứng minh điều này.

## Phân hoạch thành nhiều nhất ba phần

Theo phép liên hợp, các phân hoạch của $n$ thành nhiều nhất ba phần nhiều như các phân hoạch của $n$ thành các phần 1, 2 và 3, tức là các cách trả $n$ bằng ba loại đồng xu này. Gọi $p_3(n)$ là số của chúng. Mẫu số $(1 - x)(1 - x^2)(1 - x^3)$ có nghiệm 1 ba lần, nghiệm $-1$ một lần, và hai căn bậc ba của đơn vị $\omega, \omega^2$ khác 1, mỗi căn một lần. Phân thức đơn giản cho
$$ p_3(n) = \frac{6n^2 + 36n + 47}{72} + \frac{(-1)^n}{8} + \frac{2}{9} \cos \frac{2\pi n}{3} . $$ {#eq:tfm-three-parts}
Đây là một tựa đa thức chu kỳ 6 và bậc 2, với số hạng dẫn đầu $n^2/12$ của @eq:tfm-coin-leading. Số hạng đầu tiên là $(n + 3)^2/12 - 7/72$, và $7/72 + 1/8 + 2/9 = 32/72 < 1/2$. Vậy $p_3(n)$ là số nguyên gần $(n + 3)^2/12$ nhất. Với $n = 6$ số này là $81/12 = 6.75$, làm tròn thành 7: các phân hoạch là $6$, $5 + 1$, $4 + 2$, $3 + 3$, $4 + 1 + 1$, $3 + 2 + 1$ và $2 + 2 + 2$.

::: check chk:tfm-rational
1. Trong các hàm $n^2 (-1)^n$, $2^n$ và $\lfloor n/3 \rfloor$, hàm nào là tựa đa thức? Cho một chu kỳ của mỗi hàm là tựa đa thức.
2. Có bao nhiêu cách trả 12 bằng các đồng xu 1, 2 và 5? So sánh với số nguyên gần $(12 + 4)^2/20$ nhất.
3. Tìm $p_3(9)$ từ @eq:tfm-three-parts, và liệt kê các phân hoạch.
:::

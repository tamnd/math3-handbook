---
title: "Các hằng số và hàm zeta"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/04-eums-constants.md
source_hash: "18404236"
translator: agent
reviewed_by: ""
---

## Từ một tổng hữu hạn đến vô cùng

Các số hạng hiệu chỉnh trong @eq:eums-even-form dùng các đạo hàm của $f$ tại cả hai đầu mút. Tại một $b$ lớn, các đạo hàm này thường nhỏ. Tại $a$, chúng có thể lớn, và khi đó công thức từ $a$ đến $b$ là vô dụng. Cách khắc phục là chỉ dùng công thức từ $n$ đến vô cùng, và cộng riêng từng số hạng đứng trước $n$. Tất cả những gì không phụ thuộc vào $n$ gộp thành một hằng số.

::: proposition prop:eums-constant (Hằng số của một tổng) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $a$ là một số nguyên.

1. Cho $m \ge 1$, và giả sử $f \colon [a, \infty) \to \mathbb{C}$ có $2m$ đạo hàm liên tục với $\int_a^\infty |f^{(2m)}(x)| \, dx < \infty$. Khi đó có một số $C$ sao cho với mọi số nguyên $n \ge a$
$$ \sum_{k=a}^{n} f(k) = C + \int_a^n f(x) \, dx + \frac{f(n)}{2} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(n) + \frac{1}{(2m)!} \int_n^\infty \tilde B_{2m}(x) f^{(2m)}(x) \, dx . $$ {#eq:eums-constant}
2. Cho $m \ge 0$, và giả sử $f \colon [a, \infty) \to \mathbb{R}$ có $2m + 4$ đạo hàm liên tục. Giả sử $f^{(2m+2)}$ và $f^{(2m+4)}$ cùng $\ge 0$ trên $[a, \infty)$, hoặc cùng $\le 0$, và giả sử $f^{(2m+1)}(x) \to 0$ khi $x \to \infty$. Khi đó có một số $C$ sao cho với mỗi số nguyên $n \ge a$ có một $\theta \in [0, 1]$ thỏa mãn
$$ C = \sum_{k=a}^{n} f(k) - \int_a^n f(x) \, dx - \frac{f(n)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(n) - \theta \, \frac{B_{2m+2}}{(2m + 2)!} f^{(2m+1)}(n) . $$ {#eq:eums-constant-error}
:::

::: proof
*Phần 1.* Với $n = a$, đẳng thức là định nghĩa của $C$ dưới đây. Với $n > a$, lấy @eq:eums-even-form với $b = n$, và viết tích phân của $\tilde B_{2m} f^{(2m)}$ trên $[a, n]$ thành tích phân trên $[a, \infty)$ trừ đi tích phân trên $[n, \infty)$. Cả hai tích phân này tồn tại, vì $\tilde B_{2m}$ bị chặn. Ta được @eq:eums-constant với
$$ C = \frac{f(a)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(a) - \frac{1}{(2m)!} \int_a^\infty \tilde B_{2m}(x) f^{(2m)}(x) \, dx . $$

*Phần 2.* Gọi $C(n)$ là vế phải của @eq:eums-constant-error khi bỏ số hạng cuối. Với các số nguyên $b > n$, hiệu $C(b) - C(n)$ là sai số $E_m$ của @eq:eums-error trên $[n, b]$. Theo @thm:eums-sign-of-error, hiệu này nằm giữa 0 và
$$ \frac{B_{2m+2}}{(2m + 2)!} \Big( f^{(2m+1)}(b) - f^{(2m+1)}(n) \Big) . $$ {#eq:eums-cauchy}
Biểu thức này tiến tới 0 khi $n$ và $b$ tiến tới vô cùng, nên các số $C(b)$ lập thành một dãy Cauchy. Gọi $C$ là giới hạn của dãy. Với $n$ cố định và $b \to \infty$, số $C - C(n)$ nằm giữa 0 và $-\frac{B_{2m+2}}{(2m+2)!} f^{(2m+1)}(n)$.
:::

Nếu cả $m$ và $m + 1$ đều thỏa mãn giả thiết của phần 1 thì chúng cho cùng một hằng số. Thật vậy, khi đó $f^{(2m-1)}$ và $f^{(2m+1)}$ có giới hạn tại vô cùng, vì đạo hàm của chúng khả tích, và do đó giới hạn của $f^{(2m+1)}$ bằng 0. Hai đẳng thức @eq:eums-constant khác nhau ở những số hạng tiến tới 0.

::: example ex:eums-gamma (Hằng số Euler từ mười số hạng)
Cho $f(x) = 1/x$ và $a = 1$. Đạo hàm cấp lẻ $2j - 1$ là $-(2j - 1)! \, x^{-2j}$, và mọi đạo hàm cấp chẵn đều dương. Hằng số $C$ là giới hạn của $H_n - \ln n$ với $H_n = 1 + \frac12 + \dots + \frac1n$, nên nó là [[euler-constant|hằng số Euler]] $\gamma$. Với mỗi $m \ge 0$ và $n \ge 1$, phần 2 cho
$$ \gamma = H_n - \ln n - \frac{1}{2n} + \sum_{j=1}^{m} \frac{B_{2j}}{2j \, n^{2j}} + \theta \, \frac{B_{2m+2}}{(2m + 2) \, n^{2m+2}} , \qquad 0 \le \theta \le 1 . $$ {#eq:eums-gamma}
Ta lấy $n = 10$, khi đó $H_{10} = \frac{7381}{2520} = 2.928968253968$ và $\ln 10 = 2.302585092994$.

| Số hạng hiệu chỉnh | Giá trị xấp xỉ | Sai số |
| --- | --- | --- |
| $m = 0$ | $0.576383160974$ | $8.3 \cdot 10^{-4}$ |
| $+ 1/(12 \cdot 10^2)$ | $0.577216494308$ | $-8.3 \cdot 10^{-7}$ |
| $- 1/(120 \cdot 10^4)$ | $0.577215660974$ | $3.9 \cdot 10^{-9}$ |
| $+ 1/(252 \cdot 10^6)$ | $0.577215664942$ | $-4.1 \cdot 10^{-11}$ |
| $- 1/(240 \cdot 10^8)$ | $0.577215664901$ | $7.4 \cdot 10^{-13}$ |

Sau ba số hạng hiệu chỉnh, số hạng tiếp theo là $-4.2 \cdot 10^{-11}$, nên $\gamma$ nằm giữa $0.577215664900$ và $0.577215664943$. Như vậy ta có mười chữ số thập phân. Sau bốn số hạng hiệu chỉnh, số hạng tiếp theo là $7.6 \cdot 10^{-13}$, và sai số nhỏ hơn $10^{-12}$. Giá trị đến mười hai chữ số thập phân là $\gamma = 0.577215664902$.
:::

Nếu $\sum f(k)$ hội tụ, ta có thể dùng cùng công thức đó cho chính tổng ấy. Giả sử phần 1 áp dụng được, $\int_a^\infty f \, dx$ hội tụ, còn $f$ và các đạo hàm cấp lẻ của nó đến cấp $2m - 1$ tiến tới 0. Cho $n \to \infty$ trong @eq:eums-constant, ta được $\sum_{k \ge a} f(k) = C + \int_a^\infty f \, dx$, và do đó
$$ \sum_{k=a}^{\infty} f(k) = \sum_{k=a}^{n} f(k) + \int_n^\infty f(x) \, dx - \frac{f(n)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(n) - \frac{1}{(2m)!} \int_n^\infty \tilde B_{2m} f^{(2m)} \, dx . $$ {#eq:eums-tail}
Với $f(x) = 1/x^2$, đây là phép tính của @ex:eums-basel, nay đã có chứng minh. Theo phần 2, sai số nằm giữa 0 và số hạng hiệu chỉnh tiếp theo.

## Hàm zeta

Với $f(x) = x^{-s}$, công thức còn làm được nhiều hơn việc tính một tổng. Vế trái chỉ có nghĩa với $\operatorname{Re} s > 1$. Vế phải có nghĩa trong một nửa mặt phẳng lớn hơn, và nửa mặt phẳng này rộng thêm khi số các số hạng hiệu chỉnh tăng. Ta viết $(s)_n = s (s + 1) \cdots (s + n - 1)$ cho tích của $n$ thừa số bắt đầu từ $s$, và $(s)_0 = 1$.

::: theorem thm:eums-zeta (Công thức Euler-Maclaurin cho hàm zeta) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $N \ge 1$ và $m \ge 1$ là các số nguyên, và cho $s \in \mathbb{C}$ với $\operatorname{Re} s > 1 - 2m$ và $s \ne 1$. Khi đó
$$ \zeta(s) = \sum_{n=1}^{N-1} \frac{1}{n^s} + \frac{N^{-s}}{2} + \frac{N^{1-s}}{s - 1} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} (s)_{2j-1} N^{-s-2j+1} - \frac{(s)_{2m}}{(2m)!} \int_N^\infty \tilde B_{2m}(x) \, x^{-s-2m} \, dx , $$ {#eq:eums-zeta}
và tích phân hội tụ tuyệt đối.
:::

::: proof
Trước hết ta chứng minh công thức với $\operatorname{Re} s > 1$ từ @eq:eums-tail. Sau đó ta chỉ ra rằng vế phải chỉnh hình với $\operatorname{Re} s > 1 - 2m$, $s \ne 1$, và dùng định lý đồng nhất.

*Trường hợp $\operatorname{Re} s > 1$.* Đặt $f(x) = x^{-s}$ trên $[N, \infty)$. Khi đó $f^{(j)}(x) = (-1)^j (s)_j x^{-s-j}$. Tất cả các hàm này tiến tới 0 tại vô cùng, còn $f$ và $f^{(2m)}$ khả tích. Ta lấy $a = n = N$ trong @eq:eums-tail và cộng thêm các số hạng $1, 2^{-s}, \dots, (N - 1)^{-s}$. Từ đó có @eq:eums-zeta, vì $\int_N^\infty x^{-s} dx = \frac{N^{1-s}}{s - 1}$ và $f^{(2j-1)}(N) = -(s)_{2j-1} N^{-s-2j+1}$.

*Tích phân là chỉnh hình.* Gọi $I_k(s)$ là tích phân của $\tilde B_{2m}(x) x^{-s-2m}$ trên $[k, k + 1]$, với $k \ge N$. Hàm dưới dấu tích phân liên tục theo $(x, s)$ và chỉnh hình theo $s$, nên $I_k$ là một hàm nguyên (@prop:cif-integral-holomorphic). Cho $\varepsilon > 0$. Với $\operatorname{Re} s \ge 1 - 2m + \varepsilon$, ta có
$$ |I_k(s)| \le \int_k^{k+1} |\tilde B_{2m}(x)| \, x^{-\operatorname{Re} s - 2m} \, dx \le |B_{2m}| \, k^{-1-\varepsilon} $$
theo @eq:eums-bernoulli-size. Tổng của các cận này hội tụ. Vậy tích phân trên $[N, \infty)$ hội tụ tuyệt đối, và $\sum_k I_k$ hội tụ đều tới tích phân đó trên nửa mặt phẳng này (@prop:nsp-m-test). Theo @thm:cif-weierstrass, tổng chỉnh hình với $\operatorname{Re} s > 1 - 2m$, vì $\varepsilon$ tùy ý.

*Bước cuối.* Tập $U = \{ s : \operatorname{Re} s > 1 - 2m , \, s \ne 1 \}$ là một miền. Cả hai vế của @eq:eums-zeta chỉnh hình trên $U$: vế trái theo @thm:gz-functional-equation, còn vế phải vì $\frac{N^{1-s}}{s-1}$ có cực điểm duy nhất tại 1. Hai vế bằng nhau với $\operatorname{Re} s > 1$, nên chúng bằng nhau trên $U$ theo @thm:cif-identity.
:::

Chứng minh này còn cho một cách dựng thứ hai của thác triển. Nếu ta chỉ biết $\zeta$ với $\operatorname{Re} s > 1$ thì vế phải của @eq:eums-zeta xác định một hàm chỉnh hình trên $U$, và điều này đúng với mỗi $m$. Vậy $\zeta$ thác triển được lên $\mathbb{C} \setminus \{1\}$ với một cực điểm đơn tại 1, mà không cần hàm theta nào.

Tại một số nguyên âm, số hạng dư bằng 0, vì tích $(s)_{2m}$ chứa thừa số 0. Khi đó công thức cho một giá trị chính xác. Cho $n \ge 2$, $s = 1 - n$ và $N = 1$, và chọn $m$ với $2m > n$. Với $2j \le n$,
$$ (1 - n)_{2j-1} = - (n - 1)(n - 2) \cdots (n - 2j + 1) = - \frac{(n - 1)!}{(n - 2j)!} , $$
và với $2j > n$ thì tích này bằng 0. Vậy
$$ \zeta(1 - n) = \frac12 - \frac1n - \sum_{2 \le 2j \le n} \frac{B_{2j}}{(2j)!} \cdot \frac{(n - 1)!}{(n - 2j)!} = - \frac1n \sum_{k=0}^{n} \binom nk B_k , $$
và do đó
$$ \zeta(1 - n) = - \frac{B_n(1)}{n} = - \frac{B_n}{n} , \qquad n \ge 2 . $$ {#eq:eums-zeta-values}
Ta đã dùng $B_k = 0$ với $k \ge 3$ lẻ, rồi @eq:eums-bernoulli-expansion, và phần 5 của @prop:eums-bernoulli-rules. Với $n = 1$, cùng phép tính đó cho $\zeta(0) = \frac12 - 1 = -\frac12$, tức là $-B_1(1)$. Đây là các giá trị của @prop:gz-zeta-bernoulli. N5 tìm ra chúng từ phương trình hàm. Ví dụ, $\zeta(-1) = -\frac1{12}$, $\zeta(-2) = 0$ và $\zeta(-3) = \frac1{120}$.

::: example ex:eums-zeta-three (Hàm zeta tại 3)
Lấy $s = 3$, $N = 10$ và $m = 2$. Tổng của chín số hạng đầu tiên là $1.196531985674$. Các phần còn lại là
$$ \frac{1}{2 \cdot 10^3} + \frac{1}{2 \cdot 10^2} + \frac{B_2}{2!} \cdot \frac{3}{10^4} + \frac{B_4}{4!} \cdot \frac{3 \cdot 4 \cdot 5}{10^6} = 0.0005 + 0.005 + \frac{1}{40000} - \frac{1}{12 \cdot 10^6} . $$
Kết quả là $1.202056902341$. Số hạng tiếp theo là $\frac{B_6}{6!} \cdot \frac{3 \cdot 4 \cdot 5 \cdot 6 \cdot 7}{10^8} = 8.3 \cdot 10^{-10}$. Theo @prop:eums-constant, sai số nằm giữa 0 và số này. Sai số bằng $8.2 \cdot 10^{-10}$, vì $\zeta(3) = 1.202056903160$.
:::

Hằng số của một tổng phân kỳ có thể là một giá trị của hàm zeta ở ngoài $\operatorname{Re} s > 1$. Cho $\operatorname{Re} s > -1$ và $s \ne 1$. Ta dùng @eq:eums-zeta với $m = 1$ và $N = n$, và cộng $\frac12 n^{-s}$ vào cả hai vế:
$$ \sum_{k=1}^{n} \frac{1}{k^s} = \frac{n^{1-s}}{1 - s} + \zeta(s) + \frac{n^{-s}}{2} + O \big( n^{-\operatorname{Re} s - 1} \big) , \qquad n \to \infty , $$ {#eq:eums-zeta-constant}
trong đó hằng số của ký hiệu $O$ phụ thuộc vào $s$. Phần cuối tiến tới 0. Với $s = -1$, phần này không tiến tới 0. Khi đó số hạng ứng với $B_2$ là $\frac{1}{12}$ với mọi $n$, và số hạng này cùng với $\zeta(-1) = -\frac1{12}$ triệt tiêu lẫn nhau trong $1 + 2 + \dots + n = \frac{n^2}{2} + \frac n2$.

::: check chk:eums-constants
1. Theo @eq:eums-gamma, cận của sai số tại $n = 1$ và $m = 1$ là bao nhiêu? Giá trị xấp xỉ là bao nhiêu?
2. Dùng @eq:eums-zeta với $N = 1$ và $m = 1$ để tìm $\zeta(0)$ và $\zeta(-\frac12)$ sai khác một số hạng dư. Phần nào của số hạng dư bằng 0 với $s = 0$?
3. Vì sao phải loại $s = 1$ trong @thm:eums-zeta, và thặng dư của $\zeta$ tại đó là bao nhiêu?
:::

---
title: "Trung bình Cesàro mọi cấp"
source: content/N23-special-functions-asymptotics-approximation/03-summability/03-smby-cesaro-order.md
source_hash: "316b22cb"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Các trung bình Cesàro không lấy được tổng của $1 - 2 + 3 - 4 + \cdots$, nhưng chúng đến gần hơn: chúng có các điểm giới hạn $\frac12$ và $0$, và trung bình của hai số này là $\frac14$. Vì vậy ta lấy trung bình một lần nữa. Có hai cách làm việc này. Một cách là lấy trung bình của các trung bình, và đó là phương pháp Hölder. Cách kia dùng các tổng lặp và chỉ chia ở bước cuối. Cách này cho các công thức đơn giản hơn, và có nghĩa cả với những cấp không phải là số nguyên.

Với số thực $k$ và số nguyên $n \ge 0$, đặt
$$ A_n^k = \frac{(k + 1)(k + 2) \cdots (k + n)}{n!} = \frac{(k + 1)_n}{n!} , \qquad A_0^k = 1 . $$ {#eq:smby-binomials}
Ở đây $(s)_n = s (s + 1) \cdots (s + n - 1)$. Chỉ số trên $k$ không phải là một số mũ. Với số nguyên $k \ge 0$, số này là hệ số nhị thức $\binom{n + k}{k}$, nên $A_n^0 = 1$ và $A_n^1 = n + 1$. Với $k > -1$, mọi thừa số đều dương, nên $A_n^k > 0$. Chuỗi nhị thức (@prop:cps-binomial) nói rằng
$$ \sum_{n=0}^{\infty} A_n^k x^n = (1 - x)^{-k-1} , \qquad |x| < 1 , $$ {#eq:smby-generating}
vì $\binom{-k-1}{n} (-1)^n = A_n^k$. Ta nhân hai chuỗi như vậy bằng @thm:cauchy-product và so sánh các hệ số:
$$ \sum_{j=0}^{n} A_{n-j}^{a} A_j^{b} = A_n^{a + b + 1} , \qquad a, b \in \mathbb{R} . $$ {#eq:smby-convolution}
Để biết độ lớn của các số này, ta dùng giới hạn Gauss @eq:gz-gauss tại $z = k + 1$. Giới hạn này cho
$$ A_n^k \sim \frac{n^k}{\Gamma(k + 1)} , \qquad n \to \infty , \quad k \ne -1, -2, \dots $$ {#eq:smby-binomial-size}

::: definition def:smby-cesaro-order (Trung bình Cesàro cấp k) {lean="none: Mathlib chỉ có trung bình Cesàro cấp 1"}
Cho $k > -1$ là một số thực. **Trung bình Cesàro cấp $k$** của chuỗi $\sum a_n$ là
$$ \sigma_n^k = \frac{1}{A_n^k} \sum_{j=0}^{n} A_{n-j}^k a_j . $$ {#eq:smby-cesaro-order}
Chuỗi này *khả tổng $(C, k)$* với tổng $s$ nếu $\sigma_n^k \to s$ khi $n \to \infty$.
:::

Chỉ số $k$ trong $\sigma_n^k$ là cấp chứ không phải một số mũ. Ta viết $S_n^k = \sum_{j \le n} A_{n-j}^k a_j$ cho tử số, nên $S_n^0 = s_n$ là tổng riêng. Hàm sinh cho thấy các tử số này thay đổi ra sao. Nếu $\sum a_n x^n$ hội tụ với $|x|$ nhỏ thì
$$ \sum_{n=0}^{\infty} S_n^k x^n = (1 - x)^{-k-1} \sum_{n=0}^{\infty} a_n x^n . $$ {#eq:smby-numerators}
Vậy thêm một thừa số $(1 - x)^{-1}$ có nghĩa là thêm một lần lấy tổng: $S_n^{k+1} = S_0^k + S_1^k + \dots + S_n^k$. Đây là @eq:smby-convolution với $a = 0$ và $b = k$. Với $a = k - 1$ và $b = 0$, công thức đó viết trung bình này thành một trung bình của các tổng riêng:
$$ \sigma_n^k = \frac{1}{A_n^k} \sum_{j=0}^{n} A_{n-j}^{k-1} s_j . $$ {#eq:smby-cesaro-partial}
Với $k = 0$, trung bình này là $s_n$, nên $(C, 0)$ là sự hội tụ. Với $k = 1$, đó là [[cesaro-mean|trung bình Cesàro]] thông thường.

::: example ex:smby-orders (Các cấp 1 và 2 đối với 1 - 2 + 3 - 4 + ...)
Các tổng riêng là $1, -1, 2, -2, 3, -3, \dots$ Các tổng của chúng là $S_n^1 = 1, 0, 2, 0, 3, 0, \dots$ Vậy $S_n^2$ bằng $1 + 2 + \dots + (m + 1)$ với $m = \lfloor \frac n2 \rfloor$, và
$$ \sigma_n^2 = \frac{(m + 1)(m + 2)}{2} \cdot \frac{2}{(n + 1)(n + 2)} = \frac{(m + 1)(m + 2)}{(n + 1)(n + 2)} \to \frac14 . $$
Chuỗi này khả tổng $(C, 2)$ với tổng $\frac14$, con số mà ta đã tìm được bằng các trung bình Abel. Với 999 số hạng ($n = 998$), trung bình cấp 1 là $\frac{500}{999} = 0.5005$, và trung bình cấp 2 là $\frac{250500}{999000} = 0.25075$. Với 1000 số hạng, hai số này là $0$ và $\frac{250500}{1001000} = 0.25025$. @fig:smby-orders cho thấy các trung bình từ cấp 0 đến cấp 3.
:::

::: figure fig:smby-orders {fig=n23-smby-orders width=1}
Các trung bình $\sigma_n^k$ của $1 - 2 + 3 - 4 + \cdots$ với $0 \le n \le 30$, trong đó (a) $k = 0$, (b) $k = 1$, (c) $k = 2$ và (d) $k = 3$. Các tổng riêng trong (a) có độ lớn tăng, và hình vẽ chỉ cho thấy những tổng có $|s_n| \le 3$. Các trung bình cấp 1 có hai điểm giới hạn $0$ và $\frac12$. Các trung bình cấp 2 và cấp 3 tiến tới $\frac14$ (đường nét đứt).
:::

## Cấp lớn hơn lấy được tổng của nhiều chuỗi hơn

::: theorem thm:smby-cesaro-inclusion (Sự bao hàm giữa các cấp) {lean="none: Mathlib chỉ có trung bình Cesàro cấp 1"}
Cho $-1 < k < l$. Nếu một chuỗi khả tổng $(C, k)$ với tổng $s$ thì chuỗi đó khả tổng $(C, l)$ với tổng $s$.
:::

::: proof
Theo @eq:smby-convolution với $a = l - k - 1$ và $b = k$, ta có $S_n^l = \sum_{j \le n} A_{n-j}^{l-k-1} S_j^k$. Đây là phép so sánh các hệ số trong $(1 - x)^{-l-1} = (1 - x)^{-(l-k)} (1 - x)^{-k-1}$, và đẳng thức này đúng với mọi dãy $(a_n)$, vì $S_n^l$ chỉ phụ thuộc vào $a_0, \dots, a_n$. Với $S_j^k = A_j^k \sigma_j^k$, ta được
$$ \sigma_n^l = \sum_{j=0}^{n} c_{nj} \, \sigma_j^k , \qquad c_{nj} = \frac{A_{n-j}^{l-k-1} A_j^k}{A_n^l} . $$ {#eq:smby-order-change}
Ta kiểm tra các điều kiện của @thm:smby-silverman-toeplitz cho ma trận tam giác này. Vì $l - k - 1 > -1$ và $k > -1$, mọi $c_{nj}$ đều dương. Tổng của chúng theo $j$ bằng 1 theo @eq:smby-convolution. Đây là các điều kiện 1 và 3. Với $j$ cố định và $n \to \infty$, @eq:smby-binomial-size cho
$$ c_{nj} \sim A_j^k \, \frac{\Gamma(l + 1)}{\Gamma(l - k)} \cdot \frac{(n - j)^{l-k-1}}{n^l} , $$
và biểu thức này có cỡ $n^{-k-1}$. Nó tiến tới 0 vì $k > -1$, kể cả khi $l < 1$ hoặc $k < 0$. Vậy ma trận là chính quy, và $\sigma_n^l \to s$.
:::

Với $k = 0$, định lý nói rằng $(C, l)$ là chính quy với mỗi $l > 0$. Với $-1 < k < 0$, sự bao hàm có chiều ngược lại: một chuỗi khả tổng $(C, k)$ thì hội tụ, nhưng không phải chuỗi hội tụ nào cũng khả tổng $(C, k)$. Thật vậy, trọng số của $s_n$ trong @eq:smby-cesaro-partial là $\frac{1}{A_n^k}$. Trọng số này tiến tới vô cùng, vì $A_n^k \to 0$ với $k < 0$. Vậy điều kiện 1 của @thm:smby-silverman-toeplitz không đúng.

## Trung bình Cesàro và giới hạn Abel

N8 chỉ ra rằng các trung bình Cesàro thông thường và các trung bình Abel cho cùng một tổng (@prop:fejr-cesaro-abel). Điều tương tự đúng với mỗi cấp.

::: theorem thm:smby-cesaro-abel (Khả tổng Cesàro cấp bất kỳ thì khả tổng Abel) {lean="none: Mathlib chỉ có trung bình Cesàro cấp 1"}
Cho $k > -1$, và cho $\sum a_n$ khả tổng $(C, k)$ với tổng $s$. Khi đó $\sum a_n x^n$ hội tụ tuyệt đối với $|x| < 1$, và tổng của nó tiến tới $s$ khi $x \to 1-$.
:::

::: proof
*Sự hội tụ.* Các trung bình $\sigma_n^k$ hội tụ, nên bị chặn, và $|S_n^k| \le C A_n^k$ với một hằng số $C$. Theo @eq:smby-generating, chuỗi $g(x) = \sum S_n^k x^n$ hội tụ tuyệt đối với $|x| < 1$. Ta nhân chuỗi này với chuỗi của $(1 - x)^{k+1} = \sum A_n^{-k-2} x^n$, cũng hội tụ tuyệt đối. Hệ số của $x^n$ trong tích là $\sum_{j \le n} A_{n-j}^{-k-2} S_j^k$. Theo @eq:smby-convolution, hệ số này bằng $\sum_{i \le n} A_{n-i}^{-1} a_i = a_n$, vì $A_0^{-1} = 1$ và $A_m^{-1} = 0$ với $m \ge 1$. Theo @thm:cauchy-product, $\sum a_n x^n$ hội tụ tuyệt đối, và
$$ \sum_{n=0}^{\infty} a_n x^n = (1 - x)^{k+1} \sum_{n=0}^{\infty} S_n^k x^n , \qquad |x| < 1 . $$ {#eq:smby-abel-cesaro}

*Giới hạn.* Cho $0 < x < 1$. Theo @eq:smby-generating, $1 = (1 - x)^{k+1} \sum A_n^k x^n$, với lũy thừa thực dương. Vậy
$$ \sum_{n=0}^{\infty} a_n x^n - s = \sum_{n=0}^{\infty} w_n(x) (\sigma_n^k - s) , \qquad w_n(x) = (1 - x)^{k+1} A_n^k x^n . $$
Các trọng số $w_n(x)$ đều dương và có tổng bằng 1. Với $n$ cố định, chúng tiến tới 0 khi $x \to 1-$, vì $k + 1 > 0$. Với mỗi dãy $x_m \to 1$ trong $(0, 1)$, ma trận $(w_n(x_m))_{m, n}$ thỏa mãn các điều kiện 1 và 2 của @thm:smby-silverman-toeplitz, và $\sigma_n^k - s$ là một dãy hội tụ về 0. Vậy tổng này tiến tới 0.
:::

Như vậy phương pháp Abel mạnh hơn tất cả các phương pháp $(C, k)$ gộp lại. Nó thực sự mạnh hơn: @exr:smby-abel-not-cesaro có một chuỗi có tổng Abel nhưng không khả tổng $(C, k)$ với bất kỳ giá trị $k$ nào. Kết quả tiếp theo cho một cách kiểm tra nhanh những khẳng định như vậy.

::: proposition prop:smby-cesaro-growth (Độ lớn của các số hạng) {lean="none: Mathlib chỉ có trung bình Cesàro cấp 1"}
Cho $k \ge 0$ là một số nguyên. Nếu $\sum a_n$ khả tổng $(C, k)$ thì $a_n = o(n^k)$ khi $n \to \infty$.
:::

::: proof
Gọi $s$ là tổng, và viết $S_n^k = A_n^k (s + \varepsilon_n)$ với $\varepsilon_n \to 0$. Trong chứng minh trước, ta đã thấy rằng $a_n = \sum_{j=0}^{n} A_j^{-k-2} S_{n-j}^k$. Ở đây $A_j^{-k-2} = (-1)^j \binom{k+1}{j}$, và số này bằng 0 với $j > k + 1$. Vậy với $n \ge k + 1$
$$ a_n = s \sum_{j=0}^{k+1} (-1)^j \binom{k + 1}{j} A_{n-j}^k + \sum_{j=0}^{k+1} (-1)^j \binom{k + 1}{j} A_{n-j}^k \, \varepsilon_{n-j} . $$
Tổng thứ nhất là $\sum_j A_j^{-k-2} A_{n-j}^k = A_n^{-1} = 0$ theo @eq:smby-convolution. Tổng thứ hai có $k + 2$ số hạng. Mỗi số hạng là một hằng số nhân với $A_{n-j}^k \, \varepsilon_{n-j}$, và $A_{n-j}^k \le A_n^k = O(n^k)$. Vậy mỗi số hạng là $o(n^k)$.
:::

Với $k = 0$, đây là sự kiện quen thuộc rằng các số hạng của một chuỗi hội tụ tiến tới 0. Với $k = 1$, mệnh đề cho một chứng minh mới rằng $\sum (-1)^n (n + 1)$ không khả tổng $(C, 1)$, vì $n + 1$ không phải là $o(n)$. Tổng quát, $\sum (-1)^n (n + 1)^m$ với số nguyên $m \ge 0$ không khả tổng $(C, m)$.

::: pitfall pit:smby-growth-converse (Các số hạng nhỏ là chưa đủ)
Điều kiện $a_n = o(n^k)$ là cần nhưng không đủ. Chuỗi $\sum \frac{1}{n + 1}$ có các số hạng tiến tới 0, nhưng không khả tổng $(C, k)$ với bất kỳ giá trị $k$ nào. Nếu có, theo @thm:smby-cesaro-abel, chuỗi này sẽ có một tổng Abel, nhưng $\sum \frac{x^n}{n + 1} = \frac1x \ln \frac{1}{1 - x} \to \infty$ khi $x \to 1-$.
:::

::: check chk:smby-cesaro-order
1. Tính $A_n^{1/2}$ với $n = 0, 1, 2, 3$, và kiểm tra @eq:smby-convolution với $a = b = -\frac12$ và $n = 2$.
2. Một chuỗi khả tổng $(C, \frac12)$. @thm:smby-cesaro-inclusion và @prop:smby-cesaro-growth nói gì về các số hạng của chuỗi này?
3. Vì sao ta cần $k > -1$ trong chứng minh của @thm:smby-cesaro-abel, và giả thiết này được dùng ở đâu?
:::

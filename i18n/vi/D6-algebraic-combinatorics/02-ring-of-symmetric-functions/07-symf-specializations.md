---
title: "Phép đặc biệt hóa"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/07-symf-specializations.md
source_hash: "660b3b6d"
translator: agent
reviewed_by: ""
---

Trong mục này, $q$ là một biến, không phải một số nguyên tố như trong @sec:symf-power-sums. Ta đặt các số hoặc các lũy thừa của $q$ vào các biến của một hàm đối xứng. Một phép thế như vậy là một phép đặc biệt hóa. Hai phép đặc biệt hóa nối $\Lambda$ với các $q$-tương tự của D2 và với các hàm sinh mũ.

## Lũy thừa của q

Cho $f \in \Lambda$ và $n \ge 1$. Ta đặt $x_i = q^{i-1}$ với $i \le n$ và $x_i = 0$ với $i > n$. Kết quả $f(1, q, \dots, q^{n-1})$ là giá trị của $\pi_n(f)$ tại các giá trị này, và nó là một đa thức theo $q$.

Ta cũng có thể đặt $x_i = q^{i-1}$ với mọi $i$. Kết quả là một chuỗi lũy thừa hình thức theo $q$. Hệ số của nó tại $q^m$ là một tổng hữu hạn. Thật vậy, giả sử $f$ có bậc không quá $d$. Một đơn thức $x^\alpha$ trở thành $q^{\sum_i (i-1) \alpha_i}$. Để kết quả này là $q^m$, ta cần $\alpha_i = 0$ với $i > m + 1$, và $\alpha_1 \le d$. Vậy chỉ có hữu hạn $\alpha$ đóng góp. Điều kiện bậc bị chặn là cần thiết ở đây: tổng $\sum_k h_k$, vốn không thuộc $\Lambda$, sẽ cho hệ số $1 + 1 + 1 + \cdots$ tại $q^0$, mỗi số $1$ đến từ một $x_1^k$.

::: definition def:symf-principal (Phép đặc biệt hóa chính) {lean="none: Mathlib không có vành các hàm đối xứng"}
**Phép đặc biệt hóa chính** của $f \in \Lambda$ là chuỗi lũy thừa $f(1, q, q^2, \dots) \in \mathbb{Z}[\![q]\!]$. Dạng hữu hạn của nó trong $n$ biến là đa thức $f(1, q, \dots, q^{n-1})$.
:::

Các biến $x_i$ với $i > m + 1$ chỉ thay đổi các hệ số tại $q^{m+1}$ và các lũy thừa cao hơn. Vậy hệ số của $q^m$ trong $f(1, q, \dots, q^{n-1})$ là như nhau với mọi $n \ge m + 1$, và nó bằng hệ số trong $f(1, q, q^2, \dots)$. Cả hai phép đặc biệt hóa là đồng cấu vành. Với phép hữu hạn, điều này đúng vì $\pi_n$ và một phép thế là các đồng cấu vành. Phép vô hạn thừa hưởng tính chất này từ các phép hữu hạn, tại mỗi hệ số.

::: proposition prop:symf-specializations (Phép đặc biệt hóa chính của e và h) {lean="none: Mathlib không có vành các hàm đối xứng"}
Với $n \ge 1$ và $k \ge 0$,

$$ e_k(1, q, \dots, q^{n-1}) = q^{\binom{k}{2}} \binom{n}{k}_q , \qquad h_k(1, q, \dots, q^{n-1}) = \binom{n + k - 1}{k}_q . $$

Như các chuỗi lũy thừa theo $q$, với mọi $k \ge 0$,

$$ h_k(1, q, q^2, \dots) = \frac{1}{(q)_k} , \qquad e_k(1, q, q^2, \dots) = \frac{q^{\binom{k}{2}}}{(q)_k} . $$
:::

Ở đây $\binom{n}{k}_q$ là hệ số nhị thức Gauss của @def:qan-gaussian-binomial, và $(q)_k = (1 - q) \cdots (1 - q^k)$ như trong @def:ptid-q-pochhammer. Với $k > n$, cả hai vế của công thức thứ nhất bằng $0$: D2 đặt $\binom{n}{k}_q = 0$, và $e_k$ bằng $0$ trong $n$ biến. Công thức thứ hai không có trường hợp như vậy, vì $h_k$ khác $0$ trong $n$ biến.

::: proof
Trong $n$ biến, $\prod_{i=1}^n (1 + x_i t) = \sum_k e_k t^k$, như trong @eq:symf-vieta. Ta thế $x_i = q^{i-1}$ trong mỗi hệ số. Vế trái trở thành $\prod_{i=0}^{n-1} (1 + q^i t)$, và @thm:qan-q-binomial-theorem cho công thức thứ nhất. Tương tự, $\prod_{i=1}^n (1 - x_i t)^{-1} = \sum_k h_k t^k$ trong $\mathbb{Z}[x_1, \dots, x_n][\![t]\!]$, như trong chứng minh của @thm:symf-omega. Sau phép thế, @prop:qan-negative-q-binomial cho công thức thứ hai.

Với các giới hạn, ta cố định $m$ và lấy $n \ge m + 1$. Khi đó các hệ số của $q^m$ trong phép đặc biệt hóa hữu hạn và trong phép đặc biệt hóa vô hạn bằng nhau. Theo @cor:qan-box-limit với $a = k$, hệ số của $q^m$ trong $\binom{k + b}{k}_q$ bằng hệ số trong $1/(q)_k$ với mọi $b \ge m$. Với $h_k$, ta lấy $b = n - 1$, và với $e_k$, ta lấy $b = n - k$ và hệ số của $q^{m - \binom{k}{2}}$. Trong cả hai trường hợp, $b \ge m$ khi $n$ lớn.
:::

Công thức cho $h_k(1, q, q^2, \dots)$ cũng có một chứng minh trực tiếp. Một đơn thức bậc $k$ là $x_{i_1} x_{i_2} \cdots x_{i_k}$ với $i_1 \le i_2 \le \dots \le i_k$. Đơn thức này trở thành $q^{(i_1 - 1) + \dots + (i_k - 1)}$. Các số $i_k - 1 \ge \dots \ge i_1 - 1$ tạo thành một phân hoạch có nhiều nhất $k$ phần khác 0. Vậy @prop:ptid-at-most-k-parts lại cho $1/(q)_k$.

::: example ex:symf-h2-q (Ba biến) {lean="none: một ví dụ tính cụ thể"}
Sáu đơn thức bậc $2$ tại $1, q, q^2$ là $1, q, q^2, q^2, q^3, q^4$, từ $x_1^2, x_1 x_2, x_1 x_3, x_2^2, x_2 x_3, x_3^2$. Vậy $h_2(1, q, q^2) = 1 + q + 2q^2 + q^3 + q^4$. Mặt khác, $\binom{4}{2}_q = (1 + q^2)(1 + q + q^2)$, và đây là cùng một đa thức. Tại $q = 1$, cả hai cho $6$.
:::

## Phép đặc biệt hóa mũ

Theo @prop:symf-power-expansions, các $p_k$ là các phần tử sinh tự do của $\Lambda_{\mathbb{Q}}$. Vậy ta có thể chọn ảnh của chúng một cách tùy ý.

::: definition def:symf-ex (Phép đặc biệt hóa mũ) {lean="none: Mathlib không có vành các hàm đối xứng"}
**Phép đặc biệt hóa mũ** là đồng cấu vành $\operatorname{ex} \colon \Lambda_{\mathbb{Q}} \to \mathbb{Q}[t]$ sao cho $\operatorname{ex}(c) = c$ với $c \in \mathbb{Q}$, $\operatorname{ex}(p_1) = t$ và $\operatorname{ex}(p_k) = 0$ với $k \ge 2$.
:::

::: proposition prop:symf-exponential (Phép đặc biệt hóa mũ) {lean="none: Mathlib không có vành các hàm đối xứng"}
Cho $f \in \Lambda_{\mathbb{Q}}^n$ với $n \ge 0$, và gọi $c$ là hệ số của $x_1 x_2 \cdots x_n$ trong $f$. Khi đó $\operatorname{ex}(f) = c \, t^n / n!$. Nói riêng, $\operatorname{ex}(h_n) = \operatorname{ex}(e_n) = t^n / n!$.
:::

Với $n = 0$, đơn thức $x_1 \cdots x_n$ là tích rỗng $1$, và mệnh đề nói rằng $\operatorname{ex}(c) = c$.

::: proof
Cả hai vế là tuyến tính theo $f$, nên chỉ cần kiểm tra chúng trên cơ sở $p_\lambda$ với $\lambda \vdash n$. Nếu $\lambda = (1^n)$, thì $\operatorname{ex}(p_1^n) = t^n$. Hệ số của $x_1 \cdots x_n$ trong $p_1^n = (x_1 + x_2 + \cdots)^n$ là $n!$, mỗi thứ tự của $n$ biến cho một, và $n! \, t^n / n! = t^n$. Nếu $\lambda$ có một phần $\lambda_i \ge 2$, thì $\operatorname{ex}(p_\lambda) = 0$. Mỗi đơn thức của $p_\lambda$ chứa một $x_j^{\lambda_i}$ nào đó, nên hệ số của $x_1 \cdots x_n$ cũng bằng $0$. Với $n = 0$, $p_\emptyset = 1$ và cả hai vế bằng $1$. Cuối cùng, $x_1 \cdots x_n$ có hệ số $1$ trong $h_n$ và trong $e_n$.
:::

Vậy $\operatorname{ex}(h_\lambda) = \operatorname{ex}(e_\lambda) = t^n / (\lambda_1! \lambda_2! \cdots)$ với $\lambda \vdash n$, và $\operatorname{ex}(H(u)) = \sum_n t^n u^n / n! = e^{tu}$; điều này giải thích tên gọi. Cũng có một giới hạn. Đặt $x_1 = \dots = x_N = t/N$ và các biến khác bằng $0$. Khi đó $p_k$ trở thành $N (t/N)^k = t^k N^{1-k}$, và số này tiến tới $t$ khi $k = 1$ và tiến tới $0$ khi $k \ge 2$. Một đa thức theo các $p_k$ tiến tới cùng đa thức đó của các giới hạn, nên $f(t/N, \dots, t/N, 0, \dots)$ tiến tới $\operatorname{ex}(f)$, theo từng hệ số theo $t$.

::: check chk:symf-specializations
1. Tính $e_2(1, q, q^2)$ trực tiếp và bằng @prop:symf-specializations.
2. Vì sao $p_1(1, 1, 1, \dots)$ không xác định, mặc dù $p_1(1, q, q^2, \dots) = 1/(1 - q)$ xác định?
3. Chỉ ra rằng $\operatorname{ex}(\omega f) = \operatorname{ex}(f)$ với mọi $f \in \Lambda_{\mathbb{Q}}$.
:::

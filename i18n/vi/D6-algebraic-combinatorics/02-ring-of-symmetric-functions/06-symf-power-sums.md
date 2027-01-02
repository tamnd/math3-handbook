---
title: "Tổng lũy thừa"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/06-symf-power-sums.md
source_hash: "ec14fdd8"
translator: agent
reviewed_by: ""
---

Các số của phần mở đầu là các tổng lũy thừa. Mục này viết các tổng lũy thừa theo các cơ sở của $\Lambda$, chứng minh hệ thức truy hồi của phần mở đầu, và chứng minh tính chia hết cho một số nguyên tố.

::: definition def:symf-power-sum (Hàm đối xứng tổng lũy thừa) {lean="none: Mathlib chỉ có psum theo hữu hạn biến"}
Với $k \ge 1$, **hàm đối xứng tổng lũy thừa** là $p_k = m_k = x_1^k + x_2^k + \cdots$. Với một phân hoạch $\lambda$, ta viết $p_\lambda = p_{\lambda_1} p_{\lambda_2} \cdots p_{\lambda_\ell}$, với $p_\emptyset = 1$.
:::

## Các hệ thức truy hồi của Newton

::: theorem thm:symf-newton (Hằng đẳng thức Newton) {lean="none: Mathlib chứng minh dạng hữu hạn dưới tên MvPolynomial.psum_eq_mul_esymm_sub_sum"}
Với mọi $n \ge 1$, trong $\Lambda$,

$$ n h_n = \sum_{k=1}^{n} p_k h_{n-k} , \qquad n e_n = \sum_{k=1}^{n} (-1)^{k-1} p_k e_{n-k} . $$ {#eq:symf-newton}

Trong $m$ biến, các đẳng thức này vẫn đúng, với $e_n = 0$ khi $n > m$.
:::

::: proof
Ta so sánh các hệ số của một đơn thức $x^\alpha$ với $\lvert \alpha \rvert = n$. Ta không bao giờ phải chia.

Với đẳng thức thứ nhất, vế trái có hệ số $n$. Ở vế phải, một số hạng của $p_k h_{n-k}$ bằng $x^\alpha$ là một cách chọn $i$ sao cho $\alpha_i \ge k$, nhân với đơn thức $x^{\alpha - k \epsilon_i}$ của $h_{n-k}$. Vậy hệ số là số các cặp $(i, k)$ với $1 \le k \le \alpha_i$, tức là $\sum_i \alpha_i = n$.

Với đẳng thức thứ hai, một số hạng của $p_k e_{n-k}$ bằng $x^\alpha$ là $x_i^k$ nhân với một tích $x_S$ của $n - k$ biến khác nhau. Khi đó mọi số mũ của $x^\alpha$, có thể trừ $\alpha_i$, không quá $1$. Có ba trường hợp.

1. Mọi $\alpha_j \le 1$. Khi đó $k = 1$ và $i \notin S$, và $i$ là một chỉ số bất kỳ trong $n$ chỉ số có $\alpha_i = 1$. Dấu là $+1$, nên hệ số là $n$, như trong $n e_n$.
2. Có một $\alpha_i = a \ge 2$, và các $\alpha_j$ còn lại không quá $1$. Khi đó $i$ được xác định duy nhất. Hoặc $i \notin S$ và $k = a$, với dấu $(-1)^{a-1}$, hoặc $i \in S$ và $k = a - 1$, với dấu $(-1)^{a-2}$. Hai số hạng triệt tiêu nhau, và $e_n$ không có đơn thức nào như vậy.
3. Có hai số mũ ít nhất bằng $2$. Khi đó cả hai vế đều không có số hạng nào như vậy.

Cuối cùng, $\pi_m$ là một đồng cấu vành với $\pi_m(e_n) = 0$ khi $n > m$.
:::

Các đẳng thức này cho mỗi $p_n$ như một đa thức hệ số nguyên theo các $e_k$. Ta bắt đầu từ $p_1 = e_1$ và giải đẳng thức thứ hai theo $p_n$.

::: example ex:symf-p4 (Tổng lũy thừa bậc bốn) {lean="none: một ví dụ tính cụ thể"}
Đẳng thức thứ hai với $n = 2, 3, 4$ cho

$$ p_2 = e_1 p_1 - 2 e_2 , \quad p_3 = e_1 p_2 - e_2 p_1 + 3 e_3 , \quad p_4 = e_1 p_3 - e_2 p_2 + e_3 p_1 - 4 e_4 . $$

Ta thế lần lượt từng bước: $p_2 = e_1^2 - 2 e_2$, rồi $p_3 = e_1^3 - 3 e_1 e_2 + 3 e_3$, và

$$ p_4 = e_1^4 - 4 e_1^2 e_2 + 2 e_2^2 + 4 e_1 e_3 - 4 e_4 . $$

Để thử lại, ta đặt $x_1 = x_2 = 1$ và mọi biến khác bằng $0$. Khi đó $e_1 = 2$, $e_2 = 1$, $e_3 = e_4 = 0$, và vế phải là $16 - 16 + 2 = 2 = p_4(1, 1)$.
:::

Trong ba biến, đẳng thức thứ hai với $n \ge 4$ chỉ có các số hạng với $k \ge n - 3$. Đẳng thức đó nói rằng $p_n = e_1 p_{n-1} - e_2 p_{n-2} + e_3 p_{n-3}$. Với các nghiệm của $x^3 - x - 1$, ta có $e_1 = 0$, $e_2 = -1$ và $e_3 = 1$. Vậy $p_n = p_{n-2} + p_{n-3}$, đó là hệ thức truy hồi của phần mở đầu. Các giá trị ban đầu đến từ @ex:symf-p4: $p_1 = 0$, $p_2 = 2$ và $p_3 = 3$.

## Ba khai triển

Cho $\lambda$ có $m_i$ phần bằng $i$. Ta dùng các số $z_\lambda = \prod_i i^{m_i} m_i!$ và $\varepsilon_\lambda = (-1)^{\lvert \lambda \rvert - \ell(\lambda)}$. Theo @lem:pol-cycle-type-count, $n!/z_\lambda$ là số các hoán vị của $\{1, \dots, n\}$ có kiểu chu trình $\lambda$. Dấu của một hoán vị như vậy là $\varepsilon_\lambda$, vì một chu trình độ dài $i$ có dấu $(-1)^{i-1}$.

::: proposition prop:symf-power-expansions (Khai triển theo tổng lũy thừa) {lean="none: Mathlib không có vành các hàm đối xứng"}
Các $p_\lambda$ với $\lambda \vdash n$ tạo thành một cơ sở của không gian vectơ $\Lambda_{\mathbb{Q}}^n$ trên $\mathbb{Q}$, nên $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$, và các $p_k$ là độc lập đại số. Hơn nữa

$$ h_n = \sum_{\lambda \vdash n} \frac{p_\lambda}{z_\lambda} , \qquad e_n = \sum_{\lambda \vdash n} \varepsilon_\lambda \frac{p_\lambda}{z_\lambda} , \qquad \omega(p_\lambda) = \varepsilon_\lambda \, p_\lambda . $$ {#eq:symf-power-expansions}
:::

::: proof
Tính sinh. Bằng quy nạp theo $n$, đẳng thức thứ hai của @eq:symf-newton cho $e_n$ như một đa thức theo $p_1, \dots, p_n$ với hệ số hữu tỉ; ở đây ta chia cho $n$, điều này được phép trong $\Lambda_{\mathbb{Q}}$. Mỗi phần tử của $\Lambda_{\mathbb{Q}}^n$ là một tổ hợp hữu tỉ của các $m_\lambda$, nên nó là một đa thức theo các $e_k$ theo @thm:symf-fundamental. Vậy $\Lambda_{\mathbb{Q}}^n$ là bao tuyến tính của các $p_\lambda$ với $\lambda \vdash n$. Có $p(n)$ phần tử như vậy, và số chiều là $p(n)$, nên chúng là một cơ sở. Tính độc lập của các $p_k$ suy ra như trong Bước 3 của chứng minh @thm:symf-fundamental.

Công thức cho $h_n$. Đặt $c_n = \sum_{\lambda \vdash n} p_\lambda / z_\lambda$ và $c_0 = 1$. Khi đó $n! \, c_n = \sum_{\sigma} p_{\lambda(\sigma)}$ trên mọi hoán vị $\sigma$ của $\{1, \dots, n\}$, trong đó $\lambda(\sigma)$ là kiểu chu trình. Ta phân loại các hoán vị theo độ dài $k$ của chu trình chứa $n$. Có $(n-1)!/(n-k)!$ cách chọn chu trình này: ta liệt kê $k - 1$ phần tử đứng sau $n$ trong chu trình. Trên $n - k$ phần tử còn lại, ta lấy một hoán vị bất kỳ. Vậy

$$ n! \, c_n = \sum_{k=1}^{n} \frac{(n-1)!}{(n-k)!} \, p_k \, (n-k)! \, c_{n-k} , \quad \text{tức là} \quad n c_n = \sum_{k=1}^{n} p_k c_{n-k} . $$

Các $h_n$ thỏa mãn cùng hệ thức truy hồi này theo @eq:symf-newton, với $h_0 = c_0$. Vậy $c_n = h_n$ với mọi $n$.

Ánh xạ $\omega$. Áp dụng $\omega$ vào đẳng thức thứ nhất của @eq:symf-newton. Theo @thm:symf-omega, $n e_n = \sum_{k} \omega(p_k) e_{n-k}$. Giả sử $\omega(p_k) = (-1)^{k-1} p_k$ với $k < n$. Trừ đẳng thức thứ hai: mọi số hạng triệt tiêu nhau, trừ $\omega(p_n) - (-1)^{n-1} p_n = 0$. Vậy $\omega(p_\lambda) = \prod_i (-1)^{\lambda_i - 1} p_\lambda = \varepsilon_\lambda p_\lambda$. Áp dụng $\omega$ vào công thức cho $h_n$ để được công thức cho $e_n$.
:::

Công thức cho $h_n$ là chỉ số chu trình của nhóm đối xứng. D2 viết nó là $Z(S_n) = \sum_m p_1^{m_1} p_2^{m_2} \cdots / z_m$ trong @eq:pol-symmetric, trong đó các $p_k$ là các biến và $m$ là vectơ gồm số chu trình của mỗi độ dài (@def:pol-cycle-index). Ở đây vectơ $m$ là phân hoạch $\lambda$ có $m_i$ phần bằng $i$, và $z_m = z_\lambda$. Vậy $h_n$ là $Z(S_n)$ khi ta đặt các tổng lũy thừa vào chỗ các biến. Khi đó @thm:pol-symmetric-cycle-index trở thành $H(t) = \exp \sum_{k \ge 1} p_k t^k / k$. Với $n = 2$, ta được $h_2 = (p_1^2 + p_2)/2$ và $e_2 = (p_1^2 - p_2)/2$.

Các hệ số $1/z_\lambda$ không là số nguyên, và điều này là cần thiết. Các $p_\lambda$ không là một cơ sở của $\Lambda^n$ trên $\mathbb{Z}$ với $n \ge 2$. Khai triển của $h_n$ trong cơ sở $p_\lambda$ của $\Lambda_{\mathbb{Q}}^n$ là duy nhất, và hệ số của nó tại $p_1^n$ là $1/n!$. Ví dụ, $h_2 = (p_1^2 + p_2)/2$.

## Tính chia hết cho một số nguyên tố

Với $f \in \Lambda$, ta viết $f(x^q)$ cho chuỗi mà ta được khi thay mỗi $x_i$ bằng $x_i^q$. Chuỗi này lại đối xứng và có bậc bị chặn, nên $f(x^q) \in \Lambda$. Ví dụ, $p_1(x^q) = p_q$.

::: proposition prop:symf-prime (Lũy thừa theo môđun một số nguyên tố) {lean="none: Mathlib không có vành các hàm đối xứng"}
Cho $q$ là một số nguyên tố và $f \in \Lambda$. Khi đó $f^q - f(x^q) \in q \Lambda$.
:::

::: proof
Đặt $g = f^q - f(x^q)$. Khi đó $g \in \Lambda$. Ta chỉ ra rằng mỗi hệ số của $g$ chia hết cho $q$. Khi đó $g / q$ có hệ số nguyên, có bậc bị chặn và có cùng tính đối xứng, nên $g / q \in \Lambda$.

Lấy một đơn thức $x^\alpha$, và chọn $n$ đủ lớn để $x^\alpha$ chỉ dùng $x_1, \dots, x_n$. Phép cắt cụt $\pi_n$ giữ nguyên hệ số của $x^\alpha$. Vì $f$ có bậc bị chặn, $F = \pi_n(f)$ là một đa thức, tức là một tổng hữu hạn $\sum_\beta c_\beta x^\beta$. Theo định lý đa thức, $F^q$ là tổng trên mọi cách chọn $q$ số hạng có lặp, với các hệ số đa thức $q!/(k_1! k_2! \cdots)$. Nếu không có $k_j$ nào bằng $q$, thì mọi $k_j$ nhỏ hơn $q$, và $q$ chia hết hệ số này, vì $q$ chia hết $q!$ nhưng không chia hết mẫu số. Vậy $F^q \equiv \sum_\beta c_\beta^q x^{q\beta}$ theo môđun $q$. Mà $c^q \equiv c$ với mọi số nguyên $c$: với $c \ge 1$, đây là [[fermat-little-theorem|định lý Fermat nhỏ]] (@cor:pol-fermat), và mỗi số nguyên đồng dư theo môđun $q$ với một số nguyên dương. Vậy $c_\beta^q \equiv c_\beta$ và $F^q \equiv F(x_1^q, \dots, x_n^q)$. Đây chính là $\pi_n(g) \equiv 0$ theo môđun $q$, theo từng hệ số.
:::

Bây giờ lấy $f = p_1$, nên $p_1^q - p_q = q g$ với $g \in \Lambda$. Ta đặt vào đó các nghiệm $a, b, c$ của $x^3 - x - 1$. Theo @sec:symf-elementary, $\pi_3(g)$ nhận một giá trị nguyên $G$ tại các nghiệm này. Vậy $p_1(a, b, c)^q - p_q(a, b, c) = qG$. Ở đây ta dùng $p_1(a, b, c) = 0$: điều này cho $p_q(a, b, c) = -qG$, và $q$ chia hết $p_q$. @exr:symf-fermat-roots xét mọi đa thức monic có hệ số nguyên.

::: example ex:symf-271441 (Một hợp số vượt qua phép thử) {lean="none: một phép tính bằng chương trình"}
Mệnh đề đảo không đúng: $k \mid p_k$ không buộc $k$ là số nguyên tố. Một phép tìm kiếm trên mọi $k < 271441$, với $p_k$ được tính theo môđun $k$, không tìm thấy hợp số $k$ nào sao cho $k \mid p_k$. Nhưng $k = 271441 = 521^2$ vượt qua phép thử. Số $p_{271441}$ có $33150$ chữ số. Ma trận $A$ có các hàng $(0, 1, 1)$, $(1, 0, 0)$ và $(0, 1, 0)$ có đa thức đặc trưng $x^3 - x - 1$, nên các trị riêng của nó là $a, b, c$, và $p_k$ là vết của $A^k$. Gói `symfun` tính $A^k$ bằng bình phương liên tiếp, với các số nguyên chính xác, hoặc theo môđun `mod` nếu số này được cho:

```go file=examples/D6/symfun/roots.go region=perrin
for ; n > 0; n >>= 1 {
    if n&1 == 1 {
        R = mul3(R, A, mod)
    }
    A = mul3(A, A, mod)
}
t := new(big.Int).Add(R[0][0], R[1][1])
t.Add(t, R[2][2])
```

Phép kiểm thử của gói tính $p_{271441}$ không theo môđun nào và kiểm tra rằng $271441$ chia hết số đó.
:::

::: check chk:symf-power-sums
1. Viết $p_3$ theo các $h_k$, bằng đẳng thức thứ nhất của @eq:symf-newton.
2. Tính $z_\lambda$ với các phân hoạch của $3$, và kiểm tra rằng $\sum_{\lambda \vdash 3} 1/z_\lambda = 1$.
3. Với các nghiệm của $x^2 - x - 1$, tìm $p_5$ theo môđun $5$ bằng @prop:symf-prime, và so sánh với số Lucas $11$.
:::

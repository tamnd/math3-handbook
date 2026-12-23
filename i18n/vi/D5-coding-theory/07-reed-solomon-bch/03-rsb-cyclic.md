---
title: "Mã Reed-Solomon như mã cyclic"
source: content/D5-coding-theory/07-reed-solomon-bch/03-rsb-cyclic.md
source_hash: "fdba8e82"
translator: agent
reviewed_by: ""
---

Trong mục này, $q \ge 3$, $n = q - 1$, và $\alpha$ là một phần tử sinh của $\mathbb{F}_q^\times$. Các điểm là $\alpha_i = \alpha^{i-1}$, nên mọi phần tử khác không đều xuất hiện. Như trong Chương 6, ta đánh số các vị trí từ 0, và một thông điệp $f$ có từ mã $c_i = f(\alpha^i)$ với $0 \le i < n$. Đây là phép biến đổi của chính $f$ (@def:ffc-fourier). Một phép biến đổi thứ hai trả lại các hệ số theo thứ tự ngược.

::: theorem thm:rsb-cyclic-rs (Mã Reed-Solomon là mã cyclic) {lean="none: needs the zeros of the codeword polynomials at the powers of a primitive element and a count of dimensions; the proof is long"}
Cho $q \ge 3$, $n = q - 1$ và $1 \le k < n$. Mã $\operatorname{RS}_q[n, k]$ với các điểm $1, \alpha, \dots, \alpha^{n-1}$ là mã cyclic có đa thức sinh
$$ g(x) = \prod_{j=1}^{n-k} (x - \alpha^j) . $$ {#eq:rsb-cyclic-g}
:::

::: proof
Cho $f = f_0 + \dots + f_{n-1} x^{n-1}$ với $f_l = 0$ khi $l \ge k$, và cho $c_i = f(\alpha^i)$. Phép biến đổi của $c$ là
$$ C_j = \sum_{i=0}^{n-1} f(\alpha^i) \, \alpha^{ij} = \sum_{l=0}^{n-1} f_l \sum_{i=0}^{n-1} \alpha^{i(l + j)} = n f_{-j} , $$ {#eq:rsb-spectrum}
trong đó chỉ số $-j$ được đọc theo modulo $n$. Tổng bên trong bằng $n$ nếu $l + j \equiv 0 \pmod n$. Nếu không, nó là một tổng cấp số nhân có giá trị 0, như trong @thm:ffc-fourier-inverse. Với $1 \le j \le n - k$, chỉ số $-j$ ứng với $n - j \ge k$, nên $C_j = 0$.

Đặt $T = \{1, \dots, n - k\}$. Ta có $\alpha \in \mathbb{F}_q$, nên mỗi lớp kề chia đường tròn chỉ có một phần tử, và $T$ là tập xác định của mã cyclic của $g$. Theo @thm:cycc-zeros, mã này chứa $c$, và số chiều của nó là $n - (n - k) = k$. Mã Reed-Solomon có cùng số chiều, nên hai mã bằng nhau.
:::

Trong $\mathbb{F}_q$, số $n = q - 1$ bằng $-1$, nên @eq:rsb-spectrum nói rằng $C_j = -f_{-j}$. Trong đặc số 2, dấu trừ biến mất (@fig:rsb-spectrum).

::: figure fig:rsb-spectrum {fig=d5-rsb-spectrum width=1}
Một từ $f$ gồm 5 hệ số trên $\mathbb{F}_{16}$, từ mã $c$ của nó trong $\operatorname{RS}_{16}[15, 5]$, và phép biến đổi $C$ của $c$. Một số $e$ thay cho $\alpha^e$, và một ô trống là 0. Phép biến đổi bằng 0 tại 10 vị trí $1, \dots, 10$. Các ô còn lại chứa thông điệp theo thứ tự ngược.
:::

## Hai bộ mã hóa

::: algorithm alg:rsb-encode-cyclic (Mã hóa bằng đa thức sinh)
1. đầu vào: một phần tử sinh $\alpha$ của $\mathbb{F}_q^\times$ và một thông điệp $m_0, \dots, m_{k-1}$ với $1 \le k < n = q - 1$
2. $g \leftarrow \prod_{j=1}^{n-k} (x - \alpha^j)$
3. $\rho \leftarrow x^{n-k} m(x) \bmod g(x)$, bằng thanh ghi của @alg:cycc-encode
4. trả về $x^{n-k} m(x) - \rho(x)$
:::

Theo @prop:cycc-encoding, $k$ chữ cái cuối của đầu ra là thông điệp. Với $k$ cố định, thanh ghi thực hiện $k(n - k)$ phép nhân.

::: example ex:rsb-two (Một thông điệp, hai từ mã)
Lấy $\operatorname{RS}_{16}[15, 5]$ và thông điệp $m = 1 + x^3$, tức là $10010$. @alg:rsb-encode cho các giá trị $1 + \alpha^{3i}$. Chúng lặp lại với chu kỳ 5:
$$ 0, \ \alpha^{14}, \ \alpha^{13}, \ \alpha^7, \ \alpha^{11}, \ 0, \ \alpha^{14}, \ \dots $$
@alg:rsb-encode-cyclic cho từ
$$ \alpha^5, \ \alpha^9, \ \alpha^3, \ \alpha^6, \ \alpha^{13}, \ \alpha^2, \ \alpha^{12}, \ \alpha^3, \ \alpha^4, \ \alpha^9, \ 1, \ 0, \ 0, \ 1, \ 0 . $$
Cả hai từ đều thuộc mã, nhưng chúng khác nhau. Hai bộ mã hóa đưa một thông điệp tới hai từ mã khác nhau. Tập mọi từ mã thì vẫn là một.
:::

Phép thử `TestTwoEncoders` kiểm tra điều này cho chín trường có nhiều nhất 16 phần tử, với mỗi $k < n$ và 40 thông điệp ngẫu nhiên. Phép biến đổi của các giá trị bằng 0 tại $1, \dots, n - k$. Từ hệ thống, sau khi nội suy, cho một đa thức bậc nhỏ hơn $k$.

::: check chk:rsb-cyclic
1. Với $q = 5$ và $\alpha = 2$, hãy khai triển đa thức sinh của $\operatorname{RS}_5[4, 2]$.
2. Trong @fig:rsb-spectrum, phần tử nào của $C$ là hệ số $f_4$?
3. Vì sao @thm:rsb-cyclic-rs không áp dụng cho $\operatorname{RS}_q[q, k]$, mã có 0 trong số các điểm?
:::

---
title: Bình phương tối thiểu và đa thức trực giao
source: content/C1-numerical-analysis/04-best-approximation/02-bap-least-squares.md
source_hash: "1f98e44c"
translator: agent
reviewed_by: ""
---

Khớp $f$ trên $[0, 1]$ theo chuẩn 2 bằng $p(x) = c_0 + c_1 x + \dots + c_{n - 1} x^{n - 1}$. Theo @prop:bap-unique-2-norm, sai số phải trực giao với mỗi $x^{i}$, điều này cho [[normal-equations|hệ phương trình chuẩn]] của A1 (@def:normal-equations):
$$ \sum_{j = 0}^{n - 1} \Bigl( \int_0^1 x^{i + j} \, dx \Bigr) c_j = \int_0^1 x^{i} f(x) \, dx \qquad (i = 0, \dots, n - 1) . $$ {#eq:bap-normal}
Ma trận này có một cái tên nổi tiếng.

::: definition def:bap-hilbert (Ma trận Hilbert)
**Ma trận Hilbert** cấp $n$ là ma trận $n \times n$ $H_n$ với các phần tử $(H_n)_{ij} = 1/(i + j + 1)$, $i, j = 0, \dots, n - 1$. Nó là ma trận Gram $\int_0^1 x^{i} x^{j} \, dx$ của các đơn thức trên $[0, 1]$.
:::

::: lean def:bap-hilbert
:::

$H_n$ đối xứng và xác định dương, vì $c^{\mathsf T} H_n c = \int_0^1 p(x)^2 \, dx > 0$ với $c \ne 0$. Nhưng số điều kiện của nó tăng nhanh, như @fig:bap-hilbert cho thấy. Với $n = 12$, nó vượt quá $10^{16}$, nên hệ phương trình chuẩn bậc 11 trong độ chính xác kép có thể mất mọi chữ số. Lý do là $x^{10}$ và $x^{11}$ gần như song song theo chuẩn 2: góc giữa chúng khoảng $0.045$ radian, nhỏ hơn 3 độ.

::: figure fig:bap-hilbert {fig=c1-bap-hilbert width=0.75}
Số điều kiện $\kappa_2(H_n)$ của ma trận Hilbert theo $n$, trên thang lũy thừa của mười. Nó bằng $19.3$ với $n = 2$, $1.6 \cdot 10^{13}$ với $n = 10$ và vượt quá $1/u \approx 10^{16}$ (nét đứt) tại $n = 12$. Mỗi hàng mới nhân nó với một thừa số từ 25 đến 34.
:::

Cách chữa là một cơ sở tốt hơn. Nếu cơ sở trực giao, ma trận của hệ phương trình chuẩn là ma trận đường chéo và mỗi hệ số là một tích trong.

## Đa thức trực giao

Cho $w$ là một hàm trọng trên $(a, b)$: liên tục, dương trên $(a, b)$, và có $\int_a^b \lvert x \rvert^{k} w(x) \, dx$ hữu hạn với mọi $k$. Nó cho [[inner-product|tích trong]]
$$ \langle f, g \rangle = \int_a^b f(x) g(x) w(x) \, dx . $$ {#eq:bap-weighted}

::: definition def:bap-orthogonal-polynomials (Đa thức trực giao)
Một dãy $p_0, p_1, p_2, \dots$ các đa thức với $\deg p_k = k$ và $\langle p_j, p_k \rangle = 0$ khi $j \ne k$ là một dãy **đa thức trực giao** với hàm trọng $w$. Dãy là monic nếu mỗi $p_k$ có hệ số cao nhất bằng 1.
:::

::: lean def:bap-orthogonal-polynomials
:::

[[gram-schmidt|Quá trình Gram-Schmidt]] (@thm:gram-schmidt) áp dụng cho $1, x, x^2, \dots$ cho một dãy như vậy. Dãy này duy nhất nếu không kể một thừa số ở mỗi $p_k$: các đa thức bậc không quá $k$ trực giao với $\mathcal{P}_{k - 1}$ tạo thành một không gian một chiều. Vì $p_0, \dots, p_n$ là một cơ sở trực giao của $\mathcal{P}_n$, xấp xỉ tốt nhất bậc $n$ theo chuẩn 2 có trọng là
$$ p^*(x) = \sum_{k = 0}^{n} \frac{\langle f, p_k \rangle}{\langle p_k, p_k \rangle} \, p_k(x) . $$ {#eq:bap-ls-orth}
Không cần giải ma trận nào, và việc tăng bậc thêm một số hạng mà không thay đổi các số hạng khác.

Gram-Schmidt tốn $O(n^2)$ tích trong và có thể mất tính trực giao trong số học dấu phẩy động. Có một con đường ngắn hơn nhiều.

::: theorem thm:bap-three-term (Hệ thức truy hồi ba số hạng) {lean="none: Mathlib không có đa thức trực giao cho một hàm trọng tổng quát"}
Các đa thức trực giao monic với một hàm trọng $w$ thỏa mãn $p_0 = 1$, $p_1 = x - \alpha_0$ và **hệ thức truy hồi ba số hạng**
$$ p_{k + 1}(x) = (x - \alpha_k) \, p_k(x) - \beta_k \, p_{k - 1}(x) \qquad (k \ge 1) , $$ {#eq:bap-three-term}
với
$$ \alpha_k = \frac{\langle x p_k, p_k \rangle}{\langle p_k, p_k \rangle} , \qquad \beta_k = \frac{\langle p_k, p_k \rangle}{\langle p_{k - 1}, p_{k - 1} \rangle} > 0 . $$
:::

::: proof
Đa thức $x p_k - p_{k + 1}$ có bậc không quá $k$, nên nó là một tổ hợp $\sum_{j \le k} c_j p_j$ với $c_j = \langle x p_k - p_{k + 1}, p_j \rangle/\langle p_j, p_j \rangle = \langle p_k, x p_j \rangle/\langle p_j, p_j \rangle$. Ở đây ta đã dùng $\langle p_{k + 1}, p_j \rangle = 0$ và $\langle x p_k, p_j \rangle = \langle p_k, x p_j \rangle$, đẳng thức này đúng vì $x$ là số thực. Với $j \le k - 2$, đa thức $x p_j$ có bậc nhỏ hơn $k$, nên nó trực giao với $p_k$ và $c_j = 0$. Với $j = k$, ta được $c_k = \alpha_k$. Với $j = k - 1$, $x p_{k - 1} = p_k + q$ với $\deg q < k$, nên $c_{k - 1} = \langle p_k, p_k \rangle/\langle p_{k - 1}, p_{k - 1} \rangle = \beta_k$. Trường hợp $k = 0$ giống như vậy nhưng không có $p_{-1}$.
:::

Vậy mỗi đa thức mới cần hai tích trong, và việc tính $p_0(x), \dots, p_n(x)$ tại một điểm tốn $O(n)$ phép toán. Một phản ví dụ cho thấy hệ thức truy hồi phụ thuộc vào tính đối xứng $\langle x f, g \rangle = \langle f, x g \rangle$. Với tích trong $\langle f, g \rangle + f'(0) g'(0)$, phép nhân với $x$ không đối xứng, và các đa thức trực giao cần mọi số hạng trước đó.

## Đa thức Legendre

Với $w = 1$ trên $[-1, 1]$, các đa thức trực giao được chuẩn hóa bởi $P_k(1) = 1$ là các **đa thức Legendre**. Chúng thỏa mãn $P_0 = 1$, $P_1 = x$ và
$$ (k + 1) P_{k + 1}(x) = (2k + 1) \, x P_k(x) - k P_{k - 1}(x) , $$ {#eq:bap-legendre}
một bài tập suy ra hệ thức này từ @thm:bap-three-term. Vậy $P_2 = \frac{1}{2}(3x^2 - 1)$ và $P_3 = \frac{1}{2}(5x^3 - 3x)$, và $\langle P_k, P_k \rangle = 2/(2k + 1)$. @fig:bap-legendre cho thấy sáu đa thức đầu tiên.

::: figure fig:bap-legendre {fig=c1-bap-legendre width=0.75}
Các đa thức Legendre $P_0, \dots, P_5$ trên $[-1, 1]$, với $P_5$ có màu nhấn. Tất cả đều bằng $1$ tại $x = 1$, và $P_k$ có $k$ không điểm bên trong khoảng.
:::

Hàm Go tính chúng bằng hệ thức truy hồi:

```go file=examples/C1/approx/approx.go region=legendre
p := make([]float64, n+1)
p[0] = 1
if n > 0 {
    p[1] = x
}
for k := 1; k < n; k++ {
    p[k+1] = (float64(2*k+1)*x*p[k] - float64(k)*p[k-1]) / float64(k+1)
}
return p
```

Với $e^{x}$ trên $[-1, 1]$, @eq:bap-ls-orth cùng $\langle e^{x}, 1 \rangle = e - e^{-1}$ và $\langle e^{x}, x \rangle = 2 e^{-1}$ lại cho đường thẳng $\sinh 1 + (3/e) x$ của @sec:bap-normed. Với cơ sở Legendre, phép khớp bình phương tối thiểu bậc 30 không khó hơn phép khớp bậc 1, trong khi cơ sở đơn thức thất bại ở bậc 11.

## Các không điểm

Các không điểm của $P_k$ trong @fig:bap-legendre là thực, đơn và nằm bên trong khoảng. Điều này đúng với mọi hàm trọng, và Chương 6 dùng các không điểm này làm các nút của cầu phương Gauss.

::: proposition prop:bap-zeros-real (Không điểm của đa thức trực giao) {lean="none: Mathlib không có đa thức trực giao cho một hàm trọng tổng quát"}
Với $k \ge 1$, đa thức trực giao $p_k$ với một hàm trọng $w$ trên $(a, b)$ có $k$ không điểm thực phân biệt, tất cả nằm trong $(a, b)$.
:::

::: proof
Cho $z_1 < \dots < z_m$ là các điểm của $(a, b)$ nơi $p_k$ đổi dấu, và đặt $q(x) = (x - z_1) \cdots (x - z_m)$, với $q = 1$ nếu $m = 0$. Khi đó $p_k q$ không đổi dấu trên $(a, b)$ và không đồng nhất bằng không, nên $\langle p_k, q \rangle \ne 0$. Nếu $m < k$ thì $\deg q < k$ và $\langle p_k, q \rangle = 0$, điều này sai. Vậy $m \ge k$, và vì $p_k$ có bậc $k$, các không điểm của nó chính là $z_1, \dots, z_k$, mỗi không điểm là đơn.
:::

::: pitfall pit:bap-monomial-normal
Đừng thiết lập phép khớp đa thức bình phương tối thiểu bằng cơ sở đơn thức. Hệ phương trình chuẩn @eq:bap-normal có ma trận Hilbert trên $[0, 1]$, và trên các khoảng khác có một ma trận cùng loại, có điều kiện xấu như vậy. Hãy dùng một cơ sở trực giao, hoặc phân tích QR của Chương 7 trên một tập điểm rời rạc.
:::

::: check chk:bap-least-squares
1. Viết hệ phương trình chuẩn cho đường thẳng tốt nhất với $f(x) = x^2$ trên $[0, 1]$ và giải nó.
2. Tìm các đa thức trực giao monic $p_0$, $p_1$, $p_2$ với $w = 1$ trên $[0, 1]$.
3. Kiểm tra rằng $P_2$ từ @eq:bap-legendre trực giao với $1$ trên $[-1, 1]$.
:::

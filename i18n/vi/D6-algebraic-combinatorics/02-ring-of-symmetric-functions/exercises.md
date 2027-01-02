---
title: "Bài tập"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/exercises.md
source_hash: "2c6f27ee"
translator: agent
reviewed_by: ""
---

::: exercise exr:symf-m21-three {level=1}
Liệt kê sáu đơn thức của $m_{21}(x_1, x_2, x_3)$ và tính $m_{21}(1, 2, 3)$. Kiểm tra con số của bạn bằng $m_{21} = e_1 e_2 - 3 e_3$.
:::

::: exercise exr:symf-p3 {level=1}
Viết $p_3$ như một đa thức theo $e_1, e_2, e_3$ bằng @eq:symf-newton. Dùng đa thức đó để tìm $p_3$ cho các nghiệm của $x^3 - x - 1$, và so sánh với @sec:symf-opening.
:::

::: exercise exr:symf-h3 {level=1}
Viết $h_3$ như một đa thức theo $e_1, e_2, e_3$ bằng @eq:symf-eh. Sau đó áp dụng $\omega$ để được $e_3$ theo $h_1, h_2, h_3$.
:::

::: exercise exr:symf-e21-h21 {level=1}
Viết $e_2 e_1$ và $h_2 h_1$ trong cơ sở $m_\lambda$. Với tích thứ nhất, so sánh với @ex:symf-matrices-21.
:::

::: exercise exr:symf-z-four {level=1}
Tính $z_\lambda$ với năm phân hoạch của 4, và chỉ ra rằng $\sum_{\lambda \vdash 4} 1/z_\lambda = 1$. Giải thích tổng này bằng @eq:symf-power-expansions tại $x_1 = 1$ và $x_2 = x_3 = \dots = 0$.
:::

::: exercise exr:symf-quartic {level=2}
Cho $x_1, \dots, x_4$ là các nghiệm phức của $x^4 + a x^3 + b x^2 + c x + d$. Tìm $\sum x_i^2$ và $\sum_{i < j} x_i^2 x_j^2$ như các đa thức theo $a, b, c, d$. Thử lại cả hai đáp số với $x^4 - 1$.
:::

::: exercise exr:symf-newton-short {level=2}
Chỉ ra rằng trong $n$ biến, $p_k = \sum_{i=1}^{n} (-1)^{i-1} e_i p_{k-i}$ với mỗi $k > n$. Cho hai chứng minh: một chứng minh từ @eq:symf-newton, và một chứng minh từ @eq:symf-vieta tại mỗi $x_j$. Quy tắc này nói gì về phần mở đầu?
:::

::: exercise exr:symf-transpose {level=2}
Chỉ ra rằng $M_{\lambda\mu} = M_{\mu\lambda}$. Viết ma trận $(M_{\lambda\mu})$ với các phân hoạch của 3 và kiểm tra rằng ma trận này đối xứng.
:::

::: exercise exr:symf-ex-m {level=2}
Tìm $\operatorname{ex}(m_\lambda)$ với mỗi phân hoạch $\lambda$. Sau đó tính $\operatorname{ex}(e_\lambda)$ bằng các ma trận $M_{\lambda\mu}$, và so sánh với $\operatorname{ex}(e_\lambda) = \prod_i t^{\lambda_i}/\lambda_i!$.
:::

::: exercise exr:symf-fermat-roots {level=2}
Cho $f$ là một đa thức monic có hệ số trong $\mathbb{Z}$, và gọi $p_k$ là tổng các lũy thừa bậc $k$ của các nghiệm phức của $f$. Chỉ ra rằng $p_q \equiv p_1 \pmod{q}$ với mỗi số nguyên tố $q$.
:::

::: exercise exr:symf-perrin-compute {level=2 compute=true}
Với các nghiệm của $x^3 - x - 1$, tính $p_k \bmod k$ với $k = 1, \dots, 1000$ bằng quy tắc của @exr:symf-newton-short theo môđun $k$. Những số $k$ nào chia hết $p_k$?
:::

::: exercise exr:symf-lean-newton {level=2}
Trong Mathlib, `MvPolynomial.esymm σ R k` và `MvPolynomial.psum σ R k` là $e_k$ và $p_k$ theo các biến được đánh chỉ số bởi một kiểu hữu hạn `σ`. Định lý `MvPolynomial.psum_eq_mul_esymm_sub_sum` là đẳng thức thứ hai của @eq:symf-newton, được giải theo $p_k$. Dùng định lý đó để chứng minh trong Lean rằng `2 * esymm σ R 2 = psum σ R 1 ^ 2 - psum σ R 2` với mỗi vành giao hoán `R`.
:::

::: exercise exr:symf-m-denominators {level=3}
Chỉ ra rằng $m_{11}$ không thuộc nhóm con của $\Lambda^2$ được sinh bởi $p_2$ và $p_{11}$. Tổng quát hơn, chỉ ra rằng số nguyên nhỏ nhất $N \ge 1$ sao cho $N e_n$ thuộc nhóm con được sinh bởi các $p_\lambda$ với $\lambda \vdash n$ là $n!$.
:::

::: exercise exr:symf-power-index {level=3}
Chỉ ra rằng các $p_\lambda$ với $\lambda \vdash n$ sinh ra một nhóm con của $\Lambda^n$ có chỉ số $\prod_{\lambda \vdash n} \prod_{i \ge 1} m_i(\lambda)!$, trong đó $m_i(\lambda)$ là số phần của $\lambda$ bằng $i$. Gợi ý: hệ số của $m_\mu$ trong $p_\lambda$ bằng $0$, trừ khi các phần của $\mu$ là tổng của các tập rời nhau gồm các phần của $\lambda$.
:::

::: exercise exr:symf-graphs {level=3}
Xét các đồ thị trên các đỉnh $1, 2, \dots, \ell(\lambda)$ có $n$ cạnh và không có khuyên, trong đó đỉnh $i$ có bậc $\lambda_i$. Chỉ ra rằng số các đồ thị này là hệ số của $m_\lambda$ trong $h_n[e_2]$. Hai đỉnh có thể được nối bởi nhiều hơn một cạnh. Viết $h_2[e_2]$ theo các $m_\lambda$.
:::

::: exercise exr:symf-integer-values {level=3}
Chỉ ra rằng $\frac{1}{2} m_{21}(x_1, \dots, x_n)$ nhận giá trị nguyên tại mọi điểm của $\mathbb{Z}^n$, nhưng nó không thuộc $\Lambda_n$ với $n \ge 2$. Chỉ ra thêm rằng một đa thức thuần nhất một biến có tính chất này có hệ số thuộc $\mathbb{Z}$.
:::

::: exercise exr:symf-quintic {level=3}
Cho $x_1, \dots, x_5$ là các nghiệm của $x^5 + a x + b$. Chỉ ra rằng $\prod_{i < j} (x_i - x_j)^2 = 256 a^5 + 3125 b^4$. Gợi ý: vế trái là một đa thức theo $e_4$ và $e_5$ với hệ số nguyên, và nó có bậc 20 theo các nghiệm.
:::

---
title: "Bài tập"
source: content/N13-harmonic-analysis/05-littlewood-paley/exercises.md
source_hash: "0c58996f"
translator: agent
reviewed_by: ""
---

::: exercise exr:hlp-three-frequencies {level=1}
Cho $f(x) = \cos 2\pi x + \cos 6\pi x + \cos 16\pi x$ trên $\mathbb{T}$, với các tần số $1$, $3$ và $8$. Tìm mọi mảnh $\Delta_j f$, $j \ge 0$, và hàm $\sum_j |\Delta_j f|^2$.
:::

::: exercise exr:hlp-low-symbol {level=1}
Tìm ký hiệu của $\sum_{j < 3} \Delta_j$ trên $\xi \ne 0$. Nó bằng $1$ ở đâu, và bằng $0$ ở đâu?
:::

::: exercise exr:hlp-khinchin-two {level=1}
Chứng minh @eq:hlp-khinchin với $p = 2$ và $A_2 = B_2 = 1$, từ các tích phân của $r_i r_j$.
:::

::: exercise exr:hlp-dilation {level=1}
Cho $f \in L^p(\mathbb{R}^n)$ và $f_2(x) = f(2x)$. Tìm các mảnh của $f_2$ từ các mảnh của $f$, và tìm $S f_2$ từ $Sf$.
:::

::: exercise exr:hlp-fourth-moment {level=2}
Cho $a_1, \dots, a_N$ là các số thực, $F = \sum_j a_j r_j$ và $\sigma^2 = \sum_j a_j^2$. Chứng minh @eq:hlp-fourth-moment. Suy ra rằng $\lVert F \rVert_1 \ge \frac{\sigma}{\sqrt3}$ từ các chuẩn với $p = 2$ và $p = 4$.
:::

::: exercise exr:hlp-marcinkiewicz-zygmund {level=2}
Chứng minh @prop:hlp-marcinkiewicz-zygmund.
:::

::: exercise exr:hlp-dual-square {level=2}
Cho $1 < p < \infty$, và giả sử ta chỉ biết rằng $\lVert Sf \rVert_p \le K \lVert f \rVert_p$ với mọi $f \in L^p(\mathbb{R}^n)$. Chứng minh rằng $\lVert f \rVert_{p'} \le 3K \lVert Sf \rVert_{p'}$ với mọi $f \in L^2 \cap L^{p'}$.
:::

::: exercise exr:hlp-gradient {level=2}
Cho $1 \le p \le \infty$, và cho $f \in L^p(\mathbb{R}^n)$ có các tần số trong $|\xi| \le R$. Chứng minh rằng $\lVert \nabla f \rVert_p \le C R \lVert f \rVert_p$. Với $\Delta_j f$ hãy chứng minh bất đẳng thức $\lVert \Delta_j f \rVert_p \le C 2^{-j} \lVert \nabla \Delta_j f \rVert_p$ theo chiều ngược lại.
:::

::: exercise exr:hlp-sobolev-sup {level=2}
Cho $s > \frac n2$ và $f \in H^s(\mathbb{R}^n)$. Dùng các mảnh để chứng minh rằng $\lVert f \rVert_\infty \le C \lVert f \rVert_{H^s}$.
:::

::: exercise exr:hlp-fs-small-p {level=3}
Chứng minh @eq:hlp-fs-weak, rồi chứng minh trường hợp $1 < p < r$ của @thm:hlp-fefferman-stein.
:::

::: exercise exr:hlp-fs-one {level=3}
Với các hàm $f_j$ của @ex:hlp-many-intervals chứng minh rằng $\sum_{j=1}^N Mf_j(x) \ge \frac12 \log N$ với mọi $x \in [0, 1)$. Suy ra rằng @eq:hlp-fefferman-stein sai với $r = 1$ và mọi $p$.
:::

::: exercise exr:hlp-sharp-endpoint {level=3}
Cho $f$ là một hàm Schwartz trên $\mathbb{R}$ với $\hat f(1) \ne 0$. Chứng minh rằng $D_0 f \notin L^1(\mathbb{R})$. Vậy cận trên của @thm:hlp-sharp sai với $p = 1$. Chứng minh rằng có một cận yếu cho riêng toán tử $D_0$.
:::

::: exercise exr:hlp-weierstrass {level=3}
Cho $0 < \gamma < 1$ và $W(x) = \sum_{j \ge 1} 2^{-j\gamma} \cos(2\pi 2^j x)$. Chứng minh rằng $W \in C^{0,\gamma}$, và rằng $W \notin C^{0,\beta}$ với mỗi $\beta > \gamma$. @thm:fwrk-nowhere thêm được điều gì?
:::

::: exercise exr:hlp-riesz-products {level=3}
Cho $(k_j)$ là một dãy thưa, cho $\sum_j |a_j|^2 < \infty$, và cho tổng $f$ của $\sum_j a_j e_{k_j}$ bị chặn. Chứng minh rằng $\sum_j |a_j| < \infty$. Lấy tích phân của $f$ nhân với các tích $\prod_j \big( 1 + \operatorname{Re}(\varepsilon_j e_{k_j}) \big)$ có $|\varepsilon_j| = 1$, trước hết cho một dãy có tỉ số lớn.
:::

::: exercise exr:hlp-best-constant {level=4 source=haagerup1981}
Chứng minh rằng $A_1 = \frac{1}{\sqrt2}$ là hằng số tốt nhất cho $p = 1$ trong @eq:hlp-khinchin, với các hệ số thực và với các hệ số phức. Cho $\varepsilon \in \{1, -1\}^N$ và $\varphi(\varepsilon) = |\sum_j a_j \varepsilon_j|$, và gọi $\varepsilon^i$ là $\varepsilon$ với dấu thứ $i$ bị đổi. Trước hết chứng minh rằng $\sum_i \varphi(\varepsilon^i) \ge (N - 2) \varphi(\varepsilon)$.
:::

::: exercise exr:hlp-arbitrary-intervals {level=4 source=rubiodefrancia1985}
Cho $I_j = [j, j + 1)$ với $j \in \mathbb{Z}$.

1. Chứng minh @eq:hlp-rubio với các khoảng này và $2 \le p < \infty$.
2. Chứng minh rằng @eq:hlp-rubio sai với các khoảng này và $1 < p < 2$.
:::

::: exercise exr:hlp-compute {level=2 compute=true}
Dùng @alg:hlp-pieces và @alg:hlp-exponent để tính số mũ của các hàm $|\sin \pi x|^{3/4}$, $|\sin \pi x|^{3/2}$ và $\sum_{j=1}^{15} 2^{-j/4} \cos(2\pi 2^j x)$, cùng với sai số chuẩn của phép khớp. Với hàm nào trong ba hàm thì số mũ nói được nhiều hơn lớp Hölder?
:::

::: exercise exr:hlp-lean {level=2 lean=true}
Gọi $S(u)$ là tổng của $(u \pm a_1 \pm \dots \pm a_N)^4$ trên mọi $2^N$ cách chọn dấu, với một danh sách các số hữu tỉ $a_j$. Chứng minh trong Lean bằng quy nạp theo danh sách rằng
$$ S(u) = 2^N \Big( u^4 + 6 u^2 \sigma^2 + 3 \sigma^4 - 2 \sum_{j=1}^N a_j^4 \Big) , \qquad \sigma^2 = \sum_{j=1}^N a_j^2 . $$
Với $u = 0$ đây là @eq:hlp-fourth-moment. Vì sao phép quy nạp cần mọi $u$?
:::

::: lean exr:hlp-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao hàm bình phương trong @thm:hlp-sharp không thay đổi nếu ta đổi dấu một số mảnh $D_j f$. Điều này nói gì về chuẩn của $f$, và vì sao?
- Thảo luận: những chứng minh nào của chương này dùng không gian Hilbert $\ell^2$ một cách thiết yếu, và những chứng minh nào vẫn đúng với $\ell^r$?
- Dự án: ghi một âm thanh ngắn, tính các mảnh của nó, và nghe từng mảnh.

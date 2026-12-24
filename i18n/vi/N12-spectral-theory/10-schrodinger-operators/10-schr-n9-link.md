---
title: "Các hàm điều hòa cầu"
source: content/N12-spectral-theory/10-schrodinger-operators/10-schr-n9-link.md
source_hash: "c5f98fd7"
translator: agent
reviewed_by: ""
---

## Các hàm điều hòa cầu trong N9 {#sec:schr-link-n9 link=N9}

Không gian $\mathcal{H}_l$ của N9 là $h_\ell$ của ta, và các hàm điều hòa cầu bậc $l$ của N9 (@def:psv-spherical-harmonic) lập thành $\mathcal{H}_\ell$ của ta. @prop:psv-dimension có phân tích $P_\ell = h_\ell \oplus |x|^2 P_{\ell - 2}$, số chiều $2\ell + 1$ và tính trực giao. Mệnh đề này còn cho biết rằng một hàm điều hòa cầu $Y$ bậc $\ell$ thỏa mãn $-\Delta_S Y = \ell(\ell + 1) Y$ với toán tử Laplace $\Delta_S$ của mặt cầu. Với $\Delta = \partial_r^2 + \frac2r \partial_r + \frac{1}{r^2} \Delta_S$, đó là nguồn gốc của số hạng $\ell(\ell + 1)/r^2$ trong @eq:schr-radial; @eq:schr-product tránh dùng $\Delta_S$. @thm:psv-spherical-harmonics là tính đầy đủ, được chứng minh như trong phần 3 của @thm:schr-spherical-harmonics.

N9 đi xa hơn theo hai hướng. Các đa thức trong $h_\ell$ không đổi dưới các phép quay quanh trục $x_3$ là các bội của $r^\ell p_\ell(x_3/r)$, với $p_\ell$ là đa thức Legendre bậc $\ell$, theo @eq:psv-axial. N9 lấy được một cơ sở của $h_\ell$ từ các đạo hàm $p_\ell^{(m)}$, dưới dạng $r^{\ell - m} p_\ell^{(m)}(x_3/r)$ nhân với phần thực và phần ảo của $(x_1 + i x_2)^m$ (@fig:psv-harmonics). Khai triển @eq:psv-generating của $1/|x - y|$ theo các đa thức này giải bài toán Dirichlet trong hình cầu. Với hiđrô không cần tới cả hai điều này: phép chứng minh @thm:schr-hydrogen chỉ dùng số chiều của $\mathcal{H}_\ell$ và tính đầy đủ. Trong hình tròn, N9 tách biến cho mặt trống (@thm:psv-disc), và ở đó các hàm Bessel thay cho các đa thức xuyên tâm $v_{n\ell}$ của ta.

::: check chk:schr-link-n9
1. Kiểm tra $-\Delta_S Y = 6 Y$ với $Y = x_1 x_2$ trên mặt cầu, từ $\Delta(x_1 x_2) = 0$ và công thức của $\Delta$ trong tọa độ cực.
2. Viết ra vectơ riêng của $H$ với $n = 3$ và $\ell = 2$ mà phần góc chỉ phụ thuộc vào $x_3/r$. Đa thức Legendre bậc $2$ là $(3c^2 - 1)/2$.
:::

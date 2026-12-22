---
title: "Tách biến"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/07-fpde-n4-link.md
source_hash: "edc9b0c8"
translator: agent
reviewed_by: ""
---

## Cùng phương pháp trên một khoảng {#sec:fpde-link-n4 link=N4}

Trên $[0, 1]$ với $u = 0$ tại cả hai đầu mút N4 tìm các nghiệm $X(x) \, T(t)$ của $u_t = u_{xx}$. Chúng là $e^{-k^2 \pi^2 t} \sin k\pi x$ với $k = 1, 2, \dots$, và dữ kiện được khai triển theo các hàm sin (@eq:bvp-sine-coefficient):
$$ u(x, t) = \sum_{k \ge 1} b_k \, e^{-k^2 \pi^2 t} \sin k\pi x , \qquad f(x) = \sum_{k \ge 1} b_k \sin k\pi x . $$
Với sóng thừa số của $\sin k\pi x$ là $\cos k\pi t$. Với một toán tử có hệ số biến thiên các hàm sin nhường chỗ cho các hàm riêng của nó (@thm:strm-expansion).

Đường thẳng có cùng cấu trúc ấy. Hàm $e^{2\pi i x \xi}$ là một hàm riêng của $\frac{d^2}{dx^2}$ với trị riêng $-4\pi^2 \xi^2$, và @thm:ftr-inversion viết $f$ như một tích phân của các hàm này thay cho một tổng. Các hàm này không nằm trong $L^2(\mathbb{R})$, nên sự hội tụ cần các định lý riêng của nó.

Nếu ta mở rộng $f$ thành một hàm lẻ có chu kỳ $2$, chuỗi sin là chuỗi Fourier của nó. N4 chứng minh trong phần 3 của @thm:strm-expansion rằng nó hội tụ đều nếu $f$ thuộc lớp $C^2$ trên $[0, 1]$ và $f(0) = f(1) = 0$. Với các $f$ khác, xem các Mục 2.3 (tại một điểm), 2.5 (cho các trung bình) và 3.3 (trong $L^2$), và Mục 2.9 cho các chuỗi sin. Mục 4.5 giải phương trình truyền nhiệt trên đường tròn với nhân $H_t$, và công thức tổng Poisson nối hai nhân với nhau: $H_t(\theta) = 2\pi \sum_{k \in \mathbb{Z}} K_t(\theta + 2\pi k)$. Nhiệt trên một đường tròn là nhiệt trên đường thẳng đã quấn vòng, và đây cũng là sai số của @alg:fpde-heat.

N9 tiếp tục từ đây đến các miền, các nguồn và các phương pháp năng lượng.

::: check chk:fpde-link-n4
1. Một sợi dây trên $[0, 1]$ với hai đầu cố định có $u_{tt} = u_{xx}$. Chứng tỏ rằng mọi nghiệm có dạng một chuỗi sin có chu kỳ $2$ theo $t$.
2. Nhân tử nào trên đường thẳng tương ứng với thừa số $e^{-k^2\pi^2 t}$? Nó được đọc tại những tần số $\xi$ nào?
:::

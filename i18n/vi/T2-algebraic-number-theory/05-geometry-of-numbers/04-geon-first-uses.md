---
title: "Những ứng dụng đầu tiên"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/04-geon-first-uses.md
source_hash: "7c394864"
translator: agent
reviewed_by: ""
---

Trước khi trở lại các trường số, ta thử định lý với ba bài toán trên $\mathbb{Z}$. Trong mỗi bài toán, ta chọn một dàn và một tập lồi, rồi so sánh hai thể tích.

## Tổng các bình phương

T1 chứng minh các định lý sau bằng những phương pháp khác (T1, @thm:sqs-two-squares-prime và @thm:sqs-four-squares). Ở đây cùng một bước chứng minh cả hai.

::: proposition prop:geon-squares (Hai bình phương và bốn bình phương)
1. Mọi số nguyên tố $p \equiv 1 \pmod 4$ là tổng của hai bình phương.
2. Mọi số nguyên không âm là tổng của bốn bình phương.
:::

::: proof
1. Có một số nguyên $u$ với $u^2 \equiv -1 \pmod p$. Cho $\Lambda$ là dàn các $(x, y) \in \mathbb{Z}^2$ với $y \equiv ux \pmod p$. Đối thể tích của nó là $p$ (@ex:geon-congruence). Đĩa mở $x^2 + y^2 < 2p$ lồi và đối xứng với diện tích $2\pi p > 4p$. Vậy nó chứa một điểm $(x, y) \neq 0$ của $\Lambda$. Ta có $x^2 + y^2 \equiv x^2(1 + u^2) \equiv 0 \pmod p$ và $0 < x^2 + y^2 < 2p$. Vậy $x^2 + y^2 = p$.
2. Theo đẳng thức Euler (T1, @prop:sqs-euler-identity), một tích của các tổng bốn bình phương lại là một tổng như vậy, và $0$ và $1$ cũng thế. Vậy chỉ cần xét một số nguyên tố $p$. Có các số nguyên $r$ và $s$ với
$$ r^2 + s^2 + 1 \equiv 0 \pmod p . $$
Với $p = 2$, lấy $r = 1$ và $s = 0$. Với $p$ lẻ, $\frac{p+1}{2}$ bình phương modulo $p$ và $\frac{p+1}{2}$ lớp của các số $-1 - s^2$ tổng cộng là $p + 1$ lớp, nên có một lớp nằm trong cả hai tập. Đặt
$$ \Lambda = \{ (x, y, z, w) \in \mathbb{Z}^4 : z \equiv rx + sy, \; w \equiv sx - ry \pmod p \} . $$
Nó là hạt nhân của một đồng cấu toàn ánh $\mathbb{Z}^4 \to (\mathbb{Z}/p\mathbb{Z})^2$. Vậy theo @prop:geon-index, nó là một dàn có đối thể tích $p^2$. Với các điểm của nó
$$ z^2 + w^2 \equiv (rx + sy)^2 + (sx - ry)^2 = (r^2 + s^2)(x^2 + y^2) \equiv -(x^2 + y^2) \pmod p , $$
nên $p$ chia hết $x^2 + y^2 + z^2 + w^2$. Hình cầu bán kính $R$ trong $\mathbb{R}^4$ có thể tích $\frac{\pi^2}{2}R^4$ (N2, @thm:volume-ball). Với hình cầu mở có $R^2 = 2p$, đó là $2\pi^2p^2 = 19.7\ldots p^2$, và nó lớn hơn $2^4\operatorname{covol}(\Lambda) = 16p^2$. Vậy hình cầu chứa một điểm của $\Lambda$ khác $0$. Tổng bốn bình phương của nó là một bội của $p$ nằm giữa $0$ và $2p$, nên nó là $p$.
:::

::: lean prop:geon-squares
:::

::: example ex:geon-seven (Dàn bốn bình phương với $p = 7$)
Lấy $r = 2$ và $s = 3$, vì $4 + 9 + 1 = 14$. Dàn được cho bởi $z \equiv 2x + 3y$ và $w \equiv 3x - 2y \pmod 7$, và đối thể tích của nó là $49$. Hình cầu với $R^2 = 14$ có thể tích $98\pi^2 = 967.2\ldots$, còn $16 \cdot 49 = 784$. Với $x = y = 1$ ta được $z \equiv 5 \equiv -2$ và $w \equiv 1$. Điểm $(1, 1, -2, 1)$ cho $7 = 1 + 1 + 4 + 1$.
:::

Trong hai chiều, tỉ số của các thể tích là $\frac{\pi}{2} = 1.57\ldots$, và trong bốn chiều nó là $\frac{\pi^2}{8} = 1.23\ldots$. Vậy cả hai chứng minh đều dùng được, nhưng chứng minh thứ hai còn dư ít chỗ.

## Các dạng tuyến tính

::: proposition prop:geon-linear-forms (Định lý Minkowski về các dạng tuyến tính) {lean="none: định lý Minkowski về các dạng tuyến tính cần thể tích của một hộp qua một ánh xạ tuyến tính và một lập luận compact, mà Mathlib không đóng gói sẵn"}
Cho $L_i(x) = \sum_j a_{ij}x_j$ với $i = 1, \dots, n$ là các dạng tuyến tính có hệ số thực và $D = \det(a_{ij}) \neq 0$. Cho $c_1, \dots, c_n$ là các số dương với $c_1c_2 \cdots c_n \geq \lvert D \rvert$. Khi đó có $x \in \mathbb{Z}^n$, $x \neq 0$, với
$$ \lvert L_1(x) \rvert \leq c_1, \qquad \lvert L_i(x) \rvert < c_i \quad (i = 2, \dots, n) . $$
:::

Đây là **định lý Minkowski về các dạng tuyến tính**. Tập mọi $x \in \mathbb{R}^n$ với $\lvert L_i(x) \rvert \leq c_i$ với mọi $i$ là một hình hộp có thể tích $2^nc_1 \cdots c_n/\lvert D \rvert \geq 2^n$. Vậy @cor:geon-compact cho khẳng định với dấu $\leq$ ở mọi chỗ. Để được bất đẳng thức ngặt ở mọi chỗ trừ một chỗ, cần thêm một bước nữa, và đó là @exr:geon-linear-forms. Không thể ngặt ở mọi chỗ, như các dạng $L_i(x) = x_i$ với $c_i = 1$ cho thấy.

Định lý Dirichlet về xấp xỉ (T1, @prop:cfr-dirichlet) suy ra ngay. T1 chứng minh nó bằng nguyên lý chuồng bồ câu hoặc liên phân số, cho một số. Phương pháp của mục này xử lý nhiều số cùng một lúc.

::: corollary cor:geon-dirichlet (Định lý Dirichlet cho nhiều số) {lean="none: chứng minh dùng định lý Minkowski về các dạng tuyến tính, mà Mathlib không có"}
Cho $x_1, \dots, x_m$ là các số thực và $N \geq 1$ là một số nguyên. Có các số nguyên $q, p_1, \dots, p_m$ với $1 \leq q \leq N^m$ và $\lvert qx_i - p_i \rvert < \frac1N$ với mọi $i$.
:::

::: proof
Lấy $m + 1$ dạng $L_1 = q$ và $L_{i+1} = qx_i - p_i$ theo các biến $q, p_1, \dots, p_m$. Ma trận của chúng là tam giác với đường chéo $1, -1, \dots, -1$, nên $\lvert D \rvert = 1$. Đặt $c_1 = N^m$ và $c_2 = \dots = c_{m+1} = \frac1N$. Tích là $1$, và @prop:geon-linear-forms cho các số nguyên, không đồng thời bằng $0$, với $\lvert q \rvert \leq N^m$ và $\lvert qx_i - p_i \rvert < \frac1N$. Nếu $q = 0$ thì $\lvert p_i \rvert < \frac1N \leq 1$, nên mọi $p_i = 0$, mâu thuẫn. Nếu $q < 0$, ta đổi mọi dấu.
:::

Với $x_1 = \sqrt2$, $x_2 = \sqrt3$ và $N = 10$, hệ quả cho một $q \leq 100$ nào đó với cả hai sai số nhỏ hơn $0.1$. Số $q$ nhỏ nhất như vậy là $41$. Ở đây $41\sqrt2 = 57.98\ldots$ và $41\sqrt3 = 71.01\ldots$, nên các phân số $\frac{58}{41}$ và $\frac{71}{41}$ gần $\sqrt2$ và $\sqrt3$ với cùng một mẫu số.

::: check chk:geon-first-uses
1. Viết $13$ thành tổng của hai bình phương bằng dàn $y \equiv 5x \pmod{13}$.
2. Vì sao chứng minh phần 1 của @prop:geon-squares không dùng được với $p \equiv 3 \pmod 4$?
3. Cho $m = 1$, $x_1 = \sqrt2$ và $N = 5$ trong @cor:geon-dirichlet. Tìm $q$ và $p_1$.
:::

---
title: "Bài tập"
source: content/N20-geometric-measure-theory/09-federer-fleming/exercises.md
source_hash: "d77e3dbc"
translator: agent
reviewed_by: ""
---

Trong các bài này, $S$ là đường tròn đơn vị và $D$ là hình tròn đơn vị đóng trong mặt phẳng, với định hướng thông thường. “Phần lấp” nghĩa là một dòng nguyên có giá compact và có biên cho trước.

::: exercise exr:fefl-short {level=1}
Với $k \ge 1$, cho $T_k = \sum_{j=1}^k [\![(0, \frac jk), (\frac1k, \frac jk)]\!]$.

1. Tính $\mathbf{M}(T_k)$ và $\mathbf{M}(\partial T_k)$.
2. Tìm giới hạn yếu $T$. Nó sống trên tập nào, và $\vec{T}$ là gì?
3. Dòng $T$ có khả trường không? Cận nào của @thm:fefl-closure không được thỏa mãn?
:::

::: exercise exr:fefl-triangle {level=1}
Cho $\Delta$ là một tam giác có diện tích $a$ trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$, và cho $T$ là một phần lấp của $\partial [\![\Delta]\!]$.

1. Chứng minh rằng $\mathbf{M}(T) \ge a$.
2. Chứng minh rằng $\mathbf{M}(T) > a$ nếu $\operatorname{supp} T$ không nằm trong mặt phẳng đó. Hãy xét $T \llcorner x_3^2$.
:::

::: exercise exr:fefl-segment {level=1}
Cho $p \ne q$ trong $\mathbb{R}^n$. Tìm một dạng định cỡ mà $[\![p, q]\!]$ được định cỡ bởi nó. Những dạng nào có hệ số hằng có tính chất này?
:::

::: exercise exr:fefl-polygon {level=1}
Cho $P_k$ là đa giác đều có $k$ đỉnh trên $S$, với định hướng của $S$. Chứng minh rằng $\mathbf{F}_{\mathbb{Z}}([\![S]\!] - [\![P_k]\!]) \to 0$. Tính cận trên và $\mathbf{M}([\![S]\!] - [\![P_k]\!])$ với $k = 6$.
:::

::: exercise exr:fefl-curve-grid {level=2}
Cho $T$ là một đường cong có độ dài $\ell$ trong mặt phẳng từ $a$ tới $b$, và lấy một lưới hình vuông cạnh $\varepsilon$. Hãy chứng minh trực tiếp @thm:fefl-deformation cho $T$. Cắt đường cong thành các mảnh có độ dài không quá $\varepsilon$, dời mỗi điểm cắt tới một đỉnh gần nhất của lưới, và nối các đỉnh này dọc theo các cạnh. Tìm các cận tường minh cho $\mathbf{M}(P)$, $\mathbf{M}(R)$ và $\mathbf{M}(S)$ trong $T = P + \partial R + S$.
:::

::: exercise exr:fefl-centers {level=2}
Cho $u$ có phân phối đều trong hình lập phương $[-\frac12, \frac12]^n$ và $\lambda = 2 \max_i |u_i|$. Đây là số $\lambda$ của @eq:fefl-retraction với $m = n - 1$.

1. Chứng minh rằng với $n = 2$, trung bình của $\frac1\lambda$ là $2$.
2. Chứng minh rằng trung bình của $\lambda^{-(n-1)}$ là $n$.
3. Trung bình của $\lambda^{-n}$ là gì? Điều này nói gì về việc đẩy một dòng có số chiều $n$ lên biên của hình lập phương?
:::

::: exercise exr:fefl-dust {level=2}
Cho $T_k$ là tổng của $k^2$ đoạn thẳng có độ dài $k^{-2}$, bắt đầu tại các điểm $(\frac ik, \frac jk)$ với $1 \le i, j \le k$ và chạy theo hướng $e_1$. Tính $\mathbf{M}(T_k)$ và $\mathbf{M}(\partial T_k)$, và tìm giới hạn yếu. Vì sao điều này không mâu thuẫn với @thm:fefl-closure?
:::

::: exercise exr:fefl-annulus {level=2}
Cho $S_1$ và $S_2$ là các đường tròn bán kính $1$ và $2$ quanh $0$ trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$, cả hai chạy ngược chiều kim đồng hồ.

1. Tìm phần lấp của $[\![S_2]\!] - [\![S_1]\!]$ có khối lượng nhỏ nhất, và chứng minh rằng nó là phần lấp duy nhất như vậy. Giá của nó có một lỗ.
2. Làm tương tự với $[\![S_2]\!] + [\![S_1]\!]$.
:::

::: exercise exr:fefl-hull {level=2}
Cho $T$ là một dòng cực tiểu hóa khối lượng có số chiều $m \ge 1$, và cho $C$ là bao lồi của $\operatorname{supp} \partial T$. Giả sử $\operatorname{supp} T \not\subset C$.

1. Tìm một vectơ đơn vị $e$ và một số $a$ sao cho $f(x) = \langle e, x \rangle - a$ không quá $0$ trên $C$ và $\lVert T \rVert(\{f > 0\}) > 0$.
2. Đặt $p(x) = x - \max(f(x), 0) \, e$. So sánh $\mathbf{M}(p_\# T)$ với $\mathbf{M}(T)$, và chứng minh rằng $\nabla^E f = 0$ hầu khắp nơi trên $E \cap \{f > 0\}$.
3. Dùng các lát cắt của $T$ theo $f$ để tìm một phần lấp có khối lượng nhỏ hơn. Từ đó suy ra điều gì?
:::

::: exercise exr:fefl-catenoid {level=2 compute=true}
Lập một bảng của $c$ và của diện tích @eq:fefl-catenoid với $h = 0.5, 1, 1.1, 1.2, 1.3$, với nghiệm lớn hơn $c$ của $c \cosh \frac{h}{2c} = 1$. Tìm khoảng cách mà tại đó mặt dây xích và hai hình tròn có diện tích bằng nhau, và khoảng cách lớn nhất mà với nó còn có nghiệm.
:::

::: exercise exr:fefl-omega {level=2}
1. Tính $\frac12 \Omega^2$ trong $\mathbb{C}^2$ và trong $\mathbb{C}^3$. Tìm chuẩn Euclid của dạng thứ hai và so sánh nó với đối khối lượng.
2. Tính giá trị của nó trong $\mathbb{C}^3$ trên mặt phẳng sinh bởi $\partial_{x_1}, \partial_{y_1}, \partial_{x_2}, \cos \alpha \, \partial_{y_2} + \sin \alpha \, \partial_{x_3}$.
:::

::: exercise exr:fefl-lines {level=2}
Cho $D_1 = \{(z, 0) : |z| \le 1\}$ và $D_2 = \{(0, w) : |w| \le 1\}$ trong $\mathbb{C}^2$ với định hướng tự nhiên của chúng. Chứng minh rằng $[\![D_1]\!] + [\![D_2]\!]$ và $[\![D_1]\!] - [\![D_2]\!]$ cực tiểu hóa khối lượng. Giá có phải là một mặt ở gần $0$ không?
:::

::: exercise exr:fefl-code {level=2 compute=true}
Cho $c$ là tổng của ba mặt của một hình lập phương cạnh $2$ gặp nhau tại một đỉnh, với định hướng của chúng trong biên của hình lập phương. Tính khối lượng nhỏ nhất của $c + Dy$ bằng chương trình. Sau đó chứng minh giá trị này bằng tay với ba phép chiếu.
:::

::: exercise exr:fefl-unimodular {level=2}
Cho $D$ là một ma trận với các phần tử $0$, $1$ và $-1$, trong mỗi hàng có không quá một số $1$ và không quá một số $-1$. Chứng minh rằng $D$ hoàn toàn đơn modula. Chứng minh rằng khi đó $Ax = b$ có một nghiệm nguyên với mỗi khối vuông không suy biến $A$ và mỗi $b$ nguyên.
:::

::: exercise exr:fefl-closure-one {level=3}
Chứng minh @thm:fefl-closure với $m = 1$ bằng các đường cong và không dùng lát cắt.

1. Chứng minh rằng một xích trên lưới $P$ có số chiều $1$ với số bội nguyên là một tổng của không quá $\frac12 \mathbf{M}(\partial P)$ đường đi và của các đường đi kín. Tổng của mọi độ dài phải bằng $\mathbf{M}(P)$.
2. Thay $T_j$ bằng các xích trên lưới nhờ @thm:fefl-deformation. Đánh số các đường đi kín của xích thứ $j$ theo độ dài giảm dần, và lấy giới hạn của từng đường đi bằng định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli).
3. Chứng minh rằng đóng góp của các đường đi kín đứng sau $N$ đường đầu tiên vào giá trị tại một dạng $\omega$ tiến tới $0$ khi $N \to \infty$, đều theo $j$.
:::

::: exercise exr:fefl-two-fillings {level=3}
Với $h > 0$, gọi $S_h$ là chu trình của @ex:fefl-circles với định hướng ngược nhau.

1. Cho $T$ là một phần lấp của $S_h$ có khối lượng nhỏ nhất với $\mathbf{M}(T) < 2\pi$. Chứng minh rằng $\langle T, x_3, t \rangle \ne 0$ với hầu hết mọi $t \in (0, h)$.
2. Đặt $g(s) = \lVert T \rVert( \{ |x_3 - \frac h2| < s \} )$. Dùng @thm:fefl-isoperimetric để chứng minh rằng $g(s) \ge \delta s^2$ với $0 < s < \frac h2$, với một hằng số $\delta > 0$ không phụ thuộc vào $h$ và $T$.
3. Chứng minh rằng có một $h$ nhỏ nhất mà với nó hai hình tròn có khối lượng nhỏ nhất. Chứng minh rằng với $h$ này, chu trình $S_h$ có hai phần lấp khác nhau có khối lượng nhỏ nhất.
:::

::: exercise exr:fefl-lean {level=3 lean=true}
Cho $A$ là một ma trận vuông gồm các số nguyên, hoàn toàn đơn modula và có định thức khác $0$. Chứng minh trong Lean rằng mọi phần tử của $A^{-1}$ là $0$, $1$ hoặc $-1$. Dùng `Matrix.IsTotallyUnimodular`.
:::

::: exercise exr:fefl-lagrangian {level=4 source=harveylawson1982}
Trong $\mathbb{C}^m = \mathbb{R}^{2m}$, cho $\phi$ là phần thực của $dz_1 \wedge \dots \wedge dz_m$. Chứng minh rằng $\phi$ là một dạng định cỡ. Cho $V$ là một mặt phẳng $m$ chiều có định hướng. Chứng minh rằng $V$ có giá trị $1$ khi và chỉ khi $V = U(\mathbb{R}^m)$ cùng với định hướng của nó, với một ma trận unita $U$ có định thức $1$.
:::

## Cùng trao đổi

1. Một màng xà phòng, một mô hình bằng giấy và một dòng nguyên có thể có cùng biên. Mỗi thứ đó đếm cái gì là diện tích?
2. Một dạng định cỡ chứng minh một cực tiểu bằng một dạng vi phân. Bạn đã thấy những chứng minh khác thuộc loại này ở đâu, cho các luồng, các lát cắt hay chi phí?
3. Vì sao các số nguyên giúp ích khi lấy giới hạn, mặc dù số thực dễ xử lý hơn trên máy tính?

Dự án: chọn một đường đi kín trên các cạnh của một hình lập phương cạnh $3$. Tìm phần lấp tốt nhất của nó bằng chương trình, in ra dạng $w$, và vẽ cả hai. Sau đó nhúng một mô hình bằng dây của đường đi này vào nước xà phòng rồi so sánh.

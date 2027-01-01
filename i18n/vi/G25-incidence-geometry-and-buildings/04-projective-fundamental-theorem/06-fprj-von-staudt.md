---
title: "Đường thẳng cần một cấu trúc khác"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/06-fprj-von-staudt.md
source_hash: "08e55756"
translator: agent
reviewed_by: ""
---

Giả sử $\dim V = 2$. Khi đó $\mathbf{P}(V) = \mathbf{P}^1(D)$ chỉ có một đường thẳng, nên mỗi song ánh trên các điểm của nó biến các đường thẳng lên các đường thẳng. Ta viết $\infty = [1 : 0]$ và $t = [t : 1]$ với $t \in D$.

::: proposition prop:fprj-line (Các song ánh của một đường thẳng) {lean="none: this library has not stated it yet"}
Cho $D$ là một vành chia.

1. Nếu $|D| \ge 5$, thì có một song ánh của $\mathbf{P}^1(D)$ không phải là $\mathbf{P}(f)$ với bất kỳ ánh xạ nửa tuyến tính $f$ nào.
2. Nếu $|D| \le 4$, thì mỗi song ánh của $\mathbf{P}^1(D)$ là $\mathbf{P}(f)$ với một ánh xạ nửa tuyến tính song ánh $f$.
:::

::: proof
*Phần 1.* Chọn $x \ne y$ trong $D$, cả hai đều khác $0$ và $1$. Cho $\beta$ là song ánh đổi chỗ hai điểm $x$ và $y$ và cố định mọi điểm khác. Giả sử $\beta = \mathbf{P}(f)$, trong đó $f$ là $\sigma$-nửa tuyến tính. Vì $\beta$ cố định $\infty$, $0$ và $1$, ta được $f(e_1) = e_1a$, $f(e_2) = e_2b$ và $f(e_1 + e_2) = (e_1 + e_2)c$, nên $a = b = c$. Ánh xạ nửa tuyến tính $g(v) = f(v)a^{-1}$ có $\mathbf{P}(g) = \beta$ và cố định $e_1$ và $e_2$. Cho $\tau$ là tự đẳng cấu của $g$. Khi đó $g(e_1t + e_2) = e_1\tau(t) + e_2$, nên $\beta(t) = \tau(t)$ với mỗi $t \in D$. Vậy $\tau$ cố định mỗi phần tử của $S = D \setminus \{x, y\}$, và $\tau(x) = y$. Các phần tử mà $\tau$ cố định tạo thành một vành con, và vành con này là $S$, vì $x$ và $y$ không được cố định. Vậy $S$ là một nhóm con cộng tính của $D$, và $D$ là hợp của các lớp kề của $S$. Các lớp kề khác $S$ nằm trong $\{x, y\}$, và có ít nhất một lớp kề như vậy. Vậy $|S| \le 2$, và $|D| \le |S| + 2 \le 4$. Điều này sai với $|D| \ge 5$.

*Phần 2.* Một vành chia hữu hạn là một trường (@thm:csa-little-wedderburn). Vậy $D$ là $\mathbb{F}_2$, $\mathbb{F}_3$ hoặc $\mathbb{F}_4$, và $\mathbf{P}^1(D)$ có $3$, $4$ hoặc $5$ điểm. Theo @cor:fprj-order, nhóm $\mathrm{P}\Gamma\mathrm{L}_2(\mathbb{F}_q)$ có $e \cdot q(q^2 - 1)$ phần tử, tức là $6 = 3!$, $24 = 4!$ và $2 \cdot 60 = 5!$. Đây là các song ánh khác nhau, nên đó là tất cả các song ánh.
:::

Vậy đường thẳng cần một cấu trúc khác: hàng điểm điều hòa. Cho $F$ là một trường. Với các điểm $A = [a]$, $B = [b]$, $C = [c]$, $D = [d]$ của $\mathbf{P}^1(F)$, đặt $|x \, y| = x_1y_2 - x_2y_1$. Tỉ số kép là
$$ (A, B; C, D) = \frac{|c \, a| \, |d \, b|}{|c \, b| \, |d \, a|} $$
với $A, B, C$ đôi một khác nhau và $D \ne A$, như trong @def:pmap-cross-ratio. Theo tọa độ $t$, tỉ số kép là $(c - a)(d - b) / ((c - b)(d - a))$, và các thừa số chứa $\infty$ được bỏ đi (@lem:pmap-cross-ratio-coordinates). Vì $|Ax \, Ay| = \det A \, |x \, y|$, nhóm $\mathrm{PGL}_2(F)$ bảo toàn tỉ số kép. Bốn điểm đôi một khác nhau tạo thành một hàng điểm điều hòa nếu $(A, B; C, D) = -1$ (@def:pmap-harmonic).

*Trung điểm.* Với $D = \infty$, tỉ số kép là $(c - a)/(c - b)$. Vậy $(a, b; c, \infty)$ là điều hòa khi và chỉ khi $c - a = b - c$, tức là $2c = a + b$. Nếu $2 \ne 0$, điều này nói rằng $c$ là trung điểm $(a + b)/2$ (@ex:pmap-midpoint).

*Đặc số $2$.* Nếu tỉ số kép bằng $1$, thì $C = D$, vì $|c \, a| \, |d \, b| - |c \, b| \, |d \, a| = |a \, b| \, |c \, d|$ (khai triển các dấu ngoặc). Ở đây $|a \, b| \ne 0$, vì $A \ne B$. Nếu $2 = 0$, thì $-1 = 1$, và không có hàng điểm điều hòa nào.

::: theorem thm:fprj-von-staudt (Định lý von Staudt) {lean="none: this library has not stated it yet"}
Cho $F$ và $F'$ là các trường với $2 \ne 0$. Cho $\varphi \colon \mathbf{P}^1(F) \to \mathbf{P}^1(F')$ là một song ánh biến mỗi hàng điểm điều hòa thành một hàng điểm điều hòa. Khi đó $\varphi = \mathbf{P}(f)$ với một đẳng cấu $\sigma \colon F \to F'$ và một ánh xạ $\sigma$-nửa tuyến tính song ánh $f$.
:::

Đây là **định lý von Staudt**. Giả thiết chỉ đòi hỏi một chiều: ảnh của một hàng điểm điều hòa là một hàng điểm điều hòa, còn chiều ngược lại không được giả sử. @fig:fprj-harmonic cho thấy hai hàng điểm điều hòa của chứng minh.

::: figure fig:fprj-harmonic {fig=g25-fprj-harmonic width=0.95}
Hai hàng điểm điều hòa trên đường thẳng thực, mỗi hàng cùng với tứ đỉnh dựng một điểm của nó (@prop:pmap-complete-quadrilateral). Bên trái: $(a, b; c, \infty)$ với trung điểm $c$. Đường thẳng $RS$ qua $\infty$ song song với trục, các đường thẳng $aS$ và $bR$ cắt nhau tại $T$, và $PT$ cắt trục tại $c$. Bên phải: $(x, -x; 1, x^2)$ với $x = 2$, nên $x^2 = 4$. Ở đây đường thẳng $RS$ đi qua $1$, và cùng các bước đó cho $x^2$.
:::

::: proof
*Chuẩn hóa.* Theo phần 1 của @thm:fprj-frames, có một $g = \mathbf{P}(A) \in \mathrm{PGL}_2(F')$ biến $\varphi(\infty)$, $\varphi(0)$, $\varphi(1)$ thành $\infty, 0, 1$. Ánh xạ $g \circ \varphi$ bảo toàn các hàng điểm điều hòa, và nếu $g \circ \varphi = \mathbf{P}(f)$, thì $\varphi = \mathbf{P}(A^{-1}f)$. Vậy ta có thể giả sử rằng $\varphi$ cố định $\infty$, $0$ và $1$. Khi đó $\varphi(t) = s(t)$ với một song ánh $s \colon F \to F'$ có $s(0) = 0$ và $s(1) = 1$.

*Tổng.* Với $a \ne b$, bộ bốn $(a, b; (a + b)/2, \infty)$ là điều hòa, và ảnh của nó cũng vậy, với $\infty$ ở vị trí cuối. Vậy
$$ s\Bigl(\frac{a + b}{2}\Bigr) = \frac{s(a) + s(b)}{2} , $$ {#eq:fprj-midpoint}
và đẳng thức này cũng đúng với $a = b$. Với $b = 0$, ta được $s(a/2) = s(a)/2$, nên $s(2x) = 2s(x)$. Với $a = 2x$ và $b = 2y$, ta được $s(x + y) = s(x) + s(y)$. Vậy $s$ cộng tính, và $s(-x) = -s(x)$.

*Bình phương.* Giả sử $x \ne 0$ và $x^2 \ne 1$. Khi đó các điểm $x$, $-x$, $1$, $x^2$ khác nhau: $x \ne -x$ vì $2 \ne 0$, $x^2 \ne \pm x$ vì $x \ne 0, \pm 1$, và $1 \ne \pm x$. Tỉ số kép của chúng là
$$ \frac{(1 - x)(x^2 + x)}{(1 + x)(x^2 - x)} = \frac{(1 - x)\,x(x + 1)}{(1 + x)\,x(x - 1)} = -1 . $$
Đặt $y = s(x)$. Ảnh $(y, -y; 1, s(x^2))$ là điều hòa, nên $d = s(x^2)$ thỏa $(1 - y)(d + y) = -(1 + y)(d - y)$. Điều này cho $2d = 2y^2$, nên $s(x^2) = s(x)^2$. Với $x = 0$ và $x = \pm 1$, đẳng thức này cũng đúng, vì $s(0) = 0$ và $s(\pm 1) = \pm 1$.

*Tích.* Ta có $4xy = (x + y)^2 - (x - y)^2$, và $4 \ne 0$. Theo hai bước trước, $4s(xy) = s(4xy) = (s(x) + s(y))^2 - (s(x) - s(y))^2 = 4s(x)s(y)$. Vậy $s$ là một đồng cấu vành song ánh, và ta đặt $\sigma = s$. Khi đó $\varphi = \mathbf{P}(\sigma)$, trong đó $\sigma$ tác động lên từng tọa độ: nó biến $[t : 1]$ thành $[\sigma(t) : 1]$ và cố định $[1 : 0]$.
:::

Trên $\mathbb{R}$, tự đẳng cấu duy nhất là ánh xạ đồng nhất, nên một song ánh của $\mathbf{P}^1(\mathbb{R})$ bảo toàn các hàng điểm điều hòa là một phép biến đổi xạ ảnh. Đây là dạng mà von Staudt đã phát biểu định lý (@exr:pmap-von-staudt). Chương trình kiểm tra định lý này với các trường nhỏ: số song ánh của $\mathbf{P}^1(\mathbb{F}_q)$ bảo toàn các hàng điểm điều hòa là $24$, $120$ và $336$ với $q = 3, 5, 7$, và đây là cấp của $\mathrm{P}\Gamma\mathrm{L}_2(\mathbb{F}_q)$.

::: check chk:fprj-von-staudt
1. $(1, 3; 2, \infty)$ có phải là một hàng điểm điều hòa của $\mathbf{P}^1(\mathbb{F}_5)$ không?
2. Trong bước về bình phương, vì sao bốn điểm $y$, $-y$, $1$, $s(x^2)$ khác nhau?
3. Trên $\mathbb{F}_5$, hãy tìm điểm thứ tư $d$ sao cho $(2, 3; 1, d)$ là điều hòa.
:::

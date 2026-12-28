---
title: "Các mặt Lagrange trong số chiều bốn"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/06-lagr-self-intersection.md
source_hash: "23038f3b"
translator: agent
reviewed_by: ""
---

Phân thớ pháp của một đa tạp con Lagrange $L$ là $T^*L$. Vậy không gian quanh $L$ biết đặc trưng Euler của $L$. Điều này cho một điều kiện mà một đa tạp đóng phải thỏa mãn nếu nó là một đa tạp con Lagrange của $\mathbb{R}^{2n}$. Với các mặt trong $\mathbb{R}^4$ điều kiện này là mạnh.

## Số tự giao

Cho $(M, \omega)$ có số chiều $2n$ và có định hướng của $\omega^n$. Cho $L \subseteq M$ là một đa tạp con đóng, đã định hướng, có số chiều $n$. Ta dời $L$ một chút và đếm xem bản sao đã dời gặp $L$ bao nhiêu lần.

Một *phép đẩy lệch* của $L$ là một họ trơn các ánh xạ $f_s \colon L \to M$, $0 \le s \le 1$, sao cho $f_0$ là phép bao hàm và $f_1$ hoành với $L$. Điều này có nghĩa là $T_yM = T_yL \oplus df_1(T_xL)$ với mỗi $x \in L$ mà $y = f_1(x) \in L$. Một điểm $x$ như vậy có dấu $+1$ nếu một cơ sở dương của $T_yL$, theo sau là ảnh của một cơ sở dương của $T_xL$, là một cơ sở dương của $T_yM$. Nếu không, dấu là $-1$. *Số tự giao* của $L$ là
$$ L \cdot L = \sum_{x \in L ,\; f_1(x) \in L} \operatorname{sign}(x) . $$ {#eq:lagr-self-intersection}

::: theorem thm:lagr-self-intersection (Số tự giao của một đa tạp con Lagrange) {lean="none: Mathlib has no intersection numbers of submanifolds"}
Ta dùng hai sự kiện mà G9 chứng minh và ở đây ta chỉ phát biểu.

1. Mỗi đa tạp con đóng, đã định hướng, có số chiều $n$ trong $M$ có một phép đẩy lệch. Tổng @eq:lagr-self-intersection là hữu hạn, và nó như nhau với mọi phép đẩy lệch.
2. Mỗi đa tạp đóng $L$ có một trường vectơ $X$ với hữu hạn không điểm mà tại đó ma trận $DX$ của các đạo hàm bậc nhất trong một bản đồ là khả nghịch. Tổng các dấu của $\det DX$ tại các không điểm là $\chi(L)$.

Cho $L$ là một đa tạp con Lagrange đóng, đã định hướng, có số chiều $n$. Khi đó
$$ L \cdot L = (-1)^{n(n-1)/2}\,\chi(L) . $$ {#eq:lagr-euler}
:::

::: proof
Cho $X$ là một trường như trong sự kiện thứ hai. Chọn một mêtric Riemann $g$ trên $L$, và cho $\alpha = g(X, \cdot)$. Cho $\Phi$ là ánh xạ của @thm:lagr-weinstein. Với một $\delta > 0$ nhỏ, họ $f_s(x) = \Phi(x, s\delta\alpha_x)$ được xác định trên $L$, và $f_0$ là phép bao hàm. Điểm $f_1(x)$ nằm trên $L$ khi và chỉ khi $X(x) = 0$.

*Dấu tại một không điểm.* Lấy một bản đồ dương $(q_1, \dots, q_n)$ của $L$ quanh một không điểm $x$, và các tọa độ chính tắc $(q, p)$ của $T^*L$. Các thành phần của $\alpha$ là $\sum_j g_{ij}X_j$. Vì $X(x) = 0$, ma trận $A$ của các đạo hàm bậc nhất của chúng tại $x$ là ma trận $(g_{ij})$ nhân với $DX$. Nhân tử thứ nhất xác định dương, nên $\det A$ và $\det DX$ có cùng dấu, và nó khác không. Các vectơ $\partial_{q_j}$ là một cơ sở dương của không gian tiếp xúc của lát cắt không. Bản sao đã dời có các vectơ tiếp xúc $\partial_{q_j} + \delta\sum_i A_{ij}\partial_{p_i}$. Trong cơ sở có thứ tự $\partial_{q_1}, \dots, \partial_{q_n}, \partial_{p_1}, \dots, \partial_{p_n}$, cả $2n$ vectơ có định thức
$$ \det\begin{pmatrix} I & I \\ 0 & \delta A \end{pmatrix} = \delta^n\det A \ne 0 . $$
Vậy $f_1$ hoành với $L$. Ánh xạ $\Phi$ đưa $(-d\lambda)^n$ đến $\omega^n$, nên nó giữ nguyên định hướng. Theo @eq:dfm-canonical, cơ sở có thứ tự này có dấu $(-1)^{n(n-1)/2}$ đối với $\omega^n$. Do đó dấu của $x$ là $(-1)^{n(n-1)/2}$ nhân với dấu của $\det DX$. Tổng trên mọi không điểm cho công thức.
:::

Với một mặt, con số này là $-\chi(L)$. Nếu $n$ lẻ, thì $\chi(L) = 0$ theo @prop:pdual-odd-euler, và công thức chỉ nói rằng $L \cdot L = 0$.

::: example ex:lagr-antidiagonal (Phản đường chéo)
Trên $S^2 \times S^2$ lấy dạng $\sigma \oplus \sigma$. Ánh xạ xuyên tâm đối $a(x) = -x$ của $S^2$ có $a^*\sigma = -\sigma$. Vậy đồ thị của nó $\bar\Delta = \{ (x, -x) \}$ là một mặt cầu Lagrange, vì phép kéo lùi của dạng lên đồ thị là $\sigma + a^*\sigma = 0$. Định lý cho $\bar\Delta \cdot \bar\Delta = -\chi(S^2) = -2$.

Ta kiểm tra điều này bằng một phép đẩy lệch khác. Cho $R_s$ là phép quay $S^2$ quanh trục thẳng đứng một góc $s$, và cho $f_s(x) = (x, -R_sx)$. Điểm $f_1(x)$ nằm trên $\bar\Delta$ khi và chỉ khi $R_1x = x$, nên $x$ là một trong hai cực. Cho $e_1, e_2$ là một cơ sở dương của mặt phẳng tiếp xúc tại một cực như vậy. Các cơ sở của hai không gian tiếp xúc là $(e_j, -e_j)$ và $(e_j, -R_1e_j)$. Là các vectơ trong tổng của hai bản sao của mặt phẳng, chúng có định thức $\det(I - R_1) = 2 - 2\cos 1 > 0$. Nhưng mặt phẳng thứ hai là mặt phẳng tiếp xúc tại cực đối diện, nơi cơ sở $e_1, e_2$ là âm. Vậy cả hai dấu là $-1$, và tổng là $-2$.
:::

## Những mặt nào nhúng được vào không gian bốn chiều

::: corollary cor:lagr-euclidean (Các đa tạp con Lagrange của không gian chuẩn) {lean="none: Mathlib has no intersection numbers of submanifolds"}
Cho $L$ là một đa tạp con Lagrange đóng, định hướng được của $\mathbb{R}^{2n}$, trong đó $n \ge 1$. Khi đó $\chi(L) = 0$. Nếu $n = 2$ và $L$ liên thông, thì $L$ đồng phôi với mặt xuyến $T^2$, và mặt xuyến có xuất hiện.
:::

::: proof
Cho $v \in \mathbb{R}^{2n}$ là một vectơ dài hơn đường kính của $L$. Các phép tịnh tiến $f_s(x) = x + sv$ là một phép đẩy lệch, và $f_1(L) \cap L$ là rỗng. Vậy tổng trong @eq:lagr-self-intersection không có số hạng nào, và $L \cdot L = 0$. Vậy $\chi(L) = 0$ theo định lý, và định lý này dựa trên hai sự kiện mà ta chỉ phát biểu. Một mặt đóng liên thông định hướng được có $\chi = 2 - 2g$, và giống $g$ xác định nó (@cor:cw-distinct-surfaces). Vậy $g = 1$. Xuyến $T(1, 1)$ là một ví dụ.
:::

Một mặt có giống $2$ chắc chắn nhúng được vào $\mathbb{R}^4$, vì nó nhúng được vào $\mathbb{R}^3$. Dạng symplectic loại trừ nó. Theo @thm:darb-darboux và @exr:lagr-torus-everywhere, các mặt xuyến xuất hiện trong mọi đa tạp symplectic có số chiều $4$.

Nếu mặt không định hướng được, thì $L$ và bản tịnh tiến của nó không gặp nhau với các dấu. Ta chỉ có thể đếm modulo $2$, và lập luận của ta cho thấy $\chi(L)$ là chẵn. Hai kết quả sau đây được phát biểu mà không chứng minh. Givental dựng các phép nhúng Lagrange vào $\mathbb{R}^4$ của mọi mặt đóng không định hướng được có đặc trưng Euler là một bội âm của $4$ [@givental1986]. Chai Klein có đặc trưng Euler $0$, và Shevchishin chứng minh rằng nó không có phép nhúng Lagrange nào vào $\mathbb{R}^4$ [@shevchishin2009]. Trong $S^2 \times S^2$ nó có một phép nhúng như vậy, như @exr:lagr-klein cho thấy.

::: check chk:lagr-self-intersection
1. $L \cdot L$ có thay đổi không nếu ta đảo ngược định hướng của $L$, hoặc của $M$?
2. Trong những số chiều $n \le 6$ nào mặt cầu $S^n$ thỏa mãn điều kiện $\chi(L) = 0$?
3. Cho $L$ là một mặt cầu Lagrange trong một đa tạp symplectic có số chiều $4$. Một vi phôi Hamilton có thể dời $L$ ra khỏi chính nó không?
4. Trong $S^2 \times S^2$ với dạng $\sigma \oplus \sigma$ lấy $E \times E$ với xích đạo $E$. Tính số tự giao theo hai cách.
:::

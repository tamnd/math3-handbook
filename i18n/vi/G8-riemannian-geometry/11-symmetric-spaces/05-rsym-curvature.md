---
title: "Tính độ cong bằng các móc"
source: content/G8-riemannian-geometry/11-symmetric-spaces/05-rsym-curvature.md
source_hash: "425a2ad8"
translator: agent
reviewed_by: ""
---

Trong mục này, $(G, K)$ là một cặp đối xứng, và $M = G/K$ có một mêtric được $G$ bảo toàn. Ta đồng nhất $T_oM$ với $\mathfrak{p}$. Mỗi $X \in \mathfrak{g}$ cho trường Killing $X^*$ của $M$ với $X^*_x = \frac{d}{dt}|_{t = 0} \exp(tX)x$. Giá trị $X^*_o$ là phần của $X$ trong $\mathfrak{p}$. Trường $X^*$ có liên hệ $\pi$ với trường bất biến phải của $X$ trên $G$. Vậy các trường này đổi dấu của móc: $[X^*, Y^*] = -[X, Y]^*$ (@exr:lgp-right-invariant). Ta viết $\operatorname{ad} X$ cho ánh xạ $Z \mapsto [X, Z]$. Khi đó $\mathrm{Ad}(\exp tX) = e^{t \operatorname{ad} X}$, vì đạo hàm của $\mathrm{Ad}(\exp tX)$ tại $t = 0$ là $\operatorname{ad} X$ (@prop:vff-lie-derivative cho các trường bất biến trái).

::: theorem thm:rsym-curvature (Đường trắc địa và độ cong)
Cho $X, Y, Z \in \mathfrak{p}$.

1. Nếu $X \ne 0$, thì $\gamma(t) = \exp(tX)o$ là một đường trắc địa, và $\exp(tX)$ tác động lên $M$ như phép tịnh tiến trắc địa $\tau_t$ dọc theo $\gamma$.
2. Tại điểm $o$, ta có
$$ R(X, Y)Z = -[[X, Y], Z] . $$ {#eq:rsym-curvature}
:::

Công thức này như nhau với mọi mêtric được $G$ bảo toàn. Chỉ có $K(X, Y) = -\langle [[X, Y], Y], X \rangle$ với $X, Y$ trực chuẩn là phụ thuộc vào mêtric.

::: proof
*Phần 1.* Ta có $s_o(\exp(tX)x) = \exp(-tX)s_o(x)$, nên $s_o$ đưa trường $X^*$ đến $-X^*$. Nó bảo toàn $\nabla$ và bằng $-1$ tại $o$. Vậy với $v \in T_oM$, vectơ $\nabla_v X^*$ đi đến $\nabla_{-v}(-X^*) = \nabla_v X^*$ và cũng đi đến $-\nabla_v X^*$. Do đó $\nabla X^* = 0$ tại $o$ với $X \in \mathfrak{p}$. Gọi $c$ là đường trắc địa với $c'(0) = X$, và gọi $X'$ là trường vận tốc của các phép tịnh tiến trắc địa dọc theo $c$. Cả $X^*$ và $X'$ đều là trường Killing có giá trị $X$ và đạo hàm $0$ tại $o$ (@prop:rsym-transvection). Dọc theo mỗi đường trắc địa xuất phát từ $o$, chúng là các trường Jacobi có cùng dữ liệu tại $o$ (@prop:jac-killing). Vậy $X^* = X'$, và các dòng trùng nhau: $\exp(tX) = \tau_t$ trên $M$. Nói riêng, $\exp(tX)o = \tau_t(o) = c(t)$.

*Phần 2.* Cho $W$ là một trường vectơ gần $o$ và $X \in \mathfrak{p}$. Vì $\nabla$ không có độ xoắn và $\nabla X^* = 0$ tại $o$, ta có $\nabla_{X^*}W = [X^*, W]$ tại đó. Dòng của $Y^*$ bảo toàn $\nabla$, nên $[Y^*, \nabla_V W] = \nabla_{[Y^*, V]}W + \nabla_V [Y^*, W]$ với mọi trường $V, W$, theo @prop:vff-lie-derivative. Ta dùng cả hai điều này tại $o$, nơi $[X^*, Y^*] = \nabla_{X^*}Y^* - \nabla_{Y^*}X^* = 0$:
$$ \nabla_{X^*} \nabla_{Y^*} Z^* = [X^*, \nabla_{Y^*} Z^*] = \nabla_{[X^*, Y^*]}Z^* + \nabla_{Y^*}[X^*, Z^*] = [Y^*, [X^*, Z^*]] . $$
Hai lần đổi dấu của các móc triệt tiêu nhau, nên biểu thức này là $[Y, [X, Z]]^*$. Hoán đổi $X$ và $Y$ rồi trừ. Số hạng $\nabla_{[X^*, Y^*]}Z^*$ bằng $0$ tại $o$, nên
$$ R(X, Y)Z = [Y, [X, Z]] - [X, [Y, Z]] = -[[X, Y], Z] $$
theo đồng nhất thức Jacobi. Nó nằm trong $\mathfrak{p}$ theo @eq:rsym-brackets.
:::

::: example ex:rsym-signs (Dấu trên $S^2$ và $\mathbb{H}^2$)
Cho $E_1, E_2, E_3$ là cơ sở của $\mathfrak{so}(3)$ với $[E_1, E_2] = E_3$ và các hệ thức có được bằng hoán vị vòng quanh. Với nhóm con ổn định của một điểm có đại số Lie $\mathbb{R}E_3$, ta có $\mathfrak{p} = \mathbb{R}E_1 + \mathbb{R}E_2$. Với mặt cầu đơn vị, $E_1, E_2$ trực chuẩn, và $R(E_1, E_2)E_2 = -[E_3, E_2] = E_1$, nên $K(E_1, E_2) = 1$. Với $\mathbb{H}^2$, cho $\mathrm{SL}(2, \mathbb{R})$ tác động lên nửa mặt phẳng trên, với $K = \mathrm{SO}(2)$ và $o = i$. Ở đây $\sigma(g) = (g^{\mathsf{T}})^{-1}$, nên $\mathfrak{p}$ gồm các ma trận đối xứng có vết $0$. Đặt $X = \frac{1}{2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ và $Y = \frac{1}{2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Đường cong $\exp(tX)i = e^t i$ có tốc độ $1$, và $X, Y$ trực chuẩn. Ta được $[X, Y] = \frac{1}{2}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $[[X, Y], Y] = X$. Vậy $R(X, Y)Y = -X$ và $K(X, Y) = -1$.
:::

::: example ex:rsym-group-curvature (Trở lại các nhóm)
Trong @ex:rsym-group-pair, phần tử $(X, -X)$ của $\mathfrak{p}$ là vectơ tiếp xúc $x = 2X$ của $U$ tại $1$. Với ba phần tử như vậy, $-[[(X, -X), (Y, -Y)], (Z, -Z)]$ là $(W, -W)$ với $W = -[[X, Y], Z]$. Viết theo $x, y, z$, ta có
$$ R(x, y)z = -\tfrac{1}{4}[[x, y], z] , \qquad \langle R(x, y)y, x \rangle = \tfrac{1}{4}|[x, y]|^2 , $$
công thức của @exr:lcc-lie-group.
:::

## Các không gian con hoàn toàn trắc địa

Những không gian con nào của $\mathfrak{p}$ tiếp xúc với một đa tạp con hoàn toàn trắc địa?

::: definition def:rsym-triple (Hệ bộ ba Lie)
Một không gian con $\mathfrak{s} \subseteq \mathfrak{p}$ là một **hệ bộ ba Lie** nếu $[[X, Y], Z] \in \mathfrak{s}$ với mọi $X, Y, Z \in \mathfrak{s}$.
:::

::: proposition prop:rsym-triple (Các đa tạp con hoàn toàn trắc địa)
1. Nếu $N \subseteq M$ là một đa tạp con hoàn toàn trắc địa với $o \in N$, thì $T_oN$ là một hệ bộ ba Lie.
2. Cho $\mathfrak{s}$ là một hệ bộ ba Lie, và giả sử $\exp_o$ là một vi phôi từ $B_\rho(0)$ lên một hình cầu chuẩn tắc. Khi đó $S = \exp_o(\mathfrak{s} \cap B_\rho(0))$ là một đa tạp con hoàn toàn trắc địa với $T_oS = \mathfrak{s}$.
:::

::: proof
*Phần 1.* Nếu $\mathrm{II} = 0$, @eq:rcur-codazzi cho thấy $R(X, Y)Z$ tiếp xúc với $N$ với $X, Y, Z \in T_oN$.

*Phần 2.* Đặt $\mathfrak{h} = \mathfrak{s} + [\mathfrak{s}, \mathfrak{s}]$. Theo đồng nhất thức Jacobi, $[[\mathfrak{s}, \mathfrak{s}], [\mathfrak{s}, \mathfrak{s}]] \subseteq [\mathfrak{s}, \mathfrak{s}]$, nên $\mathfrak{h}$ là một đại số Lie con. Cho $x = ao \in S$ với $a = \exp X$, $X \in \mathfrak{s}$.

*Đẳng thức $T_xS = da(\mathfrak{s})$.* Theo @prop:jac-dexp, các vectơ của $T_xS$ là $J(1)$ với các trường Jacobi $J$ dọc theo $\exp(tX)o$ mà $J(0) = 0$ và $J'(0) \in \mathfrak{s}$. Viết $J(t) = d(\exp tX)j(t)$ với $j(t) \in \mathfrak{p}$. Đạo hàm của $\exp tX$ là phép vận chuyển song song, và nó bảo toàn $R$. Vậy $j'' = -R(j, X)X = [[j, X], X]$. Vế phải của phương trình này biến $\mathfrak{s}$ thành chính nó, nên $j$ ở lại trong $\mathfrak{s}$. Các số chiều bằng nhau.

*Các trường tiếp xúc.* Cho $Z \in \mathfrak{h}$. Khi đó $Z^*_x = da\big((\mathrm{Ad}(a^{-1})Z)^*_o\big)$, và $\mathrm{Ad}(a^{-1})Z = e^{-\operatorname{ad} X}Z \in \mathfrak{h}$. Phần trong $\mathfrak{p}$ của một phần tử của $\mathfrak{h}$ nằm trong $\mathfrak{s}$, vì $[\mathfrak{s}, \mathfrak{s}] \subseteq \mathfrak{k}$. Vậy $Z^*$ tiếp xúc với $S$ tại mỗi điểm $x$ của $S$.

*Các đường trắc địa.* Một đường trắc địa của $M$ tiếp xúc với $S$ tại $x$ là $a\exp(tY)o = \exp(t \, \mathrm{Ad}(a)Y)x$ với $Y \in \mathfrak{s}$. Nó là đường cong tích phân qua $x$ của $(\mathrm{Ad}(a)Y)^*$. Trường này tiếp xúc với $S$, nên đường trắc địa ở lại trong $S$ với $|t|$ nhỏ. Do đó $S$ hoàn toàn trắc địa.
:::

Hợp của mọi đường trắc địa xuất phát từ $o$ theo các hướng của $\mathfrak{s}$ không nhất thiết là một tập con đóng của $M$. Trong xuyến phẳng $\mathbb{R}^2/\mathbb{Z}^2$, mỗi đường thẳng trong $\mathfrak{p} = \mathbb{R}^2$ là một hệ bộ ba Lie, và một đường thẳng có hệ số góc vô tỉ là trù mật.

::: check chk:rsym-curvature
1. Mêtric trên $\mathfrak{p}$ được nhân với $c > 0$. Khi đó $R(X, Y)Z$ và $K$ thay đổi thế nào?
2. Không gian $\mathfrak{p}$ có phải là một đại số Lie không? Khi nào một hệ bộ ba Lie là một đại số Lie con?
3. Tìm một mặt phẳng trong $\mathfrak{p}$ của $\mathbb{C}P^2$ không phải là một hệ bộ ba Lie. Hãy dùng @eq:rcur-cpn.
:::

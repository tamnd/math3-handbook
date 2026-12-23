---
title: "Các tập mở chính"
source: content/G7-algebraic-varieties/01-affine-varieties/07-avar-principal.md
source_hash: "211fdb09"
translator: agent
reviewed_by: ""
---

Đường thẳng bỏ đi gốc tọa độ không đóng trong $\mathbb{A}^1$. Thế nhưng hypebol $xy = 1$ chiếu lên nó bằng một song ánh. Vậy tập mở này là một đa tạp afin, nếu ta đặt nó trong mặt phẳng. Cách làm này đúng cho mọi tập mở được cho bởi một điều kiện $f \neq 0$.

::: definition def:avar-principal (Tập mở chính)
Cho $X$ là một đa tạp afin và $f \in k[X]$. Tập $D(f) = \{ p \in X : f(p) \neq 0 \} = X \setminus V(f)$ là **tập mở chính** của $f$.
:::

::: lean def:avar-principal
:::

A7 dùng cùng ký hiệu đó cho tập iđêan nguyên tố tương ứng, và các điểm của $D(f)$ của ta là các điểm đóng của tập ấy. Ta có $D(f) \cap D(g) = D(fg)$. Mọi tập mở $X \setminus V(f_1, \dots, f_r)$ là hợp của các tập $D(f_1), \dots, D(f_r)$. Vậy các tập mở chính tạo thành một cơ sở của tôpô, và với mỗi tập mở chỉ cần hữu hạn tập trong số đó.

Mọi phần tử của địa phương hóa $k[X]_f$ là một phân thức $g/f^n$ (A7, @def:lclz-away), và nó cho hàm $p \mapsto g(p)/f(p)^n$ trên $D(f)$. Ta tìm một đa tạp có các hàm này. Hàm mới $1/f$ trở thành một tọa độ mới $s$ (@fig:avar-hyperbola). Với $X \subseteq \mathbb{A}^n$ đặt
$$ X_f = \{ (p, s) \in X \times \mathbb{A}^1 : s\,f(p) = 1 \} \subseteq \mathbb{A}^{n + 1} . $$ {#eq:avar-xf}

::: figure fig:avar-hyperbola {fig=g7-avar-hyperbola width=0.6}
Các điểm thực của hypebol $xs = 1$ trên đường thẳng. Mỗi điểm $x \neq 0$ của đường thẳng có đúng một điểm của đường cong ở trên hoặc ở dưới nó, tại độ cao $s = 1/x$. Không có điểm nào của đường cong nằm trên $0$.
:::

::: proposition prop:avar-principal (Một tập mở chính là một đa tạp afin) {lean="none: Mathlib has no affine variety X_f in k^(n + 1) for a principal open set, nor the isomorphism of its coordinate ring with the localization"}
Cho $X$ là một đa tạp afin và $f \in k[X]$. Tập $X_f$ là một đa tạp afin, và phép chiếu $\pi : X_f \to X$, $(p, s) \mapsto p$, là một phép đồng phôi từ $X_f$ lên $D(f)$. Vành tọa độ $k[X_f]$ đẳng cấu với địa phương hóa $k[X]_f$.
:::

::: proof
*Tập.* $X_f$ là tập không điểm của $sf - 1$ trong đa tạp $X \times \mathbb{A}^1$, nên nó đóng. Ánh xạ $\pi$ là một song ánh lên $D(f)$ với ánh xạ ngược $p \mapsto (p, 1/f(p))$.

*Tôpô.* Ánh xạ $\pi$ là một ánh xạ đa thức, nên nó liên tục. Ta chứng tỏ rằng nó đưa các tập đóng đến các tập con đóng của $D(f)$. Mọi tập con đóng của $X_f$ là giao của các tập $V(h)$ với $h \in k[X_f]$, và $\pi$ là đơn ánh, nên chỉ cần xét một $V(h)$. Viết $h = \sum_{i=0}^{N} g_i s^i$ với $g_i \in k[X]$. Vì $sf = 1$ trên $X_f$, ta được $f^N h = \sum_i g_i f^{N - i}$, và đó là một hàm $g$ trong $k[X]$. Thừa số $f^N$ không có không điểm nào trên $X_f$. Vậy $\pi(V(h)) = V(g) \cap D(f)$, một tập con đóng của $D(f)$.

*Vành.* Phép kéo lùi $\pi^* : k[X] \to k[X_f]$ đưa $f$ đến một phần tử khả nghịch với nghịch đảo $s$. Theo A7, @thm:lclz-universal, có một đồng cấu $\alpha : k[X]_f \to k[X_f]$ với $\alpha(g/f^n) = \pi^*(g)\,s^n$. Nó là toàn ánh, vì $k[X_f]$ được sinh bởi $\pi^*(k[X])$ và $s = \alpha(1/f)$. Về hạt nhân, cho $\alpha(g/f^n) = 0$. Khi đó $g(p)/f(p)^n = 0$ với mọi $p \in D(f)$, nên $g$ triệt tiêu trên $D(f)$, và $fg$ triệt tiêu trên $X$. Do đó $fg = 0$ trong $k[X]$, và $g/f^n = fg/f^{n+1} = 0$ trong $k[X]_f$.
:::

Từ đây trở đi ta xem $D(f)$ là một đa tạp afin, nhờ song ánh $\pi$, với vành tọa độ $k[X]_f$.

::: example ex:avar-principal-plane (Các mảnh của mặt phẳng)
Trong $\mathbb{A}^2$ tập $D(x)$ là mặt phẳng bỏ đi đường thẳng $x = 0$, và vành tọa độ của nó là $k[x, x^{-1}, y]$. Tập $D(xy) = D(x) \cap D(y)$ là mặt phẳng bỏ đi hai trục. Vành của nó là $k[x, x^{-1}, y, y^{-1}]$.

Hợp $U = D(x) \cup D(y) = \mathbb{A}^2 \setminus \{(0, 0)\}$ là mở và không có dạng $D(f)$. Nếu $U = D(f)$ thì $V(f)$ là gốc tọa độ, nên $f$ khác hằng số. Theo @prop:avar-hypersurface, khi đó iđêan $(x, y)$ của gốc tọa độ có một phần tử sinh. Nhưng $x$ và $y$ không có nhân tử chung nào ngoài các hằng số. Chương 3 cho thấy nhiều hơn: với một định nghĩa tự nhiên về các hàm của nó, $U$ không phải là một đa tạp afin.
:::

## Các nhóm ma trận

Các ma trận cỡ $n \times n$ với phần tử trong $k$ là các điểm của $\mathbb{A}^{n^2}$, với các tọa độ $x_{ij}$. Định thức là một đa thức theo các $x_{ij}$. Vậy nhóm tuyến tính đặc biệt và nhóm tuyến tính tổng quát là
$$ \mathrm{SL}_n(k) = V(\det - 1) , \qquad \mathrm{GL}_n(k) = D(\det) . $$ {#eq:avar-groups}
Nhóm thứ nhất là một siêu mặt trong $\mathbb{A}^{n^2}$. Nhóm thứ hai là một tập mở chính, nên nó là một đa tạp afin với vành tọa độ là $k[x_{ij}]$ có $\det$ được nghịch đảo. Với $n = 1$ nó là hypebol. Là một tập con mở khác rỗng của một không gian bất khả quy, $\mathrm{GL}_n(k)$ là bất khả quy. Điều này cũng đúng cho $\mathrm{SL}_n(k)$, theo @exr:avar-sl2.

Cấu trúc nhóm gồm các ánh xạ đa thức. Các phần tử của một tích $AB$ là các đa thức theo các phần tử của $A$ và $B$. Các phần tử của $A^{-1}$ là các phần tử của ma trận phụ hợp chia cho $\det A$. Chúng là các đa thức theo các $x_{ij}$ và $1/\det$, nên chúng nằm trong vành tọa độ của $\mathrm{GL}_n(k)$. Trên $\mathrm{SL}_n(k)$ nghịch đảo là ma trận phụ hợp.

::: check chk:avar-principal
1. Cho $X = V(xy) \subseteq \mathbb{A}^2$. Tìm tập $D(x)$, bao đóng của nó trong $X$ và vành $k[X]_x$.
2. Chứng tỏ rằng $D(f) = X$ khi và chỉ khi $f$ là một phần tử khả nghịch của $k[X]$.
3. Ánh xạ $A \mapsto A^{-1}$ trên $\mathrm{SL}_2(k)$ có các tọa độ là các đa thức bậc $1$ theo các phần tử của ma trận. Hãy viết chúng ra.
:::

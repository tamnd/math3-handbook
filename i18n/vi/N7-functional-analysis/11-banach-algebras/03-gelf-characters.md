---
title: "Đặc trưng"
source: content/N7-functional-analysis/11-banach-algebras/03-gelf-characters.md
source_hash: "6b742842"
translator: agent
reviewed_by: ""
---

Phép lấy giá trị $f \mapsto f(s)$ tại một điểm $s$ của $K$ là một ánh xạ tuyến tính trên $C(K)$ bảo toàn phép nhân. Ý tưởng của Gelfand là tìm các ánh xạ như vậy trên mỗi đại số Banach giao hoán, và xem chúng như các điểm của một không gian. Trong mục này $A$ là một đại số Banach giao hoán có đơn vị.

::: definition def:gelf-character (Đặc trưng)
Một **đặc trưng** của $A$ là một ánh xạ tuyến tính $\varphi \colon A \to \mathbb{C}$, không đồng nhất bằng $0$, với $\varphi(a b) = \varphi(a) \varphi(b)$ với mọi $a, b \in A$.
:::

::: lean def:gelf-character
:::

Trên $\ell^1(\mathbb{Z})$, ánh xạ $\varphi(x) = \sum_n x_n$ là một đặc trưng, vì tổng của tích chập @eq:gelf-convolution là tích của các tổng. Theo ngôn ngữ của $W$, đây là phép lấy giá trị tại $t = 0$. Kết quả tiếp theo chỉ ra rằng các đặc trưng bị chặn, mà không cần giả thiết liên tục nào.

::: lemma lem:gelf-character-norm (Các đặc trưng có chuẩn 1)
Cho $\varphi$ là một đặc trưng của $A$. Khi đó $\varphi(1) = 1$, $\varphi(a) \in \sigma(a)$ với mỗi $a \in A$, và $\varphi$ bị chặn với $\lVert \varphi \rVert = 1$.
:::

::: proof
Lấy $a$ với $\varphi(a) \ne 0$. Từ $\varphi(a) = \varphi(a 1) = \varphi(a) \varphi(1)$ ta được $\varphi(1) = 1$. Nếu $b$ khả nghịch, thì $1 = \varphi(b) \varphi(b^{-1})$, nên $\varphi(b) \ne 0$. Bây giờ $\varphi(\varphi(a) - a) = \varphi(a) - \varphi(a) = 0$, nên $\varphi(a) - a$ không khả nghịch, và $\varphi(a) \in \sigma(a)$. Theo @prop:gelf-spectrum, $|\varphi(a)| \le \lVert a \rVert$. Vậy $\lVert \varphi \rVert \le 1$, và $\varphi(1) = 1 = \lVert 1 \rVert$ cho dấu bằng.
:::

::: lean lem:gelf-character-norm
:::

## Iđêan

Một iđêan của $A$ là một không gian con tuyến tính $J$ với $a j \in J$ với mọi $a \in A$ và $j \in J$. Iđêan đó là thực sự nếu $J \ne A$. Một iđêan tối đại là một iđêan thực sự không nằm trong iđêan thực sự nào lớn hơn. Một iđêan thực sự không chứa phần tử khả nghịch $u$ nào, vì nếu không thì $a = (a u^{-1}) u \in J$ với mỗi $a$. Vậy một iđêan thực sự không cắt hình cầu mở bán kính $1$ quanh $1$, theo phần 1 của @prop:gelf-units-open. Bao đóng của nó lại là một iđêan, và là iđêan thực sự, vì nó không chứa $1$. Vậy mỗi iđêan tối đại đều đóng.

Với một đặc trưng $\varphi$, hạt nhân $\ker \varphi$ là một iđêan. Nó là iđêan thực sự, vì $\varphi(1) = 1$. Với $C(K)$ và phép lấy giá trị tại $s$, hạt nhân là iđêan các hàm triệt tiêu tại $s$.

::: proposition prop:gelf-maximal (Đặc trưng và iđêan tối đại)
1. Ánh xạ $\varphi \mapsto \ker \varphi$ là một song ánh từ các đặc trưng của $A$ lên các iđêan tối đại của $A$.
2. Mỗi iđêan thực sự của $A$ nằm trong một iđêan tối đại. Vậy $a \in A$ khả nghịch khi và chỉ khi $\varphi(a) \ne 0$ với mỗi đặc trưng $\varphi$.
:::

::: proof
Với phần 1, cho $\varphi$ là một đặc trưng. Mỗi $a$ có dạng $a = (a - \varphi(a) 1) + \varphi(a) 1$ với $a - \varphi(a) 1 \in \ker \varphi$. Vậy $A = \ker \varphi + \mathbb{C} 1$. Một iđêan $J$ chứa $\ker \varphi$ và một phần tử $b$ với $\varphi(b) \ne 0$ thì cũng chứa $1 = (b - (b - \varphi(b) 1)) / \varphi(b)$. Vậy $J = A$, và $\ker \varphi$ là tối đại. Nếu $\ker \varphi = \ker \psi$, thì $a - \varphi(a) 1 \in \ker \psi$, nên $\psi(a) = \varphi(a)$. Ánh xạ là đơn ánh.

Cho $J$ là một iđêan tối đại. Nó đóng, nên thương $A / J$ là một không gian Banach với chuẩn thương, theo @thm:bsp-quotient-banach. Tích $(a + J)(b + J) = a b + J$ được định nghĩa tốt, vì $J$ là một iđêan. Với $j, k \in J$, ta có $(a + j)(b + k) \in a b + J$, nên $\lVert a b + J \rVert \le \lVert a + j \rVert \lVert b + k \rVert$. Lấy cận dưới đúng theo $j$ và $k$: chuẩn thương thỏa mãn bất đẳng thức của @def:gelf-banach-algebra. Ngoài ra $\lVert 1 + J \rVert \le \lVert 1 \rVert = 1$, và $1 + J \ne 0$ thỏa mãn $\lVert 1 + J \rVert \le \lVert 1 + J \rVert^2$. Vậy $\lVert 1 + J \rVert = 1$, và $A / J$ là một đại số Banach giao hoán có đơn vị.

Cho $a \notin J$. Tập $J + a A$ là một iđêan lớn hơn $J$, nên nó bằng $A$, và $1 = j + a b$ với một $j \in J$ và một $b \in A$ nào đó. Khi đó $(a + J)(b + J) = 1 + J$. Vậy mỗi phần tử khác không của $A / J$ đều khả nghịch, và @thm:gelf-mazur cho $A / J = \{ z (1 + J) \}$. Cho $\varphi(a)$ là số với $a + J = \varphi(a) (1 + J)$. Khi đó $\varphi$ tuyến tính và nhân tính, $\varphi(1) = 1$, và $\ker \varphi = J$.

Với phần 2, cho $J_0$ là một iđêan thực sự. Các iđêan thực sự chứa $J_0$, sắp thứ tự theo quan hệ bao hàm, có tính chất là mỗi xích có một cận trên, chính là hợp của xích đó. Hợp này là iđêan thực sự, vì nó không chứa $1$. Bổ đề Zorn cho một phần tử tối đại, và đó là một iđêan tối đại. Nếu $a$ không khả nghịch, thì $a A$ là một iđêan không chứa $1$. Nó nằm trong một iđêan tối đại $\ker \varphi$, nên $\varphi(a) = 0$. Ngược lại, nếu $a$ khả nghịch, thì $\varphi(a) \ne 0$ theo chứng minh của @lem:gelf-character-norm.
:::

::: lean prop:gelf-maximal
:::

## Không gian đặc trưng

::: definition def:gelf-character-space (Không gian đặc trưng)
Không gian $\Delta(A)$ của $A$ gồm các đặc trưng của $A$, với tôpô yếu-sao của $A^*$ (@def:wtop-weak-star), được gọi là **không gian đặc trưng**. Theo @prop:gelf-maximal, nó song ánh với tập các iđêan tối đại, và nó cũng được gọi là **không gian các iđêan tối đại** của $A$.
:::

::: lean def:gelf-character-space
:::

Một lưới $(\varphi_\alpha)$ các đặc trưng hội tụ tới $\varphi$ trong $\Delta(A)$ đúng khi $\varphi_\alpha(a) \to \varphi(a)$ với mỗi $a \in A$. Điều này trang bị cho tập các đặc trưng của một đại số Banach giao hoán tôpô yếu-sao, và định lý Banach-Alaoglu biến nó thành một không gian compact.

::: theorem thm:gelf-compact-space (Không gian đặc trưng là compact)
Không gian đặc trưng $\Delta(A)$ là một không gian Hausdorff compact khác rỗng.
:::

::: proof
Theo @lem:gelf-character-norm, $\Delta(A)$ nằm trong hình cầu đơn vị đóng của $A^*$. Hình cầu này compact yếu-sao theo @thm:wtop-alaoglu, mà chứng minh cho vô hướng phức dùng các đĩa thay cho các khoảng. Cho $\psi$ nằm trong bao đóng yếu-sao của $\Delta(A)$. Với $a, b$ cố định, các ánh xạ $\varphi \mapsto \varphi(a b) - \varphi(a) \varphi(b)$ và $\varphi \mapsto \varphi(1)$ liên tục yếu-sao trên $A^*$. Chúng nhận các giá trị $0$ và $1$ trên $\Delta(A)$, nên chúng nhận cùng các giá trị đó tại $\psi$. Do đó $\psi$ nhân tính và $\psi(1) = 1$, nên $\psi \in \Delta(A)$. Vậy $\Delta(A)$ là một tập con đóng của một không gian compact, và nó compact. Tôpô yếu-sao là Hausdorff (Mục 7.4). Iđêan $\{0\}$ là thực sự, nên theo @prop:gelf-maximal nó nằm trong một iđêan tối đại, và có một đặc trưng.
:::

::: lean thm:gelf-compact-space
:::

## Các đặc trưng của C(K)

Với $s \in K$, đặt $\delta_s(f) = f(s)$ trên $C(K)$. Mỗi $\delta_s$ là một đặc trưng. Không có đặc trưng nào khác.

::: proposition prop:gelf-ck-characters (Các đặc trưng của $C(K)$)
Cho $K$ là một không gian Hausdorff compact. Các đặc trưng của $C(K)$ là các phép lấy giá trị $\delta_s$, $s \in K$, và $s \mapsto \delta_s$ là một đồng phôi từ $K$ lên $\Delta(C(K))$.
:::

::: proof
Cho $\varphi$ là một đặc trưng, và $J = \ker \varphi$. Giả sử với mỗi $s \in K$ có một $f_s \in J$ với $f_s(s) \ne 0$. Các tập mở $\{ f_s \ne 0 \}$ phủ $K$, nên hữu hạn trong số chúng, ứng với $s_1, \dots, s_m$, đã phủ nó. Hàm $g = \sum_i \overline{f_{s_i}} \, f_{s_i} = \sum_i |f_{s_i}|^2$ nằm trong $J$ và dương trên $K$. Vậy $g$ khả nghịch trong $C(K)$, điều không thể xảy ra trong một iđêan thực sự. Do đó có một $s$ với $f(s) = 0$ với mỗi $f \in J$, nên $J \subseteq \ker \delta_s$. Cả hai iđêan đều tối đại, nên $J = \ker \delta_s$ và $\varphi = \delta_s$ theo @prop:gelf-maximal. Ánh xạ $s \mapsto \delta_s$ là một đồng phôi lên ảnh của nó theo @prop:wtop-dirac, và ảnh của nó là toàn bộ $\Delta(C(K))$.
:::

::: lean prop:gelf-ck-characters
:::

Vậy không gian $K$ có thể đọc ra từ đại số $C(K)$. @fig:gelf-characters vẽ bản sao của $K = [0, 1]$ trong không gian đối ngẫu. Mỗi phiếm hàm $\varphi$ được vẽ thành điểm $(\varphi(u_1), \varphi(u_2))$, với $u_1(s) = s$ và $u_2(s) = s^2$.

::: figure fig:gelf-characters {fig=n7-gelf-characters width=0.95}
Bên trái: các hàm $u_1(s) = s$ và $u_2(s) = s^2$ trên $K = [0, 1]$, với một điểm $s$. Bên phải: các phiếm hàm trên $C[0, 1]$ vẽ theo giá trị của chúng tại $u_1$ và $u_2$. Các đặc trưng $\delta_s$ cho cung $(s, s^2)$, một bản sao của $K$. Phiếm hàm $u \mapsto \int_0^1 u \, ds$ có chuẩn $1$ và cho điểm $(\frac12, \frac13)$ nằm ngoài cung. Nó không phải là một đặc trưng.
:::

Tích phân không nhân tính, vì $\int_0^1 s^2 \, ds = \frac13$ và $\big( \int_0^1 s \, ds \big)^2 = \frac14$. Trong hình, điều kiện nhân tính $\varphi(u_2) = \varphi(u_1)^2$ chính là parabol.

::: check chk:gelf-characters
1. Chứng minh rằng hạt nhân của một đặc trưng là đóng, mà không dùng @lem:gelf-character-norm.
2. Tìm iđêan tối đại của $C[0, 1]$ chứa $f(s) = s - \frac12$.
3. Iđêan các $f \in C[0, 1]$ triệt tiêu trên $[0, \frac12]$ có tối đại không?
:::

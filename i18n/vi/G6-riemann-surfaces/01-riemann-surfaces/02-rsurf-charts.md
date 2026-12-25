---
title: Bản đồ và cấu trúc phức
source: content/G6-riemann-surfaces/01-riemann-surfaces/02-rsurf-charts.md
source_hash: "e0cf4318"
translator: agent
reviewed_by: ""
---

Mặt Riemann là một không gian mà gần mỗi điểm trông giống một tập mở của $\mathbb{C}$, theo cách sao cho từ “chỉnh hình” có nghĩa trên đó. G4 đã dựng các đa tạp trơn từ các bản đồ có ánh xạ chuyển trơn. Ở đây các ánh xạ chuyển là chỉnh hình, và các lập luận cũ vẫn dùng được.

## Bản đồ và tập bản đồ

::: definition def:rsurf-complex-chart (Bản đồ phức)
Cho $X$ là một không gian tôpô. Một **bản đồ phức** trên $X$ là một phép đồng phôi $\varphi \colon U \to V$ từ một tập mở $U \subseteq X$ lên một tập mở $V \subseteq \mathbb{C}$. Hai bản đồ phức $\varphi_1 \colon U_1 \to V_1$ và $\varphi_2 \colon U_2 \to V_2$ là tương thích nếu $U_1 \cap U_2$ rỗng hoặc [[transition-map|ánh xạ chuyển]]
$$ \varphi_{2} \circ \varphi_1^{-1} \colon \varphi_1(U_1 \cap U_2) \to \varphi_2(U_1 \cap U_2) $$ {#eq:rsurf-transition}
là chỉnh hình.
:::

::: lean def:rsurf-complex-chart
:::

Ánh xạ chuyển là một song ánh giữa hai tập mở của $\mathbb{C}$. Nếu nó chỉnh hình thì nó đơn diệp, nên ánh xạ ngược $\varphi_1 \circ \varphi_2^{-1}$ của nó chỉnh hình theo @thm:argp-inverse. Vậy quan hệ tương thích là đối xứng, và các ánh xạ chuyển của những bản đồ tương thích là song chỉnh hình với đạo hàm khác không. @fig:rsurf-charts vẽ hai bản đồ tương thích.

::: figure fig:rsurf-charts {fig=g6-rsurf-charts width=0.85}
Hai bản đồ $\varphi_1$ và $\varphi_2$ trên một mặt $X$, với các miền xác định $U_1$ và $U_2$ chồng lên nhau. Phần chung đi tới các tập tô bóng $\varphi_1(U_1 \cap U_2)$ và $\varphi_2(U_1 \cap U_2)$ trong hai bản sao của $\mathbb{C}$, và ánh xạ chuyển $\varphi_2 \circ \varphi_1^{-1}$ nối chúng với nhau.
:::

::: definition def:rsurf-holomorphic-atlas (Tập bản đồ chỉnh hình và cấu trúc phức)
Một **tập bản đồ chỉnh hình** trên $X$ là một họ các bản đồ phức trên $X$ có miền xác định phủ $X$ và tương thích từng đôi một. Một tập bản đồ chỉnh hình là cực đại khi nó không nằm trong một tập bản đồ chỉnh hình lớn hơn. Một **cấu trúc phức** trên $X$ là một tập bản đồ chỉnh hình cực đại.
:::

::: lean def:rsurf-holomorphic-atlas
:::

Mỗi tập bản đồ chỉnh hình $\mathcal{A}$ nằm trong đúng một tập bản đồ tối đại. Tập này gồm mọi bản đồ phức tương thích với mỗi bản đồ của $\mathcal{A}$. Hai tập bản đồ cho cùng một cấu trúc phức khi và chỉ khi hợp của chúng là một tập bản đồ chỉnh hình. Đây là các khẳng định của @thm:smf-maximal-atlas, và chứng minh của nó vẫn đúng khi thay “trơn” bằng “chỉnh hình”. Điểm duy nhất cần kiểm tra là các bản đồ mới tương thích với nhau. Cho $\psi_1$ và $\psi_2$ tương thích với mọi bản đồ của $\mathcal{A}$, và cho $x$ nằm trong cả hai miền xác định. Lấy một bản đồ $\varphi$ của $\mathcal{A}$ tại $x$. Gần $\psi_1(x)$ ta có $\psi_2 \circ \psi_1^{-1} = (\psi_2 \circ \varphi^{-1}) \circ (\varphi \circ \psi_1^{-1})$, một hợp thành của các ánh xạ chỉnh hình. Tính chỉnh hình là một tính chất địa phương, nên $\psi_2 \circ \psi_1^{-1}$ chỉnh hình.

Vì thế trong thực hành một cấu trúc phức được cho bởi một tập bản đồ, thường chỉ có hai hoặc ba bản đồ, và ta gọi tên cấu trúc theo tập bản đồ đó. Một bản đồ của cấu trúc là một tọa độ địa phương. Một bản đồ $\varphi$ với $\varphi(p) = 0$ được gọi là có tâm tại $p$, và ta thường viết $z$ cho $\varphi$ và cho các giá trị của nó.

## Mặt Riemann

::: definition def:rsurf-riemann-surface (Mặt Riemann)
Một **mặt Riemann** là một [[hausdorff-space|không gian Hausdorff]] liên thông $X$ có cơ sở đếm được, cùng với một cấu trúc phức trên $X$.
:::

::: lean def:rsurf-riemann-surface
:::

Mặt phẳng $\mathbb{C}$ với tập bản đồ $\{ \mathrm{id} \}$ là một mặt Riemann. Mỗi tập mở liên thông của $\mathbb{C}$ cũng vậy, với một bản đồ duy nhất cho bởi phép bao hàm. Tập bản đồ $\{ \bar{z} \}$ trên tập $\mathbb{C}$ cho một cấu trúc phức thứ hai, vì $\bar{z}$ không phải là một hàm chỉnh hình của $z$. Nhưng phép liên hợp $z \mapsto \bar z$ biến cấu trúc này thành cấu trúc kia, nên hai mặt là như nhau sai khác một phép đặt lại tên các điểm. Mục 1.5 làm rõ điều này.

Điều kiện Hausdorff không tự động thỏa. Lấy hai bản sao của $\mathbb{C}$ và dán chúng bằng ánh xạ đồng nhất trên $\mathbb{C} \setminus \{ 0 \}$. Không gian thương có hai gốc tọa độ không có lân cận rời nhau, và hai bản sao của $\mathbb{C}$ cho một tập bản đồ chỉnh hình. Tính liên thông là vấn đề quy ước. Một không gian có cấu trúc phức là hợp của các thành phần liên thông mở, và mỗi thành phần là một mặt Riemann nếu nó Hausdorff và có cơ sở đếm được.

::: proposition prop:rsurf-orientable (Mặt Riemann là mặt định hướng được) {lean="none: Mathlib chỉ có hướng của không gian vectơ, không có hướng của đa tạp"}
Cho $X$ là một mặt Riemann. Xem mỗi bản đồ phức như một ánh xạ vào $\mathbb{R}^2$. Khi đó các bản đồ của $X$ tạo thành một tập bản đồ trơn, nên $X$ là một $2$-đa tạp trơn. Mỗi ánh xạ chuyển có định thức Jacobi dương, nên tập bản đồ đó là một [[oriented-atlas|tập bản đồ định hướng]] và $X$ định hướng được.
:::

::: proof
Theo định nghĩa, $X$ là một $2$-đa tạp tôpô. Một hàm chỉnh hình là trơn khi xem như ánh xạ giữa các tập mở của $\mathbb{R}^2$, nên các bản đồ tương thích trơn và tạo thành một tập bản đồ trơn (@def:smf-atlas). Cho $f = u + i v$ là một ánh xạ chuyển. Theo các phương trình Cauchy-Riemann $u_x = v_y$ và $u_y = -v_x$, định thức Jacobi của nó là
$$ \det \begin{pmatrix} u_x & u_y \\ v_x & v_y \end{pmatrix} = u_x v_y - u_y v_x = u_x^2 + v_x^2 = |f'|^2 . $$ {#eq:rsurf-jacobian}
Các ánh xạ chuyển có $f' \neq 0$, nên định thức này dương. Vậy tập bản đồ là định hướng (@def:stk-oriented-atlas), và nó xác định một định hướng theo nghĩa của @def:stk-orientation.
:::

Ta luôn cho một mặt Riemann định hướng của @prop:rsurf-orientable, trong đó mỗi bản đồ phức là dương. Một mặt trơn không định hướng được, như dải Möbius hay $\mathbb{R}P^2$, không có cấu trúc phức nào.

## Cơ sở đếm được

Cơ sở đếm được trong @def:rsurf-riemann-surface cần cho các phân hoạch đơn vị ở Phần II. Với mặt Riemann nó không phải là một điều kiện thêm vào. Năm 1925 Radó chứng minh rằng mỗi không gian Hausdorff liên thông có cấu trúc phức đều có cơ sở đếm được [@rado1925]. Ta không chứng minh điều này ở đây, và @exr:rsurf-rado phác họa một chứng minh. Cấu trúc phức đóng vai trò quyết định. Mặt Prüfer là một mặt trơn Hausdorff liên thông không có cơ sở đếm được, nên theo định lý Radó nó không có cấu trúc phức nào.

::: check chk:rsurf-charts
1. Chứng tỏ rằng các bản đồ $z$ và $2z + 1$ trên $\mathbb{C}$ là tương thích, còn $z$ và $z|z|$ thì không.
2. Cho $f = u + iv$ với $f(z) = z^2$. Tính định thức Jacobi của $(u, v)$ tại $z = 1 + i$, và so sánh với $|f'(z)|^2$.
3. Vì sao một bản đồ tương thích với mỗi bản đồ của $\mathcal{A}$ thì tương thích với mỗi bản đồ của tập bản đồ tối đại của $\mathcal{A}$?
:::

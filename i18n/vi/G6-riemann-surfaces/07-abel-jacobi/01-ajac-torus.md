---
title: "Trở lại với xuyến"
source: content/G6-riemann-surfaces/07-abel-jacobi/01-ajac-torus.md
source_hash: "767d03b7"
translator: agent
reviewed_by: ""
---

Chương 5 mô tả các ước chính trên một xuyến bằng luật nhóm. Mục này nói lại điều đó bằng các tích phân của $dz$, dưới một dạng có nghĩa trên mọi mặt compact.

## Điểm như tích phân

Cho $\Lambda \subset \mathbb{C}$ là một lưới và $X = \mathbb{C}/\Lambda$. Cố định một điểm gốc $p_0 = [z_0]$. Cho $\gamma$ là một đường đi từ $p_0$ đến một điểm $p$. Phép nâng của nó lên $\mathbb{C}$ với điểm đầu $z_0$ có điểm cuối là một $z$ nào đó với $[z] = p$, và $\int_\gamma dz = z - z_0$. Một đường đi khác từ $p_0$ đến $p$ cho một phép nâng có điểm cuối khác, và hai điểm cuối sai khác một phần tử của $\Lambda$. Vậy lớp
$$ A(p) = \int_{p_0}^p dz \bmod \Lambda $$ {#eq:ajac-torus-map}
không phụ thuộc vào đường đi, và $A(p) = p - p_0$ trong nhóm $\mathbb{C}/\Lambda$. Với $p_0 = [0]$, ánh xạ $A$ là ánh xạ đồng nhất của $X$.

Bây giờ cho $D = \sum_i n_i [a_i]$ là một ước bậc $0$ trên $X$. Theo @prop:divl-torus-classes, ước này là ước chính đúng khi $\sum_i n_i a_i = 0$ trong $\mathbb{C}/\Lambda$. Theo @eq:ajac-torus-map, điều này nói rằng
$$ \sum_i n_i \int_{p_0}^{[a_i]} dz \in \Lambda . $$ {#eq:ajac-torus-abel}
Điểm gốc không quan trọng, vì $\sum_i n_i = 0$. Tập $\Lambda$ cũng là một tập các tích phân: nó là tập các chu kỳ của $dz$ dọc các đường đi kín (@ex:sdf-torus-periods). Vậy @eq:ajac-torus-abel chỉ nói về các tích phân của $dz$.

## Câu hỏi ở giống $g$

Cho $X$ là một mặt Riemann compact giống $g$, và cho $\omega_1, \dots, \omega_g$ là một cơ sở của $\Omega(X)$ (@thm:hodg-dimension). Với một đường đi $\gamma$, ta lấy vectơ $\big( \int_\gamma \omega_1 , \dots , \int_\gamma \omega_g \big) \in \mathbb{C}^g$. Hai đường đi có cùng hai đầu cho hai vectơ sai khác vectơ của một đường đi kín. Theo @thm:sdf-period-map, vectơ của một đường đi kín chỉ phụ thuộc vào lớp của nó trong $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$. Từ đó có ba câu hỏi.

1. Các vectơ của các đường đi kín cần lập thành một lưới trong $\mathbb{C}^g = \mathbb{R}^{2g}$. Các Mục 7.2 đến 7.4 chứng minh điều này.
2. Một ước bậc $0$ cần là ước chính đúng khi tổng các vectơ tương ứng nằm trong lưới này. Đây là định lý Abel trong Mục 7.5.
3. Mỗi vectơ trong $\mathbb{C}^g$, modulo lưới, cần là vectơ của một ước bậc $0$. Đây là bài toán nghịch đảo Jacobi, và Mục 7.6 giải nó.

Khi $g = 0$, không có vi phân chỉnh hình khác không, $\mathbb{C}^0$ là một điểm, và mọi điều kiện đều rỗng. Trên $\mathbb{P}^1$, mỗi ước bậc $0$ là ước chính (@prop:divl-sphere-classes), đúng như câu hỏi thứ hai dự đoán.

::: example ex:ajac-half-periods (Nửa chu kỳ trên $y^2 = x^5 - 1$)
Cho $X$ là mặt $y^2 = x^5 - 1$ giống $2$, với $\omega_1 = dx/y$ và $\omega_2 = x \, dx/y$. Đặt $\zeta = e^{2 \pi i/5}$, và cho $p = (1, 0)$ và $q = (\zeta, 0)$ là hai điểm phân nhánh. Nâng đoạn thẳng từ $1$ đến $\zeta$ thành một đường đi $\gamma$ trên $X$ từ $p$ đến $q$. Phép nâng còn lại của đoạn thẳng là $\sigma \circ \gamma$ với $\sigma(x, y) = (x, -y)$. Vì $\sigma^* \omega_j = - \omega_j$, ta có $\int_{\sigma \circ \gamma} \omega_j = - \int_\gamma \omega_j$. Vậy đường đi kín đi theo $\gamma$ rồi quay về dọc $\sigma \circ \gamma$ có tích phân $2 \int_\gamma \omega_j$, đồng thời với cả hai giá trị của $j$. Điều này khớp với câu hỏi thứ hai, vì $2q - 2p$ là ước của $(x - \zeta)/(x - 1)$. Ước $q - p$ không phải là ước chính, vì một hàm có đúng một cực điểm đơn chỉ tồn tại trên $\mathbb{P}^1$ (@cor:brc-simple-pole).
:::

Mục sau dùng những đường đi kín như vậy, nằm trên các đoạn thẳng nối hai điểm rẽ nhánh, để dựng một cơ sở của $H_1(X, \mathbb{Z})$.

::: check chk:ajac-torus
1. Cho $\Lambda = \mathbb{Z} + i \mathbb{Z}$ và $D = [\frac{1}{2}] + [\frac{i}{2}] - 2 [a]$. Với những $a$ nào thì $D$ là ước chính?
2. Vì sao tổng trong @eq:ajac-torus-abel không phụ thuộc vào $p_0$? Điều gì thay đổi với một ước bậc $1$?
3. Với các điểm của @ex:ajac-half-periods, hãy tìm một hàm có ước $5q - 5p$, hoặc chứng minh rằng không có hàm nào như vậy.
:::

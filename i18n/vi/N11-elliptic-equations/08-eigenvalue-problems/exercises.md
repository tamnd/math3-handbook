---
title: "Bài tập"
source: content/N11-elliptic-equations/08-eigenvalue-problems/exercises.md
source_hash: "5a4bdec7"
translator: agent
reviewed_by: ""
---

Nếu không nói gì khác, $U$ bị chặn và mở. Ta viết $\varphi_1$ cho hàm riêng đầu tiên hoặc hàm riêng chính.

::: exercise exr:eei-neumann-rectangle {level=1}
Hãy chứng minh @eq:eei-rectangle: chứng tỏ rằng các tích của các hàm cosin thỏa mãn @eq:eei-neumann-weak trong $(0, l) \times (0, h)$, và rằng không có trị riêng Neumann nào khác. Khi nào thì $\mu_2 = \mu_3$?
:::

::: exercise exr:eei-drift-length {level=1}
Hãy tìm trị riêng chính và hàm riêng chính của $-u'' + bu'$ trên $(0, l)$ với một hằng số $b$. Với những $\mu$ nào thì nguyên lý cực đại đúng cho $-u'' + bu' - \mu u$ trên $(0, l)$ với mọi $l$?
:::

::: exercise exr:eei-product {level=1}
Hãy vẽ tập nút của $\sin 2x \sin 3y$ trong $(0, \pi)^2$ và đếm các miền nút. Trị riêng của hàm này ở vị trí nào trong danh sách? So sánh với @thm:eei-courant.
:::

::: exercise exr:eei-tanh {level=1}
Bằng cách lấy đạo hàm, hãy chứng tỏ $u = \tanh(x / \sqrt2)$ thỏa mãn $-u'' = u - u^3$. Sau đó hãy tìm một nghiệm của $-u'' = \kappa \, (u - u^3)$ đi từ $-1$ tới $1$, với $\kappa > 0$. Điều gì xảy ra với lớp chuyển tiếp khi $\kappa \to \infty$?
:::

::: exercise exr:eei-constants {level=2}
Cho $\lambda_k$ là các trị riêng của @eq:eei-drum với $A$ và $\rho$, và cho $\alpha, \beta > 0$.

1. Hãy tìm các trị riêng ứng với $\alpha A$ và $\beta \rho$.
2. Cho $R > 0$. Hãy tìm các trị riêng trong $RU$ ứng với các hệ số $A(x/R)$ và $\rho(x/R)$.
3. Một dây thép được thay bằng một dây có cùng độ dài, có đường kính bằng một nửa đường kính cũ và cùng lực căng. Mỗi tần số $\omega_k$ thay đổi theo thừa số nào?
:::

::: exercise exr:eei-second {level=2}
Cho $U$ liên thông, và cho $u$ là một hàm riêng của $-\Delta$ ứng với $\lambda_2$ với giá trị biên bằng không. Hãy chứng tỏ $u$ có đúng $2$ miền nút.
:::

::: exercise exr:eei-gradient-drift {level=2}
Cho $h \in C^\infty(\bar U)$, và đặt $Lu = -\Delta u - 2 \nabla h \cdot \nabla u$. Biên thuộc lớp $C^\infty$, và $U$ liên thông.

1. Đặt $u = e^{-h} v$, và chứng tỏ $Lu = e^{-h} \big( -\Delta v + (|\nabla h|^2 + \Delta h) \, v \big)$.
2. Từ đó hãy suy ra rằng mọi trị riêng của $L$ là số thực, và viết $\lambda_1(L)$ dưới dạng một giá trị nhỏ nhất.
3. Hãy chứng tỏ $L$ có dạng của @eq:eei-weak với $A = \rho \, I$ và $\rho = e^{2h}$.
4. Hãy kiểm tra phần 1 với @ex:eei-drift.
:::

::: exercise exr:eei-neumann-proof {level=2}
Hãy chứng minh @prop:eei-neumann. Dùng tích vô hướng $\int_U (\nabla u \cdot \nabla v + uv) \, dx$ trên $H^1(U)$ và chứng minh của @thm:eei-spectrum.
:::

::: exercise exr:eei-simple {level=3}
Cho $U$ liên thông, và cho $A$, $c$ và $\rho$ như trong @thm:eei-spectrum. Ta chứng tỏ rằng $\lambda_1$ là đơn và $\varphi_1$ chỉ có một dấu.

1. Cho $u$ là một hàm riêng ứng với $\lambda_1$. Hãy chứng tỏ $|u|$ cũng vậy, và $u_+$ là một hàm riêng hoặc bằng $0$.
2. Cho $w \ge 0$ là một hàm riêng ứng với $\lambda_1$, và cho $B$ là một hình cầu có bao đóng nằm trong $U$. Dùng hàm thử $\frac{\eta^2}{w + \varepsilon}$, hãy chặn $\int_B |\nabla \log(w + \varepsilon)|^2 \, dx$ bởi một số không phụ thuộc vào $\varepsilon > 0$.
3. Giả sử $w = 0$ trên một tập con của $B$ có độ đo dương. Hãy áp dụng @prop:esm-zero-set cho $\log(1 + \frac w\varepsilon)$, và chứng tỏ $w = 0$ hầu khắp nơi trong $B$.
4. Hãy rút ra kết luận.
:::

::: exercise exr:eei-triangle {level=3}
Cho $U$ bị chặn và mở, không có điều kiện nào về biên.

1. Cho $w > 0$ thuộc lớp $C^2$ trên $U$ với $-\Delta w \ge \kappa w$. Gọi $\lambda_1(U)$ là trị riêng đầu tiên của $-\Delta$. Hãy chứng tỏ $\lambda_1(U) \ge \kappa$. Chứng minh của @prop:eei-positive-stable có ích ở đây.
2. Cho $U$ là tam giác có ba cạnh dài $1$. Gọi $l_1, l_2, l_3$ là các khoảng cách từ $x$ tới ba đường thẳng chứa các cạnh. Hãy chứng tỏ $w = l_1 l_2 l_3$ cho ta cận dưới $36$.
3. Hãy chứng tỏ rằng hàm thử nghiệm $w$ cho ta cận trên $56$. (Với các số nguyên $a, b, c \ge 0$, trung bình của $l_1^a l_2^b l_3^c$ trên $U$ là $\frac{2 \, a! \, b! \, c!}{(a + b + c + 2)!} \, h^{a+b+c}$, trong đó $h$ là chiều cao của tam giác.)
4. Dùng $v = \sum_i \sin \frac{2 \pi l_i}{h}$, hãy chứng tỏ $\lambda_1(U) = \frac{16 \pi^2}{3} = 52.64$.
:::

::: exercise exr:eei-translation {level=3}
Cho $\partial U$ thuộc lớp $C^\infty$.

1. @eq:eei-hadamard cho ta những đồng nhất thức nào với $V(x) = e$, trong đó $e$ là một vectơ hằng, và, trong mặt phẳng, với $V(x, y) = (-y, x)$?
2. Cho $F$ thuộc lớp $C^1$ trên $\mathbb{R}$ với $f = F'$ và $F(0) = 0$. Cho $u$ là một nghiệm của $-\Delta u = f(u)$ thuộc lớp $C^2$ trên $\bar U$ với $u = 0$ trên $\partial U$. Hãy chứng tỏ $\int_{\partial U} (\partial_\nu u)^2 \, \nu \, dS = 0$, kể cả khi $u$ không đến từ một trị riêng.
3. Cho $u$ như trong phần 2. Đạo hàm $\partial_\nu u$ có thể triệt tiêu trên toàn bộ $\partial U$ trừ phần có $\nu_1 > 0$ không?
:::

::: exercise exr:eei-pohozaev-ball {level=3}
Cho $B$ là hình cầu đơn vị trong $\mathbb{R}^3$.

1. Cho $u > 0$ thuộc lớp $C^2$ trên $\bar B$ với $-\Delta u = \mu u + u^5$ trong $B$ và $u = 0$ trên $\partial B$. Hãy chứng tỏ
$$ \mu \int_B u^2 \, dx = \frac12 \int_{\partial B} (\partial_\nu u)^2 \, dS , $$
và suy ra $0 < \mu < \pi^2$.
2. Hãy chứng tỏ $w(x) = \big( 1 + \frac{|x|^2}{3} \big)^{-1/2}$ thỏa mãn $-\Delta w = w^5$ trong $\mathbb{R}^3$. Vậy nghiệm xuyên tâm với $w(0) = 1$ không bao giờ bằng $0$.
3. Với $\varepsilon > 0$, đặt $w_\varepsilon(x) = \varepsilon^{-1/2} \, w(x / \varepsilon)$. Hãy chứng tỏ hàm này là nghiệm của cùng phương trình đó, và $w_\varepsilon \to 0$ trên $\partial B$ khi $\varepsilon \to 0$. So sánh với @fig:eei-pohozaev.
:::

::: exercise exr:eei-minimizer {level=3}
Cho $u$ là một nghiệm của $-\Delta u = u - u^3$ trong $\mathbb{R}^n$. Ta gọi $u$ là một *hàm cực tiểu hóa* nếu $E_B(u) \le E_B(u + \xi)$ với mỗi hình cầu $B$ và mỗi $\xi \in C_c^\infty(B)$, trong đó $E_B$ là tích phân @eq:eei-allen-cahn-energy trên $B$.

1. Hãy chứng tỏ một hàm cực tiểu hóa là ổn định.
2. Lấy $n = 1$. Hãy chứng tỏ rằng với mỗi hàm $w$ thuộc lớp $C^1$ ta có
$$ \tfrac12 w'^2 + \tfrac14 (1 - w^2)^2 \ge \frac{d}{dx} \, \frac{1}{\sqrt2} \Big( w - \frac{w^3}{3} \Big) , $$
và có đẳng thức ở mọi nơi với $w = \tanh(x / \sqrt2)$. Từ đó hãy suy ra rằng biên dạng này là một hàm cực tiểu hóa.
3. Bằng cách so sánh với một hàm bằng $1$ trong một hình cầu lớn, hãy chứng tỏ $u = 0$ không phải là một hàm cực tiểu hóa. Các hằng số $\pm 1$ có phải là các hàm cực tiểu hóa không?
:::

::: exercise exr:eei-perron {level=3}
Cho $M$ là một ma trận $n \times n$ có các phần tử dương.

1. Gọi $\Sigma$ là tập các vectơ có các phần tử $\ge 0$ và tổng bằng $1$. Dùng @thm:fred-schauder-fixed-point, mà với $\mathbb{R}^n$ là định lý Brouwer, hãy chứng tỏ $M$ có một vectơ riêng trong $\Sigma$. Hãy chứng tỏ các phần tử của vectơ này và trị riêng $\mu$ của nó đều dương.
2. Áp dụng phần 1 cho ma trận chuyển vị, hãy chứng tỏ mỗi trị riêng phức $\lambda$ của $M$ thỏa mãn $|\lambda| \le \mu$.
3. Hãy chứng tỏ mọi vectơ riêng của $M$ có các phần tử $\ge 0$ là một bội của vectơ riêng trong phần 1.
4. Những bước nào trong chứng minh của @thm:eei-principal tương ứng với các phần 1 và 3?
:::

::: exercise exr:eei-general-domains {level=4 source=berestycki1994}
Cho $U$ bị chặn và liên thông, không có điều kiện nào về biên. Cho $L$ như trong @eq:eei-operator, với các hệ số trong $C^{0,\gamma}(\bar U)$. Ta định nghĩa $\lambda_1(L, U)$ là cận trên đúng của tập các số $\lambda$ sao cho có một hàm $w > 0$ thuộc lớp $C^2$ trên $U$ với $Lw \ge \lambda w$.

1. Hãy chứng tỏ định nghĩa này phù hợp với @thm:eei-principal nếu $\partial U$ thuộc lớp $C^\infty$.
2. Cho $U_1, U_2, \dots$ là các miền liên thông có biên trơn, với $\bar U_j \subset U_{j+1}$ và với hợp là $U$. Hãy chứng tỏ $\lambda_1(L, U_j)$ giảm, và giới hạn của nó là $\lambda_1(L, U)$.
3. Hãy chứng tỏ có một hàm $\varphi > 0$ trong $U$ với $L \varphi = \lambda_1(L, U) \, \varphi$.
:::

::: exercise exr:eei-three-dimensions {level=4 source=ambrosiocabre2000}
Cho $u$ là một nghiệm bị chặn của $-\Delta u = u - u^3$ trong $\mathbb{R}^3$ với $\partial_3 u > 0$. Giả sử thêm rằng $u(x', x_3) \to 1$ khi $x_3 \to \infty$, với mỗi $x' \in \mathbb{R}^2$. Gọi $E_R(u)$ là năng lượng @eq:eei-allen-cahn-energy trong hình cầu $B_R$.

1. Đặt $u^t(x) = u(x', x_3 + t)$. Hãy chứng tỏ $\frac{d}{dt} E_R(u^t) = \int_{\partial B_R} \partial_\nu u^t \, \partial_t u^t \, dS$.
2. Lấy tích phân từ $t = 0$ tới $\infty$, hãy chứng tỏ $E_R(u) \le C R^2$ với $R \ge 1$.
3. Dùng @lem:eei-liouville, hãy suy ra rằng các tập mức của $u$ là các mặt phẳng.
4. Ambrosio và Cabré bỏ điều kiện bổ sung này như thế nào?
:::

::: exercise exr:eei-compute-nodal {level=2 compute=true}
Trên hình chữ nhật $(0, 1) \times (0, \sqrt2)$, hãy lập danh sách năm mươi hàm riêng đầu tiên $\sin j \pi x \, \sin \frac{k \pi y}{\sqrt2}$ của $-\Delta$. Với mỗi hàm, hãy tìm vị trí của nó trong danh sách, trong đó các trị riêng bằng nhau có chung vị trí đầu tiên, và đếm các miền nút của nó bằng @alg:eei-nodal. Ở những vị trí nào thì số đếm bằng vị trí? Thương của số đếm và vị trí lớn đến đâu với mười hàm cuối? So sánh với @eq:eei-pleijel.
:::

::: exercise exr:eei-lean-perron {level=1 lean=true}
Hãy phát biểu và chứng minh trong Lean: một ma trận thực $2 \times 2$ có các phần tử dương có một trị riêng dương với một vectơ riêng có hai phần tử dương.
:::

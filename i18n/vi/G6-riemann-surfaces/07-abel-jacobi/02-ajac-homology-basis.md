---
title: "Một cơ sở đồng điều chính tắc"
source: content/G6-riemann-surfaces/07-abel-jacobi/02-ajac-homology-basis.md
source_hash: "d21fdbd9"
translator: agent
reviewed_by: ""
---

Nhóm $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$ không cho biết những chu trình nào cắt nhau. Tích cup của G5 mang thông tin này. Mục này chuyển thông tin đó sang các chu trình, chọn một cơ sở có bảng giao đơn giản nhất, và tìm một cơ sở như vậy trên mỗi mặt $y^2 = h(x)$.

## Số giao

Cho $X$ là một mặt Riemann compact giống $g$ với định hướng của cấu trúc phức, và cho $[X] \in H_2(X, \mathbb{Z})$ là lớp cơ bản (@def:pdual-fundamental-class). Với các $1$-dạng thực đóng $\theta$ và $\eta$ trên $X$,
$$ \int_X \theta \wedge \eta = \langle [\theta] \smile [\eta] , [X] \rangle . $$ {#eq:ajac-wedge-cup}
Ta dùng một sự kiện chuẩn: tổng các tam giác định hướng dương của một tam giác phân trơn của $X$ biểu diễn $[X]$. Vậy giá trị của lớp của một $2$-dạng trên $[X]$ là tích phân của dạng đó trên $X$, và định lý de Rham (@thm:drc-de-rham) biến tích ngoài thành tích cup.

Theo đối ngẫu Poincaré (@thm:pdual-closed), mỗi lớp $c \in H_1(X, \mathbb{Z})$ bằng $\xi_c \frown [X]$ với đúng một $\xi_c \in H^1(X; \mathbb{Z})$. Ta định nghĩa *số giao* của hai lớp $a, b \in H_1(X, \mathbb{Z})$ bằng dạng giao của @def:pdual-intersection-form,
$$ a \cdot b = \langle \xi_a \smile \xi_b , [X] \rangle \in \mathbb{Z} . $$ {#eq:ajac-intersection-number}
Cho $\eta_c$ là một dạng thực đóng thuộc lớp của $\xi_c$ trong $H^1(X; \mathbb{R})$. Với mỗi dạng đóng $\theta$, quy tắc $\langle \theta, \xi_c \frown [X] \rangle = \langle \xi_c \smile \theta, [X] \rangle$ (@prop:pdual-cap-cup) và @eq:ajac-wedge-cup cho
$$ \int_c \theta = \int_X \eta_c \wedge \theta , \qquad \text{nên} \qquad a \cdot b = \int_X \eta_a \wedge \eta_b = \int_a \eta_b . $$ {#eq:ajac-dual-form}
Theo @prop:drc-poincare-duality, công thức thứ nhất xác định $\eta_c$ sai khác một dạng khớp. Nhờ tính tuyến tính, công thức này cũng đúng với các dạng đóng phức $\theta$.

::: proposition prop:ajac-intersection (Số giao) {lean="none: Mathlib có đồng điều kỳ dị nhưng không có dạng giao trên đồng điều thứ nhất của một mặt"}
Cho $X$ là một mặt Riemann compact giống $g \geq 1$.

1. Số $a \cdot b$ song tuyến tính theo $a, b \in H_1(X, \mathbb{Z})$, và $b \cdot a = - a \cdot b$.
2. Nếu $2g$ lớp $c_1, \dots, c_{2g}$ có $\det(c_i \cdot c_j) = \pm 1$ thì chúng lập thành một cơ sở của $H_1(X, \mathbb{Z})$.
3. Cho $\varphi \colon X \to M_g$ là một phép đồng phôi lên mặt của từ $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$, và cho $a_i, b_i \in H_1(X, \mathbb{Z})$ là các lớp mà $\varphi$ chuyển thành các vòng $a_i, b_i$. Nếu $\varphi_*[X] = [M_g]$ thì
$$ a_i \cdot b_j = \delta_{ij} , \qquad a_i \cdot a_j = b_i \cdot b_j = 0 \qquad (1 \leq i, j \leq g) . $$ {#eq:ajac-canonical-table}
Nếu $\varphi_*[X] = - [M_g]$ thì điều tương tự đúng sau khi đổi chỗ $a_i$ và $b_i$ với mỗi $i$.
:::

::: proof
1. Ánh xạ $c \mapsto \xi_c$ là tuyến tính, và $\int_X \eta_a \wedge \eta_b = - \int_X \eta_b \wedge \eta_a$.

2. Nhóm $H^1(X; \mathbb{Z}) \cong \operatorname{Hom}(H_1(X, \mathbb{Z}), \mathbb{Z})$ không có phần tử xoắn. Theo @thm:pdual-pairing, ma trận $J$ của các số $a \cdot b$ trong một cơ sở của $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$ có định thức $\pm 1$. Viết các $c_i$ trong cơ sở này thành các cột của một ma trận nguyên $C$. Khi đó $\det(C^{\mathsf T} J C) = \pm 1$, nên $(\det C)^2 = 1$ và $C$ khả nghịch trên $\mathbb{Z}$.

3. Cho $\alpha_i, \beta_i \in H^1(X; \mathbb{Z})$ là đối ngẫu của các lớp $a_i, b_i$. Trước hết giả sử $\varphi_*[X] = [M_g]$. Theo @prop:cup-surfaces, $\langle \alpha_i \smile \beta_j, [X] \rangle = \delta_{ij} = - \langle \beta_j \smile \alpha_i, [X] \rangle$, và tích của hai $\alpha$ hay của hai $\beta$ bằng $0$. Vậy $\langle - \beta_i \smile \alpha_j , [X] \rangle = \delta_{ij}$ và $\langle - \beta_i \smile \beta_j, [X] \rangle = 0$. Điều này nói rằng $\alpha_j$ và $\beta_j$ nhận các giá trị $\delta_{ij}$ và $0$ trên $- \beta_i \frown [X]$, nên lớp này là $a_i$ và $\xi_{a_i} = - \beta_i$. Tương tự, $\xi_{b_i} = \alpha_i$. Khi đó $a_i \cdot b_j = \langle - \beta_i \smile \alpha_j , [X] \rangle = \delta_{ij}$, và các tích khác bằng $0$. Nếu $\varphi_*[X] = - [M_g]$ thì mọi số đều đổi dấu, nên $b_i \cdot a_j = \delta_{ij}$, và phép đổi chỗ cho bảng trên.
:::

::: definition def:ajac-canonical-basis (Cơ sở đồng điều chính tắc) {lean="none: định nghĩa dùng dạng giao và giống của một mặt, mà Mathlib không có"}
Một **cơ sở đồng điều chính tắc** của một mặt Riemann compact $X$ giống $g$ là một cơ sở $a_1, b_1, \dots, a_g, b_g$ của $H_1(X, \mathbb{Z})$ có các số giao @eq:ajac-canonical-table.
:::

Mỗi $X$ đều có một cơ sở như vậy. Khi $g \geq 1$, đây là phần 3, vì $X$ đồng phôi với $M_g$ theo @def:rsurf-genus. Khi $g = 0$, cơ sở là rỗng. Cơ sở này không duy nhất. Khi $g = 1$, các lớp $a' = p a + q b$ và $b' = r a + s b$ có $a' \cdot b' = ps - qr$, nên chúng lập thành một cơ sở chính tắc đúng khi $ps - qr = 1$. @fig:ajac-polygon cho thấy đa giác, và @fig:ajac-cycles cho thấy bốn đường cong trên một mặt giống $2$.

::: figure fig:ajac-polygon {fig=g6-ajac-polygon width=0.5}
Hình tám cạnh với từ $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$, đọc ngược chiều kim đồng hồ từ đỉnh thấp nhất bên trái. Các cạnh cùng màu được dán sao cho các mũi tên khớp nhau. Mọi đỉnh trở thành một điểm. Bốn vòng đi qua điểm đó lập thành một cơ sở chính tắc của mặt giống $2$, với định hướng của mặt phẳng.
:::

::: figure fig:ajac-cycles {fig=g6-ajac-cycles width=0.85}
Các đường cong cho một cơ sở chính tắc trên một mặt giống $2$ trong không gian. Đường cong $a_i$ (liền nét) đi vòng quanh lỗ thứ $i$ ở phía gần, và $b_i$ (nét đứt) đi xuyên qua lỗ. Phần chấm chấm của $b_i$ nằm ở phía xa, nên $a_i$ và $b_i$ cắt nhau tại một điểm, và các đường cong của những quai khác nhau không gặp nhau.
:::

## Giao điểm của các đường cong

Số giao đếm các giao điểm. Ta chỉ cần trường hợp đơn giản nhất. Cho $\psi \colon \{ 1/R < |w| < R \} \to N$ là một vi phôi bảo toàn định hướng từ một hình vành khăn lên một tập mở $N \subset X$, và cho $c$ là đường đi kín $\psi(e^{i \varphi})$ với $0 \leq \varphi \leq 2 \pi$. Phần $|w| < 1$ của $N$ nằm bên trái $c$, và phần $|w| > 1$ nằm bên phải.

::: lemma lem:ajac-crossing (Một giao điểm) {lean="none: Mathlib có đồng điều kỳ dị nhưng không có dạng giao trên đồng điều thứ nhất của một mặt"}
Cho $c'$ là một đường đi kín trên $X$. Nếu $c'$ không gặp $c$ thì $c' \cdot c = 0$. Nếu $c'$ gặp $c$ đúng một lần và tại đó đi từ bên trái $c$ sang bên phải thì $c' \cdot c = 1$.
:::

::: proof
Cho $\rho$ là một hàm trơn trên $N$ chỉ phụ thuộc vào $|w|$, với $\rho = 1$ khi $|w| \leq 1 - \varepsilon$ và $\rho = 0$ khi $|w| \geq 1 + \varepsilon$. Dạng $- d\rho$, mở rộng bằng $0$, là một dạng đóng $\eta$ trên $X$. Với một dạng đóng $\theta$, định lý Stokes trên hình vành khăn giữa $|w| = 1 - \varepsilon$ và $|w| = 1 + \varepsilon$ cho
$$ \int_X \eta \wedge \theta = - \int_N d(\rho \theta) = \int_{|w| = 1 - \varepsilon} \theta = \int_c \theta . $$
Đường tròn trong mang dấu trừ trong biên của hình vành khăn, và hai dấu trừ triệt tiêu nhau. Bước cuối là định lý Stokes @eq:sdf-stokes trên hình vành khăn $1 - \varepsilon \leq |w| \leq 1$, nơi $d\theta = 0$. Vậy $\eta$ là một dạng $\eta_c$ của @eq:ajac-dual-form, và $c' \cdot c = \int_{c'} \eta$. Nếu $c'$ không gặp $c$, chọn $\varepsilon$ đủ nhỏ để $c'$ không gặp hình vành khăn. Khi đó tích phân bằng $0$. Trong trường hợp còn lại, một khúc ngắn của $c'$ quanh giao điểm nằm trong $N$, và phần còn lại của $c'$ có khoảng cách dương tới $c$. Với $\varepsilon$ nhỏ, chỉ khúc ngắn này gặp hình vành khăn. Trên khúc đó $\rho$ đi từ $1$ xuống $0$, nên $\int_{c'} \eta = -(0 - 1) = 1$.
:::

Trên xuyến $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$, cho $a$ là đường đi $t \mapsto [t]$ và $b$ là đường đi $t \mapsto [it]$. Đường đi $a$ đi từ bên trái $b$ sang bên phải, nên $a \cdot b = 1$. Tổng quát, với một giao điểm, $a \cdot b = 1$ nếu tại đó các hướng của $a$ và $b$, theo thứ tự này, lập thành một khung dương.

## Một cơ sở trên $y^2 = h(x)$

Cho $h$ là một đa thức monic có các nghiệm phân biệt và có bậc $N = 2g + 1$ hoặc $N = 2g + 2$, với $g \geq 1$. Cho $X$ là mặt compact $y^2 = h(x)$ giống $g$. Đánh số các nghiệm là $e_1, \dots, e_N$ sao cho các đoạn $[e_k, e_{k+1}]$ với $1 \leq k \leq 2g$ không chứa nghiệm nào khác và chỉ gặp nhau tại các đầu mút chung. Điều này làm được: sắp các nghiệm theo phần thực, và các nghiệm có cùng phần thực theo phần ảo.

Đặt $m_k = \frac{1}{2}(e_k + e_{k+1})$, $r_k = \frac{1}{2}(e_{k+1} - e_k)$ và $h(x) = (x - e_k)(x - e_{k+1}) \, q_k(x)$. Đa thức $q_k$ không có không điểm trên đoạn đó, nên trên đoạn này nó có một căn bậc hai liên tục $s_k$, duy nhất sai khác dấu. Xét đường đi kín
$$ c_k \colon \quad x = m_k + r_k \cos \varphi , \qquad y = i \, r_k \sin \varphi \; s_k(x) , \qquad 0 \leq \varphi \leq 2 \pi . $$ {#eq:ajac-circle}
Nó nằm trên $X$, vì $(x - e_k)(x - e_{k+1}) = r_k^2 (\cos^2 \varphi - 1)$. Nó đi trên đoạn thẳng từ $e_{k+1}$ đến $e_k$ trên một lá và quay về trên lá kia.

::: proposition prop:ajac-hyperelliptic-basis (Một cơ sở chính tắc trên $y^2 = h(x)$) {lean="none: phát biểu dùng một cơ sở đồng điều chính tắc và các bản đồ của y² = h(x), mà Mathlib không có"}
Có thể chọn dấu của các căn $s_1, \dots, s_{2g}$ sao cho $c_k \cdot c_{k+1} = 1$ với $1 \leq k < 2g$. Khi đó các lớp $a_j = c_1 + c_3 + \dots + c_{2j - 1}$ và $b_j = c_{2j}$ với $1 \leq j \leq g$ lập thành một cơ sở đồng điều chính tắc của $X$.
:::

::: proof
*Các đường cong.* Với $R > 1$ gần $1$, các công thức $x = m_k + \frac{1}{2} r_k (w + w^{-1})$ và $y = \frac{1}{2} r_k (w - w^{-1}) \, s_k(x)$ xác định một ánh xạ chỉnh hình từ $1/R < |w| < R$ vào $X$, vì ảnh của $x$ là một elip mỏng quanh đoạn thẳng. Ánh xạ này là đơn ánh: $w$ và $w^{-1}$ có cùng $x$ và các giá trị $y$ đối nhau. Vậy nó song chỉnh hình lên một tập mở, và $c_k$ là ảnh của $w = e^{i \varphi}$. Khi thay $s_k$ bằng $- s_k$, ta được điểm ứng với góc $- \varphi$, nên $c_k$ chạy ngược lại và lớp của nó đổi dấu.

*Các giao điểm.* Nếu $|j - k| \geq 2$ thì các đoạn thẳng rời nhau và $c_j \cdot c_k = 0$. Các đường cong $c_k$ và $c_{k+1}$ chỉ gặp nhau tại điểm $(e_{k+1}, 0)$, nơi $y$ là một bản đồ. Tại đó $c_k$ đi qua khi $\varphi = 0$ với $dy/d\varphi = u$, và $c_{k+1}$ đi qua khi $\varphi = \pi$ với $dy/d\varphi = v$, trong đó
$$ u = i \, r_k \, s_k(e_{k+1}) , \qquad v = - i \, r_{k+1} \, s_{k+1}(e_{k+1}) . $$ {#eq:ajac-directions}
Gần điểm này, $x - e_{k+1} = y^2/h'(e_{k+1}) + \cdots$. Nếu $u/v$ là số thực thì $u^2/v^2 > 0$, và hai đoạn thẳng sẽ xuất phát từ $e_{k+1}$ theo cùng một hướng. Điều này bị loại trừ. Vậy hai đường cong cắt nhau, và $c_k \cdot c_{k+1} = \pm 1$ theo @lem:ajac-crossing. Dấu là $+$ đúng khi $\operatorname{Im}(\bar u v) > 0$. Chọn $s_1$ tùy ý, rồi chọn lần lượt dấu của $s_2, \dots, s_{2g}$.

*Bảng giao.* Các lớp $b_i$ và $b_j$ có $b_i \cdot b_j = 0$, và các lớp $a_i$ và $a_j$ cũng vậy, vì mọi chỉ số có cùng tính chẵn lẻ. Trong $a_j \cdot b_i$ chỉ có thể xuất hiện các số hạng $c_{2i - 1} \cdot c_{2i} = 1$ và $c_{2i + 1} \cdot c_{2i} = -1$. Khi $j < i$, không số hạng nào xuất hiện. Khi $j = i$, chỉ số hạng thứ nhất xuất hiện, và khi $j > i$, cả hai đều xuất hiện. Vậy $a_j \cdot b_i = \delta_{ij}$. Ma trận của $2g$ lớp này có định thức $1$, và chúng lập thành một cơ sở theo phần 2 của @prop:ajac-intersection.
:::

@fig:ajac-hyperelliptic-basis cho thấy các đường cong của $y^2 = x^5 - 1$ với $e_k = \zeta^{k - 1}$, khi đó bốn đoạn thẳng là các cạnh của một ngũ giác đều. Cơ sở là $a_1 = c_1$, $b_1 = c_2$, $a_2 = c_1 + c_3$ và $b_2 = c_4$. Nếu thay $a_2$ bằng $c_3$ thì cơ sở không còn chính tắc, vì $c_3 \cdot c_2 = -1$.

::: figure fig:ajac-hyperelliptic-basis {fig=g6-ajac-hyperelliptic-basis width=0.95}
Các đường cong $c_1, \dots, c_4$ trên $y^2 = x^5 - 1$. (a) Trong mặt phẳng $x$, mỗi $c_k$ nằm trên đoạn $[\zeta^{k-1}, \zeta^k]$. Các vòng được vẽ hơi tách khỏi các đoạn thẳng, liền nét trên một lá và nét đứt trên lá kia. (b) Gần điểm phân nhánh $(\zeta, 0)$, trong bản đồ $y$, các đường cong $c_1$ và $c_2$ cắt nhau một lần, và $c_1 \cdot c_2 = 1$.
:::

::: check chk:ajac-homology-basis
1. Cho $a, b$ là cơ sở chính tắc của xuyến vuông ở trên. Tìm $(2a + b) \cdot (a + b)$. Hai lớp này có lập thành một cơ sở không?
2. Trong @lem:ajac-crossing, tìm $c' \cdot c$ nếu $c'$ gặp $c$ hai lần, lần đầu từ trái sang phải và lần sau từ phải sang trái.
3. Khi $g = 3$, viết cơ sở chính tắc của @prop:ajac-hyperelliptic-basis qua $c_1, \dots, c_6$, và tính $a_3 \cdot b_2$.
:::

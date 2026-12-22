---
title: Bài tập
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/exercises.md
source_hash: "19c9ca06"
translator: agent
reviewed_by: ""
---

::: exercise exr:lgb-three-right-angles {level=1}
1. Tìm một tam giác trắc địa trên mặt cầu đơn vị có ba góc vuông, và kiểm tra @thm:lgb-girard cho nó.
2. Chứng minh rằng trên mặt cầu bán kính $r$ mọi tam giác trắc địa có ba góc vuông đều có diện tích $\pi r^2/2$, một phần tám mặt cầu.
3. Một tam giác trắc địa trong mặt phẳng, hoặc trên một mặt với $K \le 0$, có thể có ba góc vuông không?
:::

::: exercise exr:lgb-disc {level=1}
Kiểm tra @thm:lgb-gauss-bonnet trong mặt phẳng cho các miền đơn sau, với biên chạy ngược chiều kim đồng hồ.

1. Một hình vuông cạnh $c$.
2. Nửa đĩa $x^2 + y^2 \le r^2$, $y \ge 0$.
:::

::: exercise exr:lgb-cap-holonomy {level=1}
Trên mặt cầu bán kính $r$, cho $C_\rho$ là đường tròn gồm các điểm cách cực bắc một khoảng $\rho$ dọc theo mặt cầu, với $0 < \rho < \pi r$.

1. Dùng @thm:lgb-holonomy để tìm góc holonomy của $C_\rho$, chạy sao cho chỏm cầu quanh cực bắc nằm bên trái nó.
2. Tìm góc holonomy chia cho diện tích của chỏm cầu, và so sánh nó với @prop:lgb-small-loop.
3. Với $\rho$ nào thì góc holonomy là một bội của $2\pi$?
:::

::: exercise exr:lgb-spherical-area {level=2}
1. Các điểm $(1, 1, 1)/\sqrt3$, $(1, -1, -1)/\sqrt3$, $(-1, 1, -1)/\sqrt3$ và $(-1, -1, 1)/\sqrt3$ là các đỉnh của một tứ diện đều. Các đường tròn lớn qua từng cặp điểm cắt mặt cầu đơn vị thành bốn tam giác trắc địa bằng nhau. Dùng @thm:lgb-girard để tìm các góc của các tam giác này.
2. Kiểm tra kết quả của phần 1 bằng cách tìm góc tại một đỉnh từ các tiếp tuyến của hai cạnh, như trong chứng minh của @thm:lgb-girard.
3. Các đường tròn lớn qua các cặp đỉnh kề nhau của một hình lập phương cắt mặt cầu đơn vị thành sáu tứ giác trắc địa bằng nhau. Dùng @thm:lgb-angle-sum để tìm các góc của chúng, và kiểm tra kết quả tại một đỉnh của hình lập phương.
:::

::: exercise exr:lgb-pseudosphere-triangle {level=2}
Bài tập này kiểm tra các con số của @ex:lgb-pseudosphere-triangle, với $A = (0, 1.5)$, $B = (0, 4)$ và $C = (1.5, 2.5)$ trong nửa mặt phẳng.

1. Tìm tâm và bán kính của các nửa đường tròn qua $A$ và $C$ và qua $B$ và $C$ có tâm trên trục $u$.
2. Chứng minh rằng các góc của tam giác là $\arctan\frac{18}{25}$ tại $A$, $\arctan\frac85$ tại $B$, và góc giữa các bán kính của hai nửa đường tròn tại $C$. Tìm chúng theo độ.
3. Tìm diện tích $\iint dv\,du/v^2$ của tam giác ở dạng đóng, dùng $\int du/\sqrt{R^2 - (u - c)^2} = \arcsin\big((u - c)/R\big)$. Kiểm tra rằng nó bằng $\pi$ trừ tổng các góc.
:::

::: exercise exr:lgb-latitude-region {level=2}
Cho $-\pi/2 < v_0 < \pi/2$, và dùng bản đồ cùng các kết quả của @ex:lgb-latitude trên mặt cầu đơn vị với pháp tuyến hướng ra ngoài.

1. Chứng minh rằng vĩ tuyến $v = v_0$, chạy về hướng đông, là biên định hướng dương của chỏm cầu $z \ge \sin v_0$. Kiểm tra @thm:lgb-gauss-bonnet cho chỏm cầu.
2. Chạy vĩ tuyến về hướng tây. Chứng minh rằng độ cong trắc địa của nó là $-\tan v_0$, và kiểm tra @thm:lgb-gauss-bonnet cho chỏm cầu $z \le \sin v_0$.
3. Chỏm cầu $z \ge \sin v_0$ chứa cực bắc, điểm mà bản đồ bỏ sót. Nêu một bản đồ trong đó chỏm cầu là một miền đơn.
:::

::: exercise exr:lgb-paris {level=2}
Dùng mô hình của @sec:lgb-holonomy, với ngày thiên văn dài $23.93$ giờ.

1. Paris nằm ở vĩ độ $48.85^\circ$ bắc. Tìm góc mà mặt phẳng dao động của một con lắc Foucault ở Paris quay được trong một ngày thiên văn và trong một giờ, và thời gian cho một vòng trọn.
2. Một con lắc với sợi dây dài $L = 67$ m dao động với chu kỳ $2\pi\sqrt{L/g}$, trong đó $g = 9.81\ \mathrm{m/s^2}$. Tìm chu kỳ và góc quay của mặt phẳng trong một lần dao động ở Paris.
3. Tìm các vĩ độ mà tại đó mặt phẳng quay được $90^\circ$ trong một ngày thiên văn.
:::

::: exercise exr:lgb-angle-derivative {level=3}
Chứng minh @thm:lgb-angle-derivative không dùng bản đồ. Đặt $\mathbf{u} = \mathbf{N} \times \mathbf{v}$, sao cho $\mathbf{w} = \cos\varphi\,\mathbf{v} + \sin\varphi\,\mathbf{u}$ và $\mathbf{N} \times \mathbf{w} = \cos\varphi\,\mathbf{u} - \sin\varphi\,\mathbf{v}$. Tính $\mathbf{w}' \cdot (\mathbf{N} \times \mathbf{w})$, và dùng các hệ thức giữa $\mathbf{u}$, $\mathbf{v}$ và các đạo hàm của chúng.
:::

::: exercise exr:lgb-cylinder-geodesics {level=3}
Trên mặt trụ $\mathbf{x}(u, v) = (\cos u, \sin u, v)$, cho $\boldsymbol{\gamma}_1(t) = \mathbf{x}(0, t)$ và $\boldsymbol{\gamma}_2(t) = \mathbf{x}(t, ct)$ với $c > 0$.

1. Chứng minh rằng $\boldsymbol{\gamma}_1$ và $\boldsymbol{\gamma}_2$ là các đường trắc địa qua $\mathbf{x}(0, 0)$ gặp lại nhau tại $\mathbf{x}(0, 2\pi c)$, và tìm các góc giữa chúng tại hai điểm.
2. Giả sử hai cung giữa các điểm này bao một miền đơn. @thm:lgb-gauss-bonnet sẽ nói gì? Chứng minh rằng điều này sai.
3. Giải thích vì sao không có mâu thuẫn với @prop:lgb-no-digon.
:::

::: exercise exr:lgb-annulus {level=3}
1. Cho $-\pi/2 < v_1 < v_2 < \pi/2$, và cho $Z$ là đới $\sin v_1 \le z \le \sin v_2$ của mặt cầu đơn vị. Chạy đường tròn dưới của nó về hướng đông và đường tròn trên về hướng tây, sao cho $Z$ nằm bên trái cả hai. Chứng minh rằng
$$ \oint_{\partial Z} \kappa_g\,ds + \iint_Z K\,dA = 0 . $$
2. Cho $Z$ là một miền của một mặt mà hai cung cắt nó thành hai miền đơn $R_1$ và $R_2$, sao cho mỗi cung nối biên ngoài của $Z$ với biên trong. Áp dụng @thm:lgb-gauss-bonnet cho $R_1$ và $R_2$ rồi cộng lại. Chứng minh rằng tổng của $\oint \kappa_g\,ds$ trên cả hai đường cong biên của $Z$ và $\iint_Z K\,dA$ bằng $0$, nếu các đường cong biên trơn.
:::

::: exercise exr:lgb-holonomy-per-area {level=3}
Dùng mặt xuyến $\mathbf{x}(u, v) = ((2 + \cos v)\cos u, \ (2 + \cos v)\sin u, \ \sin v)$ và hình chữ nhật $Q = [u_0, u_1] \times [v_0, v_1]$ của bản đồ của nó, với $v_1 - v_0 < 2\pi$.

1. Tích phân @eq:lgb-parallel dọc theo bốn cạnh của biên của $Q$, và chứng minh rằng góc holonomy là $(u_1 - u_0)(\sin v_1 - \sin v_0)$, giá trị trong bảng của @sec:lgb-holonomy.
2. Chia cho diện tích ảnh của $Q$, và tìm giới hạn khi $u_1 \to u_0$ và $v_1 \to v_0$. So sánh nó với $K$.
3. Tìm một hình chữ nhật với $v_0 < v_1$ mà biên của nó có góc holonomy $0$, dù $K \ne 0$ tại hầu hết các điểm của nó.
:::

::: exercise exr:lgb-gauss1827 {level=4 source=gauss1827}
Trong Mục 20 của cuốn Disquisitiones năm 1827 [@gauss1827], Gauss nghiên cứu một tam giác tạo bởi các đường ngắn nhất trên một mặt cong. Ông chứng minh rằng phần vượt của tổng các góc so với hai góc vuông bằng độ cong toàn phần của tam giác. Độ cong toàn phần của một miền theo ông là diện tích ảnh của miền đó trên mặt cầu phụ qua ánh xạ Gauss, có kèm dấu.

1. Chứng minh rằng độ cong toàn phần của ông là $\iint K\,dA$, theo @thm:gcv-area-ratio.
2. Phát biểu định lý của ông bằng ngôn ngữ của @thm:lgb-angle-sum.
3. Trong các Mục 26 đến 29 Gauss so sánh một tam giác trắc địa nhỏ với tam giác phẳng có cùng các cạnh, như trong @thm:lgb-legendre. Trên mặt cầu bán kính $r$, chứng minh rằng số dư của một tam giác có các cạnh dài khoảng $\ell$ có cỡ $\ell^2/r^2$. Tìm số dư của một tam giác có ba cạnh dài $100$ km trên một mặt cầu bán kính $6371$ km.
:::

::: exercise exr:lgb-bonnet1848 {level=4 source=bonnet1848}
Trong công trình năm 1848 [@bonnet1848], Bonnet định nghĩa độ cong trắc địa của một đường cong trên một mặt. Lấy một phần của một mặt có hình học của một đĩa, được bao bởi một đường cong đóng không có góc. Bonnet chứng minh rằng tích phân của độ cong trắc địa dọc theo biên và độ cong toàn phần của phần đó cộng lại bằng $2\pi$.

1. Chứng minh rằng đây là @thm:lgb-gauss-bonnet cho một miền đơn có biên trơn.
2. Chứng minh rằng định lý cho một tam giác trắc địa (@thm:lgb-angle-sum) suy ra từ phát biểu của Bonnet. Hãy làm tròn các góc của tam giác bằng các cung tròn nhỏ trong một bản đồ, và cho các cung co lại về các góc.
3. Giải thích vì sao phát biểu của Bonnet cần điều kiện về hình học của phần mặt, bằng ví dụ một đới của mặt cầu từ @exr:lgb-annulus.
:::

::: exercise exr:lgb-foucault1851 {level=4 source=foucault1851}
Trong ghi chú năm 1851 [@foucault1851], Foucault mô tả một con lắc với một sợi dây dài và một quả cầu nặng. Ông lập luận rằng tại một cực mặt phẳng dao động đứng yên trong không gian trong khi Trái Đất quay bên dưới nó, nên nó quay so với mặt đất một vòng trong một ngày thiên văn. Tại một vĩ độ $v_0$ ông phát biểu rằng góc quay so với mặt đất bằng góc quay của Trái Đất nhân với sin của vĩ độ.

1. Chứng minh rằng phát biểu của ông tại một cực là @prop:lgb-foucault với $v_0 = \pi/2$.
2. Suy ra phát biểu của ông tại vĩ độ $v_0$ từ @prop:lgb-foucault.
3. Một lập luận khác tách vận tốc góc của Trái Đất thành một phần thẳng đứng và một phần nằm ngang tại vị trí của con lắc. Tìm phần thẳng đứng, và giải thích vì sao chỉ phần này làm mặt phẳng dao động quay so với mặt đất.
:::

::: exercise exr:lgb-torus-holonomy-compute {level=2 compute=true}
Dùng `Holonomy`, `Rectangle` và `Circle` của gói `examples/G3/holonomy` với mặt xuyến của @sec:lgb-holonomy.

1. Tìm góc holonomy của vĩ tuyến $v = v_0$ với $v_0 = 0.5$, $1$, $2$ và $3$. Viết vĩ tuyến thành một `Piece`, $t \mapsto (2\pi t, v_0)$. So sánh với $-2\pi\sin v_0$, và giải thích giá trị bằng phép tính của @exr:lgb-holonomy-per-area cho hình chữ nhật $[0, 2\pi] \times [v_0, \pi]$.
2. Tìm góc holonomy của kinh tuyến $u = 0$ và của các xích đạo ngoài và trong $v = 0$ và $v = \pi$.
3. Với các đường tròn bán kính $\rho = 0.4$, $0.2$, $0.1$ quanh $(0, 0.6)$ trong mặt phẳng $(u, v)$, tìm góc holonomy chia cho diện tích của ảnh, và sai số so với $K = \cos 0.6/(2 + \cos 0.6)$.
:::

::: exercise exr:lgb-lean {level=2 lean=true}
Trong mặt phẳng, các góc ngoài của một tam giác cộng lại bằng $2\pi$, chính là @eq:lgb-turning cho một tam giác. Hoàn thành chứng minh. Bổ đề `EuclideanGeometry.angle_add_angle_add_angle_eq_pi` có ích.

```lean
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) (hAB : A ≠ B) (hBC : B ≠ C) (hCA : C ≠ A) :
    (Real.pi - ∠ C A B) + (Real.pi - ∠ A B C) + (Real.pi - ∠ B C A) = 2 * Real.pi := by
  sorry
```
:::

::: lean exr:lgb-lean
:::

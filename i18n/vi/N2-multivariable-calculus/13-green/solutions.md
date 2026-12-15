---
title: Lời giải
source: content/N2-multivariable-calculus/13-green/solutions.md
source_hash: "3c95408e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:green-rectangle
1. $\operatorname{curl} \mathbf{F} = 2x - x = x$, nên tích phân bằng $\int_0^3 \int_0^1 x \, dx \, dy = 3 \cdot \tfrac{1}{2} = \tfrac{3}{2}$.
2. Từ $(-1, 0)$ đến $(1, 0)$, từ $(1, 0)$ đến $(1, 2)$, từ $(1, 2)$ đến $(-1, 2)$, và từ $(-1, 2)$ đến $(-1, 0)$.
:::

::: answer chk:green-elementary
1. Là một miền trên trục $x$: $-2 \le x \le 2$ và $-\sqrt{4 - x^2} \le y \le \sqrt{4 - x^2}$. Là một miền trên trục $y$: $-2 \le y \le 2$ và $-\sqrt{4 - y^2} \le x \le \sqrt{4 - y^2}$.
2. $\operatorname{curl} \mathbf{F} = -3x^2 - 3y^2$. Trong tọa độ cực, tích phân kép bằng $\int_0^{2\pi} \int_0^1 (-3r^2) \, r \, dr \, d\theta = -\tfrac{3}{4} \cdot 2\pi = -\tfrac{3\pi}{2}$.
:::

::: answer chk:green-pieces
1. Các hình chữ nhật $[-2, 2] \times [1, 2]$, $[-2, 2] \times [-2, -1]$, $[-2, -1] \times [-1, 1]$ và $[1, 2] \times [-1, 1]$. Hình vuông ngoài chạy ngược chiều kim đồng hồ và hình vuông trong chạy theo chiều kim đồng hồ.
2. Trường thuộc lớp $C^1$ trên một tập mở chứa hình vành khăn $1 \le \lVert \mathbf{x} \rVert \le 5$, và hình vành khăn này cắt được thành bốn phần tư sơ cấp như trong @sec:green-pieces. Theo @prop:green-pieces, $\int_{C_5} \mathbf{F} \cdot d\mathbf{r} - \int_{C_1} \mathbf{F} \cdot d\mathbf{r} = \iint 0 \, dA = 0$.
:::

::: answer chk:green-general
1. Gốc tọa độ nằm ngoài hình vuông thứ nhất, nên tích phân bằng 0. Gốc tọa độ nằm trong $[-1, 1]^2$, nên tích phân bằng $2\pi$ theo @prop:green-angle-field.
2. Gốc tọa độ nằm trong elip. Khi chạy ngược chiều kim đồng hồ tích phân bằng $2\pi$, nên khi chạy theo chiều kim đồng hồ nó bằng $-2\pi$.
:::

::: answer chk:green-area
1. Các số hạng là $1 \cdot 2 - 4 \cdot 1 = -2$, $4 \cdot 5 - 2 \cdot 2 = 16$ và $2 \cdot 1 - 1 \cdot 5 = -3$. Tổng của chúng là 11, nên diện tích bằng $11/2$.
2. Tại $t = 0$ đường cong ở điểm $(1, 0)$ và đi lên, nên nó chạy ngược chiều kim đồng hồ. Với $\int x \, dy$ và $dy = 2\cos 2t \, dt$, diện tích bằng $\int_{-\pi/2}^{\pi/2} 2 \cos t \cos 2t \, dt = \int_{-\pi/2}^{\pi/2} (\cos 3t + \cos t) \, dt = -\tfrac{2}{3} + 2 = \tfrac{4}{3}$.
:::

::: answer chk:green-flux
1. $\operatorname{div} \mathbf{F} = 2x + x = 3x$ và $\operatorname{curl} \mathbf{F} = y - (-1) = y + 1$.
2. $\operatorname{div} \mathbf{F} = 3x^2 + 3y^2$, và $\int_0^1 \int_0^1 (3x^2 + 3y^2) \, dx \, dy = 1 + 1 = 2$.
:::

## Bài tập

::: solution exr:green-verify-rectangle
Trên cạnh dưới $y = 0$, nên $P = 0$ và $dy = 0$, và cạnh này cho 0. Cạnh phải là $(1, t)$ với $0 \le t \le 2$ và cho $\int_0^2 t^2 \, dt = 8/3$. Cạnh trên chạy từ $(1, 2)$ đến $(0, 2)$, và $P(x, 2) = 2x^2$, nên nó cho $\int_1^0 2x^2 \, dx = -2/3$. Trên cạnh trái $x = 0$, nên $Q = 0$ và $dx = 0$. Tích phân đường bằng $8/3 - 2/3 = 2$.

Rot vô hướng là $y^2 - x^2$, và $\int_0^1 \int_0^2 (y^2 - x^2) \, dy \, dx = \int_0^1 (8/3 - 2x^2) \, dx = 8/3 - 2/3 = 2$.
:::

::: solution exr:green-compute
1. $\operatorname{curl} = 2 - 1 = 1$, nên tích phân bằng diện tích $1/2$ của tam giác.
2. $\operatorname{curl} = 7 - 3 = 4$, nên tích phân bằng $4 \cdot 4\pi = 16\pi$. Các số hạng $e^{\sin x}$ và $\sqrt{y^4 + 1}$ không ảnh hưởng gì đến kết quả.
3. $\operatorname{curl} = 2x - x = x$, và $\int_0^2 \int_0^2 x \, dx \, dy = 2 \cdot 2 = 4$.
:::

::: solution exr:green-curl-div
1. $\operatorname{curl} \mathbf{F} = 1 - (-1) = 2$ và $\operatorname{div} \mathbf{F} = 1 + 1 = 2$.
2. $\operatorname{curl} \mathbf{F} = -e^x \sin y - (-e^x \sin y) = 0$ và $\operatorname{div} \mathbf{F} = e^x \cos y - e^x \cos y = 0$.
3. $\nabla f = (2xy, \ x^2 - y^2)$. Khi đó $\operatorname{curl} \mathbf{F} = 2x - 2x = 0$, như với mọi trường gradient, và $\operatorname{div} \mathbf{F} = 2y - 2y = 0$.
:::

::: solution exr:green-orientation
1. Biên của hình vuông chạy ngược chiều kim đồng hồ, và đường tròn đơn vị chạy theo chiều kim đồng hồ.
2. Đường tròn bán kính 4 chạy ngược chiều kim đồng hồ, và hai đường tròn nhỏ chạy theo chiều kim đồng hồ.
3. Một đường cong đóng: đoạn thẳng từ $(-1, 0)$ đến $(1, 0)$, rồi nửa trên của đường tròn đơn vị từ $(1, 0)$ đến $(-1, 0)$.
:::

::: solution exr:green-cycloid-area
1. Với $x = 3\cos t$ và $dy = 2\cos t \, dt$ ta được $\int_0^{2\pi} 6\cos^2 t \, dt = 6\pi$. Với $y = 2\sin t$ và $dx = -3\sin t \, dt$ ta được $-\int_0^{2\pi} (-6\sin^2 t) \, dt = 6\pi$.
2. Biên định hướng dương chạy dọc theo trục $x$ từ $(0, 0)$ đến $(2\pi, 0)$, rồi quay lại dọc theo vòm, từ $t = 2\pi$ đến $t = 0$. Ta dùng $-\int y \, dx$. Trên trục thì $y = 0$, nên phần này cho 0. Trên vòm $dx = (1 - \cos t) \, dt$, và vòm được chạy theo chiều ngược lại, nên
$$ \operatorname{area} = -\int_{2\pi}^{0} (1 - \cos t)^2 \, dt = \int_0^{2\pi} \big( 1 - 2\cos t + \cos^2 t \big) \, dt = 2\pi + \pi = 3\pi . $$
:::

::: solution exr:green-astroid
Ta có $dx = -3\cos^2 t \sin t \, dt$ và $dy = 3\sin^2 t \cos t \, dt$, nên
$$ x \, dy - y \, dx = 3\cos^4 t \sin^2 t + 3\sin^4 t \cos^2 t = 3\sin^2 t \cos^2 t = \tfrac{3}{4} \sin^2 2t $$
nhân với $dt$. Theo @eq:green-area, diện tích bằng $\tfrac{1}{2} \int_0^{2\pi} \tfrac{3}{4} \sin^2 2t \, dt = \tfrac{3}{8} \pi$.
:::

::: solution exr:green-shoelace-practice
1. Các số hạng là $1 \cdot 1 - 5 \cdot 0 = 1$, $5 \cdot 4 - 4 \cdot 1 = 16$, $4 \cdot 3 - 0 \cdot 4 = 12$ và $0 \cdot 0 - 1 \cdot 3 = -3$. Tổng của chúng là 26, nên diện tích bằng 13.
2. Đường chéo từ $(1, 0)$ đến $(4, 4)$ cắt tứ giác thành hai tam giác. Tam giác thứ nhất có các vectơ cạnh $(4, 1)$ và $(3, 4)$ xuất phát từ $(1, 0)$, với định thức $16 - 3 = 13$. Tam giác thứ hai có các vectơ cạnh $(3, 4)$ và $(-1, 3)$, với định thức $9 + 4 = 13$. Mỗi tam giác có diện tích $13/2$, nên tổng diện tích bằng 13.
3. Các số hạng là $4$, $-16$, $15$ và $-3$, có tổng bằng 0. Đa giác là một hình nơ, có hai cạnh từ $(1, 0)$ đến $(4, 4)$ và từ $(5, 1)$ đến $(0, 3)$ cắt nhau tại $(2.5, 2)$. Hai vòng của nó là hai tam giác, mỗi tam giác có diện tích $3.25$. Một vòng chạy ngược chiều kim đồng hồ và vòng kia chạy theo chiều kim đồng hồ, nên công thức cho $3.25 - 3.25 = 0$.
:::

::: solution exr:green-flux-practice
1. Trên đường tròn $\mathbf{F} = (\cos^3 t, \sin^3 t)$ và $ds = dt$, nên thông lượng bằng $\int_0^{2\pi} (\cos^4 t + \sin^4 t) \, dt = \tfrac{3\pi}{4} + \tfrac{3\pi}{4} = \tfrac{3\pi}{2}$.
2. $\operatorname{div} \mathbf{F} = 3x^2 + 3y^2$, và $\int_0^{2\pi} \int_0^1 3r^2 \cdot r \, dr \, d\theta = 2\pi \cdot \tfrac{3}{4} = \tfrac{3\pi}{2}$.
:::

::: solution exr:green-annulus-zero
1. $\operatorname{curl} \mathbf{F} = 0 - \partial_y \ln(x^2 + y^2) = -2y/(x^2 + y^2)$. Hàm này lẻ theo $y$, và hình vành khăn đối xứng qua phép biến đổi $(x, y) \mapsto (x, -y)$, nên tích phân kép bằng 0.
2. Trên đường tròn $(r\cos t, r\sin t)$ trường bằng $(\ln r^2, 0)$, một hằng, và $dx = -r\sin t \, dt$. Vậy tích phân đường bằng $-r \ln r^2 \int_0^{2\pi} \sin t \, dt = 0$ với mỗi $r$. Vế trái của @eq:green-annulus là $0 - 0$, khớp với kết quả trên.
:::

::: solution exr:green-shoelace-compute
1. Chương trình cho các diện tích $5.6568542495$, $6.1229349178$, $6.2428903045$ và $6.2730969811$ với $m = 8, 16, 32, 64$, với các sai số $6.3 \cdot 10^{-1}$, $1.6 \cdot 10^{-1}$, $4.0 \cdot 10^{-2}$ và $1.0 \cdot 10^{-2}$.
2. Ánh xạ $(x, y) \mapsto (2x, y)$ biến $m$-giác đều nội tiếp đường tròn đơn vị thành đa giác này và nhân đôi mọi diện tích. Vậy diện tích bằng $2 \cdot \tfrac{m}{2}\sin(2\pi/m) = m \sin(2\pi/m)$. Theo chuỗi Taylor của hàm sin, $m\sin(2\pi/m) = 2\pi - \tfrac{4\pi^3}{3m^2} + \dots$, nên sai số xấp xỉ $4\pi^3/(3m^2)$, và nó giảm khoảng 4 lần khi $m$ tăng gấp đôi.
:::

::: solution exr:green-angle-field
1. Phép quay một phần tư vòng biến hình vuông thành chính nó, biến mỗi cạnh thành cạnh kế tiếp, và biến $\mathbf{A}$ thành chính nó. Vậy bốn cạnh cho cùng một tích phân. Cạnh phải là $(1, t)$ với $-1 \le t \le 1$, trên đó $\mathbf{A} \cdot d\mathbf{r} = \tfrac{1}{1 + t^2} \, dt$. Cạnh này cho $\int_{-1}^{1} \tfrac{dt}{1 + t^2} = 2\arctan 1 = \tfrac{\pi}{2}$. Tổng bằng $4 \cdot \tfrac{\pi}{2} = 2\pi$.
2. Định lý Green cần một trường thuộc lớp $C^1$ trên một tập mở chứa toàn bộ hình vuông. Trường $\mathbf{A}$ không xác định tại gốc tọa độ, mà điểm này nằm trong hình vuông, nên định lý không áp dụng được.
3. Hình vuông $[1, 2] \times [-1, 1]$ không chứa gốc tọa độ, và $\mathbf{A}$ thuộc lớp $C^1$ trên nửa mặt phẳng mở $x > 0$ chứa hình vuông đó. Theo định lý Green, tích phân bằng $\iint 0 \, dA = 0$.
:::

::: hint exr:green-curl-limit
Theo định lý Green, tích phân đường bằng $\iint_{R_h} \operatorname{curl} \mathbf{F} \, dA$, và $\operatorname{curl} \mathbf{F}(\mathbf{p}) = \tfrac{1}{h^2} \iint_{R_h} \operatorname{curl} \mathbf{F}(\mathbf{p}) \, dA$. Trừ hai đẳng thức này, rồi chặn hàm dưới dấu tích phân của hiệu. Với giới hạn, hãy dùng tính liên tục của $\operatorname{curl} \mathbf{F}$ tại $\mathbf{p}$ và sự kiện mỗi điểm của $R_h$ cách $\mathbf{p}$ không quá $h/\sqrt{2}$.
:::

::: hint exr:green-identities
1. Theo quy tắc tích, $\operatorname{div}(u \nabla v) = \nabla u \cdot \nabla v + u \, \Delta v$, và $(u \nabla v) \cdot \mathbf{n} = u \, \partial v / \partial n$.
2. Viết lại công thức thứ nhất với $u$ và $v$ đổi chỗ cho nhau, rồi trừ.
3. Lấy $v = u$ trong công thức thứ nhất. Ta được $\iint_D \lVert \nabla u \rVert^2 \, dA = 0$. Một hàm liên tục không âm có tích phân bằng 0 thì bằng 0, nên $\nabla u = \mathbf{0}$ trên phần trong của $D$. Khi đó $u$ là hằng trên phần trong, vốn là tập liên thông đường, và điều kiện $u = 0$ trên biên cho thấy hằng số đó bằng 0.
:::

::: hint exr:green-zero-curl
1. Hai đường đi hợp lại thành biên của hình chữ nhật có các đỉnh $(0, 0)$ và $(x, y)$, sai khác về chiều. Áp dụng @thm:green-rectangle; một hình chữ nhật với $x < 0$ hoặc $y < 0$ được xử lý tương tự.
2. Với đường đi thứ nhất, $f(x, y) = \int_0^x P(t, 0) \, dt + \int_0^y Q(x, t) \, dt$, và với đường đi thứ hai $f(x, y) = \int_0^y Q(0, t) \, dt + \int_0^x P(t, y) \, dt$. Lấy đạo hàm dạng thứ hai theo $x$ và dạng thứ nhất theo $y$ bằng định lý cơ bản của giải tích.
3. Với trường góc, một hình chữ nhật có các đỉnh $(0, 0)$ và $(x, y)$ chứa gốc tọa độ, nơi trường không xác định. Nếu bắt đầu tại một điểm khác, chẳng hạn $(1, 0)$, hình chữ nhật vẫn có thể chứa gốc tọa độ.
:::

::: hint exr:green-planimeter
1. Một đa giác với 2000 bước trên mỗi cạnh cho $L$ nhân quãng lăn cách 1 không quá $10^{-6}$.
2. Kết quả không đổi miễn là hình vuông nằm trong dải $|y| < L$, vì định lý Green cho $\operatorname{area}/L$ với mọi miền nằm trong dải đó.
3. Mỗi vòng cộng thêm một tích phân đường, và vòng theo chiều kim đồng hồ cho số đối của một vòng ngược chiều kim đồng hồ. Dụng cụ chỉ $2 - 1 = 1$ lần diện tích.
:::

::: hint exr:green-rectangle-lean
Định lý cho $\int \int (\partial_x f + \partial_y g)$ dưới dạng bốn tích phân trên các cạnh $\int g(x, b_2) - \int g(x, a_2) + \int f(b_1, y) - \int f(a_1, y)$. Với $f = Q$ và $g = -P$, hàm dưới dấu tích phân là $Q_x - P_y$, và các số hạng cạnh là bốn cạnh của @thm:green-rectangle ở dạng dùng trong chứng minh của nó. Về các giả thiết, lấy `f' x` và `g' x` là `fderiv ℝ Q x` và `-fderiv ℝ P x`. Các hàm liên tục vì chúng khả vi. Hàm dưới dấu tích phân liên tục trên hình chữ nhật compact, nên nó khả tích trên đó.
:::

::: hint exr:green-pick
Lấy một tam giác lưới $T$ không có điểm lưới nào ngoài các đỉnh của nó. Trước hết chứng minh rằng hình bình hành dựng trên hai cạnh của nó lát kín mặt phẳng bằng các phép tịnh tiến lưới, nên diện tích của nó bằng 1, tức là diện tích của một ô lưới. Khi đó $\operatorname{area}(T) = 1/2$, khớp với $I = 0$ và $B = 3$.

Tiếp theo, chứng minh rằng vế phải $I + B/2 - 1$ có tính cộng tính: nếu một đa giác lưới được cắt thành hai đa giác lưới dọc theo một đường gồm các đoạn thẳng lưới, thì các giá trị của $I + B/2 - 1$ cộng lại với nhau. Hãy đếm xem các điểm trên đường cắt chuyển từ điểm biên thành điểm trong như thế nào. Cuối cùng, cắt mỗi đa giác lưới thành các tam giác lưới, và mỗi tam giác lưới thành các tam giác không có điểm lưới nào khác.
:::

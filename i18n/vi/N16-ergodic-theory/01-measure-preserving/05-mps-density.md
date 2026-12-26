---
title: "Mật độ"
source: content/N16-ergodic-theory/01-measure-preserving/05-mps-density.md
source_hash: "7ba850c7"
translator: agent
reviewed_by: ""
---

Hầu hết các ánh xạ của một khoảng không bảo toàn độ đo Lebesgue. Ánh xạ logistic $4x(1 - x)$ đưa nhiều điểm tới gần $0$ và $1$ hơn là tới phần giữa. Ta có thể tìm một mật độ $\rho$ sao cho ánh xạ bảo toàn độ đo $\rho \, dm$ không? Hãy đi theo khối lượng: khối lượng ở gần $y$ sau một bước đến từ các nghịch ảnh của $y$.

Cho $I \subseteq \mathbb{R}$ là một khoảng mở, bị chặn hoặc không. Trong mục này $T : I \to I$ là một ánh xạ đo được đơn điệu và trơn từng mảnh. Điều này nghĩa là có một họ đếm được các khoảng mở rời nhau $I_1, I_2, \dots$ lấp đầy $I$ sai khác một tập không, và trên mỗi $I_j$ ánh xạ $T$ thuộc lớp $C^1$ và $T' \ne 0$. Các giá trị của $T$ trên tập không đó không đóng vai trò gì. Nếu ở đó một công thức cho một giá trị ngoài $I$, ta đổi giá trị này thành một điểm bất kỳ của $I$.

::: definition def:mps-transfer (Toán tử chuyển)
**Toán tử chuyển** $\mathcal{L}$ của $T$ đưa một hàm đo được $g : I \to [0, \infty]$, hoặc một hàm khả tích $g$, tới
$$ \mathcal{L} g(y) = \sum_{Tx = y} \frac{g(x)}{\lvert T'(x) \rvert} , $$ {#eq:mps-transfer}
trong đó $x$ chạy qua các nghịch ảnh của $y$ trong $\bigcup_j I_j$.
:::

N6 viết $\mathcal{L}$ cho σ-đại số các tập đo được Lebesgue. Trong N16 ký hiệu này luôn là toán tử chuyển.

Ánh xạ kéo giãn một khoảng ngắn tại $x$ theo hệ số $\lvert T'(x) \rvert$, nên mật độ của khoảng đó bị chia cho số này.

::: proposition prop:mps-transfer (Toán tử chuyển và mật độ bất biến)
Cho $f, g, \rho$ là các hàm đo được trên $I$ nhận giá trị trong $[0, \infty)$.

1. Ta có $\int (f \circ T) \, g \, dm = \int f \, \mathcal{L} g \, dm$. Vậy $\mathcal{L} g$ là mật độ của ảnh qua $T$ của độ đo $g \, dm$. Với một hàm khả tích $g$ có dấu bất kỳ, $\lVert \mathcal{L} g \rVert_1 \le \lVert g \rVert_1$.
2. Ánh xạ $T$ bảo toàn độ đo $\rho \, dm$ khi và chỉ khi $\mathcal{L} \rho = \rho$ hầu khắp nơi.
:::

::: proof
1. Ánh xạ $T : I_j \to T(I_j)$ là một vi phôi lớp $C^1$ giữa hai khoảng mở. Theo @thm:cvar-change-of-variables với $y = Tx$,
$$ \int_{I_j} f(Tx) \, g(x) \, dx = \int_{T(I_j)} f(y) \, \frac{g(x_j(y))}{\lvert T'(x_j(y)) \rvert} \, dy , $$
trong đó $x_j(y)$ là nghịch ảnh của $y$ trong $I_j$. Hãy cộng các phương trình này lại. Mọi số hạng đều $\ge 0$, nên theo @thm:mct-monotone tổng và tích phân ở vế phải đổi chỗ được cho nhau. Đây là công thức cần chứng minh. Với $f = 1_E$ nó nói rằng $\int_{T^{-1}E} g \, dm = \int_E \mathcal{L} g \, dm$. Nếu $g$ khả tích, thì $\int \mathcal{L} \lvert g \rvert \, dm = \int \lvert g \rvert \, dm$ hữu hạn. Vậy tổng trong @eq:mps-transfer hội tụ tuyệt đối với hầu mọi $y$, và $\lvert \mathcal{L} g \rvert \le \mathcal{L} \lvert g \rvert$.
2. Theo phần 1, $T$ bảo toàn $\rho \, dm$ khi và chỉ khi $\int_E \mathcal{L} \rho \, dm = \int_E \rho \, dm$ với mọi tập Borel $E \subseteq I$. Điều này đúng nếu $\mathcal{L} \rho = \rho$ hầu khắp nơi. Ngược lại, giả sử nó đúng với mọi $E$, và lấy $E = \{ y : \mathcal{L}\rho(y) > \rho(y), \ \rho(y) \le n, \ \lvert y \rvert \le n \}$. Vế phải hữu hạn, nên $\int_E (\mathcal{L} \rho - \rho) \, dm = 0$, và $E$ là một tập không. Điều tương tự cũng đúng nếu thay $>$ bởi $<$. Hãy cho $n$ tăng.
:::

Trong phần 2 độ đo $\rho \, dm$ có thể vô hạn. Nếu $\int \rho \, dm = 1$, ta được một hệ.

::: example ex:mps-logistic (Ánh xạ logistic, theo hai cách)
Đặt $Tx = 4x(1 - x)$ trên $(0, 1)$ và cho $0 < y < 1$. Các nghịch ảnh của $y$ là $x = \frac12 (1 \pm \sqrt{1 - y})$, và tại cả hai ta có $\lvert T'(x) \rvert = 4 \lvert 1 - 2x \rvert = 4 \sqrt{1 - y}$ và $x(1 - x) = \frac{y}{4}$. Đặt $\rho(x) = \frac{1}{\pi \sqrt{x(1 - x)}}$. Khi đó $\rho(x) = \frac{2}{\pi \sqrt{y}}$ tại cả hai nghịch ảnh. Vậy $\mathcal{L}\rho(y) = 2 \cdot \frac{2}{\pi \sqrt y} \cdot \frac{1}{4 \sqrt{1 - y}} = \rho(y)$.

Cách thứ hai giải thích công thức. [[tent-map|Ánh xạ lều]] $x \mapsto 1 - \lvert 1 - 2x \rvert$ bảo toàn $m$, vì nghịch ảnh của mỗi khoảng gồm hai khoảng có độ dài bằng một nửa. Theo @prop:orb-tent-logistic hàm $\psi(x) = \sin^2(\pi x / 2)$ thỏa mãn $\psi \circ \text{lều} = T \circ \psi$. Vậy $T$ bảo toàn $\psi_* m$. Mật độ của $\psi_* m$ là đạo hàm của $\psi^{-1}(t) = \frac{2}{\pi} \arcsin \sqrt t$, và đạo hàm này là $\rho(t)$. Xem thêm @prop:erg-logistic-density.
:::

::: example ex:mps-gauss (Phép biến đổi Gauss)
Đặt $Gx = \frac1x - \lfloor \frac1x \rfloor$ trên $(0, 1)$, với $Gx = 0$ được thay bởi một giá trị khác bất kỳ. Nhánh trên $(\frac{1}{n+1}, \frac1n)$ cho nghịch ảnh $x = \frac{1}{n + y}$ của $y$ với $n = 1, 2, \dots$, và $\lvert G'(x) \rvert = x^{-2} = (n + y)^2$. Lấy $\rho(x) = \frac{1}{\log 2} \cdot \frac{1}{1 + x}$. Khi đó
$$ \mathcal{L} \rho(y) = \frac{1}{\log 2} \sum_{n \ge 1} \frac{1}{(n + y)^2} \cdot \frac{n + y}{n + y + 1} = \frac{1}{\log 2} \sum_{n \ge 1} \left( \frac{1}{n + y} - \frac{1}{n + y + 1} \right) = \frac{1}{\log 2} \cdot \frac{1}{1 + y} . $$
Vậy $\rho$ bất biến, và $\int_0^1 \rho \, dm = 1$. Chương 6 dùng mật độ này để đếm các chữ số của liên phân số.
:::

::: example ex:mps-golden (Ánh xạ vàng)
Đặt $\varphi = \frac{1 + \sqrt 5}{2}$, nên $\varphi^2 = \varphi + 1$ và $\frac{1}{\varphi} = \varphi - 1$. Ánh xạ $Tx = \varphi x \bmod 1$ biến $(0, \frac1\varphi)$ lên $(0, 1)$, và biến $(\frac1\varphi, 1)$ lên $(0, \frac1\varphi)$. Ta tìm một mật độ có giá trị $a$ trên khoảng thứ nhất và $b$ trên khoảng thứ hai. Một điểm $y < \frac1\varphi$ có một nghịch ảnh trong mỗi khoảng, còn một điểm $y > \frac1\varphi$ có một nghịch ảnh, trong khoảng thứ nhất. Vậy $\mathcal{L}\rho = \rho$ nói rằng $\frac{a + b}{\varphi} = a$ và $\frac{a}{\varphi} = b$. Cả hai phương trình đều nói rằng $a = \varphi b$. Khối lượng toàn phần $\frac{a}{\varphi} + b \left( 1 - \frac1\varphi \right) = b \left( 1 + \frac{1}{\varphi^2} \right)$ bằng $1$. Điều này cho
$$ a = \frac{5 + 3 \sqrt 5}{10} = 1.1708\ldots , \qquad b = \frac{5 + \sqrt 5}{10} = 0.7236\ldots . $$ {#eq:mps-golden}
Khoảng thứ nhất có độ đo $\frac{a}{\varphi} = b = 0.7236\ldots$. Độ dài của nó chỉ là $\frac1\varphi = 0.6180\ldots$.
:::

@fig:mps-densities cho thấy rằng biểu đồ tần suất của một quỹ đạo đi theo mật độ bất biến. Với một hệ ergodic, Chương 3 chứng minh điều này cho hầu mọi quỹ đạo. Chương đó áp dụng điều này cho ánh xạ logistic, và Chương 6 cho thấy phép biến đổi Gauss là ergodic. Ánh xạ vàng là ergodic theo một định lý của Rényi [@renyi1957], mà ta không chứng minh ở đây. Ánh xạ Boole $Tx = x - \frac1x$ trên đường thẳng bảo toàn độ đo Lebesgue $m$, vì $\mathcal{L} 1 = 1$ (@exr:mps-boole).

::: figure fig:mps-densities {fig=n16-mps-densities width=1.0}
Ba mật độ bất biến (các đường cong) và biểu đồ tần suất của một quỹ đạo gồm $2 \cdot 10^5$ điểm cho mỗi ánh xạ. Trái: ánh xạ logistic. Giữa: phép biến đổi Gauss. Phải: ánh xạ vàng.
:::

::: check chk:mps-density
1. Tìm $\mathcal{L}1$ với ánh xạ nhân đôi và với $x \mapsto x^2$ trên $(0, 1)$.
2. Chứng minh rằng $\mathcal{L}\big( (f \circ T) \, g \big) = f \, \mathcal{L}g$.
3. Phương trình $\mathcal{L}\rho = \rho$ có nghiệm $\rho = 0$ với mọi ánh xạ. Điều này nói lên điều gì?
:::

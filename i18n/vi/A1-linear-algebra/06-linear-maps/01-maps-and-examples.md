---
title: Ánh xạ tuyến tính
source: content/A1-linear-algebra/06-linear-maps/01-maps-and-examples.md
source_hash: "101955f2"
translator: agent
reviewed_by: ""
---

Ma trận $A$ biến mỗi vectơ $\mathbf{x}$ thành vectơ $A\mathbf{x}$, và theo @prop:mulvec-linear, nó bảo toàn tổng và bội. Trong @rem:every-linear-map ta đã thấy điều ngược lại: mỗi ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ bảo toàn tổng và bội đều đến từ một ma trận. Chương 4 đã đưa vào nhiều không gian vectơ khác, chẳng hạn không gian đa thức, không gian ma trận và không gian hàm. Các ánh xạ giữa những không gian ấy mà bảo toàn tổng và bội là đối tượng của chương này.

::: definition def:linear-map (Ánh xạ tuyến tính)
Cho $V$ và $W$ là các không gian vectơ. Ánh xạ $T$ từ $V$ vào $W$ là một **ánh xạ tuyến tính** nếu
$$ T(\mathbf{u} + \mathbf{v}) = T\mathbf{u} + T\mathbf{v} \qquad \text{và} \qquad T(c\mathbf{v}) = c\,T\mathbf{v} $$
với mọi vectơ $\mathbf{u}$, $\mathbf{v}$ thuộc $V$ và mọi số $c$.
:::

Ta viết $T \colon V \to W$. Không gian $V$ là [tập nguồn]{.idx} của $T$ và $W$ là [tập đích]{.idx} của nó. Ta viết $T\mathbf{v}$ hoặc $T(\mathbf{v})$ cho giá trị của $T$ tại $\mathbf{v}$, và gọi nó là ảnh của $\mathbf{v}$ qua $T$. Một ánh xạ tuyến tính từ không gian $V$ vào chính nó là một [toán tử tuyến tính]{.idx} trên $V$, gọi tắt là toán tử. Một số sách dùng từ phép biến đổi tuyến tính thay cho ánh xạ tuyến tính. Hai tên gọi này chỉ cùng một khái niệm.

Hai quy tắc nói rằng ta tổ hợp trước rồi tác động $T$, hay tác động $T$ trước rồi tổ hợp, thì kết quả như nhau. Từ chúng suy ra thêm ba quy tắc nữa.

::: proposition prop:linear-map-rules (Các quy tắc của ánh xạ tuyến tính)
Cho $T \colon V \to W$ là ánh xạ tuyến tính. Khi đó $T\mathbf{0} = \mathbf{0}$ và $T(-\mathbf{v}) = -T\mathbf{v}$ với mọi $\mathbf{v}$ thuộc $V$. Với các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_n$ của $V$ và các số $c_1, \dots, c_n$,
$$ T(c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n) = c_1\,T\mathbf{v}_1 + \dots + c_n\,T\mathbf{v}_n . $$ {#eq:linear-combination-map}
:::

::: proof
Theo @prop:scalar-rules, $\mathbf{0} = 0\mathbf{0}$ trong $V$, nên $T\mathbf{0} = T(0\mathbf{0}) = 0\,T\mathbf{0} = \mathbf{0}$, lại theo @prop:scalar-rules trong $W$. Tương tự, $-\mathbf{v} = (-1)\mathbf{v}$, nên $T(-\mathbf{v}) = (-1)T\mathbf{v} = -T\mathbf{v}$. Để chứng minh @eq:linear-combination-map, ta quy nạp theo $n$. Với $n = 1$, đó chính là quy tắc thứ hai của tính tuyến tính. Với $n > 1$, quy tắc thứ nhất tách số hạng cuối ra: $T(\sum_{i<n} c_i\mathbf{v}_i + c_n\mathbf{v}_n) = T(\sum_{i<n} c_i\mathbf{v}_i) + T(c_n\mathbf{v}_n)$. Giả thiết quy nạp biến phần thứ nhất thành $\sum_{i<n} c_i\,T\mathbf{v}_i$, còn quy tắc thứ hai biến phần thứ hai thành $c_n\,T\mathbf{v}_n$.
:::

::: lean prop:linear-map-rules
:::

Vậy ánh xạ tuyến tính biến mỗi tổ hợp tuyến tính thành tổ hợp cùng hệ số của các ảnh. Cả chương sẽ dùng tính chất này. Phép thử $T\mathbf{0} = \mathbf{0}$ cũng là một cách nhanh để thấy một ánh xạ không tuyến tính.

## Ví dụ

Ánh xạ tuyến tính có mặt khắp nơi trong toán học. Dưới đây là những ánh xạ mà chương này sẽ dùng lại.

::: example ex:linear-map-examples (Các ánh xạ tuyến tính)
1. Mỗi ma trận $A$ cỡ $m \times n$ cho ánh xạ tuyến tính $\mathbf{x} \mapsto A\mathbf{x}$ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$, theo @prop:mulvec-linear. Ta dùng cùng chữ $A$ cho ma trận và cho ánh xạ này.
2. [Ánh xạ không]{.idx} biến mọi vectơ thành $\mathbf{0}$. [Ánh xạ đồng nhất]{.idx} $I \colon V \to V$ biến mỗi vectơ thành chính nó. Với một số $c$, ánh xạ $\mathbf{v} \mapsto c\mathbf{v}$ cũng tuyến tính.
3. Phép lấy đạo hàm $D \colon \mathcal{P}_n \to \mathcal{P}_n$, $Dp = p'$, là tuyến tính, vì $(p + q)' = p' + q'$ và $(cp)' = cp'$. Chẳng hạn $D(1 + 4x - x^3) = 4 - 3x^2$.
4. Phép lấy tích phân từ 0 là ánh xạ $J \colon \mathcal{P}_n \to \mathcal{P}_{n+1}$ với $(Jp)(x) = \int_0^x p(t)\,dt$. Nó tuyến tính vì tích phân bảo toàn tổng và bội. Chẳng hạn $J(1 + 2x) = x + x^2$.
5. Cố định một số $a$. [Phép lấy giá trị]{.idx} tại $a$ là ánh xạ $\mathcal{P}_n \to \mathbb{R}$, $p \mapsto p(a)$. Nó tuyến tính, vì $(p + q)(a) = p(a) + q(a)$ và $(cp)(a) = c\,p(a)$.
6. Phép chuyển vị $A \mapsto A^{\mathsf T}$ là một ánh xạ tuyến tính từ $\mathbb{R}^{m \times n}$ vào $\mathbb{R}^{n \times m}$, và vết $A \mapsto \operatorname{tr} A$, tức tổng các phần tử trên đường chéo của một ma trận vuông, là một ánh xạ tuyến tính từ $\mathbb{R}^{n \times n}$ vào $\mathbb{R}$.
7. Trên không gian các dãy số $(a_1, a_2, a_3, \dots)$, [phép dịch trái]{.idx} $L(a_1, a_2, a_3, \dots) = (a_2, a_3, a_4, \dots)$ và [phép dịch phải]{.idx} $R(a_1, a_2, a_3, \dots) = (0, a_1, a_2, \dots)$ là tuyến tính.
:::

Trong mọi trường hợp, cách kiểm tra đều như nhau: phép toán ở vế trái của hai quy tắc được thực hiện theo từng thành phần, hoặc theo từng số hạng, nên nó tôn trọng tổng và bội. Với đạo hàm và tích phân, hai quy tắc chính là quy tắc đạo hàm của tổng và quy tắc đưa hằng số ra ngoài của giải tích. Đại số tuyến tính đặt cho những quy tắc quen thuộc này một tên chung.

## Các ánh xạ không tuyến tính

Phần lớn các ánh xạ không tuyến tính. @fig:not-linear vẽ hai ánh xạ của mặt phẳng không thỏa mãn điều kiện. Phép tịnh tiến $\mathbf{v} \mapsto \mathbf{v} + \mathbf{t}$ với $\mathbf{t} \ne \mathbf{0}$ làm dịch chuyển gốc tọa độ, nên nó vi phạm $T\mathbf{0} = \mathbf{0}$. Ánh xạ $(x, y) \mapsto (x, y + x^2/4)$ giữ nguyên gốc tọa độ, nhưng uốn các đường thẳng thành parabol. Một ánh xạ tuyến tính biến đường thẳng $\mathbf{p} + t\mathbf{d}$ thành tập các điểm $T\mathbf{p} + t\,T\mathbf{d}$, đó là một đường thẳng hoặc, nếu $T\mathbf{d} = \mathbf{0}$, là một điểm duy nhất.

::: figure fig:not-linear {fig=a1-not-linear width=0.95}
Hai ánh xạ không tuyến tính của mặt phẳng, mỗi ánh xạ được vẽ qua ảnh của một lưới ô vuông. (a) Phép tịnh tiến theo $(1, 0.5)$ giữ lưới vẫn là ô vuông, nhưng làm dịch chuyển gốc tọa độ, được đánh dấu bằng chấm tròn. (b) Ánh xạ $(x, y) \mapsto (x, y + x^2/4)$ giữ nguyên gốc tọa độ, nhưng uốn các đường lưới nằm ngang thành parabol.
:::

::: example ex:not-linear (Ba ánh xạ không tuyến tính)
Ánh xạ $f(x) = x^2$ từ $\mathbb{R}$ vào $\mathbb{R}$ không tuyến tính: $f(1 + 1) = 4$, nhưng $f(1) + f(1) = 2$. Ánh xạ $T(x, y) = (xy, x)$ từ $\mathbb{R}^2$ vào chính nó không tuyến tính: $T(2(1, 1)) = (4, 2)$, nhưng $2T(1, 1) = (2, 2)$. Ánh xạ $p \mapsto p + 1$ từ $\mathcal{P}_2$ vào chính nó không tuyến tính, vì nó biến đa thức không thành $1$.
:::

::: pitfall pit:affine-not-linear
Ở trường phổ thông, hàm số $f(x) = mx + b$ được gọi là hàm bậc nhất, hay hàm tuyến tính, vì đồ thị của nó là một đường thẳng. Trong đại số tuyến tính, nó chỉ tuyến tính khi $b = 0$, vì $f(0) = b$. Khi $b \ne 0$, nó là một [ánh xạ afin]{.idx}: một ánh xạ tuyến tính theo sau bởi một phép tịnh tiến. @sec:graphics trình bày cách xử lý ánh xạ afin bằng ma trận.
:::

::: pitfall pit:one-rule-not-enough
Cả hai quy tắc của @def:linear-map đều cần thiết. Ánh xạ $T(x, y) = (x^3 + y^3)^{1/3}$ từ $\mathbb{R}^2$ vào $\mathbb{R}$, với căn bậc ba thực, thỏa mãn $T(c\mathbf{v}) = c\,T\mathbf{v}$ với mọi $c$. Nhưng $T(1, 0) + T(0, 1) = 2$, còn $T(1, 1) = 2^{1/3}$. Vậy nó không tuyến tính.
:::

## Phép hợp

Nếu $T \colon V \to W$ và $S \colon W \to U$, ta có thể tác động $T$ trước rồi $S$ sau. Kết quả là [ánh xạ hợp]{.idx} $S \circ T \colon V \to U$, $(S \circ T)\mathbf{v} = S(T\mathbf{v})$. Ta thường viết $ST$ thay cho $S \circ T$. Cũng như với ma trận, $ST$ có nghĩa là: $T$ trước, rồi đến $S$.

::: proposition prop:composition-linear (Ánh xạ hợp)
Nếu $T \colon V \to W$ và $S \colon W \to U$ là tuyến tính thì $S \circ T$ là tuyến tính.
:::

::: proof
Với $\mathbf{u}$, $\mathbf{v}$ thuộc $V$, ta có $S(T(\mathbf{u} + \mathbf{v})) = S(T\mathbf{u} + T\mathbf{v}) = S(T\mathbf{u}) + S(T\mathbf{v})$, nhờ tính tuyến tính của $T$ rồi của $S$. Tương tự, $S(T(c\mathbf{v})) = S(c\,T\mathbf{v}) = c\,S(T\mathbf{v})$.
:::

::: lean prop:composition-linear
:::

Với ánh xạ của ma trận, @thm:product-composition nói rằng $A \circ B$ là ánh xạ của $AB$. Với các không gian khác, phép hợp cho ta những ánh xạ mới. Ánh xạ hợp $DJ$ trên $\mathcal{P}_n$ là ánh xạ đồng nhất, vì đạo hàm của $\int_0^x p$ là $p$. Theo thứ tự ngược lại thì không: $JD$ biến $p$ thành $p - p(0)$, và $JD(1 + x) = x$. Phép hợp các ánh xạ tuyến tính có tính kết hợp, vì phép hợp mọi ánh xạ đều có tính chất ấy, nhưng nó không giao hoán.

Ta cũng có thể cộng các ánh xạ tuyến tính và nhân chúng với số. Với $S, T \colon V \to W$, tổng $S + T$ là ánh xạ $\mathbf{v} \mapsto S\mathbf{v} + T\mathbf{v}$, và $cT$ là ánh xạ $\mathbf{v} \mapsto c\,T\mathbf{v}$. Cả hai đều tuyến tính, và với các phép toán này, các ánh xạ tuyến tính từ $V$ vào $W$ lập thành một không gian vectơ, ký hiệu là $\mathcal{L}(V, W)$. Vectơ không của nó là ánh xạ không. @exr:space-of-maps tìm số chiều của không gian này.

## Ánh xạ tuyến tính được xác định bởi một cơ sở

Ánh xạ tuyến tính là một đối tượng lớn: nó có giá trị tại mỗi vectơ trong vô số vectơ của $V$. Nhưng @eq:linear-combination-map cho thấy giá trị tại một vài vectơ xác định mọi giá trị còn lại. Nếu $\mathbf{v}_1, \dots, \mathbf{v}_n$ sinh ra $V$ thì mỗi $\mathbf{v}$ là một tổ hợp $\sum c_i\mathbf{v}_i$, và $T\mathbf{v} = \sum c_i\,T\mathbf{v}_i$. Với một [[basis]], ta còn có thể chọn các giá trị đó tùy ý.

::: proposition prop:map-from-basis (Ánh xạ được xác định bởi một cơ sở)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_n$ là một cơ sở của $V$, và $\mathbf{w}_1, \dots, \mathbf{w}_n$ là các vectơ bất kỳ của $W$. Khi đó có đúng một ánh xạ tuyến tính $T \colon V \to W$ với $T\mathbf{v}_i = \mathbf{w}_i$ cho $i = 1, \dots, n$.
:::

::: proof
Theo @prop:unique-combination, mỗi $\mathbf{v}$ thuộc $V$ bằng $c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$ với đúng một danh sách số $c_i$. Đặt $T\mathbf{v} = c_1\mathbf{w}_1 + \dots + c_n\mathbf{w}_n$. Khi đó $T\mathbf{v}_i = \mathbf{w}_i$, vì $\mathbf{v}_i$ có hệ số 1 ở vị trí $i$ và 0 ở các vị trí khác. Nếu $\mathbf{u} = \sum a_i\mathbf{v}_i$ và $\mathbf{v} = \sum c_i\mathbf{v}_i$ thì $\mathbf{u} + \mathbf{v} = \sum (a_i + c_i)\mathbf{v}_i$, nên $T(\mathbf{u} + \mathbf{v}) = \sum (a_i + c_i)\mathbf{w}_i = T\mathbf{u} + T\mathbf{v}$. Tương tự, $T(c\mathbf{v}) = c\,T\mathbf{v}$, nên $T$ tuyến tính. Nếu $S$ là một ánh xạ tuyến tính thứ hai với $S\mathbf{v}_i = \mathbf{w}_i$ thì theo @eq:linear-combination-map, $S\mathbf{v} = \sum c_i\,S\mathbf{v}_i = \sum c_i\mathbf{w}_i = T\mathbf{v}$ với mọi $\mathbf{v}$, nên $S = T$.
:::

::: lean prop:map-from-basis
:::

Cả hai nửa của mệnh đề đều cần đến cơ sở. Nếu các $\mathbf{v}_i$ không sinh ra $V$ thì giá trị trên chúng không xác định được $T$. Nếu chúng phụ thuộc tuyến tính thì không thể chọn các giá trị tùy ý: với $\mathbf{v}_2 = 2\mathbf{v}_1$, một ánh xạ tuyến tính phải có $T\mathbf{v}_2 = 2\,T\mathbf{v}_1$.

::: example ex:map-from-basis (Ánh xạ cho trên một cơ sở)
Trên $\mathcal{P}_2$ với cơ sở $1, x, x^2$, ta tìm ánh xạ tuyến tính $T \colon \mathcal{P}_2 \to \mathbb{R}^2$ với $T1 = (1, 0)$, $Tx = (1, 1)$ và $Tx^2 = (0, 2)$. Theo @prop:map-from-basis, có đúng một ánh xạ như vậy, và $T(a + bx + cx^2) = a(1, 0) + b(1, 1) + c(0, 2) = (a + b,\ b + 2c)$. Chẳng hạn $T(3 - x + x^2) = (2, 1)$.
:::

Thư viện Lean của cuốn sách này định nghĩa ánh xạ tuyến tính là một hàm có hai tính chất của @def:linear-map, và chứng minh rằng định nghĩa này trùng với `IsLinearMap` của Mathlib. Mathlib làm việc với kiểu `V →ₗ[K] W` gồm các ánh xạ đi kèm một chứng minh tính tuyến tính, trên một trường `K` bất kỳ, và thư viện dùng kiểu đó từ @sec:kernel-and-image trở đi.

::: lean def:linear-map
:::

::: check chk:linear-maps
1. Trong các ánh xạ từ $\mathbb{R}^2$ vào $\mathbb{R}^2$ sau, ánh xạ nào tuyến tính: $(x, y) \mapsto (y, x)$, $(x, y) \mapsto (x + 1, y)$, $(x, y) \mapsto (|x|, y)$, $(x, y) \mapsto (2x - y, 0)$?
2. Ánh xạ tuyến tính $T$ từ $\mathbb{R}^2$ vào $\mathbb{R}^2$ có $T(1, 1) = (3, 1)$ và $T(1, -1) = (1, -1)$. Tìm $T(2, 0)$ và $T(0, 1)$.
3. Chứng minh rằng $p \mapsto xp$ là một ánh xạ tuyến tính từ $\mathcal{P}_2$ vào $\mathcal{P}_3$.
:::

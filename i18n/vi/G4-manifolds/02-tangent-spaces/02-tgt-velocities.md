---
title: Vectơ tiếp xúc như vận tốc
source: content/G4-manifolds/02-tangent-spaces/02-tgt-velocities.md
source_hash: "d521627b"
translator: agent
reviewed_by: ""
---

Trước khi định nghĩa vectơ tiếp xúc trên một đa tạp, ta xem một trường hợp mà ta đã biết câu trả lời. Mặt cầu $S^2$ nằm trong $\mathbb{R}^3$, và N2 đã định nghĩa không gian tiếp xúc của nó qua vận tốc của các đường cong. Mục này tính không gian đó, rồi hỏi một vectơ tiếp xúc làm được gì mà có thể nói ra không cần đến $\mathbb{R}^3$.

## Vận tốc của các đường cong trên mặt cầu

N2 gọi một vectơ $\mathbf{v} \in \mathbb{R}^3$ là tiếp xúc với $S^2$ tại $\mathbf{p}$ khi nó là vận tốc $\boldsymbol{\gamma}'(0)$ của một đường cong $\boldsymbol{\gamma}$ trong $S^2$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$. Các vectơ này tạo thành [[tangent-space-level-set|không gian tiếp xúc]] $T_{\mathbf{p}}S^2$ của tập mức (@def:tangent-space-level-set).

::: example ex:tgt-sphere-velocities (Mặt phẳng tiếp xúc của mặt cầu)
Cho $\mathbf{p} \in S^2$. Khi đó $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp = \{ \mathbf{v} \in \mathbb{R}^3 : \mathbf{p} \cdot \mathbf{v} = 0 \}$.

Thứ nhất, mỗi vận tốc trực giao với $\mathbf{p}$. Nếu $\boldsymbol{\gamma}$ là một đường cong trong $S^2$, thì $\boldsymbol{\gamma}(t) \cdot \boldsymbol{\gamma}(t) = 1$ với mọi $t$. Lấy đạo hàm tại $0$ ta được $2\boldsymbol{\gamma}(0) \cdot \boldsymbol{\gamma}'(0) = 0$, nên $\mathbf{p} \cdot \boldsymbol{\gamma}'(0) = 0$.

Thứ hai, mỗi $\mathbf{v} \perp \mathbf{p}$ là một vận tốc. Với $\mathbf{v} = \mathbf{0}$, lấy đường cong hằng. Với $\mathbf{v} \ne \mathbf{0}$, đường tròn lớn
$$ \boldsymbol{\gamma}(t) = \cos(t \lVert \mathbf{v} \rVert) \, \mathbf{p} + \sin(t \lVert \mathbf{v} \rVert) \, \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} $$ {#eq:tgt-great-circle}
nằm trong $S^2$, vì $\mathbf{p}$ và $\mathbf{v}/\lVert \mathbf{v} \rVert$ trực chuẩn. Nó có $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}'(0) = \lVert \mathbf{v} \rVert \, \mathbf{v}/\lVert \mathbf{v} \rVert = \mathbf{v}$.
:::

Vậy không gian tiếp xúc của $S^2$ tại $\mathbf{p}$ là một mặt phẳng qua $\mathbf{0}$, và tịnh tiến $\mathbf{p} + \mathbf{p}^\perp$ của nó tiếp xúc với mặt cầu tại $\mathbf{p}$. @fig:tgt-velocities cho thấy ba đường cong qua một điểm và vận tốc của chúng. Nhiều đường cong có cùng vận tốc: một đường tròn lớn, một đường tròn nhỏ và một đường cong uốn lượn đều có thể rời $\mathbf{p}$ với cùng một $\mathbf{v}$. Vectơ tiếp xúc chỉ giữ lại dáng điệu bậc nhất của đường cong.

::: figure fig:tgt-velocities {fig=g4-tgt-velocities width=0.9}
Ba đường cong qua một điểm $\mathbf{p}$ của $S^2$: một đường tròn lớn, một vĩ tuyến và một đường cong thứ ba uốn lượn. Vận tốc của chúng tại $\mathbf{p}$ nằm trong mặt phẳng $\mathbf{p}^\perp$, được vẽ tại $\mathbf{p}$. Đường tròn lớn và đường cong thứ ba rời $\mathbf{p}$ với cùng một vận tốc.
:::

Cùng chứng minh đó đúng cho $S^n \subseteq \mathbb{R}^{n+1}$. Đây là một trường hợp của @prop:tangent-space-kernel trong N2: $S^n$ là tập mức $g = 1$ của $g(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$, và $\ker Dg(\mathbf{p}) = \ker (2\mathbf{p}^{\mathsf T}) = \mathbf{p}^\perp$.

## Một vận tốc làm gì với một hàm

Một vận tốc có thể lấy đạo hàm các hàm. Cho $f$ trơn trên một tập mở của $\mathbb{R}^3$ chứa $S^2$, và cho $\boldsymbol{\gamma}$ là một đường cong trong $S^2$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}'(0) = \mathbf{v}$. Theo quy tắc dây chuyền,
$$ \frac{d}{dt} f\big( \boldsymbol{\gamma}(t) \big) \Big|_{t = 0} = \nabla f(\mathbf{p}) \cdot \mathbf{v} = D_{\mathbf{v}} f(\mathbf{p}) , $$ {#eq:tgt-velocity-derivative}
là [[directional-derivative|đạo hàm theo hướng]] của $f$ tại $\mathbf{p}$ theo $\mathbf{v}$ (@def:directional-derivative). Số này chỉ phụ thuộc vào $\mathbf{v}$, không phụ thuộc vào đường cong. Nó cũng chỉ phụ thuộc vào các giá trị của $f$ trên mặt cầu: hai hàm trùng nhau trên $S^2$ có cùng đạo hàm dọc theo mỗi đường cong trong $S^2$.

::: example ex:tgt-height-velocity (Hàm độ cao dọc theo một đường cong)
Lấy $f(x, y, z) = z$ và điểm $\mathbf{p} = (1, 0, 0)$ trên xích đạo. Với $\mathbf{v} = (0, a, b) \in \mathbf{p}^\perp$, @eq:tgt-velocity-derivative cho $D_{\mathbf{v}} f(\mathbf{p}) = b$. Hàm $g(x, y, z) = z + x^2 + y^2 + z^2 - 1$ trùng với $f$ trên $S^2$, và $\nabla g(\mathbf{p}) \cdot \mathbf{v} = (2, 0, 1) \cdot (0, a, b) = b$ cũng vậy. Nhưng theo $\mathbf{w} = (1, 0, 0)$, vốn không tiếp xúc, $f$ và $g$ có các đạo hàm $0$ và $2$.
:::

Vậy một vectơ tiếp xúc $\mathbf{v}$ tại $\mathbf{p}$ cho một ánh xạ $f \mapsto D_{\mathbf{v}} f(\mathbf{p})$ trên các hàm trơn trên $S^2$. Ánh xạ này có hai tính chất. Nó tuyến tính theo $f$. Nó tuân theo quy tắc tích
$$ D_{\mathbf{v}}(fg)(\mathbf{p}) = f(\mathbf{p}) \, D_{\mathbf{v}} g(\mathbf{p}) + g(\mathbf{p}) \, D_{\mathbf{v}} f(\mathbf{p}) . $$ {#eq:tgt-product-rule}
Và các vectơ khác nhau cho các ánh xạ khác nhau: hàm tọa độ $x^i$ thu hẹp lên $S^2$ có đạo hàm $v^i$ theo $\mathbf{v}$, nên ánh xạ cho lại từng tọa độ của $\mathbf{v}$.

## Khó khăn với mặt phẳng xạ ảnh

Bây giờ thử làm như vậy trên $\mathbb{R}P^2$. Các điểm của nó là các đường thẳng qua $\mathbf{0}$ trong $\mathbb{R}^3$, và nó không được cho như một tập con của một $\mathbb{R}^N$ nào. Một đường cong $\gamma \colon (-\delta, \delta) \to \mathbb{R}P^2$ không có đạo hàm $\gamma'(0)$ như một vectơ, vì không có không gian vectơ nào để trừ các điểm của nó. Ta có thể chọn một bản đồ và dùng vận tốc của $\varphi \circ \gamma$ trong $\mathbb{R}^2$. Nhưng khi đó câu trả lời phụ thuộc vào bản đồ, và ta phải giải thích nó thay đổi thế nào từ bản đồ này sang bản đồ khác.

Có ba lối ra, và cả ba đều xuất hiện trong các sách.

1. *Vận tốc trong bản đồ.* Một vectơ tiếp xúc là một lớp các đường cong qua $p$ có cùng vận tốc trong một bản đồ, và do đó trong mọi bản đồ. Đây là cách gần với hình ảnh trực quan nhất.
2. *Vectơ trong bản đồ.* Một vectơ tiếp xúc là một quy tắc cho một vectơ $\mathbf{v}_\varphi \in \mathbb{R}^n$ với mỗi bản đồ $\varphi$ tại $p$, với $\mathbf{v}_\psi = D(\psi \circ \varphi^{-1})(\varphi(p)) \, \mathbf{v}_\varphi$. Đây là định nghĩa của các sách vật lý.
3. *Đạo hàm tại một điểm.* Một vectơ tiếp xúc là một ánh xạ tuyến tính trên các hàm trơn tuân theo quy tắc tích @eq:tgt-product-rule tại $p$. Nó chỉ dùng $C^\infty(M)$, không cần bản đồ và không cần đường cong.

Ta đi theo lối thứ ba, như Chevalley đã làm [@chevalley1946], vì nó không cần chọn lựa gì. @sec:tgt-derivations định nghĩa đạo hàm tại một điểm và chứng minh rằng chúng tạo thành một không gian vectơ có số chiều $n$. Sau đó @sec:tgt-differential cho thấy hai lối kia cho cùng một không gian. Mỗi vận tốc của một đường cong là một đạo hàm tại một điểm, và mỗi đạo hàm tại một điểm có một vectơ trong mỗi bản đồ thay đổi theo quy tắc của lối thứ hai. Với $S^2$, ta được lại mặt phẳng $\mathbf{p}^\perp$.

::: check chk:tgt-velocities
1. Tìm không gian tiếp xúc của đường tròn $x^2 + y^2 = 1$ tại $(0, 1)$, và một đường cong có vận tốc $(3, 0)$ tại đó.
2. Tính $D_{\mathbf{v}} f(\mathbf{p})$ với $f(x, y, z) = xy$, $\mathbf{p} = (0, 0, 1)$ và $\mathbf{v} = (1, 2, 0)$. Câu trả lời có như vậy với $f(x, y, z) = xyz$ không?
3. Cho $\mathbf{p} \in S^2$ và cho $\mathbf{v} \in \mathbf{p}^\perp$ là một vectơ đơn vị. Đạo hàm cấp hai của @eq:tgt-great-circle tại $t = 0$ là gì?
:::

---
title: Tích có hướng
source: content/A1-linear-algebra/01-vectors/06-cross-product.md
source_hash: "3f6a817b"
translator: agent
reviewed_by: ""
---

Trong @ex:plane-three-points, ta cần một vectơ trực giao với cả $\mathbf{a} = (-3, 2, 0)$ và $\mathbf{b} = (-3, 0, 1)$, và ta đã tìm ra $(2, 3, 6)$ bằng cách giải hai phương trình. Trong $\mathbb{R}^3$ có một công thức cho ngay một vectơ như vậy. Giải $\mathbf{a} \cdot \mathbf{x} = 0$ và $\mathbf{b} \cdot \mathbf{x} = 0$ với $\mathbf{a}$ và $\mathbf{b}$ tổng quát bằng phép khử, ta được một nghiệm là vectơ trong định nghĩa sau. Mỗi thành phần dùng hai thành phần của $\mathbf{a}$ và $\mathbf{b}$ ở hai vị trí còn lại.

::: definition def:cross-product (Tích có hướng)
Cho $\mathbf{u} = (u_1, u_2, u_3)$ và $\mathbf{v} = (v_1, v_2, v_3)$ là các vectơ trong $\mathbb{R}^3$. **Tích có hướng** của chúng là vectơ
$$ \mathbf{u} \times \mathbf{v} = (u_2 v_3 - u_3 v_2,\; u_3 v_1 - u_1 v_3,\; u_1 v_2 - u_2 v_1) . $$
:::

::: lean def:cross-product
:::

Có một cách để nhớ công thức. Thành phần thứ 1 dùng các vị trí 2 và 3, thành phần thứ 2 dùng 3 và 1, thành phần thứ 3 dùng 1 và 2, theo thứ tự vòng quanh $1 \to 2 \to 3 \to 1$. Với hai vectơ ở đầu mục,
$$ (-3, 2, 0) \times (-3, 0, 1) = (2 \cdot 1 - 0 \cdot 0,\; 0 \cdot (-3) - (-3) \cdot 1,\; (-3) \cdot 0 - 2 \cdot (-3)) = (2, 3, 6) , $$
chính là vectơ pháp tuyến của @ex:plane-three-points. Với các vectơ đơn vị chính tắc, $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3$, $\mathbf{e}_2 \times \mathbf{e}_3 = \mathbf{e}_1$ và $\mathbf{e}_3 \times \mathbf{e}_1 = \mathbf{e}_2$.

::: example ex:cross-area (Một tích có hướng và một diện tích)
Với $\mathbf{u} = (2, 0, 0)$ và $\mathbf{v} = (1, \tfrac32, 0)$, ta có $\mathbf{u} \times \mathbf{v} = (0 - 0,\; 0 - 0,\; 3 - 0) = (0, 0, 3)$. Cả hai vectơ nằm trong mặt phẳng $xy$, và tích có hướng của chúng dựng đứng trên mặt phẳng đó. Hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v}$ có đáy 2 và chiều cao $\tfrac32$, nên diện tích của nó là 3, đúng bằng độ dài của $\mathbf{u} \times \mathbf{v}$. @fig:cross-area vẽ hình này.
:::

::: figure fig:cross-area {fig=a1-cross-area width=0.5}
Tích có hướng $\mathbf{u} \times \mathbf{v} = (0, 0, 3)$ của $\mathbf{u} = (2, 0, 0)$ và $\mathbf{v} = (1, \tfrac32, 0)$ vuông góc với hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v}$. Độ dài 3 của nó là diện tích của hình bình hành.
:::

Tích có hướng là tích của hai vectơ chỉ trong $\mathbb{R}^3$. Giá trị của nó là một vectơ, không phải một số. Với $(1, 2, 3)$ và $(2, 4, 6)$, nó bằng $(12 - 12, 6 - 6, 4 - 4) = \mathbf{0}$: hai vectơ cùng nằm trên một đường thẳng không tạo ra hình bình hành nào, và diện tích bằng 0.

::: proposition prop:cross-rules (Các quy tắc của tích có hướng)
Cho $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ là các vectơ trong $\mathbb{R}^3$ và $c$ là một số thực. Khi đó:

1. $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$, và nói riêng $\mathbf{u} \times \mathbf{u} = \mathbf{0}$;
2. $(\mathbf{u} + \mathbf{v}) \times \mathbf{w} = \mathbf{u} \times \mathbf{w} + \mathbf{v} \times \mathbf{w}$;
3. $(c\mathbf{u}) \times \mathbf{v} = c(\mathbf{u} \times \mathbf{v})$.
:::

::: proof
Với quy tắc 1, đổi chỗ $\mathbf{u}$ và $\mathbf{v}$ trong định nghĩa: thành phần thứ 1 trở thành $v_2 u_3 - v_3 u_2 = -(u_2 v_3 - u_3 v_2)$, và hai thành phần còn lại cũng đổi dấu theo cách đó. Với $\mathbf{v} = \mathbf{u}$, ta được $\mathbf{u} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{u})$, nên $\mathbf{u} \times \mathbf{u} = \mathbf{0}$. Quy tắc 2 và 3 đúng vì mỗi thành phần của $\mathbf{u} \times \mathbf{v}$ là một tổng các tích $\pm u_i v_j$, và một biểu thức như vậy tuyến tính theo $\mathbf{u}$: chẳng hạn $(u_2 + v_2) w_3 - (u_3 + v_3) w_2 = (u_2 w_3 - u_3 w_2) + (v_2 w_3 - v_3 w_2)$.
:::

::: lean prop:cross-rules
:::

## Tính trực giao và diện tích

Mệnh đề tiếp theo là lý do của công thức. Nó nói rằng tích có hướng làm đúng điều mà @ex:cross-area đã cho thấy: nó trực giao với cả hai thừa số, và độ dài của nó là một diện tích.

::: proposition prop:cross-orthogonal (Tích có hướng trực giao với hai thừa số và đo diện tích)
Cho $\mathbf{u}$ và $\mathbf{v}$ là các vectơ trong $\mathbb{R}^3$. Khi đó:

1. $(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{u} = 0$ và $(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{v} = 0$;
2. $\lVert \mathbf{u} \times \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 - (\mathbf{u} \cdot \mathbf{v})^2$.

Nếu $\mathbf{u}$ và $\mathbf{v}$ khác $\mathbf{0}$ và $\theta$ là góc giữa chúng thì $\lVert \mathbf{u} \times \mathbf{v} \rVert = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \sin\theta$, chính là diện tích hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v}$.
:::

::: proof
Với phần 1, khai triển:
$$ (\mathbf{u} \times \mathbf{v}) \cdot \mathbf{u} = (u_2 v_3 - u_3 v_2) u_1 + (u_3 v_1 - u_1 v_3) u_2 + (u_1 v_2 - u_2 v_1) u_3 . $$
Sáu tích triệt tiêu nhau từng cặp: $u_1 u_2 v_3$ với $-u_1 u_2 v_3$, và cứ thế. Tích với $\mathbf{v}$ bằng 0 nhờ cùng cách đếm đó, hoặc nhờ quy tắc 1 của @prop:cross-rules, vì $(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{v} = -(\mathbf{v} \times \mathbf{u}) \cdot \mathbf{v}$.

Với phần 2, vế trái là tổng các bình phương $(u_i v_j - u_j v_i)^2$ theo ba cặp vị trí $i < j$. Ở vế phải, nhân ra:
$$ \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 - (\mathbf{u} \cdot \mathbf{v})^2 = \sum_{i, j} u_i^2 v_j^2 - \sum_{i, j} u_i v_i u_j v_j . $$
Các số hạng với $i = j$ triệt tiêu nhau. Mỗi cặp $i < j$ còn lại $u_i^2 v_j^2 + u_j^2 v_i^2 - 2 u_i v_i u_j v_j = (u_i v_j - u_j v_i)^2$, nên hai vế bằng nhau.

Về diện tích, @def:angle cho $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$, và phần 2 trở thành $\lVert \mathbf{u} \times \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 (1 - \cos^2\theta) = \lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 \sin^2\theta$. Vì $0 \leq \theta \leq \pi$ nên $\sin\theta \geq 0$, và ta có thể lấy căn bậc hai. Hình bình hành có đáy $\lVert \mathbf{u} \rVert$ và chiều cao $\lVert \mathbf{v} \rVert \sin\theta$, nên đây là diện tích của nó.
:::

Phần 2 là [đồng nhất thức Lagrange]{.idx}. Kết hợp với @thm:cauchy-schwarz, nó cho thấy $\mathbf{u} \times \mathbf{v} = \mathbf{0}$ khi và chỉ khi một trong hai vectơ là bội của vectơ kia, như với $(1, 2, 3)$ và $(2, 4, 6)$.

::: lean prop:cross-orthogonal
:::

Có hai hướng đơn vị trực giao với cả hai vectơ đã cho, và công thức chọn một trong hai. Cách chọn tuân theo [quy tắc bàn tay phải]{.idx}, được phát biểu trong @rem:right-hand.

::: remark rem:right-hand (Quy tắc bàn tay phải)
Duỗi các ngón tay của bàn tay phải theo $\mathbf{u}$ rồi gập chúng về phía $\mathbf{v}$. Nếu $\mathbf{u} \times \mathbf{v} \neq \mathbf{0}$ thì ngón cái chỉ theo $\mathbf{u} \times \mathbf{v}$. Điều này đúng với $\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3$ khi các trục được vẽ như trong chương này, và nó vẫn đúng khi $\mathbf{u}$ và $\mathbf{v}$ di chuyển mà không bao giờ cùng nằm trên một đường thẳng. Dạng chính xác của phát biểu này cần đến định thức, và Chương 7 sẽ trình bày nó.
:::

## Tích hỗn tạp

Ba vectơ $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ trong $\mathbb{R}^3$ là các cạnh của một hình hộp có các mặt là hình bình hành. Lấy hình bình hành dựng trên $\mathbf{u}$ và $\mathbf{v}$ làm đáy. Diện tích đáy là $\lVert \mathbf{u} \times \mathbf{v} \rVert$, và chiều cao của hình hộp là độ dài bóng của $\mathbf{w}$ trên pháp tuyến $\mathbf{u} \times \mathbf{v}$. Theo @sec:dot-length-angle, bóng đó có độ dài $|\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})| / \lVert \mathbf{u} \times \mathbf{v} \rVert$. Vậy thể tích, bằng đáy nhân chiều cao, là số $|\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})|$.

::: proposition prop:triple-product (Tích hỗn tạp)
Cho $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ là các vectơ trong $\mathbb{R}^3$. Khi đó
$$ \mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = u_1 v_2 w_3 + u_2 v_3 w_1 + u_3 v_1 w_2 - u_1 v_3 w_2 - u_2 v_1 w_3 - u_3 v_2 w_1 , $$
và $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = \mathbf{v} \cdot (\mathbf{w} \times \mathbf{u}) = \mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})$.
:::

::: proof
Theo định nghĩa,
$$ \mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = u_1 (v_2 w_3 - v_3 w_2) + u_2 (v_3 w_1 - v_1 w_3) + u_3 (v_1 w_2 - v_2 w_1) , $$
đây chính là công thức sáu số hạng. Đổi tên các vectơ theo thứ tự vòng quanh $\mathbf{u} \to \mathbf{v} \to \mathbf{w} \to \mathbf{u}$: ba số hạng mang dấu cộng chuyển thành nhau, ba số hạng mang dấu trừ cũng vậy. Vậy công thức, và cùng với nó là giá trị, không thay đổi.
:::

::: lean prop:triple-product
:::

Số $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$ là **tích hỗn tạp** của $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$. Công thức sáu số hạng là [[determinant>|định thức]] của bảng số 3 hàng 3 cột có các hàng là $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$. Chương 7 định nghĩa định thức với mọi cỡ và chứng minh lại điều này trong bối cảnh đó.

::: example ex:triple-product (Một thể tích)
Lấy $\mathbf{u} = (2, 0, 0)$, $\mathbf{v} = (1, 3, 0)$ và $\mathbf{w} = (1, 1, 2)$, hình hộp của @fig:triple-product. Khi đó $\mathbf{v} \times \mathbf{w} = (3 \cdot 2 - 0 \cdot 1,\; 0 \cdot 1 - 1 \cdot 2,\; 1 \cdot 1 - 3 \cdot 1) = (6, -2, -2)$ và $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) = 12$. Kiểm tra bằng đáy nhân chiều cao: $\mathbf{u} \times \mathbf{v} = (0, 0, 6)$, nên đáy có diện tích 6, và chiều cao của $\mathbf{w}$ so với mặt phẳng $xy$ là 2. Thể tích là $6 \cdot 2 = 12$.
:::

::: figure fig:triple-product {fig=a1-triple-product width=0.45}
Hình hộp dựng trên $\mathbf{u} = (2, 0, 0)$, $\mathbf{v} = (1, 3, 0)$ và $\mathbf{w} = (1, 1, 2)$. Mặt đáy được tô màu có diện tích 6, và đoạn nét đứt là chiều cao 2 của $\mathbf{w}$ so với đáy. Thể tích $6 \cdot 2 = 12$ là tích hỗn tạp $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$. Các cạnh vẽ bằng nét chấm bị hình hộp che khuất.
:::

Tích hỗn tạp bằng 0 khi và chỉ khi hình hộp bị dẹt, tức là khi ba vectơ cùng nằm trong một mặt phẳng qua gốc tọa độ. Điều này cho một phép thử cho câu hỏi của @sec:linear-combinations: ba vectơ trong $\mathbb{R}^3$ sinh ra toàn bộ $\mathbb{R}^3$ khi tích hỗn tạp của chúng khác 0. Với $\mathbf{w}_1 = (1, 0, 1)$, $\mathbf{w}_2 = (0, 1, 1)$ và $\mathbf{w}_3 = (1, 1, 2)$, tích hỗn tạp là $1 \cdot (2 - 1) + 0 + 1 \cdot (0 - 1) = 0$, và @ex:three-vectors đã chỉ ra rằng chúng chỉ sinh ra một mặt phẳng. Chương 7 chứng minh phép thử này cho số vectơ bất kỳ.

::: pitfall
Tích có hướng không có tính kết hợp. $(\mathbf{e}_1 \times \mathbf{e}_1) \times \mathbf{e}_2 = \mathbf{0} \times \mathbf{e}_2 = \mathbf{0}$, nhưng $\mathbf{e}_1 \times (\mathbf{e}_1 \times \mathbf{e}_2) = \mathbf{e}_1 \times \mathbf{e}_3 = -\mathbf{e}_2$. Luôn viết rõ dấu ngoặc.
:::

::: pitfall
Thứ tự là quan trọng: $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$. Một lỗi dấu trong tích có hướng làm vectơ pháp tuyến quay sang hướng ngược lại, trái với quy tắc bàn tay phải, nhưng vectơ đó vẫn nằm trên cùng một đường thẳng.
:::

::: check chk:cross-product
1. Tính $(1, 0, 0) \times (0, 0, 1)$ và kiểm tra kết quả bằng quy tắc bàn tay phải.
2. Tìm diện tích tam giác có các đỉnh $(0, 0, 0)$, $(1, 2, 0)$ và $(3, 1, 0)$.
3. Ba vectơ $(1, 1, 0)$, $(0, 1, 1)$ và $(1, 0, -1)$ có cùng nằm trong một mặt phẳng qua gốc tọa độ không?
:::

---
title: Diện tích và thể tích
source: content/A1-linear-algebra/07-determinants/01-volume.md
source_hash: "744f354f"
translator: agent
reviewed_by: ""
---

Lấy hai vectơ $\mathbf{u} = (a, b)$ và $\mathbf{v} = (c, d)$ trong mặt phẳng. Chúng là hai cạnh của một hình bình hành có một đỉnh tại gốc tọa độ. Diện tích của hình bình hành này bằng bao nhiêu? Chương 1 đã có cách tìm. Đặt các vectơ vào không gian thành $(a, b, 0)$ và $(c, d, 0)$. [[cross-product|Tích có hướng]] của chúng là $(0, 0, ad - bc)$, và theo @prop:cross-orthogonal, độ dài của nó là diện tích cần tìm. Vậy
$$ \text{diện tích} = |ad - bc| . $$ {#eq:area-two}
Với $\mathbf{u} = (3, 1)$ và $\mathbf{v} = (1, 2)$, diện tích là $|3 \cdot 2 - 1 \cdot 1| = 5$. Bạn có thể kiểm tra bằng hình vẽ: hình bình hành nằm trong hình chữ nhật $[0, 4] \times [0, 3]$ có diện tích 12. Phần hình chữ nhật nằm ngoài nó gồm hai tam giác diện tích $\tfrac32$, hai tam giác diện tích 1 và hai hình vuông đơn vị, tổng cộng là 7.

## Diện tích có dấu

Số $ad - bc$ cho biết nhiều hơn diện tích. Dấu của nó cho biết thứ tự của hai cạnh. Quay $\mathbf{u}$ về phía $\mathbf{v}$ một góc nhỏ hơn $180^\circ$. Nếu phép quay ngược chiều kim đồng hồ, như từ $\mathbf{e}_1$ đến $\mathbf{e}_2$, thì $ad - bc > 0$. Nếu phép quay theo chiều kim đồng hồ thì $ad - bc < 0$. Đổi chỗ $\mathbf{u}$ và $\mathbf{v}$ thì số này đổi dấu: $cb - da = -(ad - bc)$. @fig:signed-area vẽ một hình bình hành với hai thứ tự của nó.

::: figure fig:signed-area {fig=a1-signed-area width=0.85}
Một hình bình hành với hai dấu. (a) Từ $\mathbf{u} = (3, 1)$ đến $\mathbf{v} = (1, 2)$ phép quay ngược chiều kim đồng hồ, và diện tích có dấu là $3 \cdot 2 - 1 \cdot 1 = 5$. (b) Từ $\mathbf{v}$ đến $\mathbf{u}$ phép quay theo chiều kim đồng hồ, và diện tích có dấu là $1 \cdot 1 - 2 \cdot 3 = -5$.
:::

Vì sao dấu đi theo chiều quay? Quay cả hai vectơ cùng một góc sao cho $\mathbf{u}$ hướng theo chiều dương của trục $x$. Phép quay này không làm thay đổi số $ad - bc$. Giá trị tuyệt đối của số này là diện tích, mà phép quay giữ nguyên diện tích. Trong khi các vectơ quay, số này thay đổi liên tục, nên nó không thể nhảy từ $5$ sang $-5$ mà không đi qua 0, điều chỉ xảy ra với hình bình hành dẹt. Sau phép quay, $\mathbf{u} = (a, 0)$ với $a > 0$, và $ad - bc = ad$. Số này dương khi và chỉ khi $d > 0$, tức là khi $\mathbf{v}$ nằm phía trên trục, và khi đó phép quay từ $\mathbf{u}$ đến $\mathbf{v}$ ngược chiều kim đồng hồ. @sec:volume-scaling trình bày dạng chính xác của lập luận này cho mọi số chiều.

Ta gọi $ad - bc$ là [diện tích có dấu]{.idx} của cặp có thứ tự $\mathbf{u}$, $\mathbf{v}$. Dấu không phải là một khuyết điểm. Chính nhờ dấu mà diện tích có dấu tương thích tốt với phép cộng, như mục sau sẽ chỉ ra.

## Hình hộp

Trong không gian, ba vectơ tạo thành một chiếc hộp có các mặt nghiêng. Trong $\mathbb{R}^n$, $n$ vectơ cũng làm như vậy.

::: definition def:parallelepiped (Hình hộp)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_n$ là các vectơ trong $\mathbb{R}^n$. **Hình hộp** dựng trên $\mathbf{v}_1, \dots, \mathbf{v}_n$ là tập hợp các điểm
$$ t_1 \mathbf{v}_1 + t_2 \mathbf{v}_2 + \dots + t_n \mathbf{v}_n \quad \text{với } 0 \le t_i \le 1 \text{ cho mọi } i . $$
Các vectơ $\mathbf{v}_i$ là các [cạnh]{.idx} của nó tại gốc tọa độ.
:::

::: lean def:parallelepiped
:::

Với $n = 2$, hình hộp là hình bình hành dựng trên hai vectơ, và với $n = 1$, nó là đoạn thẳng từ 0 đến $v_1$. Với $\mathbf{e}_1, \dots, \mathbf{e}_n$, nó là [hình lập phương đơn vị]{.idx}, tập hợp các điểm có mọi tọa độ nằm giữa 0 và 1. Nếu một trong các vectơ là tổ hợp của các vectơ còn lại thì hình hộp dẹt: nó nằm trong một không gian nhỏ hơn, giống như một hình bình hành có hai cạnh song song nằm trên một đường thẳng.

Trong $\mathbb{R}^3$, Chương 1 đã tìm ra thể tích. [[triple-product|Tích hỗn tạp]] $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$ bằng thể tích của hình hộp dựng trên $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$, sai khác một dấu, và @prop:triple-product viết nó thành tổng của sáu tích các tọa độ. @fig:parallelepiped vẽ một ví dụ. Dấu ở đây lại là một thứ tự: nó dương khi $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ hướng giống như $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$, theo thứ tự của quy tắc bàn tay phải.

::: figure fig:parallelepiped {fig=a1-parallelepiped width=0.5}
Hình hộp dựng trên $\mathbf{u} = (2, 0, 0)$, $\mathbf{v} = (1, 2, 0)$ và $\mathbf{w} = (0.5, 0.5, 1.5)$. Mặt đáy dựng trên $\mathbf{u}$ và $\mathbf{v}$ có diện tích 4, chiều cao của $\mathbf{w}$ so với mặt đáy là 1.5, và thể tích là $4 \cdot 1.5 = 6$, chính là tích hỗn tạp $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$.
:::

::: example ex:area-triangle (Diện tích tam giác)
Tìm diện tích tam giác có các đỉnh $P = (1, 1)$, $Q = (4, 2)$ và $R = (2, 5)$. Hai cạnh xuất phát từ $P$ là $\overrightarrow{PQ} = (3, 1)$ và $\overrightarrow{PR} = (1, 4)$. Hình bình hành dựng trên chúng có diện tích có dấu $3 \cdot 4 - 1 \cdot 1 = 11$, và tam giác là một nửa hình bình hành đó. Diện tích tam giác là $\tfrac{11}{2}$. Dấu dương, nên các đỉnh $P$, $Q$, $R$ nối tiếp nhau theo chiều ngược kim đồng hồ.
:::

## Ba tính chất của thể tích

Ta muốn có một thể tích có dấu cho $n$ vectơ trong $\mathbb{R}^n$, với mọi $n$. Những công thức như $ad - bc$ không cho thấy cách đi tiếp, nên ta đi tìm các tính chất. Viết $D(\mathbf{u}, \mathbf{v}) = ad - bc$ cho diện tích có dấu. Có ba tính chất nổi bật.

Thứ nhất, hình vuông đơn vị có diện tích 1: $D(\mathbf{e}_1, \mathbf{e}_2) = 1$.

Thứ hai, nếu ta kéo giãn một cạnh theo hệ số $t$ thì diện tích được nhân với $t$: $D(t\mathbf{u}, \mathbf{v}) = t\, D(\mathbf{u}, \mathbf{v})$. Với $t > 0$, đáy dài ra $t$ lần còn chiều cao giữ nguyên. Với $t < 0$, cạnh đó còn bị lật ngược, và dấu thay đổi. Điều tương tự đúng với cạnh thứ hai.

Thứ ba, nếu hai cạnh bằng nhau thì hình bình hành dẹt: $D(\mathbf{u}, \mathbf{u}) = 0$.

Một tính chất thứ tư suy ra từ ba tính chất này cùng một quy tắc nữa ở mục sau, nhưng bạn cũng có thể thấy nó trực tiếp. Cộng một bội của một cạnh vào cạnh kia. Hình bình hành thay đổi hình dạng nhưng không thay đổi diện tích: $D(\mathbf{u}, \mathbf{v} + t\mathbf{u}) = D(\mathbf{u}, \mathbf{v})$. Hình bình hành mới có cùng đáy $\mathbf{u}$, và ngọn của $\mathbf{v} + t\mathbf{u}$ nằm trên đường thẳng đi qua ngọn của $\mathbf{v}$ và song song với $\mathbf{u}$, nên chiều cao cũng không đổi. @fig:shear-preserves-area vẽ [phép trượt]{.idx} này. Theo tọa độ, $a(d + tb) - b(c + ta) = ad - bc$.

::: figure fig:shear-preserves-area {fig=a1-shear-preserves-area width=0.6}
Phép trượt giữ nguyên diện tích. Hình bình hành dựng trên $\mathbf{u}$, $\mathbf{v}$ và hình bình hành dựng trên $\mathbf{u}$, $\mathbf{v} + t\mathbf{u}$ có cùng đáy $\mathbf{u}$ và cùng chiều cao 2, vì ngọn của $\mathbf{v}$ và ngọn của $\mathbf{v} + t\mathbf{u}$ nằm trên cùng một đường thẳng song song với $\mathbf{u}$. Cả hai đều có diện tích 6.
:::

Cộng một bội của một hàng vào một hàng khác là bước chính của phép khử. Vậy diện tích có dấu là một số không bị phép khử làm thay đổi, và đó là lý do định thức có thể tính được bằng phép khử (@sec:by-elimination). Ở mục sau, ta viết các cạnh thành các hàng của một ma trận và lấy các tính chất trên làm định nghĩa của định thức, với mọi cỡ.

::: pitfall pit:triangle-half
Định thức cho diện tích của hình bình hành, không phải của tam giác. Một tam giác có hai cạnh $\mathbf{u}$ và $\mathbf{v}$ có diện tích bằng một nửa diện tích đó. Trong không gian, tứ diện dựng trên $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ có thể tích bằng một phần sáu thể tích hình hộp.
:::

::: pitfall pit:sign-order
Diện tích có dấu phụ thuộc vào thứ tự các cạnh. Trước khi so sánh hai diện tích có dấu, hãy kiểm tra rằng bạn đã lấy các cạnh theo cùng một thứ tự. Để có diện tích, hãy lấy giá trị tuyệt đối.
:::

::: check chk:volume
1. Tìm diện tích có dấu của hình bình hành dựng trên $(2, 5)$ và $(1, 3)$, và của hình bình hành dựng trên $(1, 3)$ và $(2, 5)$.
2. Chứng minh rằng $D(\mathbf{u}, 3\mathbf{u}) = 0$ với mọi $\mathbf{u}$ trong mặt phẳng, và mô tả hình bình hành đó.
3. Tìm thể tích của hình hộp dựng trên $(1, 0, 0)$, $(0, 2, 0)$ và $(1, 1, 3)$.
:::

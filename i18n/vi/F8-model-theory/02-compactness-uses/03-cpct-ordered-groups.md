---
title: "Các nhóm với một thứ tự"
source: content/F8-model-theory/02-compactness-uses/03-cpct-ordered-groups.md
source_hash: "ae77c8b6"
translator: agent
reviewed_by: ""
---

Phép cộng tương thích với thứ tự của các số nguyên: từ $x < y$ suy ra $u + x < u + y$. Những nhóm nào có một thứ tự như vậy? Tính compact đưa câu hỏi này về các nhóm con hữu hạn sinh.

## Thứ tự và phần tử dương

::: definition def:cpct-orderable-group (Nhóm sắp thứ tự được)
Một thứ tự tuyến tính $<$ trên một nhóm $G$ là *bất biến* nếu $x < y$ kéo theo $uxv < uyv$ với mọi $x, y, u, v \in G$. Một nhóm là một **nhóm sắp thứ tự được** nếu nó có một thứ tự tuyến tính bất biến.
:::

::: lean def:cpct-orderable-group
:::

Vậy cả phép nhân bên trái lẫn phép nhân bên phải đều phải giữ nguyên thứ tự. Với một nhóm abel, hai điều kiện này là một. Ta biết một thứ tự bất biến nếu ta biết các phần tử lớn hơn $1$, vì $x < y$ cũng có nghĩa là $1 < x^{-1}y$.

::: lemma lem:cpct-cone (Các phần tử dương)
Ánh xạ $< \; \mapsto P = \{x \in G : 1 < x\}$ là một song ánh giữa các thứ tự tuyến tính bất biến trên $G$ và các tập con $P$ của $G$ có các tính chất sau:

1. nếu $x, y \in P$, thì $xy \in P$;
2. với mỗi $x \in G$, đúng một trong ba điều $x \in P$, $x = 1$, $x^{-1} \in P$ xảy ra;
3. nếu $x \in P$ và $g \in G$, thì $g^{-1}xg \in P$.
:::

::: proof
Cho $<$ bất biến. Từ $1 < x$ và $1 < y$ suy ra $1 < x = x \cdot 1 < xy$. Nhân $x < 1$ với $x^{-1}$ ta được $1 < x^{-1}$, và ngược lại, nên tính chất 2 đúng. Nhân $1 < x$ với $g^{-1}$ ở bên trái và với $g$ ở bên phải ta được tính chất 3. Ngược lại, cho $P$ có ba tính chất ấy, và cho $x < y$ nghĩa là $x^{-1}y \in P$. Tính chất 2 nói rằng hai phần tử khác nhau so sánh được theo đúng một cách. Tính chất 1 cho tính bắc cầu, vì $x^{-1}z = (x^{-1}y)(y^{-1}z)$. Về tính bất biến, phần tử $(uxv)^{-1}(uyv) = v^{-1}(x^{-1}y)v$ thuộc $P$ theo tính chất 3. Hai cách xây dựng này ngược nhau.
:::

::: lean lem:cpct-cone
:::

::: example ex:cpct-orders-z2 (Hai loại thứ tự trên $\mathbb{Z}^2$)

1. Trong *thứ tự từ điển*, tọa độ thứ nhất quyết định, và tọa độ thứ hai quyết định nếu các tọa độ thứ nhất bằng nhau. Ở đây $P$ gồm các cặp $(m, n)$ với $m > 0$, và các cặp $(0, n)$ với $n > 0$. Mọi bội của $(0, 1)$ đều nhỏ hơn $(1, 0)$.
2. Cho $\alpha$ là một số vô tỉ, và cho $P$ là tập các cặp với $m \alpha + n > 0$. Nếu $m \alpha + n = 0$, thì $m = n = 0$, vì $\alpha$ là số vô tỉ. Vậy tính chất 2 đúng. Tính chất 1 cũng đúng, và tính chất 3 đúng vì nhóm là abel. @fig:cpct-slope cho thấy $P$ với $\alpha = \sqrt{2}$. Ở đây, với mỗi $x$ dương và mỗi $y$, có một bội của $x$ lớn hơn $y$.

Không có tự đẳng cấu nào của $\mathbb{Z}^2$ đưa thứ tự này tới thứ tự kia. Trong thứ tự thứ nhất có các phần tử dương $x, y$ sao cho mọi bội của $x$ đều nhỏ hơn $y$, còn trong thứ tự thứ hai thì không có.
:::

::: figure fig:cpct-slope {fig=f8-cpct-slope width=0.7}
Các điểm của $\mathbb{Z}^2$ ở gần gốc tọa độ. Các điểm tô đặc là các phần tử dương $(m, n)$ với $m\sqrt{2} + n > 0$. Chúng nằm về một phía của đường thẳng đi qua gốc tọa độ, và đường thẳng này không chứa điểm nào khác của $\mathbb{Z}^2$. Hai điểm $(2, -3)$ và $(-2, 3)$ ở gần đường thẳng, nhưng không nằm trên nó. Hình vẽ cho thấy 63 điểm của nhóm vô hạn này.
:::

Một nhóm sắp thứ tự được là *không xoắn*: chỉ có $1$ có cấp hữu hạn. Thật vậy, nếu $1 < x$, thì $1 < x < x^2 < x^3 < \cdots$, nên không lũy thừa $x^n$ nào với $n \geq 1$ bằng $1$. Nếu $x < 1$, ta dùng $x^{-1}$. Một nhóm con của một nhóm sắp thứ tự được cũng sắp thứ tự được, với cùng thứ tự ấy hạn chế trên nhóm con.

## Các nhóm con hữu hạn sinh là đủ

::: proposition prop:cpct-order-local (Một tiêu chuẩn địa phương)
Một nhóm $G$ là sắp thứ tự được khi và chỉ khi mỗi nhóm con hữu hạn sinh của $G$ là sắp thứ tự được.
:::

::: proof
Một chiều đã được nói ở trên. Giả sử mỗi nhóm con hữu hạn sinh đều sắp thứ tự được.

*Bước 1, các ký hiệu mới.* Lấy một ký hiệu quan hệ $\prec$ và một hằng $c_g$ cho mỗi $g \in G$.

*Bước 2, các câu.* Cho $\Sigma$ chứa các tiên đề của thứ tự tuyến tính viết cho $\prec$, các câu $c_g \neq c_h$ với $g \neq h$, và các câu
$$ c_g \prec c_h \to c_{ugv} \prec c_{uhv} \qquad \text{với mọi } g, h, u, v \in G . $$

*Bước 3, một phần hữu hạn.* Phần ấy chứa các câu ứng với hữu hạn cách chọn $g, h, u, v$. Cho $H$ là nhóm con sinh bởi các phần tử này. Nhóm con $H$ hữu hạn sinh, và nó cũng chứa các tích $ugv$ và $uhv$.

*Bước 4, một mô hình của phần hữu hạn.* Lấy $H$ với một thứ tự bất biến. Cho $c_g$ giá trị $g$ với $g \in H$, và cho các hằng còn lại giá trị tùy ý. Phần hữu hạn đúng trong cấu trúc này.

Theo tính compact, có một mô hình $\mathfrak{M}$ của $\Sigma$. Với $g, h \in G$, đặt $g < h$ nếu $\mathfrak{M} \models c_g \prec c_h$. Như trong @thm:cpct-order-extension, đây là một thứ tự tuyến tính trên $G$, và loại câu cuối cùng làm cho nó bất biến.
:::

::: lean prop:cpct-order-local
:::

::: theorem thm:cpct-levi (Levi)
Một nhóm abel là sắp thứ tự được khi và chỉ khi nó không xoắn.
:::

::: proof
Mỗi nhóm sắp thứ tự được đều không xoắn. Cho $G$ là nhóm abel không xoắn. Theo @prop:cpct-order-local, chỉ cần sắp thứ tự một nhóm con hữu hạn sinh $H$. Theo @cor:fab-torsion-free, nhóm $H$ đẳng cấu với $\mathbb{Z}^n$, với một $n$ nào đó. Cho $P$ là tập các phần tử của $\mathbb{Z}^n$ khác $0$ và có tọa độ khác $0$ đầu tiên là dương. Đây là thứ tự từ điển. Tổng của hai phần tử của $P$ thuộc $P$: ta xét vị trí đầu tiên mà một trong hai phần tử khác $0$. Tính chất 2 của @lem:cpct-cone đúng, vì $x$ và $-x$ có các tọa độ đối nhau, và tính chất 3 đúng vì nhóm là abel.
:::

::: lean thm:cpct-levi
:::

Chẳng hạn, nhóm cộng của $\mathbb{C}$ sắp thứ tự được, và mỗi không gian vectơ trên $\mathbb{Q}$ cũng vậy. Nhưng trường $\mathbb{C}$ không có thứ tự nào tương thích với cả hai phép toán, vì $-1$ là một bình phương.

## Một nhóm không xoắn không có thứ tự

Với các nhóm không abel, điều kiện “không xoắn” là không đủ. Đặt
$$ K = \langle a, b : a^{-1} b a = b^{-1} \rangle . $$

::: example ex:cpct-klein (Nhóm với $a^{-1}ba = b^{-1}$)
*Một mô hình.* Trên $\mathbb{Z}^2$, định nghĩa một phép nhân bởi
$$ (m, n) \cdot (p, q) = (m + p, \; (-1)^p n + q) . $$
Phép nhân này kết hợp: cả hai cách nhân ba phần tử $(m, n)$, $(p, q)$, $(r, s)$ đều cho $(m + p + r, \; (-1)^{p + r} n + (-1)^r q + s)$. Phần tử đơn vị là $(0, 0)$, và nghịch đảo của $(m, n)$ là $(-m, -(-1)^m n)$. Vậy ta có một nhóm $W$. Với $a' = (1, 0)$ và $b' = (0, 1)$, ta được
$$ a'^{-1} b' a' = (-1, 1) \cdot (1, 0) = (0, -1) = b'^{-1} . $$

*Mô hình này chính là $K$.* Theo @thm:pres-dyck, có một đồng cấu từ $K$ tới $W$ với $a \mapsto a'$ và $b \mapsto b'$. Trong $K$, hệ thức cho $b a = a b^{-1}$ và cả $b a^{-1} = a^{-1} b^{-1}$, và từ hai đẳng thức này suy ra $b^{-1} a = a b$ và $b^{-1} a^{-1} = a^{-1} b$. Vậy ta có thể chuyển mọi chữ cái $a^{\pm 1}$ sang bên trái, và mỗi phần tử của $K$ có dạng $a^m b^n$. Ảnh của phần tử này là $a'^m b'^n = (m, n)$. Các cặp khác nhau có ảnh khác nhau, nên đồng cấu này là một đẳng cấu.

*Nhóm $K$ không xoắn.* Tọa độ thứ nhất của $(m, n)^k$ là $km$. Với $m \neq 0$, tọa độ này khác $0$ nếu $k \geq 1$. Với $m = 0$, lũy thừa ấy là $(0, kn)$, và nó chỉ bằng $(0, 0)$ khi $n = 0$.

*Nhóm $K$ không sắp thứ tự được.* Giả sử $<$ là một thứ tự bất biến. Ta có $b \neq 1$. Nếu $1 < b$, thì $1 < a^{-1} b a = b^{-1}$, nên $b < 1$, mâu thuẫn. Nếu $b < 1$, cùng bước ấy cho $b^{-1} < 1$, nên $1 < b$, lại mâu thuẫn.
:::

Chứng minh của phần cuối cần cả hai phía của phép nhân. Nhưng trên $K$ có một thứ tự mà chỉ phép nhân bên trái giữ nguyên (@exr:cpct-left-order). Về các nhóm tự do, xem @exr:cpct-free-orderable.

::: check chk:cpct-ordered-groups

1. Nhóm $\mathbb{Z} \times \mathbb{Z}/2$ có sắp thứ tự được không?
2. Nhóm $\mathbb{Z}$ có bao nhiêu thứ tự bất biến?
3. Trên $\mathbb{Z}^2$, xét thứ tự trong đó $(m, n) > 0$ nếu $n > 0$, hoặc nếu $n = 0$ và $m > 0$. Các phần tử dương là những phần tử nào? Ở đây có một đường thẳng như trong @fig:cpct-slope không?
:::

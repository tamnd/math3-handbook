---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/03-dot-product/exercises.md
source_hash: "25d37810"
translator: agent
reviewed_by: ""
---

::: exercise exr:dot-compute {level=1}
Tính các tích vô hướng.

(a) $(2, 3) \cdot (4, -1)$ (b) $(-1, 5) \cdot (5, 1)$ (c) $(0, 7) \cdot (3, -2)$ (d) $(3, 4) \cdot (3, 4)$
:::

::: exercise exr:dot-number-or-vector {level=1}
Cho $\mathbf{u} = (1, 2)$, $\mathbf{v} = (3, -1)$ và $\mathbf{w} = (2, 2)$. Với mỗi biểu thức, cho biết nó là một số, một vectơ, hay vô nghĩa. Tính các biểu thức có nghĩa.

(a) $\mathbf{u} \cdot \mathbf{v}$ (b) $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ (c) $\mathbf{u} \cdot (\mathbf{v} \cdot \mathbf{w})$ (d) $\mathbf{u} \cdot \mathbf{v} + \mathbf{w}$ (e) $(\mathbf{u} + \mathbf{v}) \cdot \mathbf{w}$ (f) $\lVert \mathbf{u} \rVert\,\mathbf{v}$

(g) Ali viết $\mathbf{u} \cdot \mathbf{v} = (3, -2)$. Hãy giải thích lỗi sai cho Ali trong một câu.
:::

::: exercise exr:dot-angles {level=1}
Tìm góc giữa các vectơ.

(a) $(1, 0)$ và $(1, 1)$ (b) $(1, \sqrt{3})$ và $(-1, \sqrt{3})$ (c) $(2, -1)$ và $(-4, 2)$
:::

::: exercise exr:dot-perpendicular-k {level=1}
(a) Tìm $k$ sao cho $(k, 3)$ và $(2, -4)$ vuông góc với nhau.

(b) Tìm mọi $k$ sao cho $(k, 2)$ và $(k, -8)$ vuông góc với nhau.
:::

::: exercise exr:dot-projection-basic {level=1}
Cho $\mathbf{u} = (5, 1)$. Tìm $\operatorname{proj}_{\mathbf{v}} \mathbf{u}$ với $\mathbf{v} = (1, 0)$, với $\mathbf{v} = (0, 1)$ và với $\mathbf{v} = (1, 1)$. Vẽ ba hình chiếu đó.
:::

::: exercise exr:dot-expand-rules {level=2}
Cho $\lVert \mathbf{u} \rVert = 3$, $\lVert \mathbf{v} \rVert = 2$ và $\mathbf{u} \cdot \mathbf{v} = -1$. Tính

(a) $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v})$; (b) $\lVert \mathbf{u} + \mathbf{v} \rVert$; (c) $(2\mathbf{u} - \mathbf{v}) \cdot (\mathbf{u} + 3\mathbf{v})$.

Với mỗi bước của (c), hãy nêu quy tắc của @prop:dot-rules được dùng.
:::

::: exercise exr:dot-triangle-angles {level=2}
Tìm ba góc của tam giác có các đỉnh $A = (0, 0)$, $B = (4, 0)$ và $C = (1, 3)$, làm tròn đến một phần mười độ. Kiểm tra rằng tổng của chúng bằng $180^\circ$.
:::

::: exercise exr:dot-rhombus {level=2}
Hình thoi có bốn cạnh dài bằng nhau. Gọi hai cạnh xuất phát từ một đỉnh của nó là $\mathbf{u}$ và $\mathbf{v}$, với $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$. Chứng minh rằng hai đường chéo của nó vuông góc với nhau.
:::

::: exercise exr:dot-sled-work {level=2}
Một chiếc xe trượt được kéo đi 40 m trên mặt tuyết phẳng bằng một sợi dây hợp với mặt đất góc $25^\circ$, với lực 60 N. Tính công, trước hết bằng $\lVert \mathbf{F} \rVert \, \lVert \mathbf{d} \rVert \cos\theta$, sau đó theo thành phần. Hai kết quả phải bằng nhau.
:::

::: exercise exr:dot-unit-perpendicular {level=2}
Tìm hai vectơ đơn vị vuông góc với $(3, 4)$.
:::

::: exercise exr:dot-split {level=2}
Viết $\mathbf{u} = (1, 7)$ thành $\mathbf{p} + \mathbf{q}$, trong đó $\mathbf{p}$ cùng phương với $\mathbf{v} = (1, 2)$ và $\mathbf{q}$ vuông góc với $\mathbf{v}$. Kiểm tra cả hai điều kiện.
:::

::: exercise exr:dot-same-product {level=2}
Cho $\mathbf{u} = (1, 1)$.

(a) Tìm hai vectơ khác nhau $\mathbf{v}$ và $\mathbf{w}$ sao cho $\mathbf{u} \cdot \mathbf{v} = \mathbf{u} \cdot \mathbf{w} = 4$.

(b) Mô tả mọi vectơ $\mathbf{x} = (x, y)$ sao cho $\mathbf{u} \cdot \mathbf{x} = 4$: các mũi tên của chúng vẽ từ $O$ có điểm cuối ở đâu?
:::

::: exercise exr:dot-median-length {level=3}
Trong tam giác $ABC$, gọi $M$ là trung điểm của $BC$, và đặt $a = BC$, $b = CA$, $c = AB$. Dùng @ex:dot-diagonals để chứng minh rằng
$$ AM^2 = \frac{2b^2 + 2c^2 - a^2}{4}. $$
Tìm độ dài đường trung tuyến $AM$ khi $a = 6$, $b = 5$ và $c = 7$.
:::

::: exercise exr:dot-sum-of-squares {level=3}
Áp dụng @rem:dot-bound cho $\mathbf{u} = (a, b)$ và $\mathbf{v} = (1, 1)$, rồi chứng minh rằng $(a + b)^2 \le 2(a^2 + b^2)$ với mọi số $a$ và $b$. Khi nào dấu bằng xảy ra?
:::

::: exercise exr:dot-bisector {level=3}
Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ khác $\mathbf{0}$ và không cùng phương, và đặt $\mathbf{w} = \lVert \mathbf{v} \rVert\,\mathbf{u} + \lVert \mathbf{u} \rVert\,\mathbf{v}$. Chứng minh rằng góc giữa $\mathbf{w}$ và $\mathbf{u}$ bằng góc giữa $\mathbf{w}$ và $\mathbf{v}$. Vậy $\mathbf{w}$ hướng dọc theo đường phân giác của góc giữa $\mathbf{u}$ và $\mathbf{v}$.
:::

::: exercise exr:dot-square-midpoints {level=3}
Cho $ABCD$ là một hình vuông, $M$ là trung điểm của $BC$, và $N$ là trung điểm của $CD$. Chứng minh rằng hai đoạn thẳng $AM$ và $BN$ vuông góc với nhau.
:::

::: exercise exr:dot-triangle-inequality {level=3}
Dùng @eq:dot-square-sum và @rem:dot-bound để chứng minh rằng $\lVert \mathbf{u} + \mathbf{v} \rVert \le \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$ với mọi vectơ $\mathbf{u}$ và $\mathbf{v}$. So sánh với @pit:sum-of-lengths của Chương 1.
:::

::: exercise exr:dot-altitudes {level=4 source=coxeter1967}
Các đường cao của một tam giác là ba đường thẳng đi qua một đỉnh và vuông góc với cạnh đối diện. Dùng tích vô hướng để chứng minh rằng ba đường cao của mọi tam giác đi qua một điểm.
:::

## Cùng thảo luận

1. Một số sách định nghĩa tích vô hướng bằng $\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$ rồi chứng minh công thức theo thành phần. Chương này đi theo chiều ngược lại. Hãy thảo luận xem mỗi cách phải chứng minh điều gì, và định nghĩa nào dùng được cho các vectơ có mười thành phần.
2. Giải thích cho một người bạn vì sao tích vô hướng của một vectơ với chính nó không bao giờ âm, còn tích vô hướng của hai vectơ khác nhau thì có thể âm.
3. Một người bạn nói: “Nếu $\mathbf{u} \cdot \mathbf{v} = 0$ thì $\mathbf{u} = \mathbf{0}$ hoặc $\mathbf{v} = \mathbf{0}$, giống như với các số.” Hãy tìm một phản ví dụ, và cùng nhau thống nhất phát biểu đúng.
4. Dự án: buộc một sợi dây vào một chiếc ô tô đồ chơi và kéo nó bằng một lực kế lò xo theo các góc khác nhau so với mặt sàn, trên cùng một quãng đường. Ghi lại số chỉ của lực kế và góc kéo, rồi so sánh các tích $\lVert \mathbf{F} \rVert \cos\theta$ ứng với các góc khác nhau.

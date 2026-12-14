---
title: Bài tập
source: content/S23-vectors-and-complex-numbers/04-lines/exercises.md
source_hash: "9f87997a"
translator: agent
reviewed_by: ""
---

::: exercise exr:line-points-on {level=1}
Đường thẳng $\ell$ có phương trình vectơ $\mathbf{r} = (2, -1) + t(3, 2)$.

(a) Tìm các điểm của $\ell$ ứng với $t = 0$, $t = 1$ và $t = -2$.

(b) Điểm $(8, 3)$ có nằm trên $\ell$ không? Điểm $(5, 2)$ có nằm trên $\ell$ không?
:::

::: exercise exr:line-through-two {level=1}
Cho $A = (1, 4)$ và $B = (3, -2)$. Viết một phương trình vectơ và các phương trình tham số của đường thẳng $AB$. Giá trị nào của $t$ cho trung điểm của $AB$? Điểm nào ứng với $t = 2$?
:::

::: exercise exr:line-normal-read {level=1}
Với đường thẳng $2x - 5y = 7$, hãy cho một vectơ pháp tuyến, một vectơ chỉ phương và một điểm. Sau đó viết một phương trình vectơ của đường thẳng.
:::

::: exercise exr:line-to-normal-form {level=1}
Viết mỗi đường thẳng sau dưới dạng phương trình $n_1 x + n_2 y = c$.

(a) $\mathbf{r} = (1, 2) + t(3, -1)$

(b) $\mathbf{r} = (0, -2) + t(1, 4)$
:::

::: exercise exr:line-parallel-perp {level=1}
Cho bốn đường thẳng: $\ell_1$ là $\mathbf{r} = (0, 1) + t(2, 3)$, $\ell_2$ là $3x - 2y = 5$, $\ell_3$ là $\mathbf{r} = (4, 0) + t(-3, 2)$, và $\ell_4$ là $2x + 3y = 1$. Những cặp nào song song, và những cặp nào vuông góc?
:::

::: exercise exr:line-distance-compute {level=1}
(a) Tìm khoảng cách từ $(1, 2)$ đến đường thẳng $5x - 12y = 6$.

(b) Tìm khoảng cách từ gốc tọa độ đến đường thẳng $x + y = 4$.
:::

::: exercise exr:line-meet-compute {level=2}
Tìm giao điểm của các đường thẳng $\mathbf{r} = (1, 0) + t(1, 2)$ và $\mathbf{r} = (0, 5) + s(1, -1)$, và kiểm tra rằng điểm đó nằm trên cả hai đường thẳng.
:::

::: exercise exr:line-same-or-not {level=2}
Cho $\ell$ là đường thẳng $\mathbf{r} = (1, 1) + t(2, -1)$. Với mỗi đường thẳng sau, hãy xác định nó trùng với $\ell$, song song và khác $\ell$, hay cắt $\ell$ tại một điểm.

(a) $\mathbf{r} = (5, -1) + s(-4, 2)$

(b) $\mathbf{r} = (3, 1) + s(-4, 2)$

(c) $\mathbf{r} = (3, 1) + s(1, 1)$
:::

::: exercise exr:line-angle-compute {level=2}
Chứng minh rằng góc giữa hai đường thẳng bằng góc giữa các vectơ pháp tuyến của chúng, nếu ta lấy góc này không lớn hơn $90^\circ$. Sau đó tìm góc giữa hai đường thẳng $x - 2y = 3$ và $3x + y = 1$.
:::

::: exercise exr:line-ship-speed {level=2}
Một con tàu rời điểm $(2, -1)$ lúc 12:00, và mỗi giờ nó thực hiện dịch chuyển bằng vectơ $(3, 4)$, tính theo km.

(a) Lúc 14:30 tàu ở đâu?

(b) Tàu đi với tốc độ bao nhiêu km/h?

(c) Bờ biển là đường thẳng $y = 11$. Khi nào và ở đâu tàu đến bờ?

(d) Viết một phương trình vectơ của đường đi, trong đó tham số là quãng đường đã đi, tính theo km.
:::

::: exercise exr:line-foot-compute {level=2}
Tìm chân đường vuông góc hạ từ $P = (5, 0)$ xuống đường thẳng $\mathbf{r} = (0, 1) + t(1, 1)$. Tìm khoảng cách từ $P$ đến đường thẳng theo hai cách: dùng chân đường vuông góc, và dùng @thm:distance-point-line.
:::

::: exercise exr:line-parallel-distance {level=2}
(a) Tìm khoảng cách giữa hai đường thẳng song song $3x + 4y = 2$ và $3x + 4y = 17$, tức là khoảng cách từ một điểm của đường thẳng này đến đường thẳng kia.

(b) Chứng minh rằng khoảng cách giữa hai đường thẳng $n_1 x + n_2 y = c_1$ và $n_1 x + n_2 y = c_2$ là $|c_1 - c_2| / \lVert \mathbf{n} \rVert$.
:::

::: exercise exr:line-reflect {level=2}
Ảnh đối xứng $P'$ của một điểm $P$ qua một đường thẳng là điểm có cùng chân đường vuông góc $F$ và $\overrightarrow{FP'} = -\overrightarrow{FP}$. Tìm ảnh đối xứng của $P = (5, 0)$ qua đường thẳng $x - y = -1$.
:::

::: exercise exr:line-two-ships {level=3}
Hai con tàu chuyển động với vận tốc không đổi. Tại thời điểm $t$, tính bằng giờ sau 12 giờ trưa, tàu 1 ở $(0, 0) + t(3, 1)$ và tàu 2 ở $(6, -2) + t(1, 3)$, tính theo km.

(a) Hai đường đi có cắt nhau không? Nếu có, cắt nhau ở đâu?

(b) Hai tàu có gặp nhau không?

(c) Khi nào hai tàu ở gần nhau nhất, và khi đó chúng cách nhau bao xa?
:::

::: exercise exr:line-bisectors {level=3}
Tìm tất cả các điểm cách đều đường thẳng $3x + 4y = 12$ và trục $x$. Chứng minh rằng các điểm đó tạo thành hai đường thẳng, và hai đường thẳng này vuông góc với nhau.
:::

::: exercise exr:line-triangle-area {level=3}
(a) Tìm diện tích tam giác có các đỉnh $A = (1, 1)$, $B = (5, 2)$ và $C = (2, 6)$, bằng nửa tích của đáy $AB$ với khoảng cách từ $C$ đến đường thẳng $AB$.

(b) Chứng minh rằng tam giác có $\overrightarrow{AB} = (u_1, u_2)$ và $\overrightarrow{AC} = (v_1, v_2)$ có diện tích $\tfrac{1}{2}|u_1 v_2 - u_2 v_1|$.
:::

::: exercise exr:line-sides {level=3}
Hai điểm $P$ và $Q$ không nằm trên đường thẳng $\ell$ được gọi là nằm cùng phía đối với $\ell$ khi đoạn thẳng $PQ$ không cắt $\ell$. Cho $\ell$ là đường thẳng $\mathbf{n} \cdot \mathbf{r} = c$. Chứng minh rằng $P$ và $Q$ nằm cùng phía đối với $\ell$ khi và chỉ khi hai số $\mathbf{n} \cdot \mathbf{p} - c$ và $\mathbf{n} \cdot \mathbf{q} - c$ cùng dấu.
:::

::: exercise exr:line-perp-bisector {level=3}
Cho $A$ và $B$ là hai điểm phân biệt. Chứng minh rằng các điểm $P$ thỏa mãn $PA = PB$ tạo thành đường thẳng
$$ 2(\mathbf{b} - \mathbf{a}) \cdot \mathbf{r} = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{a} \rVert^2, $$
đi qua trung điểm của $AB$ và vuông góc với $AB$. Tìm đường thẳng này với $A = (1, 2)$ và $B = (5, 4)$.
:::

::: exercise exr:bisectors-meet {level=4 source=coxeter1967}
Chứng minh rằng ba đường trung trực của ba cạnh của tam giác $ABC$ cùng đi qua một điểm $M$, và đường tròn tâm $M$ đi qua $A$ cũng đi qua $B$ và $C$. Tìm $M$ với $A = (0, 0)$, $B = (4, 0)$ và $C = (0, 2)$.
:::

## Cùng thảo luận

1. Một đường thẳng có thể được cho bằng một phương trình vectơ hoặc bằng một phương trình $n_1 x + n_2 y = c$. Với những bài toán nào trong chương này thì mỗi dạng tốt hơn? Hãy cùng một bạn lập một danh sách.
2. Hãy giải thích cho một người bạn, bằng một hình vẽ và không dùng công thức, vì sao các số 3 và 4 trong $3x + 4y = 12$ cho một hướng cắt ngang đường thẳng chứ không phải dọc theo nó.
3. Hai con tàu có đường đi cắt nhau chưa chắc đã gặp nhau. Người trực radar phải tính gì để cảnh báo va chạm, và vì sao giao điểm của hai đường đi là chưa đủ?
4. Dự án: trên bản đồ một thành phố, chọn một con đường thẳng và một ngôi nhà ở gần nó. Đặt một lưới ô vuông lên bản đồ, viết con đường dưới dạng một phương trình vectơ, và tính khoảng cách ngắn nhất từ ngôi nhà đến con đường. Đo khoảng cách đó trên bản đồ và so sánh.

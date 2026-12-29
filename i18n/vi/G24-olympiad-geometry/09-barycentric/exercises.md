---
title: "Bài tập"
source: content/G24-olympiad-geometry/09-barycentric/exercises.md
source_hash: "f14216fa"
translator: agent
reviewed_by: ""
---

Trước khi tính, hãy viết bộ ba của mỗi điểm bằng dấu hai chấm, và chỉ chuẩn hóa khi cần khoảng cách hoặc đường tròn. Hãy thử lại mỗi kết quả trên tam giác có các cạnh $14$, $15$, $13$.

::: exercise exr:bry-ten-points {level=1}
Viết tọa độ của mười điểm. Đó là các trung điểm $M_a$, $M_b$, $M_c$ của các cạnh và chân của ba đường cao. Tiếp theo là hai tiếp điểm trên $BC$: tiếp điểm $D$ của đường tròn nội tiếp và tiếp điểm $D'$ của đường tròn bàng tiếp góc $A$. Cuối cùng là hai tâm đường tròn bàng tiếp $I_b$ và $I_c$.
:::

::: exercise exr:bry-regions {level=1}
Trong các bộ ba $(2 : -1 : 1)$, $(1 : 1 : -3)$, $(-1 : -1 : 3)$, hai bộ ba nào là cùng một điểm? Chuẩn hóa mỗi bộ ba và tìm miền của nó trong @fig:bry-areas (b).
:::

::: exercise exr:bry-midline {level=1}
Chỉ ra rằng đường thẳng đi qua $M_b$ và $M_c$ có phương trình $x = y + z$. Chỉ ra rằng đường thẳng này song song với $BC$, và tìm giao điểm của nó với đường trung tuyến kẻ từ $A$.
:::

::: exercise exr:bry-incentre-distance {level=1}
Dùng @thm:bry-distance để chỉ ra rằng $\lvert AI \rvert^2 = bc(s - a)/s$.
:::

::: exercise exr:bry-euler-line {level=2}
Chỉ ra rằng $O$, $G$, $H$ thẳng hàng: trong định thức, hàng của $O$ bằng $\sigma (1, 1, 1)$ trừ đi hàng của $H$, trong đó $\sigma = S_A S_B + S_B S_C + S_C S_A$.
:::

::: exercise exr:bry-nagel-line {level=2}
Chỉ ra rằng $N_a = 3G - 2I$ với các bộ ba chuẩn hóa. Nếu bạn đã đọc Chương 6, hãy so sánh với @thm:hmt-nagel-line.
:::

::: exercise exr:bry-bisector-length {level=2}
Đường phân giác kẻ từ $A$ cắt $BC$ tại $(0 : b : c)$. Tìm độ dài của đường phân giác này bằng @thm:bry-distance, và so sánh với @cor:lgt-bisector.
:::

::: exercise exr:bry-euler-formula {level=2}
Tìm phương tích của $I$ đối với đường tròn ngoại tiếp. Dùng $abc = 4RK$ và $K = rs$ để suy ra $\lvert OI \rvert^2 = R^2 - 2Rr$ (@thm:tcc-euler-relation).
:::

::: exercise exr:bry-incircle-touch {level=2}
Thay $x = 0$ vào phương trình của đường tròn nội tiếp. Chỉ ra rằng kết quả là $\bigl( (s - b) y - (s - c) z \bigr)^2 = 0$, nên đường tròn nội tiếp chỉ cắt $BC$ tại $D$.
:::

::: exercise exr:bry-excircle {level=2}
Chỉ ra rằng phương tích của $A$, $B$, $C$ đối với đường tròn bàng tiếp góc $A$ lần lượt là $s^2$, $(s - c)^2$, $(s - b)^2$.
:::

::: exercise exr:bry-line-oi {level=3}
Cho $ABC$ là một tam giác không đều. Chỉ ra rằng đường thẳng $OI$ có phương trình $\sum bc(b - c)(s - a)\, x = 0$, trong đó tổng gồm ba số hạng, có được khi ta hoán vị vòng quanh các chữ cái. Đó là đường thẳng nào khi $b = c$?
:::

::: exercise exr:bry-bic-circle {level=3}
Chỉ ra rằng đường tròn đi qua $B$, $C$, $I$ ứng với bộ ba phương tích $(bc, 0, 0)$. Chỉ ra rằng $I_a$ nằm trên đường tròn này, và so sánh với @cor:tcc-incentre-excentre.
:::

::: exercise exr:bry-touch-area {level=3}
Gọi $D$, $E$, $F$ là các tiếp điểm của đường tròn nội tiếp. Chỉ ra rằng tam giác $DEF$ có diện tích $\tfrac{r}{2R}\, K$.
:::

::: exercise exr:bry-symmedian-squares {level=3}
Gọi $d_a$, $d_b$, $d_c$ là các khoảng cách đại số từ một điểm $P$ đến $BC$, $CA$, $AB$, dương ở phía chứa tam giác. Chỉ ra rằng $a d_a + b d_b + c d_c = 2K$ với mọi $P$. Sau đó chỉ ra rằng $d_a^2 + d_b^2 + d_c^2$ nhỏ nhất khi và chỉ khi $P$ là điểm Lemoine, và giá trị nhỏ nhất là $4K^2/(a^2 + b^2 + c^2)$.
:::

::: exercise exr:bry-newton-line {level=3}
Chứng minh @thm:cev-newton-line bằng tọa độ. Lấy ba trong bốn đường thẳng làm các đường thẳng chứa cạnh của $ABC$, và viết đường thẳng thứ tư là $px + qy + rz = 0$.
:::

::: exercise exr:bry-imo1991 {level=4 source=imo1991}
(IMO 1991, Bài 1 [@imo1991].) Cho tam giác $ABC$ có tâm đường tròn nội tiếp $I$. Các đường phân giác của các góc $A$, $B$, $C$ lần lượt cắt các cạnh đối diện tại $A'$, $B'$, $C'$. Chứng minh rằng
$$ \frac14 < \frac{\lvert AI \rvert \cdot \lvert BI \rvert \cdot \lvert CI \rvert}{\lvert AA' \rvert \cdot \lvert BB' \rvert \cdot \lvert CC' \rvert} \le \frac{8}{27} . $$
:::

## Cùng trao đổi

- Trong @ex:bry-imo2013, chứng minh bằng hình học thuần túy dùng một điểm $Z$ không hề xuất hiện trong lời giải bằng tọa độ. Trong một kỳ thi, bạn sẽ viết chứng minh nào, và vì sao?
- Dấu của một tọa độ cho biết điểm nằm ở phía nào của một đường thẳng. Hãy tìm trong chương này một bài toán mà ở đó ta dựa vào dấu của một số để phân biệt các trường hợp.
- Bạn sẽ dùng tâm nào trong @prop:bry-centres làm một đỉnh của một tam giác mới, rồi lấy tọa độ theo tam giác đó? Khi nào thì nên làm như vậy?

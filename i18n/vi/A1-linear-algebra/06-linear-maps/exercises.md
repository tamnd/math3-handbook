---
title: Bài tập
source: content/A1-linear-algebra/06-linear-maps/exercises.md
source_hash: "ad7fb3b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:which-linear {level=1}
Những ánh xạ nào sau đây là tuyến tính? Với mỗi ánh xạ không tuyến tính, hãy tìm các vectơ vi phạm một trong hai quy tắc.

1. $T(x, y) = (x + y,\ xy)$ trên $\mathbb{R}^2$
2. $T(x, y, z) = (2x - z,\ 0)$ từ $\mathbb{R}^3$ vào $\mathbb{R}^2$
3. $p \mapsto p(0) + p(1)$ từ $\mathcal{P}_2$ vào $\mathbb{R}$
4. $p \mapsto p^2$ từ $\mathcal{P}_1$ vào $\mathcal{P}_2$
5. $A \mapsto BA$ trên $\mathbb{R}^{2 \times 2}$, với một ma trận cố định $B$
6. $A \mapsto A^{\mathsf T}A$ trên $\mathbb{R}^{2 \times 2}$
:::

::: exercise exr:standard-matrices {level=1}
Tìm ma trận chính tắc của mỗi ánh xạ tuyến tính sau.

1. Phép quay mặt phẳng một góc $\theta$ ngược chiều kim đồng hồ.
2. Phép chiếu mặt phẳng lên đường thẳng $y = x$, biến $\mathbf{v}$ thành điểm gần nó nhất trên đường thẳng.
3. Ánh xạ $(x, y, z) \mapsto (x - y,\ 2z)$ từ $\mathbb{R}^3$ vào $\mathbb{R}^2$.
4. Ánh xạ $(x, y, z) \mapsto (z, x, y)$ từ $\mathbb{R}^3$ vào chính nó. Lập phương của nó là gì?
:::

::: exercise exr:matrix-in-bases {level=1}
Cho $T \colon \mathcal{P}_2 \to \mathbb{R}^2$ biến $p$ thành $(p(0), p(1))$.

1. Tìm ma trận của $T$ theo cơ sở $1, x, x^2$ của $\mathcal{P}_2$ và cơ sở chính tắc của $\mathbb{R}^2$.
2. Tìm ma trận của nó theo cơ sở $1, x, x(x - 1)$ của $\mathcal{P}_2$ và cơ sở chính tắc của $\mathbb{R}^2$.
3. Đọc hạt nhân của $T$ từ ma trận thứ hai, và kiểm tra định lý hạng và số khuyết.
:::

::: exercise exr:kernels-images {level=2}
Tìm hạt nhân và ảnh của mỗi ánh xạ sau, cùng số chiều của chúng. Kiểm tra định lý hạng và số khuyết trong từng trường hợp.

1. $D^2$, đạo hàm cấp hai, trên $\mathcal{P}_4$.
2. Vết trên $\mathbb{R}^{3 \times 3}$.
3. $A \mapsto A - A^{\mathsf T}$ trên $\mathbb{R}^{n \times n}$.
4. $X \mapsto MX$ trên $\mathbb{R}^{2 \times 2}$, với $M = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$.
:::

::: exercise exr:shift-polynomial {level=2}
Cho $S \colon \mathcal{P}_2 \to \mathcal{P}_2$ biến $p(x)$ thành $p(x + 1)$.

1. Chứng minh rằng $S$ tuyến tính, và tìm ma trận của nó theo cơ sở $1, x, x^2$.
2. Chứng minh rằng $S$ khả nghịch, và tìm ma trận của $S^{-1}$.
3. Tìm ma trận của phép lấy đạo hàm $D$ theo cơ sở $1,\ x + 1,\ (x + 1)^2$. So sánh nó với ma trận theo cơ sở $1, x, x^2$, và giải thích kết quả bằng đẳng thức $DS = SD$.
:::

::: exercise exr:x-derivative {level=2}
Cho $T \colon \mathcal{P}_3 \to \mathcal{P}_3$ biến $p$ thành $xp'$.

1. Tìm ma trận của $T$ theo cơ sở $1, x, x^2, x^3$.
2. Tìm hạt nhân và ảnh của $T$.
3. Với những số $c$ nào thì $T - cI$ là một đẳng cấu?
:::

::: exercise exr:projection-change {level=2}
Cho $T$ là phép chiếu mặt phẳng lên đường thẳng $y = 2x$.

1. Tìm ma trận của $T$ theo cơ sở $(1, 2)$, $(-2, 1)$.
2. Dùng @thm:change-of-basis để tìm ma trận chính tắc $A$ của nó.
3. Kiểm tra rằng $A^2 = A$, và giải thích điều này bằng hình vẽ.
:::

::: exercise exr:sequence-shifts {level=2}
Cho $L$ và $R$ là phép dịch trái và phép dịch phải trên không gian mọi dãy số ở @ex:linear-map-examples.

1. Chứng minh rằng $LR = I$ nhưng $RL \neq I$.
2. Tìm hạt nhân và ảnh của $L$, của $R$ và của $RL$.
3. Giải thích vì sao không có các toán tử $S$ và $T$ trên một không gian hữu hạn chiều với $ST = I$ và $TS \neq I$.
:::

::: exercise exr:isomorphism-basis {level=2}
Cho $T \colon V \to W$ là một đẳng cấu, và $\mathbf{v}_1, \dots, \mathbf{v}_k$ là các vectơ của $V$. Chứng minh:

1. nếu các $\mathbf{v}_i$ độc lập tuyến tính thì các $T\mathbf{v}_i$ cũng vậy;
2. nếu các $\mathbf{v}_i$ sinh ra $V$ thì các $T\mathbf{v}_i$ sinh ra $W$;
3. với mỗi không gian con hữu hạn chiều $U$ của $V$, tập $T(U)$ gồm các vectơ $T\mathbf{u}$ là một không gian con của $W$ với $\dim T(U) = \dim U$.
:::

::: exercise exr:affine-moves {level=2}
Dùng các ma trận cỡ $3 \times 3$ trong tọa độ thuần nhất.

1. Tìm ma trận của phép đối xứng qua đường thẳng $y = 1$.
2. Tìm ma trận của phép quay một góc $90^\circ$ ngược chiều kim đồng hồ quanh điểm $(1, 2)$.
3. Chứng minh rằng phép quay một góc $\theta$ quanh một điểm, theo sau bởi phép quay một góc $-\theta$ quanh một điểm khác, là một phép tịnh tiến.
:::

::: exercise exr:rank-nullity-second-proof {level=3}
Sau đây là chứng minh thứ hai của @thm:rank-nullity-maps. Cho $\mathbf{w}_1, \dots, \mathbf{w}_r$ là một cơ sở của $\operatorname{im} T$, chọn các $\mathbf{u}_i$ với $T\mathbf{u}_i = \mathbf{w}_i$, và cho $\mathbf{k}_1, \dots, \mathbf{k}_q$ là một cơ sở của $\ker T$. Chứng minh rằng $\mathbf{u}_1, \dots, \mathbf{u}_r, \mathbf{k}_1, \dots, \mathbf{k}_q$ là một cơ sở của $V$. Vì sao chứng minh này cần biết trước rằng $\operatorname{im} T$ hữu hạn chiều?
:::

::: exercise exr:kernel-equals-image {level=3}
1. Chứng minh rằng không có ánh xạ tuyến tính $T \colon \mathbb{R}^3 \to \mathbb{R}^3$ nào có $\ker T = \operatorname{im} T$.
2. Tìm một ánh xạ tuyến tính $T \colon \mathbb{R}^4 \to \mathbb{R}^4$ với $\ker T = \operatorname{im} T$.
3. Chứng minh rằng $\ker T = \operatorname{im} T$ kéo theo $T^2 = 0$, và $T^2 = 0$ kéo theo $\operatorname{im} T \subseteq \ker T$.
:::

::: exercise exr:product-rank {level=3 lean=true}
Cho $T \colon V \to W$ và $S \colon W \to U$ là các ánh xạ tuyến tính, với $V$ hữu hạn chiều.

1. Chứng minh rằng $\operatorname{rank}(ST) \le \operatorname{rank} S$ và $\operatorname{rank}(ST) \le \operatorname{rank} T$.
2. Suy ra $\operatorname{rank}(AB) \le \min(\operatorname{rank} A, \operatorname{rank} B)$ với các ma trận.
3. Tìm các ma trận $A$ và $B$ cỡ $2 \times 2$ có hạng 1 với $AB = 0$.
:::

::: exercise exr:st-and-ts {level=3 lean=true}
Cho $T \colon V \to W$ và $S \colon W \to V$ là các ánh xạ tuyến tính. Giả sử $ST\mathbf{v} = \lambda\mathbf{v}$ với một số $\lambda \neq 0$ và một vectơ $\mathbf{v} \neq \mathbf{0}$.

1. Chứng minh rằng $T\mathbf{v} \neq \mathbf{0}$ và $TS(T\mathbf{v}) = \lambda\,T\mathbf{v}$.
2. Chỉ ra bằng một ví dụ với $V = \mathbb{R}^2$ và $W = \mathbb{R}$ rằng khẳng định sai khi $\lambda = 0$.

Chương 8 gọi một số $\lambda$ như vậy là một trị riêng. Bài tập này cho thấy $ST$ và $TS$ có cùng các trị riêng khác không.
:::

::: exercise exr:space-of-maps {level=3}
Cho $V$ và $W$ có các cơ sở $\mathcal{B}$ gồm $n$ vectơ và $\mathcal{C}$ gồm $m$ vectơ.

1. Chứng minh rằng $T \mapsto [T]_{\mathcal{C}\mathcal{B}}$ là một đẳng cấu từ $\mathcal{L}(V, W)$ vào $\mathbb{R}^{m \times n}$.
2. Suy ra $\dim \mathcal{L}(V, W) = mn$.
3. Mô tả các ánh xạ tuyến tính ứng với các ma trận có một phần tử bằng 1 và mọi phần tử khác bằng 0.
:::

::: exercise exr:rank-normal-form {level=3}
Cho $T \colon V \to W$ là ánh xạ tuyến tính hạng $r$, với $\dim V = n$ và $\dim W = m$.

1. Tìm các cơ sở $\mathcal{B}$ của $V$ và $\mathcal{C}$ của $W$ sao cho $[T]_{\mathcal{C}\mathcal{B}}$ có các phần tử bằng $1$ ở các vị trí $(1, 1), \dots, (r, r)$ và bằng $0$ ở mọi vị trí khác. Hãy dùng chứng minh của @thm:rank-nullity-maps.
2. Suy ra hai ma trận $A$ và $B$ cỡ $m \times n$ có cùng hạng khi và chỉ khi $B = Q^{-1}AP$ với các ma trận khả nghịch $P$ và $Q$ nào đó.
:::

::: exercise exr:hermite-interpolation {level=3}
Cho $H \colon \mathcal{P}_3 \to \mathbb{R}^4$ biến $p$ thành $(p(0), p'(0), p(1), p'(1))$.

1. Chứng minh rằng $H$ là một đẳng cấu. Chỉ cần chứng minh rằng hạt nhân của nó là $\{\mathbf{0}\}$.
2. Tìm đa thức $p$ với $Hp = (1, 0, 0, 0)$.
3. Giải thích ý nghĩa của kết quả đối với một đường cong phải đi qua hai điểm với độ dốc cho trước, như trong thiết kế phông chữ và thân xe ô tô.
:::

::: exercise exr:sylvester-rank {level=4 lean=true source=hornjohnson2013}
Cho $A$ là ma trận cỡ $m \times n$ và $B$ là ma trận cỡ $n \times p$. Chứng minh [bất đẳng thức hạng Sylvester]{.idx}
$$ \operatorname{rank} A + \operatorname{rank} B - n \le \operatorname{rank}(AB) . $$
Áp dụng @thm:rank-nullity-maps cho ánh xạ của $A$ trên không gian con $C(B)$, có ảnh là $C(AB)$. Suy ra $AB = 0$ kéo theo $\operatorname{rank} A + \operatorname{rank} B \le n$, và với mỗi $r \le n$, tìm các ma trận có $AB = 0$ và đạt dấu bằng.
:::

::: exercise exr:rodrigues-rotation {level=4 compute=true source=foley1990}
Cho $\mathbf{k}$ là một vectơ đơn vị của $\mathbb{R}^3$, và $K$ là ma trận của $\mathbf{v} \mapsto \mathbf{k} \times \mathbf{v}$ ở @ex:standard-matrix.

1. Viết $\mathbf{v} = (\mathbf{k} \cdot \mathbf{v})\mathbf{k} + \mathbf{v}_\perp$, với $\mathbf{v}_\perp$ trực giao với $\mathbf{k}$. Chứng minh rằng phép quay một góc $t$ quanh trục $\mathbf{k}$ biến $\mathbf{v}$ thành
$$ (\cos t)\,\mathbf{v} + (\sin t)\,\mathbf{k} \times \mathbf{v} + (1 - \cos t)(\mathbf{k} \cdot \mathbf{v})\,\mathbf{k} . $$
2. Suy ra công thức Rodrigues cho ma trận của nó, $R = (\cos t)I + (\sin t)K + (1 - \cos t)\,\mathbf{k}\mathbf{k}^{\mathsf T}$.
3. Tính $R$ cho phép quay một góc $120^\circ$ quanh trục đi qua $(1, 1, 1)$, và chứng minh rằng nó biến $\mathbf{e}_1$ thành $\mathbf{e}_2$, $\mathbf{e}_2$ thành $\mathbf{e}_3$ và $\mathbf{e}_3$ thành $\mathbf{e}_1$.
4. Viết một chương trình trả về ma trận cỡ $4 \times 4$ của phép quay một góc $t$ quanh đường thẳng đi qua điểm $\mathbf{c}$ với hướng $\mathbf{k}$. Kiểm tra nó: các điểm của đường thẳng không được dịch chuyển, và ma trận áp dụng ba lần với $t = 120^\circ$ phải cho ma trận đơn vị.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao phép lấy đạo hàm là một ánh xạ tuyến tính, và vì sao hằng số tích phân là hạt nhân của nó. Những quy tắc nào của giải tích chính là hai quy tắc của tính tuyến tính?
- Thảo luận với bạn cùng nhóm xem ma trận là gì: một bảng số, hay một ánh xạ tuyến tính viết theo hai cơ sở. Điều gì thay đổi khi các cơ sở thay đổi, và điều gì giữ nguyên?
- Giải thích bằng hình vẽ vì sao phép tịnh tiến mặt phẳng không tuyến tính, và thêm một tọa độ làm cho nó tuyến tính như thế nào.
- Một dự án nhỏ: viết chương trình vẽ một hình lập phương theo phối cảnh từ nhiều vị trí camera, dùng các ma trận của @sec:graphics, rồi in các hình ra. Tìm các điểm tụ của các cạnh.

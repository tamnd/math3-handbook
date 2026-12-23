---
title: Mô hình Descartes
source: content/G2-classical-geometry/01-hilbert-axioms/06-hax-cartesian.md
source_hash: "691959ac"
translator: agent
reviewed_by: ""
---

Cho đến giờ, các tiên đề đã có những mô hình nhỏ mà chưa có mô hình lớn nào. Mục này kiểm tra rằng $\mathbb{R}^2$ là một mặt phẳng Hilbert, điều này chứng minh các tiên đề phi mâu thuẫn nếu các số thực phi mâu thuẫn. Sau đó mục thay đổi một quan hệ để chứng tỏ rằng c.g.c không suy ra từ các tiên đề khác.

::: theorem thm:hax-cartesian-model (Mặt phẳng Descartes) {lean="none: chứng minh cần kiểm tra từng tiên đề của mặt phẳng Hilbert trong tọa độ, và chứng minh này dài"}
Cho các điểm là các phần tử của $\mathbb{R}^2$, và các đường thẳng là các tập $\{ (x, y) : ax + by = c \}$ với $(a, b) \ne (0, 0)$. Cho $B$ nằm giữa $A$ và $C$ khi $B = A + t(C - A)$ với một $t$ nào đó thỏa $0 < t < 1$. Cho các đoạn thẳng bằng nhau khi chúng có cùng độ dài $\lVert B - A \rVert$, và các góc bằng nhau khi chúng có cùng số đo, trong đó $\angle BAC$ có số đo $\arccos \frac{(B - A) \cdot (C - A)}{\lVert B - A \rVert \, \lVert C - A \rVert}$ tính bằng độ. Đây là một mặt phẳng Hilbert, có một số đo độ, trong đó tiên đề Playfair và tiên đề Archimedes đúng.
:::

::: proof
Liên thuộc. Hai điểm phân biệt nằm trên đúng một đường thẳng: các hệ số $(a, b, c)$ là nghiệm của hai phương trình tuyến tính, và các nghiệm tạo thành một đường thẳng đi qua gốc của $\mathbb{R}^3$, cho ra một tập. Một đường thẳng chứa vô hạn điểm, và $(0, 0)$, $(1, 0)$, $(0, 1)$ không thẳng hàng.

Thứ tự. Một đường thẳng là ảnh của $s \mapsto P + s\mathbf{v}$ với một điểm $P$ nằm trên nó và một vectơ $\mathbf{v} \ne \mathbf{0}$. Một điểm nằm giữa hai điểm khác đúng khi giá trị $s$ của nó nằm giữa các giá trị của chúng. Vậy B1, B2 và B3 là các sự kiện về thứ tự của $\mathbb{R}$. Với tiên đề Pasch, cho $\ell$ là đường thẳng $f(x, y) = 0$ với $f(x, y) = ax + by - c$. Khi đó
$$f(A + t(C - A)) = (1 - t) f(A) + t f(C),$$
nên với $A$ và $C$ nằm ngoài $\ell$, đoạn thẳng $AC$ gặp $\ell$ đúng khi $f(A)$ và $f(C)$ trái dấu. Nếu $\ell$ gặp $AB$, thì $f(A)$ và $f(B)$ trái dấu, và $f(C) \ne 0$ cùng dấu với một trong hai số đó và trái dấu với số kia. Vậy $\ell$ gặp $AC$ hoặc $BC$.

Sự bằng nhau. Với C1, cho tia có gốc $C$ và hướng là vectơ đơn vị $\mathbf{u}$. Các điểm của nó là $C + s\mathbf{u}$ với $s \ge 0$, ở khoảng cách $s$ đến $C$, nên $s = \lVert B - A \rVert$ cho điểm duy nhất. C2 và C5 đúng vì bằng nhau nghĩa là các con số bằng nhau. Với C3, nếu $B = A + t(C - A)$, thì $\lVert B - A \rVert = t \lVert C - A \rVert$ và $\lVert C - B \rVert = (1 - t)\lVert C - A \rVert$, nên các độ dài cộng được dọc theo một đoạn thẳng. Với C4, quay hướng của tia một góc $+\theta$ và một góc $-\theta$; với $0 < \theta < 180$, đúng một trong hai tia mới nằm ở phía đã cho. Với C6, tích vô hướng cho định lý côsin
$$\lVert C - B \rVert^2 = \lVert B - A \rVert^2 + \lVert C - A \rVert^2 - 2 \lVert B - A \rVert \, \lVert C - A \rVert \cos \angle BAC.$$
Vậy hai cạnh và góc xen giữa chúng xác định cạnh thứ ba. Khi đó ba cạnh xác định côsin của hai góc còn lại, theo cùng định lý đó.

Số đo trong phát biểu có bốn tính chất của một số đo độ. Các đường song song với $ax + by = c$ là các đường thẳng $ax + by = c'$ với $c' \ne c$, và đúng một trong số chúng đi qua một điểm cho trước nằm ngoài đường thẳng, nên tiên đề Playfair đúng. Tiên đề Archimedes đúng vì các số thực có cùng tính chất đó.
:::

Chứng minh có một công dụng thứ hai. Nó cho thấy mỗi tiên đề phụ thuộc vào các số thực như thế nào. Trong C1, ta cần độ dài $\lVert B - A \rVert$ làm một tọa độ trên tia, và điều này cần đến căn bậc hai.

::: example ex:hax-rational-not-hilbert (Mặt phẳng hữu tỉ không phải là một mặt phẳng Hilbert)
Trong mặt phẳng hữu tỉ của @ex:hax-rational-plane, với quan hệ nằm giữa như trong $\mathbb{R}^2$, các tiên đề liên thuộc và thứ tự đúng, với cùng các chứng minh. C1 không đúng. Trên tia từ $(0, 0)$ qua $(1, 1)$, điểm ở khoảng cách $1$ đến $(0, 0)$ là $(1/\sqrt{2}, 1/\sqrt{2})$, vốn không hữu tỉ.
:::

Các tiên đề liên thuộc, thứ tự và bằng nhau của Hilbert cũng không làm cho các đường tròn gặp nhau. Có những mặt phẳng Hilbert thỏa tiên đề Playfair trong đó một đường thẳng đi qua một điểm bên trong một đường tròn mà không gặp đường tròn, và hai đường tròn lẽ ra phải gặp nhau thì không gặp [@greenberg2010]. Nhóm tiên đề thứ năm của Hilbert lấp các lỗ hổng này. Tiên đề Archimedes là một trong số đó, và tiên đề kia là một tiên đề đầy đủ. Nó nói rằng ta không thể thêm các điểm và đường thẳng mới vào mặt phẳng sao cho hệ lớn hơn vẫn thỏa mãn các tiên đề khác. Với cả năm nhóm, chỉ có một mô hình.

::: theorem thm:hax-categorical (Một mô hình) {lean="none: phát biểu dùng tiên đề đầy đủ, mà thư viện này chưa định nghĩa"}
Mỗi mặt phẳng Hilbert thỏa mãn tiên đề Playfair, tiên đề Archimedes và tiên đề đầy đủ đều đẳng cấu với mặt phẳng Descartes của @thm:hax-cartesian-model.
:::

Ta không chứng minh điều này. Chứng minh định nghĩa một tích của các đoạn thẳng và dùng nó để dựng một trường từ các đoạn thẳng của một đường thẳng [@hartshorne2000, Chapter 4]. Tiên đề Archimedes làm cho trường này là một trường con của $\mathbb{R}$, và tiên đề đầy đủ làm cho nó là toàn bộ $\mathbb{R}$.

## Mặt phẳng taxi

Giữ nguyên các điểm, các đường thẳng, quan hệ nằm giữa và sự bằng nhau của các góc của $\mathbb{R}^2$, và thay đổi sự bằng nhau của các đoạn thẳng: cho $AB \cong CD$ khi $d_T(A, B) = d_T(C, D)$, với [khoảng cách taxi]{.idx}
$$d_T(P, Q) = \lvert p_1 - q_1 \rvert + \lvert p_2 - q_2 \rvert.$$
Đây là quãng đường một chiếc taxi chạy trong một thành phố có các khu nhà hình vuông [@krause1975].

::: proposition prop:hax-taxicab-sas (Trường hợp c.g.c là độc lập) {lean="none: phát biểu dùng mặt phẳng taxi, mà thư viện này chưa định nghĩa"}
Mặt phẳng taxi thỏa mãn các tiên đề liên thuộc và thứ tự và các tiên đề C1 đến C5, và nó không thỏa mãn c.g.c.
:::

::: proof
Chỉ có sự bằng nhau của các đoạn thẳng thay đổi, nên chỉ cần kiểm tra C1, C2 và C3. Trên tia $C + s\mathbf{u}$, $s \ge 0$, khoảng cách $d_T(C, C + s\mathbf{u}) = s (\lvert u_1 \rvert + \lvert u_2 \rvert)$ tăng từ $0$ tỉ lệ với $s$, nên C1 đúng. C2 đúng vì sự bằng nhau lại là sự bằng nhau của các con số. Với C3, trên một đoạn thẳng, khoảng cách $d_T$ cũng tỉ lệ với tham số $t$, nên các độ dài cộng được.

Với c.g.c, lấy các tam giác của @fig:hax-taxicab. Trong tam giác thứ nhất, $A = (0, 0)$, $B = (-1, 1)$ và $C = (1, 1)$. Trong tam giác thứ hai, $A' = (0, 0)$, $B' = (0, 2)$ và $C' = (2, 0)$. Cả hai đều có một góc vuông tại $A$ và tại $A'$, và $d_T(A, B) = d_T(A, C) = d_T(A', B') = d_T(A', C') = 2$. Nhưng $d_T(B, C) = 2$ và $d_T(B', C') = 4$.
:::

::: figure fig:hax-taxicab {fig=g2-hax-taxicab width=1}
Trường hợp c.g.c không đúng với khoảng cách taxi. (a) Các cạnh góc vuông của tam giác vuông tại $A$ có độ dài taxi 2, và cạnh thứ ba cũng vậy. (b) Các cạnh góc vuông của tam giác vuông tại $A'$ cũng có độ dài 2, nhưng cạnh thứ ba có độ dài 4.
:::

Vậy c.g.c độc lập với các tiên đề khác của một mặt phẳng Hilbert: nó không đúng trong mặt phẳng taxi và đúng trong $\mathbb{R}^2$. Đây là lý do Hilbert lấy nó làm một tiên đề.

::: check chk:hax-cartesian
1. Tính $d_T((1, 2), (-2, 4))$ và khoảng cách Euclid giữa cùng hai điểm đó.
2. Đường thẳng $2x - y = 1$ có gặp đoạn thẳng từ $(0, 0)$ đến $(2, 1)$ không? Hãy dùng phép thử dấu trong chứng minh của tiên đề Pasch.
3. Trong mặt phẳng taxi, hãy tìm điểm trên tia từ $(0, 0)$ qua $(1, 2)$ ở khoảng cách taxi $6$ đến $(0, 0)$.
:::

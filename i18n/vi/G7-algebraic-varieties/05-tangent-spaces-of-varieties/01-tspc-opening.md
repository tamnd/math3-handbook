---
title: "Một chỗ gãy không cần đạo hàm"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/01-tspc-opening.md
source_hash: "19589705"
translator: agent
reviewed_by: ""
---


## Các đường thẳng đi qua một điểm

Một đường thẳng tiếp xúc với một đường cong tại $p$ nếu nó gặp đường cong ở đó với một không điểm kép. Để làm việc này ta chỉ cần các đa thức. Lấy mặt nón $X = V(F) \subseteq \mathbb{A}^3$ với $F = xz - y^2$, và một đường thẳng đi qua một điểm $p$ của $X$ theo hướng $v = (a, b, c) \ne 0$. Ta thế các điểm $p + tv$ của nó vào phương trình và nhìn các lũy thừa của $t$.

Tại $p = (1, 1, 1)$ ta được
$$ F(p + tv) = (1 + ta)(1 + tc) - (1 + tb)^2 = t(a + c - 2b) + t^2(ac - b^2) . $$ {#eq:tspc-cone-line}
Không có hạng tử tự do, vì $p$ nằm trên $X$. Đường thẳng có một không điểm kép tại $t = 0$ khi và chỉ khi $a + c = 2b$. Các hướng này lập thành một mặt phẳng, mặt phẳng tiếp xúc tại $p$. Trong đặc số $2$ điều kiện là $a + c = 0$, và đó cũng là một mặt phẳng.

Tại đỉnh $o = (0, 0, 0)$ ta được $F(tv) = t^2(ac - b^2)$. Bây giờ mọi đường thẳng đi qua $o$ đều có ít nhất một không điểm kép, kể cả những đường thẳng rời mặt nón ngay lập tức. Vậy điều kiện chọn ra cả $k^3$ chứ không phải một mặt phẳng.

Mặt này có số chiều $2$ ở mọi nơi, vậy tại đỉnh có quá nhiều hướng tiếp xúc. Chương này đo bước nhảy từ $2$ lên $3$.

## Các đường cong phẳng

::: example ex:tspc-orders (Cấp tiếp xúc tại gốc tọa độ)
Cho $\operatorname{char} k \ne 2$, và cho $v = (a, b) \ne 0$. Ta thế $(ta, tb)$ vào phương trình của ba đường cong đi qua gốc tọa độ (@fig:tspc-lines).

- Parabol $y - x^2 = 0$ cho $tb - t^2a^2$. Không điểm là đơn, trừ trên đường thẳng $b = 0$, nơi nó là kép. Vậy có một tiếp tuyến, trục $x$.
- Điểm nút $y^2 - x^2 - x^3 = 0$ cho $t^2(b^2 - a^2) - t^3a^3$. Mọi đường thẳng đều có ít nhất một không điểm kép. Hai đường thẳng $b = \pm a$ có một không điểm bội ba. Chúng là các tiếp tuyến của hai cung cắt nhau tại gốc tọa độ.
- Điểm lùi $y^2 - x^3 = 0$ cho $t^2b^2 - t^3a^3$. Mọi đường thẳng đều có ít nhất một không điểm kép, và $b = 0$ có một không điểm bội ba.
:::

::: figure fig:tspc-lines {fig=g7-tspc-lines width=0.95}
Các đường thẳng đi qua gốc tọa độ và cấp tiếp xúc của chúng với một parabol, một điểm nút và một điểm lùi. Các đường nét đứt có cấp cao hơn một đường thẳng tổng quát.
:::

Với parabol các hướng tiếp xúc lập thành một đường thẳng, còn với hai đường cong kia chúng lập thành mặt phẳng $k^2$. Tại điểm nút hai cung của đường cong cắt nhau. Tại điểm lùi không có gì cắt nhau, vậy mà đạo hàm vẫn phát hiện một chỗ gãy: mọi đạo hàm cấp một của $y^2 - x^3$ đều là $0$ tại gốc tọa độ.

Các đường thẳng có một không điểm cấp $3$ trở lên cho thông tin tinh hơn, và Chương 6 dùng nó. Trong chương này chỉ phần tuyến tính là đáng kể.

::: check chk:tspc-opening
1. Đường thẳng đi qua $(1, 1)$ theo những hướng nào thì tiếp xúc với đường cong có điểm lùi $y^2 = x^3$ tại điểm này? Hãy xem cả các đặc số $2$ và $3$.
2. Tìm mọi đường thẳng đi qua gốc tọa độ mà trên đó $x^2 + y^2 - 2x$ có ít nhất một không điểm kép tại gốc, trong mọi đặc số.
3. Đường thẳng $\{ (0, 0, t) \}$ nằm trên mặt nón $xz = y^2$. Không điểm của $F(tv)$ trên đường thẳng này có cấp nào, và đường thẳng này có phải là một tiếp tuyến tại điểm $(0, 0, 1)$ không?
:::

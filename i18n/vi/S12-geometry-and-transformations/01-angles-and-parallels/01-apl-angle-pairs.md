---
title: "Các cặp góc"
source: content/S12-geometry-and-transformations/01-angles-and-parallels/01-apl-angle-pairs.md
source_hash: "f15664a4"
translator: agent
reviewed_by: ""
---

Một góc có một đỉnh và hai cạnh. Khi đỉnh là $B$ và hai cạnh đi qua các điểm $A$ và $C$, ta viết $\angle ABC$ cho góc đó. Chữ cái của đỉnh luôn ở giữa. Vậy $\angle ABC$ và $\angle CBA$ là cùng một góc, nhưng $\angle BAC$ là một góc có đỉnh tại $A$. Ta cũng viết $\angle ABC$ cho số đo của góc, như trong $\angle ABC = 65^\circ$. Một chữ cái thường trong một góc, như $x$, là số đo của góc theo độ.

## Hai sự kiện từ S7

Ở S7 bạn đã đo các góc và tìm ra hai sự kiện. Ta dùng chúng trong mọi mục.

- Các góc trên một đường thẳng tại một điểm có tổng bằng $180^\circ$ (@prop:prot-on-a-line).
- Các góc quanh một điểm có tổng bằng $360^\circ$ (@prop:prot-around-point).

Một góc bẹt là nửa vòng quay, và một vòng quay trọn là hai nửa vòng quay.

## Góc bù nhau và góc phụ nhau

Hai góc gộp lại tạo thành một góc bẹt có một tên gọi. Hai góc có thể có chung một cạnh, hoặc chúng có thể ở những chỗ khác nhau.

::: definition def:apl-supplementary (Góc bù nhau)
Hai góc là **góc bù nhau** nếu số đo của chúng có tổng bằng $180^\circ$. Mỗi góc là góc bù của góc kia.
:::

::: definition def:apl-complementary (Góc phụ nhau)
Hai góc là **góc phụ nhau** nếu số đo của chúng có tổng bằng $90^\circ$. Mỗi góc là góc phụ của góc kia.
:::

@fig:apl-pairs cho thấy ba cặp góc. Ở (a), hai góc có chung một cạnh và hai cạnh còn lại tạo thành một đường thẳng, nên chúng bù nhau theo sự kiện thứ nhất của S7. Ở (b), các góc $120^\circ$ và $60^\circ$ ở những chỗ khác nhau, nhưng chúng cũng bù nhau, vì $120 + 60 = 180$. Ở (c), một tia chia một góc vuông thành $35^\circ$ và $55^\circ$, hai góc phụ nhau.

::: figure fig:apl-pairs {fig=s12-apl-pairs width=0.95}
(a) Hai góc trên một đường thẳng: $50^\circ$ và $130^\circ$ bù nhau. (b) Hai góc bù nhau ở những chỗ khác nhau. (c) $35^\circ$ và $55^\circ$ lấp đầy một góc vuông, nên chúng phụ nhau.
:::

Để tìm góc bù, lấy $180^\circ$ trừ đi góc đó. Góc bù của $70^\circ$ là $180^\circ - 70^\circ = 110^\circ$. Để tìm góc phụ, lấy $90^\circ$ trừ đi góc đó. Góc phụ của $70^\circ$ là $20^\circ$.

::: pitfall pit:apl-no-complement (Không phải góc nào cũng có góc phụ)
Góc phụ của $120^\circ$ sẽ là $90^\circ - 120^\circ = -30^\circ$. Một góc không có số đo âm, nên một góc $120^\circ$ không có góc phụ. Chỉ một góc nhỏ hơn $90^\circ$ mới có góc phụ. Tương tự, chỉ một góc nhỏ hơn $180^\circ$ mới có góc bù.
:::

## Góc chưa biết và phương trình

Khi một góc chưa biết, hãy gọi số đo của nó là $x$. Khi đó một sự kiện về góc cho ta một phương trình, và bạn giải phương trình bằng các bước biến đổi của S11. Cuối cùng, hãy đặt đáp số trở lại vào hình, và kiểm tra sự kiện đó.

::: example ex:apl-on-a-line (Một góc chưa biết trên một đường thẳng)
Một tia đứng trên một đường thẳng và tạo ra các góc $(2x + 30)^\circ$ và $x^\circ$. Tìm cả hai góc.

Hai góc nằm trên một đường thẳng, nên chúng bù nhau:
$$(2x + 30) + x = 180.$$
Khi đó $3x + 30 = 180$. Trừ $30$ ở cả hai vế: $3x = 150$. Nhân cả hai vế với $\frac{1}{3}$: $x = 50$. Các góc là $2 \cdot 50 + 30 = 130$ độ và $50$ độ. Kiểm tra: $130 + 50 = 180$.
:::

::: example ex:apl-round-point (Các góc chưa biết quanh một điểm)
Bốn tia xuất phát từ một điểm tạo ra các góc $x^\circ$, $(x + 20)^\circ$, $2x^\circ$ và $100^\circ$. Tìm $x$.

Bốn góc đi quanh điểm đó đúng một vòng, nên chúng có tổng bằng $360^\circ$:
$$x + (x + 20) + 2x + 100 = 360.$$
Thu gọn các hạng tử đồng dạng: $4x + 120 = 360$. Khi đó $4x = 240$ và $x = 60$. Bốn góc là $60^\circ$, $80^\circ$, $120^\circ$ và $100^\circ$. Kiểm tra: $60 + 80 + 120 + 100 = 360$.
:::

Phương trình trong mỗi ví dụ đến từ một sự kiện, không phải từ dáng vẻ của hình.

::: check chk:apl-pairs
1. Tìm góc bù và góc phụ của $34^\circ$.
2. Các góc $95^\circ$ và $85^\circ$ có bù nhau không? Chúng có phải có chung một cạnh không?
3. Hai góc trên một đường thẳng là $x^\circ$ và $(3x - 20)^\circ$. Tìm cả hai góc.
4. Một góc lớn hơn góc bù của nó $30^\circ$. Tìm góc đó.
:::

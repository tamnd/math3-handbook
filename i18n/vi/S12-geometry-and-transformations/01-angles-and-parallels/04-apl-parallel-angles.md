---
title: "Góc trên hai đường thẳng song song"
source: content/S12-geometry-and-transformations/01-angles-and-parallels/04-apl-parallel-angles.md
source_hash: "5b228370"
translator: agent
reviewed_by: ""
---

Trong S7, hai đường thẳng trên một trang giấy phẳng là song song khi chúng không bao giờ gặp nhau, dù ta vẽ chúng dài đến đâu (@fig:pla-meet-or-not). Bây giờ ta làm cho câu này chính xác, rồi ta tìm tám góc của một cát tuyến cắt hai đường thẳng song song.

## Hai đường thẳng song song

::: definition def:apl-parallel (Hai đường thẳng song song)
Hai đường thẳng $l$ và $m$ là song song nếu chúng là hai đường thẳng khác nhau và chúng không có điểm chung nào. Ta viết $l \parallel m$.
:::

Định nghĩa đòi hỏi hai đường thẳng khác nhau. Một đường thẳng có mọi điểm chung với chính nó, nên một đường thẳng không song song với chính nó. Chỉ có một đường thẳng đi qua hai điểm khác nhau, nên hai đường thẳng khác nhau hoặc gặp nhau tại đúng một điểm, hoặc song song. Nếu $l \parallel m$ thì $m \parallel l$.

Trong hình vẽ, các mũi tên nhỏ đánh dấu các đường thẳng song song. Cặp đường thẳng song song thứ hai có hai mũi tên trên mỗi đường thẳng.

## Sự kiện cơ bản

Trong S7, bạn đã vẽ các đường thẳng song song bằng ê ke và thước thẳng. @fig:apl-slide cho thấy lại cách làm này. Ê ke trượt dọc theo thước và không xoay. Vì vậy cạnh của nó tạo với thước cùng một góc ở cả hai vị trí, và hai đường thẳng vẽ dọc theo cạnh đó song song với nhau. Thước là một cát tuyến của hai đường thẳng, và hai góc bằng nhau là hai góc đồng vị.

::: figure fig:apl-slide {fig=s12-apl-slide width=0.75}
Ê ke trượt dọc theo thước mà không xoay. Cạnh của nó tạo với thước góc $60^\circ$ ở cả hai vị trí, và hai đường thẳng vẽ dọc theo cạnh đó song song với nhau.
:::

Phép trượt gợi ý một sự kiện về mọi cặp đường thẳng song song. Ta thừa nhận sự kiện này mà không chứng minh.

::: proposition prop:apl-corresponding (Sự kiện cơ bản về hai đường thẳng song song)
Khi một cát tuyến cắt hai đường thẳng song song, các góc đồng vị bằng nhau.
:::

Vì sao không chứng minh? Chưa có sự kiện nào của ta nói về các đường thẳng không bao giờ gặp nhau, nên sự kiện đầu tiên về đường thẳng song song phải đến từ bên ngoài. Euclid đã gặp cùng vấn đề này khoảng 2300 năm trước, và ông đã nhận một sự kiện kiểu này làm tiên đề thứ năm của mình [@joyce1996c]. Một tiên đề là một sự kiện ta chấp nhận ngay từ đầu, không chứng minh. S16 Hình học Euclid xây dựng lại các kết quả này từ một danh sách đầy đủ các tiên đề. Từ đây trở đi, mọi sự kiện về đường thẳng song song đều được chứng minh từ sự kiện cơ bản.

## Góc so le trong và góc trong cùng phía

::: theorem thm:apl-alternate (Góc so le trong trên hai đường thẳng song song)
Khi một cát tuyến cắt hai đường thẳng song song, các góc so le trong bằng nhau.
:::

::: proof
Cho cát tuyến $t$ cắt hai đường thẳng song song $l$ và $m$ tại $A$ và $B$, và cho $x$ là một góc tại $B$ nằm giữa hai đường thẳng, như trong @fig:apl-proofs (a). Góc tại $A$ ở cùng vị trí là góc đồng vị với $x$, nên nó bằng $x$ theo sự kiện cơ bản. Góc tại $A$ đối đỉnh với nó cũng bằng $x$, theo @thm:apl-vertically-opposite. Góc này nằm giữa hai đường thẳng, ở phía bên kia của $t$, nên nó là góc so le trong với $x$. Vậy các góc so le trong bằng nhau. Cặp góc so le trong còn lại là các góc bù của hai góc này, nên chúng cũng bằng nhau.
:::

::: figure fig:apl-proofs {fig=s12-apl-proofs width=0.85}
(a) Góc $x$ tại $B$ cho góc đồng vị $x$ tại $A$, và góc đối đỉnh với nó bằng $x$. (b) Góc kề với $x$ tại $A$ trên đường thẳng $t$ bằng $180^\circ - x$, và nó là góc trong cùng phía với $x$ tại $B$.
:::

::: theorem thm:apl-co-interior (Góc trong cùng phía trên hai đường thẳng song song)
Khi một cát tuyến cắt hai đường thẳng song song, các góc trong cùng phía có tổng bằng $180^\circ$.
:::

::: proof
Cho $x$ là góc tại $B$ trong @fig:apl-proofs (b). Góc đồng vị tại $A$ bằng $x$, theo sự kiện cơ bản. Góc tại $A$ nằm dưới nó có chung một cạnh với nó, và hai góc này nằm trên đường thẳng $t$, nên góc này bằng $180^\circ - x$. Nó nằm giữa hai đường thẳng, cùng phía với $x$ đối với $t$, nên nó là góc trong cùng phía với $x$. Tổng của hai góc trong cùng phía là $(180^\circ - x) + x = 180^\circ$. Cặp góc trong cùng phía còn lại cũng vậy, với $180^\circ - x$ tại $B$ và $x$ tại $A$.
:::

## Cả tám góc từ một góc

Trên hai đường thẳng song song, tám góc của một cát tuyến chỉ có hai số đo. Bốn góc bằng $x$, và bốn góc bằng $180^\circ - x$.

::: example ex:apl-opening-solved (Góc tại giao lộ thứ hai)
Trong @fig:apl-opening, phố Hồ và phố Sông song song với nhau, và góc $1$ tại $A$ bằng $65^\circ$. Hãy tìm tám góc, với lý do cho mỗi góc.

Tại $A$: góc $3$ đối đỉnh với góc $1$, nên nó bằng $65^\circ$. Các góc $2$ và $4$ là góc bù của $65^\circ$, nên chúng bằng $115^\circ$. Tại $B$: mỗi góc đồng vị với góc tại $A$ ở cùng vị trí, theo sự kiện cơ bản. Vậy các góc $5$ và $7$ bằng $65^\circ$, và các góc $6$ và $8$ bằng $115^\circ$. Dấu hỏi tại $B$ nằm trên góc $6$, nên nó bằng $115^\circ$. Mai có thể ở nhà.
:::

::: example ex:apl-parallel-equations (Phương trình trên hai đường thẳng song song)
Một cát tuyến cắt hai đường thẳng song song. Hãy tìm $x$ trong mỗi trường hợp.

(a) Hai góc đồng vị là $(2x + 15)^\circ$ và $(3x - 20)^\circ$. Chúng bằng nhau theo sự kiện cơ bản: $2x + 15 = 3x - 20$. Trừ $2x$ ở cả hai vế và cộng thêm $20$: $35 = x$. Cả hai góc đều bằng $85^\circ$.

(b) Hai góc trong cùng phía là $(x + 40)^\circ$ và $(2x + 20)^\circ$. Chúng có tổng bằng $180^\circ$ theo @thm:apl-co-interior: $(x + 40) + (2x + 20) = 180$. Khi đó $3x + 60 = 180$, $3x = 120$ và $x = 40$. Các góc là $80^\circ$ và $100^\circ$.
:::

::: pitfall pit:apl-co-interior-equal (Góc trong cùng phía không bằng nhau)
Trong @ex:apl-parallel-equations (b), một học sinh viết $x + 40 = 2x + 20$ và được $x = 20$. Khi đó cả hai góc đều bằng $60^\circ$, và tổng của chúng là $120^\circ$, không phải $180^\circ$. Các góc trong cùng phía chỉ bằng nhau khi cả hai đều là góc vuông. Hãy gọi tên cặp góc trước, rồi chọn sự kiện: bằng nhau đối với góc đồng vị và góc so le trong, tổng bằng $180^\circ$ đối với góc trong cùng phía.
:::

::: check chk:apl-parallel-angles
1. Một cát tuyến cắt hai đường thẳng song song, và một trong tám góc bằng $112^\circ$. Bảy góc còn lại có số đo bao nhiêu?
2. Hai góc so le trong trên hai đường thẳng song song là $(5x - 12)^\circ$ và $(3x + 20)^\circ$. Hãy tìm $x$ và số đo góc.
3. Hai góc trong cùng phía trên hai đường thẳng song song là $x^\circ$ và $(x + 30)^\circ$. Hãy tìm cả hai góc.
4. Ben nói rằng sự kiện cơ bản cũng suy ra được từ @thm:apl-alternate. Hãy chỉ ra cách làm: chứng minh rằng các góc đồng vị trên hai đường thẳng song song bằng nhau, từ @thm:apl-alternate và @thm:apl-vertically-opposite.
:::

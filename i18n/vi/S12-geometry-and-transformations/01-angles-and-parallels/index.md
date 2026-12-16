---
title: "Góc tại giao điểm và trên hai đường thẳng song song"
source: content/S12-geometry-and-transformations/01-angles-and-parallels/index.md
source_hash: "f6855ee6"
translator: agent
reviewed_by: ""
---

Ở thị trấn của Mai, phố Hồ và phố Sông đều thẳng, và chúng chạy song song với nhau. Chúng không bao giờ gặp nhau. Đại lộ Dài cũng thẳng, và nó cắt cả hai phố, như trong @fig:apl-opening. Tại giao lộ $A$, Mai đo góc giữa đại lộ và phố Hồ: nó bằng $65^\circ$. Bây giờ cô muốn tìm góc có dấu hỏi tại giao lộ $B$. Cô có phải mang thước đo góc đi bộ đến $B$ không, hay cô có thể tìm góc đó ở nhà?

::: figure fig:apl-opening {fig=s12-apl-opening width=0.75}
Hai phố không bao giờ gặp nhau, và một đại lộ cắt cả hai. Tại $A$ góc bằng $65^\circ$. Góc tại $B$ bằng bao nhiêu?
:::

Cô có thể tìm nó ở nhà. Trong chương này, bạn học tên của các góc tại chỗ các đường thẳng cắt nhau và các sự kiện nối chúng với nhau. Với một sự kiện về đường thẳng song song và vài chứng minh ngắn, một góc đo được cho ta cả tám góc của hình.

::: note {for=teachers}
Đây là chương đầu tiên có chứng minh trong cuốn sách, và các chứng minh của nó cố ý được viết ngắn. Một sự kiện được thừa nhận không chứng minh: trên hai đường thẳng song song, các góc đồng vị bằng nhau. Đây là một dạng phổ thông của tiên đề thứ năm của Euclid [@joyce1996c], và S16 xây dựng lại nó từ các tiên đề. Mọi điều khác trong chương được chứng minh từ sự kiện này. Một lỗi thường gặp là dùng các góc bằng nhau trên những đường thẳng không song song. Hãy yêu cầu lý do cho mỗi góc: “Sự kiện nào cho góc này, và các đường thẳng có song song không?” Thứ tự các sự kiện theo Kiselev [@kiselev2006]. Trong cuốn sách này, hai đường thẳng song song luôn là hai đường thẳng khác nhau, nên một đường thẳng không song song với chính nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm một góc chưa biết trên một đường thẳng, quanh một điểm hoặc tại một giao điểm bằng một phương trình;
- chứng minh rằng các góc đối đỉnh bằng nhau;
- gọi tên các góc đồng vị, so le trong và trong cùng phía tại chỗ một đường thẳng cắt hai đường thẳng;
- tìm cả tám góc trên hai đường thẳng song song từ một góc, và nêu sự kiện cho ra mỗi góc;
- chứng minh hai đường thẳng song song từ các góc bằng nhau, và giải thích vì sao qua một điểm chỉ có một đường thẳng song song với một đường thẳng cho trước.

## Những gì bạn cần

Bạn cần [[angle-turn|góc]] và số đo của chúng theo độ, [[straight-angle]] $180^\circ$ và [[right-angle]] $90^\circ$ từ S7. Từ S7 bạn cũng cần các đường thẳng [[perpendicular]] và các đường thẳng [[parallel]], và cách vẽ một đường thẳng song song bằng ê ke và thước thẳng. Từ S11 bạn cần giải một [[equation]] như $3x + 30 = 180$.

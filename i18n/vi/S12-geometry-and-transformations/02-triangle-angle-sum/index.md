---
title: Vì sao các góc của một tam giác có tổng bằng 180°?
source: content/S12-geometry-and-transformations/02-triangle-angle-sum/index.md
source_hash: "bfef6f81"
translator: agent
reviewed_by: ""
---

Mai vẽ một ngôi sao năm cánh bằng một nét bút liền, như trong @fig:asum-opening. Cô dùng thước đo góc đo các góc ở năm đỉnh: $37^\circ$, $36^\circ$, $38^\circ$, $35^\circ$ và $34^\circ$. Tổng của chúng bằng $180^\circ$. Kim vẽ một ngôi sao béo và méo, và năm đỉnh của bạn ấy cũng có tổng khoảng $180^\circ$. Đây có phải là chuyện tình cờ không? Ben có thể vẽ một ngôi sao năm cánh mà các góc ở đỉnh có tổng bằng $200^\circ$ không?

::: figure fig:asum-opening {fig=s12-asum-opening width=0.6}
Một ngôi sao năm cánh được vẽ bằng một nét liền. Thước đo góc của Mai cho năm góc ở các đỉnh. Tổng của chúng có luôn bằng $180^\circ$ không?
:::

Đây không phải là chuyện tình cờ. Trong chương này, bạn chứng minh rằng các góc của mọi tam giác có tổng bằng $180^\circ$. Từ một sự kiện này, bạn tìm được góc ngoài của tam giác, các góc của mọi đa giác, và những viên gạch lát kín một mặt sàn. Sự kiện về các ngôi sao cũng suy ra từ đó.

::: note {for=teachers}
Ở S7, học sinh đã đo các góc của tam giác, xé các góc ra, và thấy một lý do ngắn với hình chữ Z. Chương này biến lý do đó thành một chứng minh từ các sự kiện của Chương 1. Nó chỉ ra từng bước và sự kiện đứng sau mỗi bước: đường thẳng song song qua một đỉnh tồn tại, các góc so le trong bằng nhau, và các góc tại đỉnh lấp đầy một góc bẹt. Một lỗi thường gặp là coi một phép đo cẩn thận, hoặc một hình vẽ, là một chứng minh. Tam giác trên quả cầu trong mục đầu tiên cho thấy vì sao như vậy là chưa đủ. Một lỗi thường gặp khác là đếm $n$ tam giác trong một đa giác $n$ cạnh, thay vì $n - 2$. Thứ tự các kết quả theo Euclid, Quyển I, Mệnh đề 32 [@joyce1996c], và Kiselev [@kiselev2006].
:::

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao việc đo và xé các góc không chứng minh được rằng các góc của một tam giác có tổng bằng $180^\circ$;
- chứng minh định lý về tổng các góc của tam giác từ các sự kiện về đường thẳng song song, và nêu lý do cho mỗi bước;
- tìm các góc chưa biết của tam giác bằng tổng các góc, góc ngoài và một phương trình;
- tìm tổng các góc của một đa giác và mỗi góc của một đa giác đều;
- dùng các góc ngoài của một đa giác, và xác định những đa giác đều nào lát kín được một mặt sàn.

## Những gì bạn cần

Từ S7 bạn cần [[angle-turn|góc]] đo theo độ, [[straight-angle]], [[right-angle]], các góc [[acute-angle|nhọn]] và [[obtuse-angle|tù]], và các loại tam giác. Bạn cũng cần [[polygon|đa giác]], [[regular-polygon|đa giác đều]] và [[diagonal|đường chéo]]. Từ Chương 1 của cuốn sách này, bạn cần [[alternate-angles]] và [[corresponding-angles]], các định lý về đường thẳng song song, và đường thẳng song song qua một điểm (@thm:apl-one-parallel). Từ S11 bạn cần giải một [[equation]] như $4x + 20 = 180$.

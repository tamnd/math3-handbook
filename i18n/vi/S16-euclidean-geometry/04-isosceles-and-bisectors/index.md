---
title: Tam giác cân và đường trung trực
source: content/S16-euclidean-geometry/04-isosceles-and-bisectors/index.md
source_hash: "f347225f"
translator: agent
reviewed_by: ""
---

Hai thị trấn $A$ và $B$ nằm cùng phía đối với một tuyến đường sắt thẳng. Công ty đường sắt muốn đặt một nhà ga $S$ trên tuyến, cách đều hai thị trấn (@fig:iso-opening). Nên đặt nó ở đâu? Có phải lúc nào cũng xây được không? Và điểm nào của tuyến đường sắt gần thị trấn $A$ nhất?

::: figure fig:iso-opening {fig=s16-iso-opening width=0.8}
Hai thị trấn $A$ và $B$ và một tuyến đường sắt thẳng $r$. Đường nét đứt là tập hợp các điểm cách đều $A$ và $B$. Nhà ga $S$ nằm ở chỗ đường này cắt tuyến đường sắt, và $SA = SB$.
:::

Bạn có thể tìm $S$ bằng cách thử: trượt một điểm dọc theo tuyến đường sắt và đo. Chương này cho một câu trả lời tốt hơn. Các điểm cách đều $A$ và $B$ tạo thành một đường thẳng, và $S$ là chỗ đường thẳng đó cắt tuyến đường sắt. Trên đường đi, chương này chứng minh mệnh đề đảo của định lý về hai góc ở đáy và so sánh các cạnh và các góc của một tam giác. Nó cũng chỉ ra rằng đường vuông góc là đường ngắn nhất từ một điểm đến một đường thẳng. Và nó chứng minh bất đẳng thức tam giác: trong một tam giác, mỗi cạnh ngắn hơn tổng hai cạnh kia.

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh rằng một tam giác có hai góc bằng nhau là tam giác cân;
2. sắp thứ tự các cạnh của một tam giác theo các góc của nó, và các góc theo các cạnh;
3. chứng minh bất đẳng thức tam giác và dùng nó để quyết định xem ba độ dài có tạo thành một tam giác không;
4. chứng minh rằng đường vuông góc kẻ từ một điểm đến một đường thẳng là đoạn thẳng ngắn nhất đến đường thẳng đó, và dùng trường hợp cạnh huyền-cạnh góc vuông cho tam giác vuông;
5. mô tả đường trung trực và tia phân giác của một góc như các quỹ tích, và chứng minh cả hai chiều cho mỗi quỹ tích.

## Trước khi bắt đầu

Bạn cần Chương 1 đến 3. Từ Chương 1: bốn tiên đề, chứng minh hai cột và mệnh đề đảo của một khẳng định. Từ Chương 2 và 3: tiên đề c.g.c, các trường hợp g.c.g, c.c.c và g.g.c, định lý về hai góc ở đáy, bất đẳng thức góc ngoài và tổng các góc của một tam giác. Từ S12 Hình học và các phép biến hình, bạn cần các từ đường trung trực, tia phân giác của một góc và trung điểm, và cách dựng đường trung trực bằng thước thẳng và compa.

::: note {for=teachers}
Chương này theo Euclid I.6 và I.18 đến I.20 [@heath1908], với ký hiệu của Kiselev [@kiselev2006]. Ba mục đầu nói về một tam giác; ba mục sau nói về khoảng cách và quỹ tích. Chứng minh bất đẳng thức tam giác ở Mục 3 ngắn, nhưng học sinh thấy khó tự nghĩ ra điểm phụ $D$. Trước hết hãy hỏi các em vì sao một đường đi thẳng lại ngắn hơn, và để các em thấy rằng đó là một sự kiện về góc. Ở Mục 5 và 6, hãy nhấn mạnh hai chiều của một chứng minh quỹ tích (@pit:iso-one-direction). Điều kiện về các chân đường vuông góc trong định lý tia phân giác có thể để lại cho học sinh khá. Mục 1 và 2 vừa một tiết học, Mục 3 và 4 mỗi mục một tiết, và Mục 5 và 6 chung một tiết.
:::

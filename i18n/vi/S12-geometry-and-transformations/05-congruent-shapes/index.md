---
title: "Cùng hình dạng, cùng kích thước: hai hình bằng nhau"
source: content/S12-geometry-and-transformations/05-congruent-shapes/index.md
source_hash: "64eb8a3f"
translator: agent
reviewed_by: ""
---

Một người thợ làm các khung từ các thanh và bu lông. Một khung gồm ba thanh thì cứng: đẩy nó tại một góc, nó vẫn giữ nguyên hình dạng. Một khung gồm bốn thanh thì không cứng. Một cú đẩy nhẹ tại một góc biến hình vuông thành một hình nghiêng có cùng bốn cạnh, như trong @fig:cng-opening.

::: figure fig:cng-opening {fig=s12-cng-opening width=0.85}
Các khung bằng thanh với một bu lông ở mỗi góc. Tam giác gồm các thanh 4, 3 và 3 giữ nguyên hình dạng. Hình vuông gồm bốn thanh dài 3 có thể bị đẩy nghiêng thành một hình có cùng bốn cạnh.
:::

Vì sao ba thanh cố định được hình dạng, còn bốn thanh thì không? Độ dài ba cạnh của một tam giác xác định tất cả các góc của nó. Đó là một định lý, và chương này chứng minh nó. Cầu, mái nhà và cần cẩu dùng các tam giác bằng thép vì lý do này.

Trong Chương 3, bạn đã dựng tam giác từ ba cạnh, từ hai cạnh và góc xen giữa, và từ một cạnh và hai góc. Mỗi lần, chỉ có một tam giác được tạo ra. Trong chương này, bạn chứng minh rằng hai tam giác có những yếu tố bằng nhau như vậy là bản sao của nhau. Sau đó bạn dùng các trường hợp này để chứng minh các phép dựng hình của Chương 3 và các sự kiện về tứ giác mà bạn đã đo trong S7.

::: note {for=teachers}
Hai hình bằng nhau khi các phép trượt, phép lật và phép quay đưa hình này chồng khít lên hình kia. Chương này thừa nhận hai sự kiện: các phép biến đổi giữ nguyên độ dài và góc (Chương 4), và sự kiện về thước đo góc (Chương 1). Với các phép biến đổi, chương chứng minh các trường hợp c.g.c và g.c.g, theo cách của Mệnh đề I.4 của Euclid. Sau đó chương chứng minh hai góc ở đáy của một tam giác cân bằng c.g.c, tính chất của đường trung trực, và trường hợp c.c.c. Các lỗi thường gặp là đọc các chữ cái của $ABC \cong DEF$ sai thứ tự, dùng g.g.g hoặc c.c.g như một trường hợp bằng nhau, và coi hai tam giác là bằng nhau vì chúng trông giống nhau. Kiselev [@kiselev2006] trình bày các trường hợp theo cùng thứ tự, và Jacobs [@jacobs2003] có nhiều bài tập với hình vẽ có đánh dấu.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói khi nào hai hình bằng nhau, và gọi tên các cạnh và các góc tương ứng từ thứ tự của các chữ cái;
- chứng minh hai tam giác bằng nhau theo các trường hợp c.g.c, g.c.g và c.c.c, và giải thích vì sao g.g.g và c.c.g không phải là các trường hợp bằng nhau;
- chứng minh rằng hai góc ở đáy của một tam giác cân bằng nhau, và mệnh đề đảo;
- chứng minh rằng một điểm nằm trên đường trung trực của $AB$ khi và chỉ khi nó cách đều $A$ và $B$, và dùng điều này để giải thích các phép dựng hình của Chương 3;
- chứng minh các sự kiện về cạnh, góc và đường chéo của hình bình hành, hình chữ nhật, hình thoi và hình cánh diều.

## Những gì bạn cần

Từ Chương 4, bạn cần các [[rigid-motion|phép dời hình]]: [[translation|phép trượt]], [[reflection-in-a-line|phép lật]] và [[rotation-about-a-point|phép quay]]. Bạn cũng cần sự kiện rằng chúng giữ nguyên độ dài và góc (@prop:mov-basic). Từ Chương 1, bạn cần các [[alternate-angles|góc so le trong]] tạo bởi các đường thẳng song song và sự kiện về thước đo góc. Từ Chương 3, bạn cần [[perpendicular-bisector|đường trung trực]], [[midpoint|trung điểm]] và [[angle-bisector|tia phân giác]]. Từ S7, Chương 3, bạn cần [[isosceles-triangle|tam giác cân]], [[parallelogram|hình bình hành]], [[rectangle|hình chữ nhật]], [[rhombus|hình thoi]] và [[kite|hình cánh diều]].

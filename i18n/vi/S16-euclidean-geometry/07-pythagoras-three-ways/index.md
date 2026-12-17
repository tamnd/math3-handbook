---
title: "Ba cách chứng minh định lý Pythagore"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/index.md
source_hash: "04f15634"
translator: agent
reviewed_by: ""
---

Lấy một sợi dây và thắt 12 nút cách đều nhau, sao cho khi nối hai đầu thành một vòng thì sợi dây được chia thành 12 đoạn bằng nhau. Cầm dây ở ba nút sao cho các cạnh của tam giác có 3, 4 và 5 đoạn, rồi kéo căng (@fig:pyt-opening). Góc giữa hai cạnh 3 và 4 là góc vuông. Ngày nay thợ xây vẫn dùng mẹo này với một chiếc thước dây. Họ đánh dấu 3 m dọc theo một bức tường và 4 m dọc theo bức tường kia, và hai bức tường vuông góc với nhau khi hai dấu cách nhau 5 m. Vì sao cách này đúng? Và vì sao nó đúng với 3, 4 và 5, mà không đúng với 4, 5 và 6?

::: figure fig:pyt-opening {fig=s16-pyt-opening width=0.6}
Một vòng dây gồm 12 đoạn bằng nhau, kéo căng ở ba nút thành một tam giác có các cạnh 3, 4 và 5. Góc giữa hai cạnh 3 và 4 là góc vuông.
:::

Câu trả lời là định lý Pythagore và định lý đảo của nó. Ở S12, Chương 9, bạn đã gặp định lý này: trong một tam giác vuông, bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông. Ở đó bạn đã kiểm tra nó bằng những hình vuông cắt từ giấy và đã xem một chứng minh. Chương này chứng minh định lý từ các tiên đề của chúng ta, theo ba cách. Cách thứ nhất dùng tam giác đồng dạng của Chương 6. Cách thứ hai là chứng minh của Euclid bằng các hình vuông và diện tích. Cách thứ ba, của một nghị sĩ Mỹ về sau trở thành tổng thống, dùng một hình thang. Sau đó chương chứng minh định lý đảo, điều giải thích sợi dây ở trên, rồi áp dụng định lý vào khoảng cách, vào các tam giác đặc biệt và vào các tam giác có cạnh là số tự nhiên.

Vì sao lại chứng minh một định lý ba lần? Mỗi chứng minh cho thấy một lý do khác nhau của cùng một sự kiện, và mỗi chứng minh dùng một phần khác nhau của lý thuyết. Chứng minh bằng tam giác đồng dạng cho thấy định lý là một sự kiện về tỉ số. Chứng minh bằng diện tích cho thấy nó là một sự kiện về các mảnh của mặt phẳng. Ba chứng minh còn dẫn đến những mở rộng khác nhau ở các chương sau.

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh định lý Pythagore bằng tam giác đồng dạng, và dùng các hệ thức giữa các cạnh, đường cao và hai đoạn của cạnh huyền trong một tam giác vuông;
2. theo dõi chứng minh của Euclid bằng các hình vuông và chứng minh của Garfield bằng một hình thang, và nói được mỗi chứng minh dùng những sự kiện nào về diện tích;
3. chứng minh định lý Pythagore đảo, và từ ba cạnh của một tam giác nhận biết nó là tam giác nhọn, vuông hay tù;
4. tính khoảng cách giữa hai điểm từ tọa độ của chúng;
5. tính các cạnh của tam giác có các góc $45^\circ$, $45^\circ$, $90^\circ$ và tam giác có các góc $30^\circ$, $60^\circ$, $90^\circ$, và lập các bộ ba Pythagore bằng công thức của Euclid.

## Những gì bạn cần

Từ cuốn sách này, bạn cần các trường hợp bằng nhau c.g.c và c.c.c (@def:cgr-axiom-sas và @thm:cgr-sss), tổng các góc của tam giác (@thm:pll-angle-sum) và các hệ quả của nó (@cor:pll-angle-facts). Bạn cũng cần các sự kiện về tam giác đều (@cor:iso-equilateral), các tính chất của hình bình hành (@thm:pgm-properties) và trường hợp đồng dạng g.g (@thm:smr-aa). Từ S7, Chương 7, bạn cần diện tích hình chữ nhật, hình tam giác và hình thang. Từ S10, Chương 11, bạn cần các điểm có tọa độ, và từ S12, Chương 7 đến Chương 9, bạn cần căn bậc hai và định lý Pythagore như một sự kiện đã biết.

::: note {for=teachers}
Ba chứng minh dựa trên những phần khác nhau của lý thuyết. Chứng minh ở @sec:pyt-similar dùng trường hợp g.g của Chương 6 và hoàn toàn không cần diện tích, trừ bên trong chứng minh của định lý Thales. Chứng minh của Euclid ở @sec:pyt-euclid và chứng minh của Garfield ở @sec:pyt-garfield dùng các công thức diện tích của S7, Chương 7. Chương 10 chứng minh các công thức đó từ các tiên đề về diện tích, và các chứng minh ở đó không dùng chương này, nên thứ tự trình bày là an toàn. Hãy nói điều này trên lớp: học sinh cần thấy rằng một chứng minh chỉ chắc chắn bằng các sự kiện mà nó viện dẫn. Định lý đảo ở @sec:pyt-converse là định lý đứng sau sợi dây ở đầu chương, và đó là chỗ tốt để nhắc lại @pit:prf-converse-used. Mục 1 và Mục 4 cần mỗi mục một tiết. Mục 2 và Mục 3 vừa trong một tiết, nếu học sinh dựng hình của chứng minh Euclid bằng thước thẳng và ê ke trước. Mục 5 và Mục 6 vừa trong một tiết.
:::

---
title: "Đường tròn: dây cung, tiếp tuyến và góc nội tiếp"
source: content/S16-euclidean-geometry/08-circle-theorems/index.md
source_hash: "63fbf761"
translator: agent
reviewed_by: ""
---

Vẽ một đường tròn và đánh dấu hai điểm $A$ và $B$ trên nó. Chọn một điểm $C$ trên đường tròn, ở phía trên đường thẳng $AB$, và đo góc $\angle ACB$. Sau đó dời $C$ đến một chỗ khác phía trên đường thẳng và đo lại. @fig:cir-opening cho thấy ba lần thử: lần nào góc cũng bằng $50^\circ$. Bây giờ đặt điểm ở phía dưới đường thẳng, tại $D$. Góc $\angle ADB$ bằng $130^\circ$, và nó cũng không đổi khi $D$ di chuyển ở phía dưới đường thẳng. Để ý rằng $50 + 130 = 180$.

::: figure fig:cir-opening {fig=s16-cir-opening width=0.6}
Ba điểm $C_1$, $C_2$, $C_3$ của đường tròn ở phía trên dây $AB$ nhìn dây đó dưới cùng một góc $50^\circ$. Điểm $D$ ở phía dưới dây nhìn nó dưới góc $130^\circ$.
:::

Vì sao góc không đổi, và vì sao hai giá trị có tổng bằng $180^\circ$? Câu trả lời là định lý góc nội tiếp ở @sec:cir-inscribed: một góc có đỉnh nằm trên đường tròn bằng nửa góc ở tâm chắn cùng một cung. Trước khi chứng minh định lý, ta cần các sự kiện cơ bản về dây cung và tiếp tuyến. Sau đó, ta dùng nó cho các tứ giác có các đỉnh nằm trên một đường tròn, và dùng nó cùng với tam giác đồng dạng cho các dây cung và các cát tuyến cắt nhau.

S7 đã gọi tên các phần của đường tròn và đo chu vi, diện tích của hình tròn. Chương này chứng minh các sự kiện về đường tròn từ các tiên đề của Chương 1 đến Chương 3 và các định lý xây dựng trên chúng. Ta không cần tiên đề mới nào.

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh rằng đường vuông góc kẻ từ tâm đến một dây cung chia đôi dây đó, và tìm tâm của một đường tròn từ ba điểm của nó;
2. chứng minh rằng tiếp tuyến vuông góc với bán kính tại tiếp điểm, và hai tiếp tuyến kẻ từ một điểm nằm ngoài đường tròn có độ dài bằng nhau;
3. chứng minh định lý góc nội tiếp trong mọi trường hợp của nó, và dùng nó để tính góc;
4. chứng minh rằng góc nội tiếp chắn nửa đường tròn là góc vuông, và mệnh đề đảo của nó;
5. chứng minh rằng hai góc đối của một tứ giác nội tiếp có tổng bằng $180^\circ$, và mệnh đề đảo;
6. tính độ dài bằng tích các đoạn của hai dây cung cắt nhau, của các cát tuyến và của một tiếp tuyến.

## Những gì bạn cần

Từ Chương 1, bạn cần các tiên đề về thước thẳng, về hai phía của một đường thẳng và về thước đo góc, và sự kiện một tia xuất phát từ một đường thẳng nằm về một phía (@lem:prf-ray-one-side). Từ Chương 2, bạn cần c.g.c và các góc ở đáy của tam giác cân (@thm:cgr-base-angles). Từ Chương 3, bạn cần bất đẳng thức góc ngoài (@thm:pll-exterior-inequality), tổng các góc (@thm:pll-angle-sum) và định lý góc ngoài (@cor:pll-exterior-angle). Từ Chương 4, bạn cần định lý về cạnh lớn hơn (@thm:iso-larger-side), đoạn thẳng ngắn nhất (@thm:iso-shortest), trường hợp cạnh huyền-cạnh góc vuông (@thm:iso-rhs) và đường trung trực (@thm:iso-perp-bisector). Từ Chương 5, bạn cần các đường chéo của một tứ giác lồi (@lem:pgm-diagonals) và của một hình chữ nhật (@thm:pgm-rectangle-rhombus). @sec:cir-power dùng trường hợp g.g (@thm:smr-aa) của Chương 6, và một số ví dụ dùng định lý Pythagore của Chương 7. Từ S7, Chương 8, bạn cần các từ tâm, bán kính, đường kính và nửa đường tròn.

::: note {for=teachers}
Chương này đi theo Quyển III của bộ *Cơ sở* của Euclid [@heath1908, Volume 2], với các sự kiện về vị trí được chứng minh ở những chỗ Euclid lấy chúng từ hình vẽ. Kết quả chính là định lý góc nội tiếp (@thm:cir-inscribed). Chứng minh của nó có ba trường hợp, tùy theo vị trí của tâm, và cả lớp nên xem cả ba: một chứng minh chỉ xét trường hợp tâm nằm trong góc là chưa đầy đủ, như @pit:cir-one-case giải thích. Một cách vào bài ngắn gọn là thí nghiệm ở đầu chương, với một đường tròn lớn trên bảng và một thước đo góc. @lem:cir-inside, về các điểm của một dây cung, gánh phần lớn các sự kiện về vị trí. Cả lớp có thể chấp nhận nó và đọc chứng minh sau. Mục 1 và Mục 2 vừa trong hai tiết, Mục 3 hai tiết, Mục 4 một tiết và Mục 5 một hay hai tiết. @exr:cir-all-isosceles hoàn tất việc vạch ra chứng minh sai ở @pit:cgr-all-isosceles của Chương 2.
:::

---
title: "Thước thẳng và compa làm được gì? Dựng hình"
source: content/S16-euclidean-geometry/11-constructions/index.md
source_hash: "7d35975d"
translator: agent
reviewed_by: ""
---

Ở S12, bạn đã chia đôi một góc bằng thước thẳng và compa. Vẽ một cung tròn tâm là đỉnh $A$, cắt hai cạnh của góc tại $B$ và $C$. Vẽ hai cung tròn cùng bán kính có tâm $B$ và $C$, và gọi $D$ là giao điểm của chúng. Tia $AD$ chia góc thành hai nửa bằng nhau (@fig:cns-opening (a)). Ba cung tròn và một đường thẳng là đủ cho mỗi góc.

::: figure fig:cns-opening {fig=s16-cns-opening width=0.8}
(a) Ba cung tròn tìm ra đường phân giác $AD$ của góc $\angle BAC$. (b) Hai tia chia một góc $60^\circ$ thành ba góc $20^\circ$. Không có phép dựng hình nào bằng thước thẳng và compa tìm ra chúng.
:::

Bây giờ hãy thử chia một góc thành ba phần bằng nhau với cùng các dụng cụ đó. Với một số góc, việc này rất dễ: một góc $90^\circ$ có các phần $30^\circ$, và một tam giác đều cho góc $60^\circ$, mà bạn có thể chia đôi. Nhưng với một góc $60^\circ$, không ai tìm ra cách nào (@fig:cns-opening (b)). Các nhà hình học Hy Lạp đã thử bài toán này, và hai bài toán khác tương tự, khoảng 2400 năm trước. Năm 1837, một nhà toán học trẻ người Pháp, Pierre Wantzel, đã chứng minh rằng không có cách nào [@oconnor1997w]. Không tồn tại một phép dựng hình bằng thước thẳng và compa chia ba mọi góc.

Làm sao có thể chứng minh rằng một việc không thể làm được? Trước hết, ta phải nói chính xác các dụng cụ được phép làm gì. Sau đó, ta phải tìm một tính chất mà mọi phép dựng hình đều có và việc chia ba góc $60^\circ$ thì không có. Chương này làm đầy đủ phần thứ nhất. Nó chứng minh từ các tiên đề rằng các phép dựng hình quen thuộc là đúng, và nó tìm ra những độ dài nào thước thẳng và compa có thể tạo ra. Phần thứ hai cần đại số của một tập sau, nên chương này phát biểu kết quả và giải thích nó đến từ đâu.

## Mục tiêu

Sau chương này, bạn có thể:

1. phát biểu tiên đề về đường tròn, và từ các bán kính và khoảng cách giữa hai tâm, quyết định hai đường tròn có cắt nhau không;
2. thực hiện các phép dựng hình cơ bản (sao chép một đoạn thẳng và một góc, chia đôi một đoạn thẳng và một góc, vẽ đường vuông góc và đường song song) và chứng minh rằng mỗi phép dựng là đúng;
3. dựng một tam giác khi biết ba cạnh, khi biết hai cạnh và góc xen giữa, và khi biết một cạnh và hai góc, và đếm số tam giác mà hai cạnh và một góc không xen giữa cho ra;
4. dựng hai tiếp tuyến từ một điểm nằm ngoài một đường tròn, và chứng minh rằng có đúng hai tiếp tuyến;
5. chia một đoạn thẳng thành các phần bằng nhau, và dựng $a + b$, $a - b$, $ab$, $a / b$ và $\sqrt{a}$ từ các độ dài cho trước $a$, $b$ và một đơn vị;
6. phát biểu ba bài toán cổ và nói những kết quả nào chỉ ra rằng thước thẳng và compa không giải được chúng.

## Những gì bạn cần

Từ Chương 1, bạn cần các tiên đề về thước thẳng, về hai phía của một đường thẳng và về thước đo góc. Từ Chương 2 đến Chương 5, bạn cần các trường hợp c.g.c và c.c.c (@def:cgr-axiom-sas, @thm:cgr-sss), tam giác cân (@thm:cgr-base-angles, @cor:cgr-isosceles-half), các dấu hiệu nhận biết hai đường thẳng song song (@thm:pll-alternate-parallel), bất đẳng thức tam giác (@thm:iso-triangle-inequality) và đường trung trực (@thm:iso-perp-bisector). @sec:cns-lengths dùng các đoạn chắn bằng nhau (@thm:pgm-equal-intercepts), định lý Thales (@thm:smr-intercept) và đường cao ứng với cạnh huyền (@thm:pyt-altitude). Từ Chương 8, bạn cần đường thẳng và đường tròn (@prop:cir-line-distance), tiếp tuyến (@thm:cir-tangent-radius) và góc nội tiếp chắn nửa đường tròn (@cor:cir-semicircle). Từ S12, Chương 3, bạn cần chính các phép dựng hình, dưới dạng hình vẽ.

::: note {for=teachers}
S12 dạy các phép dựng hình dưới dạng hình vẽ kèm lý do ngắn gọn. Chương này chứng minh chúng, và để làm vậy nó cần thêm một tiên đề: hai đường tròn cắt nhau khi các bán kính và khoảng cách giữa hai tâm thỏa mãn bất đẳng thức tam giác. Euclid dùng sự kiện này trong mệnh đề đầu tiên của ông mà không phát biểu nó, và @pit:cns-euclid-gap kể lại câu chuyện đó. Sau đó chương chuyển sang độ dài: với một đơn vị, thước thẳng và compa có thể cộng, trừ, nhân, chia và khai căn bậc hai, và không gì khác. Tính không thể giải được của ba bài toán cổ điển được phát biểu một cách trung thực như một định lý mà chứng minh sẽ đến sau (A5, Chương 3). Cả lớp cần được nghe rằng “không thể” ở đây là một sự kiện đã được chứng minh chứ không phải là vì chưa có ý tưởng khéo léo nào. Mục 1 và Mục 2 vừa hai tiết, Mục 3 một tiết, Mục 4 hai tiết và Mục 5 một tiết. Các hình vẽ là một phần của bài học: mỗi phép dựng hình trong chương nên được làm một lần trên giấy.
:::

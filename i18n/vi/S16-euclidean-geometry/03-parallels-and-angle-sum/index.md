---
title: Đường thẳng song song và tổng các góc, nay có chứng minh
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/index.md
source_hash: "dd49bc0d"
translator: agent
reviewed_by: ""
---

Vào những năm 1820, Carl Friedrich Gauss chỉ đạo việc đo đạc vương quốc Hanover. Một trong các tam giác của cuộc đo đạc nối ba đỉnh núi: Brocken, Hohenhagen và Inselsberg (@fig:pll-opening). Các cạnh của nó dài từ 60 km đến 110 km. Gauss đo ba góc của nó rất cẩn thận. Sau khi tính đến độ cong của Trái Đất, tổng của chúng bằng $180^\circ$, trong phạm vi sai số của các dụng cụ đo của ông [@scholz2004]. Một câu chuyện nổi tiếng kể rằng ông làm vậy để kiểm tra xem tổng các góc của một tam giác thật có đúng bằng $180^\circ$ hay không.

::: figure fig:pll-opening {fig=s16-pll-opening width=0.49}
Tam giác nối ba đỉnh núi của cuộc đo đạc Hanover. Các cung đánh dấu ba góc của nó.
:::

Vì sao một nhà toán học lại kiểm tra một sự kiện mà mọi cuốn sách giáo khoa đều chứng minh? Hãy xem chứng minh trong S12, Chương 2. Nó vẽ một đường thẳng đi qua một đỉnh và song song với cạnh đối diện, và nó dùng sự kiện rằng hai đường thẳng song song tạo với một đường thẳng thứ ba các góc so le trong bằng nhau. S12 lấy sự kiện đó từ hình vẽ. Trong chương này, ta hỏi sự kiện đó cần những tiên đề nào của chúng ta. Câu trả lời thật bất ngờ: Tiên đề 1 đến 5 của Chương 1 và Chương 2 không thể chứng minh nó. Ta cần thêm một tiên đề nữa, tiên đề về đường thẳng song song. Với tiên đề đó, tổng các góc của mọi tam giác đúng bằng $180^\circ$, và phép đo của Gauss là một phép thử tiên đề, chứ không phải thử chứng minh.

Chương này có hai nửa. Mục 1 và 2 chứng minh những gì mà riêng Tiên đề 1 đến 5 cho ta. Một góc ngoài của tam giác lớn hơn mỗi góc của tam giác tại hai đỉnh kia, và các góc so le trong bằng nhau cho hai đường thẳng song song. Mục 3 thêm tiên đề mới, Tiên đề 6. Mục 4 đến 6 chứng minh tổng các góc của tam giác, tổng các góc của một đa giác và trường hợp cuối cùng cho hai tam giác bằng nhau, g.g.c.

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh bất đẳng thức góc ngoài và dùng nó để chỉ ra rằng một tam giác có nhiều nhất một góc không nhọn;
2. chứng minh hai đường thẳng song song từ các góc so le trong bằng nhau, các góc đồng vị bằng nhau, hoặc các góc trong cùng phía có tổng $180^\circ$;
3. phát biểu Tiên đề 6 và dùng nó để chứng minh rằng hai đường thẳng song song tạo ra các góc so le trong bằng nhau;
4. chứng minh rằng tổng các góc của một tam giác bằng $180^\circ$, và một góc ngoài bằng tổng hai góc trong không kề với nó;
5. tìm tổng các góc của một đa giác lồi và số đo mỗi góc của một đa giác đều;
6. chứng minh hai tam giác bằng nhau theo g.g.c, và giải thích vì sao c.c.g không phải là một trường hợp bằng nhau;
7. phân biệt định lý nào của chương cần Tiên đề 6 và định lý nào không cần.

## Trước khi bắt đầu

Từ cuốn sách này, bạn cần các tiên đề của Chương 1 (@def:prf-axiom-incidence, @def:prf-axiom-ruler, @def:prf-axiom-plane và @def:prf-axiom-protractor), định lý về hai góc đối đỉnh (@thm:prf-vertical-angles), tiên đề c.g.c (@def:cgr-axiom-sas) và trường hợp g.c.g (@thm:cgr-asa) của Chương 2. Từ S12, Chương 1 và 2, bạn cần tên của các góc tạo bởi hai đường thẳng và một cát tuyến, và tổng các góc như một sự kiện. Chương này chứng minh sự kiện đó.

::: note {for=teachers}
Chương này tách các định lý cần tiên đề song song khỏi các định lý không cần. Bất đẳng thức góc ngoài (@thm:pll-exterior-inequality) và dấu hiệu nhận biết hai đường thẳng song song (@thm:pll-alternate-parallel) đúng với Tiên đề 1 đến 5. Mệnh đề đảo của chúng, @thm:pll-parallel-alternate, cần Tiên đề 6. Học sinh đã học trong S12 rằng “hai đường thẳng song song tạo ra các góc bằng nhau” thường dùng hai chiều như một sự kiện, và @pit:pll-converse-direction nói về điều này. Lỗi hay gặp thứ hai là lập luận vòng quanh: một chứng minh tổng các góc dùng định lý góc ngoài, mà chính định lý này lại suy ra từ tổng các góc (@pit:pll-circular và @exr:pll-find-error). Mục 1 và 3 cần nhiều thời gian nhất. Mục 6 ngắn; g.g.c xuất hiện ở đây vì chứng minh của nó dùng tổng các góc. Các bài tập bốn sao đi vào hình học trung lập, hình học của Tiên đề 1 đến 5, và hợp với một câu lạc bộ toán.
:::

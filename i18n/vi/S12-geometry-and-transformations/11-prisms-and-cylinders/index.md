---
title: Hình lăng trụ và hình trụ
source: content/S12-geometry-and-transformations/11-prisms-and-cylinders/index.md
source_hash: "d6f6c721"
translator: agent
reviewed_by: ""
---

Lan có hai chồng xu, mỗi chồng 12 đồng xu giống nhau. Một chồng đứng thẳng. Bạn ấy đẩy chồng kia, để mỗi đồng xu nằm lệch sang phải một chút so với đồng xu bên dưới, như trong @fig:cyl-opening. Bây giờ chồng thứ hai nghiêng, và mặt bên của nó trông dài hơn mặt bên của chồng thứ nhất.

::: figure fig:cyl-opening {fig=s12-cyl-opening width=0.6}
Hai chồng xu, mỗi chồng 12 đồng xu giống nhau, có cùng chiều cao. Chồng thứ nhất đứng thẳng. Ở chồng thứ hai, mỗi đồng xu bị đẩy lệch sang phải một chút so với đồng xu bên dưới.
:::

Chồng nào có nhiều kim loại hơn? Các đồng xu đều giống nhau, nên câu trả lời phải là “không chồng nào”. Nhưng chồng xu nghiêng là một loại vật thể mới. Thể tích của nó không phải là một hộp các hình lập phương, và mặt bên của nó dài hơn. Trong chương này, bạn sẽ tìm hiểu vì sao câu trả lời “không chồng nào” là đúng, và ý tưởng này cho ta biết gì về thể tích của các vật thể khác.

Một chồng xu là một hình trụ, và một chồng giấy hình vuông là một hình lăng trụ. Bạn đã gặp cả hai vật thể này ở S7. Ở S7, Chương 10, bạn đã tìm thể tích của một cái hộp theo từng lớp. Ở đây bạn lại dùng các lớp, cho mọi hình lăng trụ và mọi hình trụ. Bạn sẽ học vì sao hình lăng trụ và hình trụ có thể tích là “diện tích đáy nhân chiều cao”, kể cả khi chúng nghiêng. Cuối chương, bạn sẽ tìm xem cần bao nhiêu bìa hay kim loại để làm một cái hộp hay một cái lon.

::: note {for=teachers}
Chương này mở rộng quy tắc “đáy nhân chiều cao” của S7 từ hình hộp sang mọi hình lăng trụ và hình trụ. Với hình lăng trụ đứng, quy tắc được chứng minh bằng cách cắt: cắt một hình hộp theo một mặt phẳng chéo cho hai hình lăng trụ tam giác, mỗi tam giác chia được thành hai tam giác vuông, và mỗi đa giác chia được thành các tam giác. Với hình lăng trụ xiên và hình trụ, chương dùng nguyên lý Cavalieri, được xem là một sự thật cơ bản và được làm cho dễ tin bằng một chồng giấy. Hình trụ được so sánh với một hình hộp có đáy diện tích $\pi r^2$, nên công thức $V = \pi r^2 h$ dùng diện tích hình tròn từ S7, Chương 9. Hãy để ý bốn lỗi thường gặp. Học sinh lấy cạnh bên xiên làm chiều cao, hoặc lấy mặt nằm trên sàn làm đáy. Các em dùng đường kính thay cho bán kính, hoặc lẫn lộn đơn vị vuông với đơn vị khối. Jacobs [@jacobs2003] và sách giáo khoa lớp 7 của Nhật Bản [@kodaira1992] trình bày cùng các vật thể này.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- gọi tên đáy và chiều cao của một hình lăng trụ, kể cả khi nó nằm nghiêng, và mô tả một mặt cắt song song với đáy;
- chứng minh rằng một hình lăng trụ đứng có thể tích $V = Bh$, bằng cách cắt nó thành các hình lăng trụ tam giác;
- phát biểu nguyên lý Cavalieri và dùng nó để tìm thể tích của một hình lăng trụ xiên;
- tìm thể tích của một hình trụ bằng $V = \pi r^2 h$, theo đơn vị khối và theo lít, và tìm một bán kính hay một chiều cao còn thiếu;
- tìm diện tích toàn phần của một hình lăng trụ và của một hình trụ từ hình khai triển.

## Những gì bạn cần

Từ S7, Chương 10, bạn cần [[volume|thể tích]] của một [[cuboid|hình hộp chữ nhật]]: chiều dài nhân chiều rộng nhân chiều cao, tức là diện tích mặt đáy nhân chiều cao. Bạn cần [[capacity|dung tích]] tính bằng [[litre|lít]], với $1\ \text{L} = 1000\ \text{cm}^3$. Từ S7, Chương 11, bạn cần [[prism|hình lăng trụ]], [[net|hình khai triển]] của nó và [[surface-area-of-solid|diện tích toàn phần]] của nó. Từ S7, Chương 8 và 9, bạn cần [[radius|bán kính]] và [[circumference|chu vi]] $2\pi r$ của một đường tròn, [[pi-ratio|số $\pi$]], và diện tích $\pi r^2$ của một hình tròn. Từ S11, bạn cần giải một [[equation|phương trình]] như $12h = 300$.

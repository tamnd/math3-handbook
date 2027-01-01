---
title: "Phương trình bậc ba thời Phục hưng: Fibonacci, del Ferro, Tartaglia, Cardano, Ferrari, Bombelli, Viète"
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/index.md
source_hash: "e0866900"
translator: agent
reviewed_by: ""
---

Chương 6 kết thúc với các bản dịch tiếng Latinh của al-Khwarizmi và với Leonardo xứ Pisa, người được gọi là Fibonacci. Chương này bắt đầu từ cuốn Liber abaci năm 1202 của ông và theo phương trình bậc ba ở Ý và ở Pháp trong gần bốn trăm năm. Khayyam tìm một nghiệm của một phương trình bậc ba như giao điểm của hai đường cônic. Các bậc thầy người Ý tìm một quy tắc bằng căn thức, giống như quy tắc mà phương trình bậc hai có. Scipione del Ferro và Niccolò Tartaglia đã tìm ra một quy tắc như vậy cho một loại phương trình bậc ba. Girolamo Cardano in quy tắc đó cùng một chứng minh trong cuốn Ars Magna năm 1545 của ông, và Lodovico Ferrari đưa phương trình bậc bốn về một phương trình bậc ba. Quy tắc này kéo theo căn bậc hai của các số âm, và năm 1572 Rafael Bombelli đã học cách tính toán với chúng. Năm 1591, François Viète viết các đại lượng đã biết và các đại lượng chưa biết bằng chữ cái. @fig:rena-timeline đặt các nguồn in của chương lên một trục năm.

::: figure fig:rena-timeline {fig=f12-rena-timeline width=0.95}
Các niên đại trong các nguồn đã mở của chương này, từ Liber abaci năm 1202 tới Isagoge năm 1591 của Viète. Các dấu phía trên trục là những sự kiện mà một nguồn thuật lại, và các dấu phía dưới là năm của các cuốn sách. Mỗi niên đại có nguồn của nó trong các Mục 7.2 tới 7.9.
:::

Chúng tôi đọc mỗi nguồn trên một bản quét của một cuốn sách in thuộc phạm vi công cộng, bằng tiếng Latinh hoặc tiếng Ý. Chúng tôi đặt bản dịch của chính chúng tôi bên cạnh lời của bản in. Các chứng minh dùng ký hiệu hiện đại. Trong cuộc tranh cãi về quy tắc, chính các bên đã viết ra các nguồn, nên @sec:rena-priority đưa ra điều mà mỗi nguồn nói và nêu tên nguồn đó.

## Mục tiêu

Sau chương này bạn có thể:

1. giải một phương trình bậc ba $x^3 + px = q$ với $p, q > 0$ bằng quy tắc Cardano, và chứng minh quy tắc bằng cách cắt một hình lập phương thành tám mảnh;
2. chỉ ra rằng phương trình bậc ba $x^3 + 2x^2 + 10x = 20$ của Flos không có nghiệm nào được dựng từ các số hữu tỉ bằng căn bậc hai, và kiểm tra nghiệm cơ số 60 của Fibonacci;
3. biết từ dấu của $(q/2)^2 + (p/3)^3$ một phương trình bậc ba có bao nhiêu nghiệm thực, và vì sao quy tắc cần căn bậc hai của số âm khi có ba nghiệm thực;
4. tính toán với các số của Bombelli, và tìm ba nghiệm thực của $x^3 = 15x + 4$ bằng phương pháp của ông và bằng phương pháp góc mang tên Viète;
5. đưa bài toán của Colla về một phương trình bậc bốn và đưa phương trình bậc bốn về phương trình bậc ba của Ferrari, và đánh giá giá trị của nghiệm mà Ars Magna in ra;
6. nêu các sự kiện của cuộc tranh chấp về quy tắc, mỗi sự kiện cùng với nguồn phát biểu nó.

## Kiến thức cần có

Từ các cuốn sách phổ thông, bạn cần [[depressed-cubic|phương trình bậc ba thu gọn]] (@prop:rrt-depress), [[rational-root-theorem|định lý về nghiệm hữu tỉ]] (@thm:rrt-rational-root) và [[complex-number|số phức]] cùng với [[imaginary-unit|đơn vị ảo]]. Từ A5 bạn cần [[cardano-formula|công thức Cardano]] (@prop:kumm-cardano) và bậc của một [[constructible-number|số dựng được]] (@thm:rcc-wantzel). Từ Chương 2 bạn cần [[sexagesimal-place-value|cách ghi số theo vị trí cơ số 60]] (@def:meso-sexagesimal), và từ Chương 6 bạn cần [[khayyam-construction|phép dựng phương trình bậc ba của Khayyam]] (@sec:arab-khayyam-conics). Các chứng minh dùng [[discriminant|biệt thức]] của một phương trình bậc hai và công thức nhân ba cho côsin (@prop:dha-triple).

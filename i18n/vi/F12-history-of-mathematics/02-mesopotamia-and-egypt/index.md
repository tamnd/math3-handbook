---
title: "Lưỡng Hà và Ai Cập: tấm đất sét, cuộn giấy cói và Plimpton 322"
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/index.md
source_hash: "ff652073"
translator: agent
reviewed_by: ""
---

Một số văn bản toán học cổ nhất mà ta đọc được đến từ Lưỡng Hà và Ai Cập. Những người chép ở Lưỡng Hà viết trên đất sét và đếm theo cơ số 60. Những người chép ở Ai Cập viết trên giấy cói và dùng các tổng của phân số đơn vị. Chương này đọc năm văn bản như thế. Ba văn bản là tấm đất sét: BM 13901, YBC 7289 và Plimpton 322. Hai văn bản là cuộn giấy cói: cuộn giấy cói Rhind với bảng 2/n của nó, và cuộn giấy cói Moscow với hình chóp cụt của nó. Với mỗi văn bản, chúng tôi phát biểu và chứng minh điều mà người chép đã tính, và chúng tôi nói chứng minh thêm vào điều gì. @fig:meso-plimpton-columns cho thấy bốn cột của Plimpton 322, văn bản có nhiều cách đọc nhất.

::: figure fig:meso-plimpton-columns {fig=f12-meso-plimpton-columns width=0.95}
Bốn cột của Plimpton 322 với các giá trị mà quy tắc của @sec:meso-plimpton-numbers cho, trong cơ số 60. Các ô có màu chứa giá trị đúng ở những chỗ tấm đất sét sai (@sec:srcm-recompute); ở hàng 15, lỗi nằm ở cột II hoặc cột III. Mép trái bị vỡ, và vị trí đầu tiên của cột I bị hư hại. Hình vẽ sơ đồ theo Robson 2001, không theo tỉ lệ.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. viết các số trong cơ số 60, quyết định những số nghịch đảo nào có khai triển hữu hạn, và chia bằng phương pháp thừa số;
2. theo một thủ tục cắt và ghép, và chứng minh rằng nó cho nghiệm dương duy nhất;
3. dựng lại một hàng của Plimpton 322 từ một số $x$, và cân nhắc ba cách đọc tấm đất sét theo bằng chứng của chúng;
4. viết một phân số thành tổng của các phân số đơn vị khác nhau bằng thuật toán tham lam, và so sánh kết quả với bảng 2/n;
5. giải một bài toán bậc nhất bằng phương pháp giả định một lần, và tìm thể tích của một hình chóp cụt;
6. phân biệt một thủ tục với một chứng minh, và một sự phục dựng với một lời tường thuật.

## Kiến thức cần có

Bạn cần [[place-value|giá trị theo hàng]] và [[prime-factorization|phân tích ra thừa số nguyên tố]] của một số nguyên (@thm:fundamental-theorem-arithmetic, @thm:euclid-lemma) từ F1. Từ các cuốn sách phổ thông, bạn cần [[completing-the-square|phương pháp hoàn thành bình phương]] cùng công thức nghiệm (@thm:qf-formula), [[pythagorean-triple|bộ ba Pythagore]] (@def:pyth-triple), [[unit-fraction|phân số đơn vị]] và thể tích của hình chóp (@thm:cone-pyramid-volume). Một bài tập dùng [[cavalieri-principle|nguyên lý Cavalieri]] (@prop:cyl-cavalieri). @sec:meso-ybc7289 dùng phép lặp Heron (@prop:cpl-heron) từ N1. Từ Chương 1, bạn cần @sec:srcm-editions và @sec:srcm-recompute.

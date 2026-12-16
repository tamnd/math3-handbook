---
title: "Ai đã được hỏi? Nghiên cứu và thí nghiệm"
source: content/S22-statistics/01-studies-experiments/index.md
source_hash: "4392b474"
translator: agent
reviewed_by: ""
---

Năm 1936, tạp chí Mỹ Literary Digest hỏi cử tri Hoa Kỳ rằng họ sẽ chọn ai làm tổng thống: Franklin Roosevelt hay Alf Landon. Tạp chí gửi đi khoảng 10 triệu tấm thẻ, và gần 2.4 triệu thẻ được gửi lại [@lusinchi2012]. Chưa có cuộc thăm dò nào trước đó hay sau đó có nhiều câu trả lời như vậy. Tạp chí dự đoán Landon sẽ thắng với 54% số phiếu. Roosevelt thắng với khoảng 61% [@lusinchi2012]. @fig:sty-opening cho thấy cuộc thăm dò và kết quả.

::: figure fig:sty-opening {fig=s22-sty-opening width=1}
Tỉ lệ phiếu của mỗi ứng viên trong cuộc thăm dò của Literary Digest và trong cuộc bầu cử năm 1936, tính theo phần trăm. Phần màu trắng của mỗi cột là các ứng viên khác.
:::

Vì sao 2.4 triệu câu trả lời lại cho ra người thắng sai, trong khi một cuộc thăm dò vài nghìn người thường cho kết quả đúng? Câu trả lời không nằm ở phép tính. Nó nằm ở cách chọn người và ở việc ai chọn trả lời. Trong chương này, trước mọi phép tính, ta hỏi dữ liệu đến từ đâu. Chỉ dữ liệu từ một mẫu được thiết kế tốt mới mô tả được một tổng thể, và chỉ một thí nghiệm ngẫu nhiên hóa mới cho thấy được một điều này gây ra một điều khác.

::: note {for=teachers}
Chương này có ít đại số và nhiều lập luận, nhưng mọi phát biểu vẫn có chứng minh. Các chứng minh dùng tổ hợp (Mục 2), trung bình có trọng số (Mục 3 và 4) và tính tuyến tính của kỳ vọng (Mục 5). Các lỗi thường gặp là tin vào một mẫu lớn nhưng bị lệch, và kết luận về nguyên nhân từ một nghiên cứu quan sát. Mỗi lần có dữ liệu, hãy hỏi “ai đã được hỏi?” và “ai đã chọn cách điều trị?”.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. gọi tên tổng thể, tham số, mẫu và thống kê của một nghiên cứu;
2. mô tả một mẫu ngẫu nhiên đơn giản và một mẫu phân tầng, và giải thích vì sao mỗi phần tử của tổng thể có cùng cơ hội được chọn;
3. tìm khung chọn mẫu của một cuộc khảo sát, và tìm sai lệch chọn mẫu, sai lệch do không trả lời hoặc sai lệch do cách đặt câu hỏi có thể làm hỏng nó;
4. phân biệt một nghiên cứu quan sát với một thí nghiệm, và gọi tên một biến gây nhiễu có thể giải thích một sự khác biệt;
5. mô tả một thí nghiệm có đối chứng ngẫu nhiên hóa và mù đôi, và giải thích vì sao chỉ có ngẫu nhiên hóa mới cho phép ta kết luận rằng một cách điều trị gây ra một hiệu quả.

## Bạn cần gì

Từ S13, bạn cần [[population|tổng thể]], [[sample-of-population|mẫu]], [[biased-sample|mẫu bị lệch]] và [[random-sample|mẫu ngẫu nhiên]] (@def:smp-population, @def:smp-biased, @def:smp-random), và số trung bình của một tổng thể gồm hai phần (@prop:smp-parts). Từ S21, bạn cần số tổ hợp $\binom{N}{n}$, [[expected-value|giá trị kỳ vọng]] và tính tuyến tính của kỳ vọng. Từ S20, bạn cần các tổng với ký hiệu $\Sigma$.

---
title: "Diện tích từ hình chữ nhật đến đa giác bất kỳ"
source: content/S16-euclidean-geometry/10-area-of-polygons/index.md
source_hash: "f59c0b75"
translator: agent
reviewed_by: ""
---

Ba hình vuông đơn vị, ghép với nhau theo các cạnh, tạo thành một hình chữ L có diện tích 3. Một hình vuông có cạnh $\sqrt3$ cũng phải có diện tích 3 (@fig:ara-opening). Câu này ẩn chứa hai câu hỏi. Thứ nhất, nói rằng một hình vuông có cạnh $\sqrt3$ có diện tích 3 nghĩa là gì? Không có hình vuông đơn vị nào, và cũng không có phần nào của nó có cạnh là một phân số của đơn vị, đặt vừa một số tự nhiên lần dọc theo cạnh của hình vuông đó, nên ta không thể đếm các hình vuông. Thứ hai, ta có thể cắt hình chữ L thành nhiều mảnh rồi xếp lại các mảnh thành hình vuông không? Hai diện tích bằng nhau gợi ý rằng ta có thể, nhưng một gợi ý không phải là một chứng minh.

::: figure fig:ara-opening {fig=s16-ara-opening width=0.6}
(a) Ba hình vuông đơn vị tạo thành một hình chữ L có diện tích 3. (b) Một hình vuông có cạnh $\sqrt3 \approx 1.73$. Có thể cắt hình chữ L thành các mảnh ghép lại được thành hình vuông không?
:::

Ở S3, bạn đã đo diện tích bằng cách đếm các hình vuông, và ở S7, Chương 7, bạn đã tìm diện tích của hình bình hành, tam giác và hình thang bằng cách cắt và di chuyển các mảnh. Chương 6 và Chương 7 của cuốn sách này đã dùng các công thức đó. Chương này đặt chúng trên các tiên đề. Tiên đề 7 liệt kê bốn tính chất của diện tích, và từ đó ta chứng minh các công thức, các sự kiện cũ về tam giác nằm giữa hai đường thẳng song song, và những kết quả mới. Cuối chương, ta trả lời câu hỏi thứ hai. Hai đa giác có cùng diện tích luôn có thể cắt thành những mảnh giống nhau. Đây là định lý Bolyai-Gerwien, và nó không còn đúng trong không gian, như Max Dehn đã chỉ ra năm 1900 [@oconnor2014d].

## Mục tiêu

Sau chương này, bạn có thể:

1. phát biểu các tiên đề diện tích và nói vì sao diện tích hình chữ nhật được lấy làm tiên đề;
2. chứng minh các công thức diện tích của hình bình hành, tam giác và hình thang từ các tiên đề, không dùng tam giác đồng dạng;
3. chứng minh rằng các tam giác có cùng đáy và nằm giữa hai đường thẳng song song thì có diện tích bằng nhau, và dùng mệnh đề đảo;
4. chứng minh các sự kiện về độ dài và diện tích bằng diện tích, chẳng hạn như sự kiện một đường trung tuyến chia một tam giác thành hai phần có diện tích bằng nhau;
5. tìm diện tích của một đa giác bất kỳ bằng cách cắt nó thành các tam giác;
6. cắt một tam giác thành các mảnh ghép lại được thành một hình chữ nhật, và giải thích định lý Bolyai-Gerwien.

## Những gì bạn cần

Từ cuốn sách này, bạn cần các trường hợp bằng nhau của tam giác (@def:cgr-axiom-sas, @thm:cgr-asa, @thm:cgr-sss và trường hợp cạnh huyền-cạnh góc vuông, @thm:iso-rhs) và khoảng cách từ một điểm đến một đường thẳng (@def:iso-distance-to-line). Bạn cũng cần các tính chất và dấu hiệu nhận biết hình bình hành (@thm:pgm-properties và @thm:pgm-tests), sự kiện hai đường thẳng song song cách đều nhau (@cor:pgm-parallel-segments) và định lý đường trung bình (@thm:pgm-midpoint). Từ S7, Chương 7, bạn cần các công thức diện tích như những sự kiện đã biết, và từ S12, Chương 7, căn bậc hai.

::: note {for=teachers}
Chương 6 đã chứng minh định lý Thales bằng công thức diện tích tam giác, và Chương 7 đã dùng nó trong các chứng minh của Euclid và Garfield. Cả hai chương đều hứa rằng chương này chứng minh công thức đó từ các tiên đề diện tích mà không dùng đến chúng. Hãy giữ lời hứa này trên lớp. Các chứng minh ở @sec:ara-formulas chỉ dùng Chương 1 đến Chương 5, và @sec:ara-same-base chỉ dùng các chứng minh này. Sau đó, tam giác đồng dạng và định lý Pythagore lại được dùng tự do. Mục 1 và Mục 2 mỗi mục cần một tiết. Mục 3 và Mục 4 vừa một tiết, Mục 5 cũng vậy. @sec:ara-bolyai dành cho các lớp khá: bước đi từ một tam giác đến một hình chữ nhật là một bài học cắt giấy tốt cho mọi học sinh, và phần còn lại của chứng minh có thể kể lại thay vì viết ra.
:::

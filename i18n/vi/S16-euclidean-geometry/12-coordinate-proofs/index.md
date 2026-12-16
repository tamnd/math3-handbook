---
title: "Tọa độ cũng chứng minh được"
source: content/S16-euclidean-geometry/12-coordinate-proofs/index.md
source_hash: "669e1a33"
translator: agent
reviewed_by: ""
---

Vẽ hệ trục tọa độ trên giấy kẻ ô vuông và vẽ tam giác có các đỉnh $A = (0, 6)$, $B = (-2, 0)$ và $C = (3, 0)$ (@fig:cop-opening). Chương 9 đã cho tam giác này ba tâm: tâm đường tròn ngoại tiếp $O$, trọng tâm $G$ và trực tâm $H$. Ở đây chúng là $O = (\tfrac12, \tfrac52)$, $G = (\tfrac13, 2)$ và $H = (0, 1)$. Từ $H$ đến $G$, các tọa độ tăng thêm $\tfrac13$ và $1$, và từ $G$ đến $O$ tăng thêm $\tfrac16$ và $\tfrac12$, tức là một nửa theo cùng một hướng. Vậy ba điểm nằm trên một đường thẳng, và $GH = 2\,OG$. Đây là đường thẳng Euler của Chương 9, tìm ra bằng phân số mà không cần tam giác đồng dạng.

::: figure fig:cop-opening {fig=s16-cop-opening width=0.5}
Tam giác có các đỉnh $A = (0, 6)$, $B = (-2, 0)$ và $C = (3, 0)$. Tâm đường tròn ngoại tiếp $O$, trọng tâm $G$ và trực tâm $H$ của nó nằm trên một đường thẳng, là đường nét đứt.
:::

Một tam giác với các con số cụ thể không chứng minh được điều gì về các tam giác khác. Nhưng nếu ta viết chữ thay cho các số, cùng phép tính đó đúng với mọi tam giác. Liệu đại số có chứng minh được các định lý của cuốn sách này theo cách đó không? Và một chứng minh bằng đại số có tốt bằng một chứng minh bằng tam giác bằng nhau không?

Chương này trả lời cả hai câu hỏi. Trước hết, chương xây dựng hệ trục tọa độ từ các tiên đề của ta, để tọa độ của một điểm và công thức khoảng cách ở Chương 7 dựa trên cùng một nền tảng với phần còn lại của cuốn sách. Sau đó, chương mô tả đường thẳng bằng phương trình và chứng minh các dấu hiệu nhận biết hai đường thẳng song song và vuông góc bằng hệ số góc. Với những công cụ này, ta chứng minh lại các định lý từ Chương 5 đến Chương 9: đường chéo của hình bình hành, định lý đường trung bình, định lý Varignon, trọng tâm, trực tâm và đường thẳng Euler. Phương trình đường tròn cho ta tiếp tuyến và góc nội tiếp chắn nửa đường tròn. Mục cuối cùng so sánh hai loại chứng minh và nhìn lại toàn bộ cuốn sách.

## Mục tiêu

Sau chương này, bạn có thể:

1. giải thích hệ trục và tọa độ được xây dựng từ các tiên đề như thế nào, và dùng công thức khoảng cách, công thức trung điểm và công thức chia đoạn thẳng;
2. viết phương trình của một đường thẳng, và dựa vào hệ số góc để biết hai đường thẳng song song hay vuông góc, có chứng minh dấu hiệu đó;
3. chọn hệ trục sao cho chứng minh bằng tọa độ ngắn gọn mà không bỏ sót trường hợp, và đếm số chữ mà một hình tổng quát cần đến;
4. chứng minh các định lý về hình bình hành, trung điểm và các tâm của tam giác bằng tọa độ;
5. tìm tâm và bán kính của một đường tròn từ phương trình của nó, và tiếp tuyến tại một điểm của đường tròn;
6. quyết định với một định lý cho trước thì chứng minh bằng tọa độ hay chứng minh bằng tam giác bằng nhau và đồng dạng là công cụ tốt hơn.

## Những gì bạn cần

Từ Chương 1, bạn cần tiên đề thước thẳng (@def:prf-axiom-ruler), quan hệ nằm giữa (@def:prf-between) và đường vuông góc tại một điểm (@thm:prf-perpendicular-unique). Từ Chương 3, bạn cần đường vuông góc kẻ từ một điểm (@thm:pll-perpendicular-exists) và các tính chất về đường thẳng song song và vuông góc (@cor:pll-corresponding-parallel và @cor:pll-perp-to-parallel). Từ Chương 4 và Chương 5, bạn cần bất đẳng thức tam giác (@thm:iso-triangle-inequality), định lý đường trung trực (@thm:iso-perp-bisector), và các tính chất và dấu hiệu nhận biết hình bình hành (@thm:pgm-properties và @thm:pgm-tests). Từ Chương 7, bạn cần định lý Pythagore, định lý đảo của nó và công thức khoảng cách (@thm:pyt-similar, @thm:pyt-converse và @cor:pyt-distance). Từ các tập trước, bạn cần hệ số góc của một đường thẳng và phương trình $y = mx + k$ (S14, Chương 2 đến Chương 5). Bạn cũng cần phương pháp hoàn thành bình phương, biệt thức và tích các nghiệm của phương trình bậc hai (S15, Chương 7, 8 và 11).

Mục 1 đến Mục 3 và Mục 6 chỉ cần Chương 1 đến Chương 7, trừ phần cuối của Mục 3, về diện tích, dùng đến Chương 10. Mục 4 chứng minh lại các kết quả của Chương 9 và dùng các tên gọi ở đó, còn Mục 5 dùng tiếp tuyến và phương tích của một điểm ở Chương 8. Bạn đọc đến đây ngay sau Chương 7 vẫn có thể đọc Mục 4 và Mục 5, nếu có sẵn các định nghĩa của những chương đó.

::: note {for=teachers}
Chương này có hai mục đích. Mục đích thứ nhất là lấp một khoảng trống: các tập trước coi tọa độ là có sẵn, và Chương 7 dùng tọa độ cho công thức khoảng cách. @sec:cop-axes xây dựng tọa độ từ các tiên đề của Chương 1 đến Chương 3, và @sec:cop-lines dùng chúng để chứng minh phương trình đường thẳng và các dấu hiệu về hệ số góc. Một lớp học có thể đọc nhanh hai mục này, nhưng dấu hiệu hệ số góc cho hai đường thẳng vuông góc (@thm:cop-perpendicular) xứng đáng có một tiết học trọn vẹn, vì nó nối định lý Pythagore với đại số của S14. Mục đích thứ hai là chính phương pháp, ở @sec:cop-choosing và @sec:cop-centres. Quy tắc đếm chữ ở @pit:cop-special-position giúp học sinh thấy khi nào một cách chọn hệ trục làm mất trường hợp. Các chứng minh về trực tâm và đường thẳng Euler ở @sec:cop-centres nên được đặt cạnh các chứng minh ở Chương 9: hãy để học sinh nói chứng minh nào thuyết phục hơn với các em và vì sao. @sec:cop-compare là một tiết thảo luận. Mục 1 và Mục 2 vừa với hai tiết, Mục 3 và Mục 4 hai tiết, Mục 5 một tiết và Mục 6 một tiết.
:::

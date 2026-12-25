---
title: "Giới hạn đồ thị và giả thuyết Sidorenko"
source: content/D7-extremal-combinatorics/11-graph-limits/index.md
source_hash: "1ec7d6d3"
translator: agent
reviewed_by: ""
---

Một dãy số hữu tỉ có thể tiến đến $\sqrt{2}$. Để nói về giới hạn của dãy đó, trước hết ta cần các số thực. Chương này làm điều tương tự cho đồ thị. Một dãy đồ thị ngày càng lớn có thể ổn định dần về một hình dạng, nhưng hình dạng đó không phải là một đồ thị.

::: figure fig:glim-opening {fig=d7-glim-opening width=1}
Ba dãy đồ thị được vẽ thành các ma trận đen trắng, với 10, 30 và 90 đỉnh. Hàng 1 ở trên cùng. (a) Mỗi cặp đỉnh là một cạnh với xác suất $\frac{1}{2}$. (b) Hai đỉnh $i$ và $j$ kề nhau nếu $i + j > n$. (c) Đỉnh $j$ được nối với mỗi đỉnh cũ hơn $i < j$ với xác suất $\frac{i}{j}$. Cột cuối cùng cho thấy ba hàm trên một hình vuông, giá trị càng lớn thì màu càng đậm.
:::

Nhìn từ xa, các ma trận của @fig:glim-opening trông giống các hình màu xám ở bên phải. Cả ba dãy đều có một nửa số cạnh có thể có, sai khác một sai số nhỏ, vậy mà chúng khác nhau. Một hình màu xám là một hàm $W(x, y)$ trên hình vuông $[0, 1]^2$. Những hàm như vậy, gọi là các graphon, là giới hạn của các đồ thị.

Giới hạn có ích vì ta có thể dùng giải tích với nó. Các graphon tạo thành một không gian compact. Vì vậy một hàm liên tục trên không gian này có giá trị nhỏ nhất, và một dãy phản ví dụ có một giới hạn mà ta có thể nghiên cứu. Bằng cách này, ta chứng minh lại bổ đề xóa bỏ của Chương 5 mà không dùng bổ đề chính quy Szemerédi. Các graphon cũng là nơi tự nhiên để đặt một câu hỏi nổi tiếng về bất đẳng thức. Với những đồ thị $H$ nào thì các đồ thị ngẫu nhiên lớn có số bản sao của $H$ ít nhất, sai khác một sai số nhỏ, trong số mọi đồ thị có cùng số đỉnh và cùng số cạnh?

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một đồ thị thành một hàm bậc thang, và tính mật độ đồng cấu $t(H, W)$ của các đồ thị nhỏ $H$;
- tìm chuẩn lát cắt của một hàm bậc thang, và so sánh hai graphon theo khoảng cách lát cắt;
- chứng minh rằng các graphon gần nhau theo khoảng cách lát cắt có các mật độ gần bằng nhau;
- giải thích tại sao không gian các graphon là compact, bằng bổ đề chính quy yếu và sự hội tụ của các martingale;
- lấy một đồ thị ngẫu nhiên từ một graphon, và chứng minh rằng các mẫu lớn ở gần graphon đó;
- chuyển một phát biểu về các đồ thị lớn thành một phát biểu về một giới hạn, và ngược lại;
- chứng minh bất đẳng thức của giả thuyết Sidorenko cho cây, chu trình chẵn, đồ thị hai phía đầy đủ và mọi đồ thị hai phía có một đỉnh kề với toàn bộ phía bên kia;
- nói rõ điều gì chỉ là giả thuyết và điều gì đã biết về các đồ thị cưỡng bức.

## Kiến thức cần có

Chương này dùng nhiều giải tích hơn các chương khác. Từ N6, bạn cần tích phân trên hình vuông, các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini), định lý hội tụ bị chặn (@cor:mct-bounded) và không gian $L^1$. Từ P3, bạn cần [[conditional-expectation|kỳ vọng có điều kiện]] theo một phân hoạch (@prop:cexp-partition) và sự hội tụ của các [[martingale|martingale]] bị chặn (@prop:mconv-lp). Từ P1, ta dùng các bất đẳng thức Chebyshev và Hoeffding (@thm:chebyshev-inequality, @thm:hoeffding), bổ đề Borel-Cantelli thứ nhất (@thm:borel-cantelli-first) và luật mạnh số lớn (@thm:strong-law). Từ tập này, bạn cần [[weak-regularity-lemma|bổ đề chính quy yếu]] và các [[quasirandom-graph|đồ thị tựa ngẫu nhiên]] của Chương 4. @sec:glim-applications cho các chứng minh mới của những định lý trong Chương 1 và Chương 5.

Mọi đồ thị đều hữu hạn, không có khuyên và không có cạnh bội. Ta dùng $H$ cho một đồ thị nhỏ cố định và $G$ cho một đồ thị lớn. Ký hiệu $\lvert S \rvert$ là độ đo Lebesgue của một tập $S \subseteq [0, 1]$, và là số phần tử của một tập hữu hạn. Trong chương này, các tập trong $[0, 1]$ và các hàm trên $[0, 1]^k$ là các tập Borel và các [[borel-measurable-function|hàm Borel]]. Quy ước này không làm mất tính tổng quát, vì mỗi hàm đo được Lebesgue bằng một hàm Borel hầu khắp nơi.

---
title: Ghi chú
source: content/F3-set-theory/04-transfinite-recursion/notes.md
source_hash: "d495b245"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép lặp siêu hạn bắt đầu trước các số siêu hạn. Trong bài báo năm 1872 về chuỗi lượng giác [@cantor1872], Cantor định nghĩa tập dẫn xuất $P'$ của một tập điểm $P$, tập các điểm giới hạn của nó, và các lần lặp $P^{(n)}$ của nó. Trong phần thứ năm của loạt bài về tập điểm, năm 1883 [@cantor1883], ông đưa vào các số siêu hạn bằng hai nguyên lý sinh, số liền sau và giới hạn. Cùng bài báo đó đặt tên cho các tập hoàn hảo và phát biểu một dạng đầu tiên của định lý rằng một tập đóng là một tập hoàn hảo và một tập đếm được. @exr:tfr-cantor-derived đi theo hướng này.

Cuốn sách năm 1914 của Hausdorff [@hausdorff1914] trình bày quy nạp siêu hạn và đệ quy siêu hạn như các nguyên lý làm việc, để dùng trong chứng minh và định nghĩa. Năm 1915 Friedrich Hartogs [@hartogs1915] làm việc trong hệ tiên đề của Zermelo không có tiên đề chọn. Với mỗi tập ông đưa ra một tập được sắp thứ tự tốt không thể ánh xạ đơn ánh vào nó, và ông kết luận rằng tính so sánh được của hai tập bất kỳ kéo theo định lý sắp thứ tự tốt. Kanamori kể rằng Hessenberg đã chỉ cho ông cách mô tả các thứ tự tốt bằng các hệ đoạn cuối [@kanamori2012]. @exr:tfr-hartogs cho chứng minh bằng các công cụ của chương này.

John von Neumann cho định lý đệ quy dạng hiện đại của nó năm 1928 [@vonneumann1928]. Ông chứng minh, với tiên đề thay thế, rằng một hàm trên các số thứ tự được xác định bởi một quy tắc cho mỗi giá trị từ các giá trị trước đó. Chứng minh của ông ghép các hàm xác định trên các đoạn đầu, như các xấp xỉ của @thm:tfr-recursion. Lịch sử tiên đề thay thế của Kanamori [@kanamori2012] chỉ ra rằng chứng minh cần tiên đề thay thế ở các tầng giới hạn, nơi các mảnh phải được gom vào một tập.

Andrzej Mostowski chứng minh định lý phép co như Định lý 3 của một bài báo năm 1949 về một mệnh đề không quyết định được của số học [@mostowski1949]. Nó trở thành công cụ tiêu chuẩn để thay một mô hình bị chặn dưới tốt và ngoại diên của lý thuyết tập hợp bằng một mô hình bắc cầu.

## Đi tiếp từ đây

Chương 5 định nghĩa tổng, tích và lũy thừa của các số thứ tự bằng đệ quy với ba trường hợp, như trong @ex:tfr-ordinal-sum. Các số $\varepsilon$ của Chương 5 là các điểm bất động của hàm chuẩn tắc $\alpha \mapsto \omega^\alpha$. Chương 6 dùng số thứ tự $h(X)$ của @exr:tfr-hartogs để dựng các số thứ tự đầu $\omega_\alpha$, bằng một phép đệ quy trên $\alpha$. Chương 7 đặt tên cho tiên đề chọn phụ thuộc của @exr:tfr-descending và chứng minh bổ đề Zorn bằng một phép đệ quy siêu hạn thực hiện một lựa chọn ở mỗi bước. Chương 9 dùng các điểm bất động của hàm chuẩn tắc để dựng các tập đóng không bị chặn. Chương 10 định nghĩa các tầng $V_\alpha$ của @ex:tfr-stages và hạng của một tập bằng đệ quy trên $\in$, với bao đóng bắc cầu của @prop:tfr-epsilon-well-founded.

Trong Lean, `WellFounded.fix` là cách định nghĩa một hàm bằng một phép đệ quy không theo cấu trúc, và chính Lean chứng minh rằng các định nghĩa như thế kết thúc nhờ một quan hệ bị chặn dưới tốt.

## Sách khác

*Elements of Set Theory* của H. Enderton [@enderton1977] chứng minh định lý đệ quy siêu hạn cho thứ tự tốt, với các xấp xỉ, và thêm nhiều bài tập. *Set Theory* của K. Kunen [@kunen2011] xử lý phép đệ quy trên các quan hệ bị chặn dưới tốt có dạng giống tập, và chứng minh phép co Mostowski ở dạng đó. *Set Theory* của T. Jech [@jech2003] trình bày mọi kết quả của chương này trong vài trang, và là tài liệu tham khảo tiêu chuẩn.

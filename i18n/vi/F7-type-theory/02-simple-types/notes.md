---
title: Ghi chú
source: content/F7-type-theory/02-simple-types/notes.md
source_hash: "03b69c9b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép tính λ năm 1932 được dự định làm một logic [@church1932], và Kleene và Rosser đã chứng minh nó là mâu thuẫn [@kleenerosser1935]. Câu trả lời năm 1940 của Church là lý thuyết kiểu đơn giản, trong đó mỗi biến mang một kiểu và một hàm chỉ có thể được áp dụng cho một đối số thuộc miền xác định của nó [@church1940]. Các hạng thức của ông là các hạng thức phong cách Church của @sec:stlc-rules, với các hằng logic của logic bậc cao được thêm vào. Curry đã gán kiểu cho các tổ hợp tử năm 1934, và ông thấy rằng các kiểu của $K$ và $S$ là các tiên đề của logic kéo theo [@curry1934]; các kiểu của ông được gán cho các hạng thức không định kiểu, theo phong cách của @sec:stlc-rules mang tên ông. Curry và Feys phát triển lý thuyết hàm tính này trong chuyên khảo của họ [@curry1958].

Robinson tìm ra thuật toán hợp nhất của @sec:stlc-inference năm 1965, cho các chứng minh bằng phép phân giải trong logic bậc nhất [@robinson1965]. Hindley áp dụng nó cho các kiểu của logic tổ hợp và chứng minh rằng mọi hạng thức định kiểu được đều có một kiểu chính [@hindley1969]. Milner tìm ra cùng thuật toán đó cho ngôn ngữ ML và thêm $\operatorname{let}$ [@milner1978], và Damas và Milner chứng minh năm 1982 rằng thuật toán W tìm ra các kiểu chính [@damasmilner1982].

Chứng minh tính chuẩn hóa yếu trong @sec:stlc-weak nằm trong một ghi chép của Turing mà ông không công bố, và Gandy công bố nó năm 1980 [@gandy1980turing]. Tait đưa ra các hạng thức khả quy của @sec:stlc-tait năm 1967, cho System T của Gödel [@tait1967]. Girard mở rộng phương pháp này cho Hệ F năm 1971, với các ứng viên khả quy [@girard1971], và trong luận án năm 1972 của ông. Các bài giảng của ông cùng Lafont và Taylor cho dạng với CR1 tới CR3 được dùng ở đây [@girard1989]. Schwichtenberg tìm ra các hàm định nghĩa được tại kiểu $N$ năm 1975 [@schwichtenberg1975].

## Đi tiếp từ đây

Chương 3 đọc các kiểu của chương này như các mệnh đề và các hạng thức có kiểu như các chứng minh. Kiểu $A \to B$ trở thành phép kéo theo, tích trở thành phép hội và tổng trở thành phép tuyển, và một bước β trở thành việc loại bỏ một đường vòng khỏi một chứng minh của suy diễn tự nhiên. Khi đó @thm:stlc-strong-normalization nói rằng mọi chứng minh có một dạng chuẩn tắc, và các hạng thức chuẩn tắc đóng của @lem:stlc-closed-normal và @exr:stlc-closed-normal trở thành các chứng minh chuẩn tắc của một mệnh đề. Chương 4 chứng minh định lý khử phép cắt cho một phép tính dãy, một định lý chuẩn hóa cho một dạng chứng minh khác. Chương 5 thêm các biến kiểu có thể bị ràng buộc, Hệ F của Girard, trong đó kiểu chính $(\alpha \to \alpha) \to \alpha \to \alpha$ của $\overline{2}$ trở thành kiểu duy nhất $\forall \alpha.(\alpha \to \alpha) \to \alpha \to \alpha$ của mọi số Church, và Chương 6 chứng minh tính chuẩn hóa mạnh của nó bằng dạng của Girard cho phương pháp của Tait. Các Chương 7 và 8 cho các kiểu phụ thuộc vào các hạng thức và thêm các kiểu quy nạp cùng các hàm đệ quy nguyên thủy của chúng, mà System T là trường hợp đơn giản nhất, và Chương 12 trở lại với hạt nhân của Lean, hạt nhân kiểm tra đẳng thức định nghĩa bằng phép rút gọn, với nhiều quy tắc hơn β.

## Sách khác

[@hindley2008, Chapters 10 to 12] xét các kiểu đơn giản theo phong cách Church và Curry, cho các λ-hạng thức và cho các tổ hợp tử, với các kiểu chính của @sec:stlc-inference, và [@hindley2008, Appendix A3] có các chứng minh tính chuẩn hóa mạnh bằng phương pháp của Tait. [@girard1989] là trình bày ngắn nhất của các chứng minh của @sec:stlc-weak và @sec:stlc-tait: Chương 4 chứng minh tính chuẩn hóa yếu bằng các bậc, Chương 6 chứng minh tính chuẩn hóa mạnh bằng tính khả quy, và Chương 7 xét System T. Cuốn sách của Barendregt về phép tính không định kiểu [@barendregt1984] có một phụ lục về phép tính λ có kiểu.

Lean 4 được de Moura và Ullrich mô tả [@demoura2021]. Bộ tinh chế của nó điền vào các kiểu mà người dùng bỏ đi, bằng một phép hợp nhất thuộc loại trong @sec:stlc-inference, và hạt nhân của nó kiểm tra kết quả theo phong cách Church.

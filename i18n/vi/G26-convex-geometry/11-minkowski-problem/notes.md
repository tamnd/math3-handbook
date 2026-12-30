---
title: "Ghi chú"
source: content/G26-convex-geometry/11-minkowski-problem/notes.md
source_hash: "5a32cbac"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các sự kiện trong đoạn này lấy từ bài tổng quan của Alexandrov, Kopteva và Kutateladze [@alexandrovkoptevakutateladze2005]. Họ phát biểu định lý cho các đa diện lồi của @thm:mnkp-polytopes kèm tên của Minkowski, và liệt kê bài báo năm 1897 của ông về các đa diện lồi cùng bài báo năm 1903 về thể tích và diện tích mặt [@minkowski1903]. Họ nói rằng A. D. Alexandrov, và một cách độc lập W. Fenchel và B. Jessen, đã đưa ra độ đo diện tích mặt vào năm 1938. Họ cũng nói rằng Alexandrov là người đầu tiên chứng minh định lý tổng quát dưới dạng của @thm:mnkp-general và @thm:mnkp-uniqueness. Họ dẫn lời Grünbaum: Blaschke là người đầu tiên mô tả tổng trong @def:mnkp-blaschke-sum cho các vật thể trơn, còn tổng của các đa diện lồi đã nằm ẩn trong công trình của Minkowski. Ví dụ của họ về hai khối tứ diện có tổng Minkowski với 14 mặt và tổng Blaschke với 8 mặt. Chúng tôi không mở các bài báo của Minkowski, của Alexandrov, của Fenchel và Jessen, của Blaschke, hay của Kneser và Süss, nên chương này không nói gì về nội dung của chúng.

Klain mô tả chứng minh của Minkowski cho các đa diện lồi gồm hai bước [@klain2004]. Một lập luận tối ưu tuyến tính cho một đa diện lồi có dữ liệu mặt tối đa cho trước. Sau đó các trường hợp dấu bằng xảy ra trong bất đẳng thức Minkowski cho tính duy nhất của nó, sai khác một phép tịnh tiến. Mục 11.3 và Mục 11.4 cũng tách riêng hai bước này. Mục 11.3 dùng trường hợp dấu bằng xảy ra trong bất đẳng thức thứ nhất của Minkowski, và Mục 11.4 tìm đa diện lồi như lời giải của một bài toán tìm giá trị lớn nhất. Bản thân Klain chứng minh sự tồn tại và tính duy nhất cùng một lúc, bằng quy nạp theo số chiều, với mặt phẳng là bước đầu tiên.

Loftin, Wang và Yang viết tổng quan về bài toán trơn [@loftinwangyang2010, Section 1]. Họ nói rằng Minkowski, Lewy và Alexandrov đã thu được sự tồn tại và tính duy nhất của các nghiệm suy rộng. Họ cũng nói rằng Nirenberg và Pogorelov, độc lập với nhau, đã chứng minh sự tồn tại của các nghiệm trơn vào đầu những năm 1950. Sau đó Cheng và Yau dùng các ước lượng tiên nghiệm của Calabi và Pogorelov để chứng minh tính chính quy của nghiệm [@chengyau1976].

## Đi tiếp từ đây

Chương 12, về các hàm định giá và định lý Hadwiger, dùng @thm:mnkp-cosine và @prop:mnkp-even-polynomials của Mục 11.6 trong bước của Klain cho các vật thể đối xứng tâm. Ở đó, nhờ biến đổi cosin, hàm tựa của một vật thể trơn đối xứng là hiệu của các hàm tựa của hai zonoid. Tập G3 hỏi về một mặt lồi đóng có độ cong Gauss cho trước, và các Mục 11.4, 11.5 và 11.8 trả lời câu hỏi này. Tập G42 về hình học lồi tiệm cận có G26 là kiến thức cần có, nhưng tập đó chưa có thư mục.

Khi tìm trong bản Mathlib đã cố định các khái niệm độ đo diện tích mặt, biến đổi cosin, zonoid, vật thể hình chiếu và bài toán Minkowski, chúng tôi không thấy khái niệm nào trong số đó. Vì vậy @exr:mnkp-lean-triangle chỉ chứng minh trong Lean sự cân bằng của các pháp tuyến cạnh của một tam giác.

## Sách khác

Hug và Weil chứng minh các kết quả chính của chương này trong tập bài giảng mở của họ [@hugweil2011]. Chúng tôi đã mở bản sửa đổi ngày 24 tháng 1 năm 2011. Tính duy nhất sai khác một phép tịnh tiến là Theorem 3.5.5 ở đó, và Corollary 3.5.6 nói rằng nếu độ đo đối xứng thì vật thể cũng đối xứng. Theorem 3.5.7 là định lý cho các đa diện lồi, và Theorem 3.5.8 là định lý tồn tại tổng quát. Trong Section 3.6, họ đặc trưng các zonoid bằng các độ đo chẵn (Theorem 3.6.2), chứng minh rằng các vật thể hình chiếu là zonoid (Corollary 3.6.3), và chứng minh định lý hình chiếu của Alexandrov (Corollary 3.6.7). Sau này Hug và Weil viết một giáo trình cho học viên cao học về cùng chủ đề [@hugweil2020].

Bài tổng quan [@alexandrovkoptevakutateladze2005] không tự trình bày chứng minh của bất đẳng thức Kneser-Süss mà dẫn tới tài liệu khác, và xét các bài toán cực trị cho các đa diện lồi có các pháp tuyến cho trước. Về các bài toán $L_p$, bài báo của Hug, Lutwak, Yang và Zhang [@huglutwakyangzhang2005] cho hai chứng minh của sự tồn tại cho các đa diện lồi khi $p > 1$. Bài báo của Böröczky, Lutwak, Yang và Zhang [@boroczkylutwakyangzhang2013] cho điều kiện tập trung trên không gian con cùng chứng minh của nó.

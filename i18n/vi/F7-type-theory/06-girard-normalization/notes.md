---
title: Ghi chú
source: content/F7-type-theory/06-girard-normalization/notes.md
source_hash: "b1dc263f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tait đưa ra tính khả quy năm 1967 để chứng minh rằng các hạng thức của Hệ T của Gödel chuẩn hóa được [@tait1967], đó là phương pháp của Chương 2. Girard mở rộng nó cho Hệ F trong một bài nói tại Hội nghị Logic Scandinavia lần thứ hai, được công bố năm 1971 [@girard1971]. Ở đó ông định nghĩa các ứng viên khả quy, đọc $\forall X$ như một phép giao trên tất cả chúng, và dùng kết quả để chứng minh định lý khử cắt cho số học bậc hai. Cũng bài báo đó mở rộng diễn giải của Gödel cho số học bậc hai, như tên của nó cho thấy. Luận án năm 1972 của ông mở rộng phương pháp cho Hệ F$\omega$, trình bày đầy đủ diễn giải của số học bậc hai trong Hệ F đứng sau @thm:girsn-unprovable, và đặc trưng hóa các hàm mà các hạng thức định nghĩa [@girard1972].

Hàm của @prop:girsn-ackermann bắt nguồn từ hàm ba đối số của Ackermann [@ackermann1928]. Dạng hai đối số trong @def:prec-ackermann đến từ Péter và Robinson [@peter1935; @robinson1948].

Gallier so sánh các điều kiện mà những tác giả khác nhau đặt lên các ứng viên, cho Hệ F và các mở rộng của nó [@gallier1990]. @exr:girsn-gallier1990 đi theo một trong các so sánh đó, với các tập bão hòa.

## Đi tiếp từ đây

Chương 7 phát biểu tính chuẩn hóa mạnh của phép tính các cấu trúc, mà các chứng minh của nó mở rộng các ứng viên của chương này. Chương 10 quay lại tính phi vị từ của `Prop`, điều đã làm cho các định nghĩa của @sec:girsn-lean khả thi. Chương 13 đặt định lý của Girard giữa các kết quả đo sức mạnh của một lý thuyết kiểu bằng hệ số học chứng minh được nó phi mâu thuẫn.

## Sách khác

[@girard1989] trình bày chứng minh của chương này theo dạng riêng của Girard, với các điều kiện CR1 đến CR3. Sách cũng trình bày phác thảo định lý biểu diễn. [@gallier1990] là một bài tổng quan dài về các biến thể của phương pháp cho Hệ F và các mở rộng của nó.

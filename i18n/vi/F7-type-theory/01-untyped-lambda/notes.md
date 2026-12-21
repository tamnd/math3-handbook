---
title: Ghi chú
source: content/F7-type-theory/01-untyped-lambda/notes.md
source_hash: "980d1c51"
translator: agent
reviewed_by: ""
---

## Lịch sử

Church đưa ra ký hiệu λ năm 1932, như một phần của một hệ logic trong đó các công thức và các hàm đều là các hạng thức [@church1932]. Kleene và Rosser, các học trò của ông, đã chứng minh năm 1935 rằng hệ này và logic tổ hợp của Curry là mâu thuẫn [@kleenerosser1935]. Phần còn lại của hệ là phép tính của chương này. Năm 1936 Church và Rosser chứng minh tính phi mâu thuẫn của nó dưới dạng @prop:ulc-unique-normal-form, với định lý nay mang tên họ [@churchrosser1936]. Cùng năm đó Church dùng tính λ-định nghĩa được để cho “tính được một cách hiệu quả” một nghĩa chính xác, và chứng minh, theo nghĩa này, rằng không có thuật toán nào quyết định một hạng thức có dạng chuẩn tắc hay không [@church1936a]. Turing chỉ ra rằng các hàm λ-định nghĩa được là các hàm mà các máy của ông tính được [@turing1937]. Trình bày của chính Church về phép tính là cuốn sách năm 1941 của ông [@church1941], cuốn sách xét phép tính λI của @exr:ulc-church1941 bên cạnh phép tính đầy đủ.

Curry và Feys đã viết chuyên khảo về logic tổ hợp và phép tính λ [@curry1958]. Định nghĩa phép thế theo các trường hợp của họ, với phép đổi tên của điều kiện 5, là định nghĩa của @def:ulc-substitution, và họ đã đưa ra định lý tiêu chuẩn hóa đằng sau @thm:ulc-normalization. Tait và Martin-Löf tìm ra chứng minh tính hợp lưu bằng phép rút gọn song song vào đầu những năm 1970, và Takahashi thêm khai triển đầy đủ $M^*$ và tính chất tam giác, làm chứng minh ngắn lại thành chứng minh của @sec:ulc-confluence [@takahashi1995]. De Bruijn đưa ra các chỉ số của ông năm 1972, cho bộ kiểm tra chứng minh Automath [@debruijn1972]. Cuốn sách năm 1984 của Barendregt trở thành tài liệu tham khảo của lĩnh vực [@barendregt1984]; quy ước về biến của @sec:ulc-terms là của ông.

## Đi tiếp từ đây

Chương 2 gán cho mỗi hạng thức một kiểu, loại bỏ $\lambda x.x x$, và chứng minh rằng mọi hạng thức có kiểu đều chuẩn hóa mạnh. Vậy các câu hỏi của @sec:ulc-strategies, chiến lược nào tìm ra dạng chuẩn tắc, biến mất với các hạng thức có kiểu. Chương 3 đọc các hạng thức có kiểu như các chứng minh, và bước β như việc loại bỏ một đường vòng khỏi một chứng minh. Các Chương 5 và 6 thêm các kiểu đa hình, và các Chương 7 tới 10 thêm các kiểu phụ thuộc, các kiểu quy nạp và các vũ trụ, cho tới lý thuyết kiểu của Lean. Mỗi phép tính này giữ các hạng thức của @def:ulc-term, phép thế của @def:ulc-substitution và quy tắc β, và các chứng minh tính hợp lưu về sau đi theo kế hoạch của @sec:ulc-confluence. Chương 12 trở lại với nhân kiểm tra của Lean, nhân kiểm tra lưu các hạng thức với các chỉ số de Bruijn của @sec:ulc-de-bruijn và quyết định đẳng thức định nghĩa bằng cách rút gọn về dạng chuẩn tắc đầu yếu. Gói Go `examples/F7/ulc` là nền tảng của các bộ kiểm tra của các chương sau.

## Sách khác

[@hindley2008, Chapter 1 and Appendices A1 and A2] xét các hạng thức, phép thế, phép chuyển đổi α và các chứng minh tính hợp lưu ở mức của chương này, và Chương 2 của nó xét logic tổ hợp, hệ của @exr:ulc-takahashi. [@barendregt1984] là tài liệu tham khảo: các Chương 2 và 3 cho phép chuyển đổi và phép rút gọn, và Phần III cho lý thuyết phép rút gọn, với định lý Church-Rosser, định lý bảo toàn cho phép tính λI và phép tiêu chuẩn hóa trong Chương 11, và các chiến lược trong Chương 13.

Lean 4 được de Moura và Ullrich mô tả [@demoura2021]. Mathlib có lý thuyết về các quan hệ của @sec:ulc-confluence [@mathlib2026]. `Relation.ReflTransGen r` là không hoặc nhiều bước của một quan hệ `r`, `Relation.ReflGen r` là nhiều nhất một bước, và `Relation.Join r a b` nói rằng `a` và `b` có một kết quả rút gọn `r` chung. Định lý `Relation.church_rosser` là @lem:ulc-tiling ở một dạng mạnh hơn, với một giả thiết yếu hơn: nếu một bước của `r` và một bước luôn có thể được nối bằng nhiều nhất một bước ở một bên và một số bước bất kỳ ở bên kia, thì hai phép rút gọn bất kỳ có thể được nối.

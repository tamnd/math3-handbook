---
title: Ghi chú
source: content/F7-type-theory/03-curry-howard/notes.md
source_hash: "cb36ac03"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thuyết trực giác của Brouwer đòi một chứng minh của một phát biểu tồn tại phải cho một cách để tìm ra đối tượng. Heyting viết ra các quy tắc của logic trực giác năm 1930, và Kolmogorov đọc các công thức như các bài toán và các chứng minh của chúng như các lời giải [@kolmogorov1932]; các mệnh đề của @def:cuho-bhk kết hợp hai cách đọc này. Gentzen đưa ra suy diễn tự nhiên năm 1935, với hệ trực giác NJ và hệ cổ điển NK [@gentzen1935]. Ông thấy rằng các quy tắc cho mỗi phép nối đi thành cặp, các phép đưa vào và các phép loại bỏ, và rằng một phép loại bỏ đứng sau một phép đưa vào có thể được loại bỏ, nhưng ông chỉ công bố định lý dạng chuẩn tắc cho phép tính dãy của mình. Prawitz chứng minh tính chuẩn hóa cho suy diễn tự nhiên năm 1965, với các phép chuyển giao hoán cho $\vee$ và $\exists$ và tính chất công thức con [@prawitz1965].

Năm 1934 Curry thấy rằng các kiểu của các tổ hợp tử là các tiên đề của logic kéo theo [@curry1934], và Curry và Feys trình bày sự ghép đôi giữa lý thuyết hàm tính và logic kéo theo trong cuốn sách năm 1958 của họ [@curry1958]. Ghi chú năm 1969 của Howard, công bố năm 1980, mở rộng nó tới suy diễn tự nhiên với mọi phép nối, ghép chuẩn hóa chứng minh với rút gọn hạng thức, và xử lý các lượng từ của số học bằng các hạng thức có kiểu phụ thuộc vào hạng thức [@howard1980]. Kripke đưa ra các mô hình của ông cho logic trực giác năm 1965 [@kripke1965], và Statman chứng minh năm 1979 rằng logic mệnh đề trực giác là PSPACE-đầy đủ [@statman1979]. Griffin phát hiện năm 1990 rằng các toán tử điều khiển của các ngôn ngữ lập trình có các kiểu của các luật cổ điển [@griffin1990]. Lambek chỉ ra rằng phép tính λ có kiểu với các tích là ngôn ngữ nội tại của các phạm trù đóng Descartes, và cuốn sách của ông với Scott cho các chi tiết [@lambek1986].

## Đi tiếp từ đây

Chương 4 chứng minh định lý khử phép cắt cho một phép tính dãy của logic trực giác. Nó cho tính chất công thức con theo một cách khác, và một phương pháp quyết định tìm kiếm chứng minh từ kết luận đi lên. Chương 5 thêm các lượng từ trên các kiểu. Qua sự tương ứng System F của nó là logic mệnh đề bậc hai, trong đó $\wedge$, $\vee$ và $\bot$ có thể định nghĩa từ $\to$ và $\forall$, và Chương 6 chứng minh tính chuẩn hóa của nó. Chương 7 thêm các kiểu phụ thuộc $\Pi$ và $\Sigma$, các kiểu này mở rộng sự tương ứng tới các lượng từ của logic bậc nhất, như @exr:cuho-howard1980 bắt đầu làm. Chương 8 thêm các kiểu quy nạp, mà các hàm khử của chúng là các chứng minh bằng quy nạp. Chương 12 quay lại Lean, mà nhân của nó kiểm tra các hạng thức chứng minh thuộc loại này với các tiên đề cổ điển của @sec:cuho-classical là các hằng. F6, trong chương về các phạm trù đóng Descartes, cho các phạm trù trong đó các hạng thức chứng minh của mảnh kéo theo và hội là các cấu xạ.

## Sách khác

[@sorensen2006] bao quát chương này và nhiều hơn: logic trực giác, suy diễn tự nhiên và tính chuẩn hóa của nó, các mô hình Kripke, độ phức tạp của bài toán cư trú, logic cổ điển với các toán tử điều khiển, và sự tương ứng cho System F và các kiểu phụ thuộc. [@girard1989, Chapter 3] cho sự tương ứng trong vài trang, Chương 4 chứng minh tính chuẩn hóa theo bậc, và Chương 10 xử lý các tổng và các phép chuyển giao hoán. [@vandalen2013] là một giáo trình logic có một chương về logic trực giác và ngữ nghĩa Kripke của nó, cùng tính đầy đủ của chúng, và một chương về tính chuẩn hóa của suy diễn tự nhiên. [@lambek1986] phát triển mặt phạm trù, mà mục cuối của chương này cho một cái nhìn thoáng qua.

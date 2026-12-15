---
title: Ghi chú
source: content/D1-discrete-mathematics/01-counting/notes.md
source_hash: "8a268130"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quy tắc cộng và quy tắc nhân cũng lâu đời như chính việc đếm, và không ai có thể nói tên người đầu tiên dùng chúng. Các văn bản cổ ở Ấn Độ, ở Trung Đông và ở châu Âu đã dùng chúng cho nhiều phép đếm. Người ta đếm các từ có thể tạo ra từ một bảng chữ cái, các vị có thể pha trộn từ một danh sách, và các thể thơ. Những phép đếm này là chủ đề của Chương 2, chương sẽ kể một phần câu chuyện đó.

Phép đếm bắt tay xuất hiện trên sách vở sớm hơn phần lớn lý thuyết đồ thị. Euler viết nó năm 1736 trong bài báo của ông về bảy cây cầu ở Konigsberg, công bố năm 1741 [@euler1741]. Ông nhận xét rằng số cầu tại bốn vùng của thành phố cộng lại bằng hai lần số cầu, vì mỗi cây cầu có hai đầu. Chứng minh của @prop:handshake-count chính là lập luận của ông được diễn đạt bằng lời khác. Công thức $v - e + f = 2$ của @ex:cnt-soccer-ball cũng là của ông, từ một bài báo muộn hơn.

Đếm bằng hai cách có nhiều tên gọi. Một số sách gọi nó là nguyên lý Fubini, theo tên định lý về thứ tự lấy tích phân trong tích phân kép, vì @eq:cnt-double đổi thứ tự của một tổng kép theo cùng cách đó. Những sách khác gọi nó là đếm theo hai cách. [@aigner2018] có một chương về phương pháp này, với những chứng minh chỉ dài vài dòng.

Chứng minh song ánh trở thành một phương pháp riêng vào thế kỷ hai mươi. [@stanley2012] yêu cầu một chứng minh tổ hợp, bằng một song ánh hoặc bằng một phép đếm hai cách, trong nhiều bài tập, và đánh giá độ khó của từng bài tập. [@benjamin2003] chứng minh hơn hai trăm đẳng thức, mỗi đẳng thức bằng cách đếm một tập theo hai cách.

Các bảng gồm các số 0 và 1 với tổng hàng và tổng cột cho trước của @exr:cnt-permutation-matrices có một lịch sử dài trong thống kê, nơi chúng là các bảng có tổng cố định. Anand, Dumir và Gupta tìm ra số đếm cho trường hợp tổng bằng 2 bằng hàm sinh vào năm 1966 [@anand1966], còn với tổng bất kỳ thì chưa có công thức dạng đóng nào được biết.

## Đi tiếp từ đây

Chương 2 dùng quy tắc nhân để đếm các cách sắp xếp và các cách chọn, và Chương 3 chỉ ra rằng số $s(n, k)$ của @ex:cnt-complement-bijection là hệ số nhị thức. Chương 4 biến quy tắc cộng thành nguyên lý chuồng bồ câu, và Chương 5 sửa quy tắc cộng cho các tập chồng lên nhau. Phép đếm bắt tay trở lại ở Chương 9 như định lý đầu tiên về đồ thị. P1 Xác suất chia một số đếm cho một số đếm khác, và mỗi xác suất trên một tập hữu hạn với các khả năng như nhau là một phép đếm của chương này. D2 Tổ hợp lấy chứng minh song ánh làm công cụ chính.

## Sách khác

[@lovasz2003, Chapter 1] trình bày cùng các quy tắc này với nhiều câu đố, và là cuốn sách gần với chương này nhất. [@levin2019, Chapter 1] có miễn phí trên mạng và có nhiều bài tập kèm gợi ý. [@stanley2012, Chapter 1] khó hơn và đi xa hơn nhiều; mục đầu tiên của nó đếm bằng song ánh ngay từ trang đầu. [@benjamin2003] là một cuốn sách về các chứng minh bằng đếm mà người đọc chương này có thể bắt đầu đọc ngay.

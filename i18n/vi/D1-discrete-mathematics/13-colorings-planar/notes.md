---
title: Ghi chú
source: content/D1-discrete-mathematics/13-colorings-planar/notes.md
source_hash: "7fd624f0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1852, khi tô màu một bản đồ các hạt của nước Anh, F. Guthrie nhận thấy rằng bốn màu là đủ. Em trai ông, Frederick, chuyển câu hỏi tới A. De Morgan, người đã viết thư về nó cho W. R. Hamilton ngay trong ngày hôm đó. A. Cayley nêu câu hỏi tại Hội Toán học London năm 1878, và năm 1879 A. B. Kempe công bố một chứng minh [@kempe1879]. Ý tưởng của ông là phép đổi hai màu dọc theo một xích, tức là xích Kempe của Mục 7. Năm 1890 P. J. Heawood tìm ra một bản đồ mà trên đó lập luận của Kempe thất bại. Từ lập luận đó ông giữ lại chứng minh cho năm màu.

Sau đó câu hỏi còn bỏ ngỏ trong 86 năm. G. D. Birkhoff và H. Heesch phát triển hai công cụ giải quyết được nó. Một cấu hình khả quy không thể xuất hiện trong một phản ví dụ nhỏ nhất. Phương pháp phóng điện di chuyển điện tích quanh một đồ thị và chứng tỏ rằng một cấu hình khả quy nào đó phải xuất hiện. K. Appel và W. Haken hoàn thành chương trình này năm 1976 với sự trợ giúp của máy tính [@appel1977]. N. Robertson, D. Sanders, P. Seymour và R. Thomas đưa ra một chứng minh ngắn hơn cùng loại năm 1997 [@robertson1997], và G. Gonthier kiểm tra đầy đủ chứng minh đó bằng trợ lý chứng minh Coq năm 2005 [@gonthier2008]. R. Wilson kể toàn bộ câu chuyện cho bạn đọc phổ thông [@wilson2014].

Công thức $v - e + f = 2$ cho các khối đa diện lồi xuất hiện trong một bức thư của L. Euler gửi C. Goldbach năm 1750. Chứng minh của chính Euler có những lỗ hổng; A.-M. Legendre đưa ra một chứng minh đầy đủ năm 1794. Cuốn sách của D. Richeson là lịch sử của công thức này và nhiều chứng minh của nó [@richeson2008]. Năm 1930 K. Kuratowski chứng minh rằng $K_5$ và $K_{3,3}$ là các vật cản duy nhất đối với tính phẳng [@kuratowski1930].

R. L. Brooks chứng minh định lý của mình năm 1941, khi còn là sinh viên ở Cambridge [@brooks1941]. Thứ tự tham lam theo bậc giảm dần là của D. Welsh và M. Powell, những người đã dùng nó năm 1967 để xếp lịch thi [@welsh1967]. J. Mycielski đưa ra cách dựng các đồ thị không có tam giác và có sắc số lớn năm 1955 [@mycielski1955]; @exr:col-mycielski theo sát bài báo hai trang của ông. V. G. Vizing chứng minh định lý của ông về tô màu cạnh năm 1964, và D. Kőnig chứng minh trường hợp đồ thị hai phía năm 1916.

## Đi tiếp từ đây

D3 Lý thuyết đồ thị chứng minh định lý Brooks, định lý Vizing và định lý Kuratowski, và nghiên cứu tô màu các đồ thị được vẽ trên các mặt khác, nơi cận Heawood thay cho bốn màu. Phương pháp xác suất của Chương 15 cho các đồ thị có chu trình ngắn nhất dài và đồng thời có sắc số lớn, một kết quả của P. Erdős năm 1959 vượt xa cách dựng của Mycielski. C2 Thuật toán trở lại câu hỏi vì sao sắc số khó tính. Quyết định xem một đồ thị có tô được bằng 3 màu hay không là NP-đầy đủ, trong khi một phép thử tính phẳng mất thời gian tỉ lệ với cỡ của đồ thị.

## Sách khác

Cuốn *Introduction to Graph Theory* của D. West [@west2001, Chapters 5 to 7] trình bày tô màu, đồ thị phẳng và tô màu cạnh chi tiết hơn chương này, với nhiều bài tập. Cuốn *Graph Theory* của R. Diestel [@diestel2017, Chapters 4 and 5] là giáo trình chuẩn cho bậc sau đại học và xử lý tô pô của mặt phẳng một cách cẩn thận. L. Lovász, J. Pelikán và K. Vesztergombi [@lovasz2003, Chapter 13] trình bày ngắn gọn và dễ đọc về đồ thị phẳng và định lý năm màu. *Proofs from THE BOOK* [@aigner2018] có các chương về công thức Euler và về tô năm màu các đồ thị phẳng đã vẽ.

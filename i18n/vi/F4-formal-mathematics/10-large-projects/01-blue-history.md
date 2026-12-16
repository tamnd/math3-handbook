---
title: "Các chứng minh lớn đầu tiên"
source: content/F4-formal-mathematics/10-large-projects/01-blue-history.md
source_hash: "f8ebf492"
translator: agent
reviewed_by: ""
---

Ý tưởng rằng một cỗ máy có thể kiểm tra cả một cuốn sách toán còn cũ hơn phần lớn các trợ lý chứng minh ngày nay. Mục này kể các chứng minh hình thức lớn đầu tiên đã ra đời thế nào, và mỗi chứng minh để lại bài học gì. @fig:blue-timeline đặt chúng trên một trục.

## Automath và Grundlagen

Năm 1967 Nicolaas de Bruijn khởi đầu ngôn ngữ Automath ở Eindhoven [@debruijn1970]. Trong Automath, một chứng minh là một hạng thức, và một phát biểu là kiểu của nó: đó là ý tưởng mệnh đề là kiểu mà Chương 2 giải thích. Một máy tính kiểm tra từng dòng. De Bruijn muốn chứng tỏ rằng toàn bộ toán học có thể viết theo cách này, nên nhóm của ông cần một cuốn sách thật để thử. Bert van Benthem Jutting chọn cuốn *Grundlagen der Analysis* của Landau [@landau1930], cuốn sách xây dựng số tự nhiên, phân số, số thực và số phức từ các tiên đề Peano. Trong luận án năm 1977, ông đã đưa toàn bộ cuốn sách vào Automath, và máy tính chấp nhận nó [@vanbenthemjutting1977]. Văn bản hình thức dài hơn cuốn sách rất nhiều, nhưng không bước nào được để lại cho người đọc. Tỉ số giữa độ dài của một văn bản hình thức và độ dài của cùng văn bản đó trên giấy vẫn là một thước đo thường dùng cho chi phí của một lần hình thức hóa.

## Định lý bốn màu

Năm 1976 Appel và Haken chứng minh rằng mọi bản đồ trong mặt phẳng đều có thể tô bằng bốn màu, sao cho các nước có chung đường biên giới nhận các màu khác nhau [@appel1977]. Một máy tính kiểm tra hơn một nghìn trường hợp của chứng minh, và không người nào có thể kiểm tra hết chúng. Robertson, Sanders, Seymour và Thomas đưa ra một chứng minh ngắn hơn năm 1997, vẫn cần máy tính [@robertson1997]. Năm 2005 Georges Gonthier và Benjamin Werner kiểm tra toàn bộ chứng minh trong trợ lý chứng minh Coq, cả phần toán lẫn các chương trình cho các trường hợp [@gonthier2008]. Chứng minh không còn phần nào mà ta phải tin. Gonthier thay tô pô của mặt phẳng bằng một mô hình tổ hợp của bản đồ, và ông tạo ra ngôn ngữ chứng minh SSReflect cho công việc này.

## Định lý cấp lẻ

Năm 1963 Feit và Thompson chứng minh rằng mọi nhóm hữu hạn có cấp lẻ đều giải được, trong một bài báo dài 255 trang [@feitthompson1963]. Năm 2006 một nhóm mười lăm người, do Gonthier dẫn dắt, bắt đầu kiểm tra nó trong Coq, và tháng 9 năm 2012 họ hoàn thành [@gonthier2013]. Các tệp của họ có hơn 150 000 dòng. Phần lớn công việc dành cho các thư viện: nhóm hữu hạn, đại số tuyến tính, lý thuyết đặc trưng, lý thuyết Galois. Chứng minh của Feit và Thompson nằm trên đỉnh của chúng. Đây là bài học thứ nhất của các dự án lớn: một chứng minh lớn cần một thư viện lớn, và thư viện có giá trị hơn một định lý đó.

## Giả thuyết Kepler

Năm 1611 Kepler phát biểu rằng không cách xếp các quả cầu bằng nhau nào trong không gian dày đặc hơn cách xếp cam ở một cửa hàng. Năm 1998 Thomas Hales và Samuel Ferguson công bố một chứng minh. Chứng minh dùng những phép tính dài: nhiều quy hoạch tuyến tính và một phép tìm kiếm qua một danh sách lớn các đồ thị phẳng. Các nhà phản biện làm việc với nó trong bốn năm. Họ nói rằng họ chắc chắn 99 phần trăm, nhưng không thể kiểm tra mọi phép tính. Vì vậy tháng 1 năm 2003 Hales khởi đầu dự án Flyspeck, để kiểm tra toàn bộ chứng minh một cách hình thức. Dự án hoàn thành ngày 10 tháng 8 năm 2014. Nó dùng hai hệ thống: HOL Light cho phần lớn chứng minh, và Isabelle cho danh sách các đồ thị phẳng [@hales2017]. Bài báo về dự án có 22 tác giả từ nhiều nước, và công việc này đã sửa nhiều lỗi nhỏ của chứng minh trên giấy. Đây là bài học thứ hai: một chứng minh lớn cần nhiều người, và họ cần một kế hoạch để chia nhau công việc.

::: figure fig:blue-timeline {fig=f4-blue-timeline width=1.0}
Các chứng minh hình thức lớn của mục này và của chương này trên một trục thời gian, cùng hệ thống đã kiểm tra mỗi chứng minh. Một thanh cho thấy các năm làm việc, khi biết được, và một chấm cho thấy điểm kết thúc. Dự án FLT ở Mục 10.5 vẫn đang chạy, nên thanh của nó không có điểm kết thúc.
:::

## Từ Coq và HOL tới Lean

Các dự án của mục này đến từ những nhóm nhỏ gồm các chuyên gia của một hệ thống. Các dự án của những mục sau đến từ một cộng đồng lớn và mở: những người dùng Lean và Mathlib, nhiều người trong số họ là nhà toán học học Lean khi đã trưởng thành. Họ cần một cách cắt một chứng minh thành những phần nhỏ mà một người mới có thể nhận. Mục 10.2 giải thích cách đó.

::: check chk:blue-history
1. Van Benthem Jutting đã kiểm tra gì trong Automath, và ông hoàn thành vào năm nào?
2. Vì sao Flyspeck cần hai hệ thống?
3. Hãy nêu hai bài học của mục này bằng lời của bạn.
:::

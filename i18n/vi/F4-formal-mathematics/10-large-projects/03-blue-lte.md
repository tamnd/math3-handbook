---
title: "Liquid Tensor Experiment"
source: content/F4-formal-mathematics/10-large-projects/03-blue-lte.md
source_hash: "117a4399"
translator: agent
reviewed_by: ""
---

Dự án lớn đầu tiên trong Lean không kiểm tra một định lý cũ. Nó kiểm tra một định lý mới, mà chính tác giả của định lý chưa chắc chắn về nó.

## Lời thách thức

Dustin Clausen và Peter Scholze xây dựng toán học cô đặc, một nền tảng mới cho những phần của toán học trộn đại số với tô pô. Một trong các định lý trung tâm của nó nói về các không gian vectơ thực lỏng. Chứng minh của định lý này dài và tinh tế, và ít người đã đọc trọn nó. Ngày 5 tháng 12 năm 2020 Scholze đăng một lời thách thức trên blog của Kevin Buzzard: hãy kiểm tra định lý này trong một trợ lý chứng minh [@scholze2022]. Ông viết rằng chưa ai khác dám xem xét các chi tiết, và bản thân ông vẫn còn vài nghi ngờ nhỏ. Ông muốn một cỗ máy xóa bỏ chúng. Ông gọi lời thách thức là Liquid Tensor Experiment.

Cộng đồng Lean nhận lời. Johan Commelin dẫn dắt công việc, với Adam Topaz là tác giả chính thứ hai. Họ viết một bản thiết kế của chứng minh, từ các bài giảng của Scholze, và cắt nó thành các nút. Dự án có hai nửa. Mục tiêu đầu tiên là Định lý 9.4 của các bài giảng, một phát biểu kỹ thuật về những đối tượng khác với định lý chính, mà Scholze coi là một bước đệm đủ mạnh. Nửa thứ hai phải chứng tỏ rằng Định lý 9.4 kéo theo định lý chính. Nhóm chứng minh Định lý 9.4 ngày 28 tháng 5 năm 2021 [@leanliquid2022].

## Chứng minh đã dạy điều gì

Ngày 5 tháng 6 năm 2021 Scholze viết về nửa năm đầu tiên [@scholze2021]. Phần khó nhất giờ đã được kiểm tra, và ông đã học được từ công việc hình thức. Chứng minh trên giấy dùng một đối tượng mà nó không xây dựng, một phép giải của Breen và Deligne. Commelin tìm ra một cách tránh nó, và điều này làm phần còn lại của lập luận tường minh hơn và sơ cấp hơn. Scholze cũng nói rằng Lean đã làm việc như một người trợ lý: nó theo dõi các chi tiết, để con người có thể nghĩ về các ý tưởng.

Nửa thứ hai xây dựng các nhóm abel cô đặc và đại số đồng điều của chúng, để toàn bộ định lý có thể được phát biểu và chứng minh. Ngày 14 tháng 7 năm 2022 dự án hoàn thành, một năm rưỡi sau lời thách thức [@commelin2022]. @fig:blue-lte-growth cho thấy kích thước của kho mã trong thời gian làm việc.

::: figure fig:blue-lte-growth {fig=f4-blue-lte-growth width=1.0}
Số dòng của các tệp Lean của Liquid Tensor Experiment vào cuối mỗi tháng, từ tháng 12 năm 2020 tới tháng 8 năm 2022, tính bằng nghìn. Các dấu cho thấy chứng minh của Định lý 9.4 ngày 28 tháng 5 năm 2021 và điểm kết thúc của dự án ngày 14 tháng 7 năm 2022. Dữ liệu lấy từ lịch sử của kho mã.
:::

Đường cong không chỉ đi lên. Tháng 6 năm 2021, sau mục tiêu đầu tiên, các tệp mất khoảng 4000 dòng. Rồi kích thước tăng tới gần 100 000 dòng, cho một định lý mà chứng minh trên giấy dài vài chục trang. Phần lớn các dòng này là lý thuyết tổng quát mà chứng minh cần và Mathlib khi đó chưa có.

## Dự án đã thay đổi điều gì

Commelin và Topaz về sau mô tả phương pháp của họ [@commelin2024]. Họ phát biểu định lý chính trong Lean từ sớm, và họ phát biểu mỗi phần lớn trước chứng minh của nó. Một phần có phát biểu hình thức chính xác là một ranh giới trừu tượng: người ta có thể chứng minh nó mà không cần biết nó được dùng thế nào, và những người khác có thể dùng nó trước khi nó được chứng minh. Phát biểu ấn định những gì một phần phải đem lại, giống như đặc tả của một chương trình, và những người ở hai phía của nó có thể làm việc cùng lúc. Bản thiết kế làm cho các ranh giới này hiện ra rõ ràng.

Dự án cũng thay đổi cách nhìn của nhiều nhà toán học. Trước nó, ít người trong số họ nghĩ rằng một trợ lý chứng minh có thể xử lý nghiên cứu ở tuyến đầu của một lĩnh vực. Các bản tin tháng 6 năm 2021 làm dự án được biết tới rộng rãi bên ngoài cộng đồng Lean, và các dự án về sau của chương này xây dựng trên các phương pháp của nó.

::: check chk:blue-lte
1. Vì sao Scholze muốn có một chứng minh hình thức cho chính định lý của mình?
2. Vì sao Định lý 9.4 là một mục tiêu đầu tiên tốt?
3. Theo lời của mục này, một ranh giới trừu tượng là gì?
:::

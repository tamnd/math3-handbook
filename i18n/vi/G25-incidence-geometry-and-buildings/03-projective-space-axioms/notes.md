---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/notes.md
source_hash: "bd4c439e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thomas Kirkman đã hỏi về các cuộc đi dạo của các nữ sinh trong Câu hỏi VI của niên giám *Lady's and Gentleman's Diary* năm 1850 [@kirkman1850]. Ông viết: "Mười lăm cô gái trẻ trong một trường học đi dạo theo hàng ba trong bảy ngày liên tiếp: cần xếp họ mỗi ngày sao cho không có hai cô nào đi cạnh nhau hai lần." Bài báo của Biggs về cuộc đời và công trình của Kirkman kể lại câu chuyện này [@biggs1981]. Cayley là người đầu tiên công bố một lời giải, và lời giải của chính Kirkman xuất hiện vài tháng sau đó. Với những số nữ sinh nào thì một câu đố như vậy có lời giải? Câu hỏi này còn mở trong hơn một trăm năm, và Ray-Chaudhuri và Wilson đã trả lời câu hỏi này vào cuối thập niên 1960. Các năm và các tên này lấy từ cùng bài báo đó [@biggs1981].

Năm 1910, Conwell đã nghiên cứu không gian có mười lăm điểm và nhóm của không gian này [@conwell1910]. Mỗi bộ đóng gói của $\mathbf{P}^3(\mathbb{F}_2)$ giải câu đố, và đây là một kết quả cổ điển. Green nêu bài báo của Conwell là nguồn của kết quả này [@green2025]. Bài báo của chính Green sắp xếp $240$ bộ đóng gói theo một thứ tự.

Năm 1908, Veblen và Young đã đưa ra một hệ tiên đề cho hình học xạ ảnh [@veblenyoung1908]. Tiên đề V2 mang tên của hai ông. Tiên đề này là một mảnh nhỏ của mặt phẳng, và tiên đề này thay cho phát biểu rằng hai đường thẳng trong một mặt phẳng cắt nhau. Với tiên đề này, các tiên đề không cần đến từ "mặt phẳng".

## Đi tiếp từ đây

Chương 4 tìm mọi phép cộng tuyến của $\mathbf{P}^n(D)$. Câu trả lời chỉ cần thêm một ý nữa: các tự đẳng cấu của $D$. Chương 5 nghiên cứu các mặt phẳng hữu hạn, và với các mặt phẳng này thì không có định lý loại này. Chương 6 dựng các mặt phẳng từ các khung trải. Chương 7 nghiên cứu các điểm và các đường thẳng mà trên đó một dạng bằng không, và các điểm và đường thẳng này thỏa những tiên đề khác. Trong Chương 11, các điểm, các đường thẳng và các mặt phẳng của một không gian cùng nhau tạo thành một building.

Mathlib có các điểm của $\mathbf{P}(V)$ dưới dạng `Projectivization`, và có các không gian con cùng với song ánh đến các không gian con tuyến tính dưới dạng `Projectivization.Subspace` [@mathlib2026]. Mathlib không có không gian xạ ảnh tổng hợp với các tiên đề V1, V2 và V3, và không có định lý của Veblen và Young.

## Các sách khác

Beutelspacher và Rosenbaum [@beutelspacherrosenbaum1998] bắt đầu với các tiên đề V1, V2 và V3 và chứng minh các định lý chính của chương này với nhịp độ chậm. Các bài giảng của Cameron [@cameronpps] chứng minh định lý của Veblen và Young trong ít trang hơn, và có thể đọc miễn phí. Artin [@artin1957] xử lý mặt phẳng bằng cùng phương pháp.

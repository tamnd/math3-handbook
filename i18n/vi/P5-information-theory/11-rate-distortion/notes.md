---
title: "Ghi chú"
source: content/P5-information-theory/11-rate-distortion/notes.md
source_hash: "f39139ab"
translator: agent
reviewed_by: ""
---

## Lịch sử

Claude Shannon mở đầu chủ đề này vào năm 1948. Phần cuối của bài báo của ông hỏi cần tốc độ nào nếu ta chỉ muốn nhận lại thông điệp với một độ trung thực cho trước [@shannon1948]. Ông đưa ra tốc độ của một nguồn nhiễu trắng đối với sai số bình phương, và so sánh tốc độ của một nguồn với dung lượng của một kênh. Yury Polyanskiy và Yihong Wu nói rằng ông đưa ra lý thuyết tốc độ theo độ méo vào năm 1959, và họ dẫn bài báo của ông trong năm đó cho chứng minh của định lý chính [@shannon1959; @polyanskiywu2025].

Stuart Lloyd tìm ra phương pháp của mình vào năm 1957 tại Bell Laboratories, nhưng mãi đến năm 1982 bài báo mới được công bố [@lloyd1982]. Polyanskiy và Wu nêu V. Koshelev là người đã tìm ra, vào năm 1963, kết quả nói rằng một lưới mịn với một mã lý tưởng hao khoảng một phần tư bit. Năm 1968, H. Gish và J. Pierce viết về các bộ lượng tử hóa có hiệu quả tiệm cận [@gishpierce1968].

Phép lặp cho $R(D)$ lấy từ bài báo năm 1972 của Richard Blahut [@blahut1972]. Một bài báo ngắn của I. Csiszár từ năm 1974 cũng nói về việc tính các hàm tốc độ theo độ méo [@csiszar1974].

## Đi tiếp từ đây

Chương 12 có nhiều bên gửi hoặc nhiều bên nhận, với các mã lại là các bảng ngẫu nhiên. Trong C6 (Xử lý tín hiệu), các bộ lượng tử hóa trở thành bộ phận của những chương trình thực tế cho ảnh và âm thanh. Câu hỏi của @prop:ratd-cover, tức là cần ít nhất bao nhiêu hình cầu để phủ mọi từ, thuộc về lý thuyết mã trong D5.

## Sách khác

Cover và Thomas trình bày lý thuyết tốc độ theo độ méo trong Chương 10 [@coverthomas2006]. Polyanskiy và Wu trình bày lý thuyết này trong các Chương 24 đến 27, với các bộ lượng tử hóa trong Chương 24 và sự tách rời trong Chương 26 [@polyanskiywu2025].

## Lean

Mathlib có entropy nhị phân dưới tên `Real.binEntropy` và bất đẳng thức `Real.add_one_le_exp` [@mathlib2026]. Ta không tìm thấy hàm tốc độ theo độ méo nào ở đó. @exr:ratd-lean chứng minh bất đẳng thức của @lem:ratd-many-trials.

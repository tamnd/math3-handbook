---
title: "Ghi chú"
source: content/F8-model-theory/11-morley-theorem/notes.md
source_hash: "dd14b2e1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1954, Łoś nhận thấy rằng mọi lý thuyết đầy đủ trong các ngôn ngữ đếm được mà ông biết đều thuộc một trong bốn dạng: phạm trù ở mọi cỡ vô hạn, chỉ ở các cỡ không đếm được, chỉ ở $\aleph_0$, hoặc không ở cỡ nào. Ông nêu giả thuyết rằng không có dạng nào khác [@los1954; @kruckman2022]. Cùng năm ấy, Vaught công bố tiêu chuẩn của ông về tính đầy đủ [@vaught1954]. Morley chứng minh giả thuyết trong luận án năm 1962 của ông, và bài báo ra sau đó, vào năm 1965 [@morley1965]. Hạng Morley, các lý thuyết ω-ổn định và cách dùng các mô hình nguyên tố và mô hình bão hòa đều đến từ công trình này [@kruckman2022].

Ehrenfeucht và Mostowski dựng các mô hình từ các dãy không phân biệt được vào năm 1956, để có được các mô hình có nhiều tự đẳng cấu [@ehrenfeuchtmostowski1956; @kruckman2022]. Vaught nghiên cứu các mô hình đếm được vào năm 1961 [@vaught1961]. Bài báo của ông viết chung với Morley năm 1962 xét các mô hình phổ dụng thuần nhất [@morleyvaught1962].

Chứng minh trong chương này không phải là chứng minh đầu tiên của Morley. Các tập cực tiểu mạnh và số chiều của chúng đến từ luận án của Marsh năm 1966. Baldwin, trong luận án do Lachlan hướng dẫn, và Lachlan đã tìm ra một tập như vậy trong các mô hình của mỗi lý thuyết phạm trù ở các cỡ không đếm được [@baldwinlachlan1971; @kruckman2022]. Lindström công bố định lý của ông về tính đầy đủ theo mô hình (@exr:mcat-lindstrom) năm 1964 [@lindstrom1964]. Định lý Shelah cho các ngôn ngữ không đếm được xuất hiện năm 1974 [@shelah1974a].

Thư viện Mathlib có định nghĩa của một lý thuyết phạm trù dưới tên `Cardinal.Categorical`. Thư viện này cũng có một chứng minh rằng lý thuyết các trường đóng đại số phạm trù ở mỗi cỡ không đếm được, dưới tên `FirstOrder.Field.ACF_categorical` [@mathlib2026].

## Câu hỏi mở

Giả thuyết Shelah về tính phạm trù nói về các lớp sơ cấp trừu tượng (abstract elementary classes), tức là các lớp cấu trúc với một quan hệ cấu trúc con được chọn trước, và không nhất thiết có các tiên đề bậc nhất. Giả thuyết này nói rằng tính phạm trù ở một cỡ lớn kéo theo tính phạm trù ở mọi cỡ lớn. Ngày 24 tháng 9 năm 2026, OpenAI công bố hai bản thảo về giả thuyết này [@openai2026ea]. Bản thứ nhất tuyên bố có một chứng minh trong ZFC, với một ngưỡng cho mỗi cận của số Löwenheim-Skolem. Bản thứ hai tuyên bố rằng nếu giả thuyết continuum đúng thì một giá trị mà người ta chờ đợi cho ngưỡng ấy là quá nhỏ. Ta chỉ đọc phần tóm tắt của hai bản thảo, vào ngày 27 tháng 12 năm 2026. Hai bản thảo này chưa được bình duyệt, và ta vẫn gọi phát biểu này là một giả thuyết.

Giả thuyết Zilber về các tập cực tiểu mạnh là sai trong trường hợp tổng quát [@hrushovski1993] và đúng trong một số bối cảnh có nhiều cấu trúc hơn [@hrushovskizilber1996; @castle2024]. Ta không biết một mô tả tổng quát nào của các bối cảnh mà trong đó giả thuyết này đúng.

## Đi tiếp từ đây

Chương 12 nghiên cứu các lý thuyết ổn định, trong đó các kiểu định nghĩa được nhưng không nhất thiết có một hạng. Cuốn sách dự kiến F19 xét việc phân loại các lý thuyết theo các mô hình của chúng.

## Sách khác

- Các chương về tính không phân biệt được và về các lý thuyết ω-ổn định [@marker2002, Chương 5 và 6].
- Các chương về các lý thuyết phạm trù ở các cỡ không đếm được và về hạng Morley [@tentziegler2012, Chương 5 và 6].
- Các bài giảng của Kruckman, miễn phí, đi theo cùng con đường tới định lý và có nhiều ví dụ [@kruckman2022].
- Các bài giảng của Chernikov, miễn phí, có định lý này trong Mục 2.9 và sau đó là lý thuyết ổn định hình học [@chernikov2017].
- Cả một cuốn sách về chủ đề này sau định lý Morley [@baldwin1988].

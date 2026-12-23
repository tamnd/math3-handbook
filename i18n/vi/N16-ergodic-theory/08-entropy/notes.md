---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/08-entropy/notes.md
source_hash: "b7458273"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1948, Shannon đưa ra entropy của một nguồn, cho các thông điệp và các mã [@shannon1948]. Kolmogorov đưa entropy vào lý thuyết ergodic năm 1958 [@kolmogorov1958], và Sinai nêu định nghĩa cho mọi hệ năm 1959 [@sinai1959]. Công thức Abramov ra đời cùng năm đó [@abramov1959]. Các bài giảng năm 1967 của Rokhlin mô tả lý thuyết của mười năm ấy [@rokhlin1967].

Năm 1953, McMillan chứng minh định lý giới hạn cho thông tin của các từ trong $L^1$ [@mcmillan1953]. Năm 1957, Breiman chứng minh định lý đó hầu khắp nơi; cả hai xét các bảng chữ cái hữu hạn [@breiman1957]. Chung mở rộng định lý cho các bảng chữ cái đếm được năm 1961 [@chung1961].

Adler, Konheim và McAndrew định nghĩa entropy tôpô năm 1965 [@adler1965]. Goodwyn chứng minh một nửa của nguyên lý biến phân năm 1969 [@goodwyn1969]. Dinaburg và Goodman hoàn thành nó vào các năm 1970 và 1971 [@dinaburg1970; @goodman1971], và chứng minh ngắn trong Mục 8.9 là của Misiurewicz [@misiurewicz1976]. Parry tìm ra độ đo trong @def:kse-parry năm 1964 [@parry1964].

## Đi tiếp đến đâu

Chương 9 hỏi khi nào entropy bằng nhau là đủ để có một đẳng cấu. Chương 12 nhắc đến entropy của các tác động của các nhóm amenable. N27 gán trọng số cho các quỹ đạo bằng một hàm, và áp suất của hàm đó thay cho entropy.

## Sách khác

Walters trình bày cả hai loại entropy và nguyên lý biến phân [@walters1982]. Petersen viết kỹ hơn về các phân hoạch sinh và về các ý tưởng đằng sau định nghĩa [@petersen1983]. Cornfeld, Fomin và Sinai tính nhiều ví dụ [@cornfeld1982]. Về các nguồn và các mã, hãy đọc Cover và Thomas [@coverthomas2006]. Về con đường từ một dãy đến độ đo, hãy đọc Shields [@shields1996].

Mathlib có hàm $\phi$ dưới tên `Real.negMulLog`, entropy tương đối dưới tên `InformationTheory.klDiv` và entropy tôpô dưới tên `Dynamics.coverEntropy`. Ta không tìm thấy ở đó entropy của một hệ bảo toàn độ đo [@mathlib2026].

---
title: "Ghi chú"
source: content/F8-model-theory/01-structures-theories/notes.md
source_hash: "084df922"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leopold Löwenheim chứng minh năm 1915 rằng một câu có một mô hình vô hạn thì có một mô hình đếm được [@lowenheim1915]. Năm 1934, Thoralf Skolem dựng một cấu trúc thỏa mãn cùng những câu như các số tự nhiên nhưng không đẳng cấu với chúng [@skolem1934]. Alfred Tarski và Robert L. Vaught đưa ra các mở rộng sơ cấp trong một bài báo năm 1957, ở đó chúng được gọi là *mở rộng số học* (arithmetical extensions) [@tarski1957]. Bài báo có tiêu chuẩn cho các mở rộng này, có định lý về các phép hợp, cả cho các họ có hướng, và có các định lý đi xuống và đi lên cho các cỡ cho trước. Một chú thích ở cuối trang nói rằng Tarski đã biết một định lý tổng quát về các cỡ từ năm 1928.

Jerzy Łoś công bố năm 1954 rằng một lý thuyết không có mô hình hữu hạn là đầy đủ nếu nó phạm trù ở một cỡ vô hạn nào đó [@los1954]. Robert L. Vaught viết về các lý thuyết đầy đủ trong cùng năm ấy [@vaught1954]. Ngoài ra, Łoś hỏi các cỡ không đếm được liên hệ với nhau như thế nào, và Michael Morley trả lời năm 1965 [@morley1965]. Các trò chơi trong bài tập về $\mathbb{Z} + \mathbb{Z}$ bắt nguồn từ Andrzej Ehrenfeucht [@ehrenfeucht1961].

Các phép diễn giải một lý thuyết trong một lý thuyết khác là một công cụ trong cuốn sách năm 1953 của Alfred Tarski, Andrzej Mostowski và Raphael M. Robinson [@tarski1953]. Trong một bài báo năm 1983 về việc khử phần tử ảo, Bruno Poizat ghi nhận cấu trúc $\mathfrak{M}^{\mathrm{eq}}$ là của Saharon Shelah [@poizat1983]. Cuốn sách của Shelah về phân loại [@shelah1990] xuất bản lần đầu năm 1978.

## Đi tiếp từ đây

Chương 2 dựng các mô hình bằng bốn bước của Mục 1.4 và tìm ra những câu vẫn đúng khi ta lấy hợp của một xích. Chương 4 dùng các sơ đồ để khử lượng từ. Trong Chương 7, các ánh xạ sơ cấp bộ phận mở rộng được mà không phải thay đổi cấu trúc đích. Chương 8 đếm các mô hình đếm được, và Chương 11 chứng minh định lý cột mốc. Trong Chương 10, bao đóng đại số có một số chiều. F9 dùng các cấu trúc con sơ cấp đếm được trong lý thuyết tập hợp.

## Sách khác

Các cuốn [@marker2002, Chương 1 và 2] và [@tentziegler2012, Chương 1 và 2] là các giáo trình sau đại học, đi nhanh hơn, và [@tentziegler2012, Mục 8.4] trình bày các phần tử ảo. Cuốn [@hodges1993, Chương 1 đến 3] có nhiều ví dụ hơn hẳn. Cuốn [@kirby2019] đi chậm hơn.

Mathlib có ngôn ngữ thêm các hằng dưới tên `FirstOrder.Language.withConstants`, sơ đồ sơ cấp dưới tên `FirstOrder.Language.elementaryDiagram`, định lý đi xuống dưới tên `FirstOrder.Language.exists_elementarySubstructure_card_eq` và tiêu chuẩn Vaught dưới tên `Cardinal.Categorical.isComplete` [@mathlib2026].

---
title: "Ghi chú"
source: content/A9-lie-algebras/12-weyl-character-formula/notes.md
source_hash: "285ada5a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hermann Weyl chứng minh công thức đặc trưng trong các bài báo năm 1925 và 1926 của ông về các biểu diễn của các nhóm nửa đơn [@weyl1925]. Chứng minh của ông dùng giải tích trên các nhóm compact: công thức tích phân của @sec:wchf-link-a8 và tính trực giao của các đặc trưng. Harish-Chandra xác định tâm của đại số bao năm 1951 [@harishchandra1951]. Freudenthal công bố công thức của ông cho các bội năm 1954 [@freudenthal1954]. Chứng minh trong cuốn sách này là phép tính vết của @sec:wchf-freudenthal. Kostant biểu diễn các bội qua hàm phân hoạch năm 1959 [@kostant1959].

Chứng minh đại số của @sec:wchf-character-formula chỉ cần phần tử Casimir. Một chứng minh với cùng các bước, nhưng xây dựng các môđun theo cách khác, có trong [@etingof2022, Section 26.4].

## Đi tiếp từ đây

Chương này khép lại tập sách. Con đường đi từ các ma trận đóng dưới móc đến các hệ nghiệm, rồi đến danh sách các đại số đơn. Nó kết thúc với các môđun hữu hạn chiều của chúng và các đặc trưng của các môđun này.

Công thức đặc trưng cũng đúng với các đại số Kac-Moody, dưới một dạng thích hợp và cho một lớp thích hợp các môđun trọng cao nhất [@kac1990]. Ở đó đồng nhất thức mẫu thức trở thành một đồng nhất thức giữa một tích vô hạn và một tổng vô hạn. Với trường hợp vô hạn đơn giản nhất nó là đồng nhất thức tích ba của Jacobi. Tập A20 xét các đại số này. Tập G12 xét các nhóm Lie compact, nơi công thức của Weyl bắt đầu.

Trong Mathlib [@mathlib2026] thể hiện `LieModule.Weight.instFinite` nói rằng một môđun Noether không xoắn có hữu hạn trọng. Tên `LieCharacter` chỉ một đồng cấu từ một đại số Lie đến vành các vô hướng của nó. Đây là một khái niệm khác với đặc trưng hình thức. Trong phiên bản mà cuốn sách này kiểm tra, chúng tôi không tìm thấy đặc trưng hình thức, không tìm thấy vectơ Weyl, và không tìm thấy công thức nào trong các công thức của Freudenthal, Weyl và Harish-Chandra.

## Sách khác

Humphreys [@humphreys1972] chứng minh các công thức của Freudenthal, Weyl và Kostant. Carter [@carter2005] xét công thức đặc trưng cho các đại số đơn và sau đó cho các đại số affine. Kac [@kac1990] xét trường hợp tổng quát ngay từ đầu.

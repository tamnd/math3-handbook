---
title: "Ghi chú"
source: content/G8-riemannian-geometry/11-symmetric-spaces/notes.md
source_hash: "80b4c619"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cartan [@cartan1926] nghiên cứu các không gian Riemann có độ cong được phép vận chuyển song song bảo toàn, và bắt tay vào việc tìm mọi không gian như vậy không phải là tích. Ông viết rằng một bài toán của Schouten và chính ông về tính song song tuyệt đối đã dẫn ông đến các không gian này. Levy đã độc lập đặt câu hỏi về các không gian này và chỉ nêu tên các không gian có độ cong hằng. Cartan chứng minh rằng một không gian như vậy có một phép đối xứng tại mỗi điểm, và chứng minh cả điều ngược lại, chính là @thm:rsym-parallel-curvature. Một trong hai phương pháp của ông dùng danh sách các nhóm đơn thực mà ông đã lập năm 1914. Chứng minh của @thm:rsym-maximal-flats bắt nguồn từ bài viết ngắn của Hunt [@hunt1956b] về các nhóm compact. Cuốn sách của Helgason [@helgason2001] là tài liệu chuẩn về lý thuyết này.

Karcher [@karcher2014] kể lại lịch sử của khối tâm. Ông cho biết rằng Cartan đã dùng điểm cực tiểu của các hàm lồi trên các đa tạp có độ cong âm từ sớm hơn nhiều. Grove và Karcher đưa ra phép dựng này năm 1973 cho các tập nhỏ trong các đa tạp tổng quát, và [@karcher1977] có các ước lượng tốt hơn. Moakher [@moakher2005] so sánh hai trung bình của các ma trận: trung bình cộng thuộc về mêtric Euclid, và trung bình nhân thuộc về mêtric @eq:rsym-spd-metric.

## Đi tiếp từ đây

Chương 12 tìm các dạng điều hòa và các trường Killing của một đa tạp compact, và các không gian đối xứng là các trường hợp thử của nó. Cuốn G30, hiện mới có trong kế hoạch, nghiên cứu các thương có thể tích hữu hạn của các không gian có kiểu không compact. G12 lấy từ đây các xuyến tối đại và hạng.

## Sách khác

[@helgason2001, Chapter IV] giới thiệu các không gian đối xứng, Chương V tách chúng thành tích, và các Chương VI và VII bàn về kiểu không compact và kiểu compact. [@oneill1983, Chapters 8 and 11] và [@petersen2016, Chapter 10] ngắn hơn. [@milnor1963, Part IV] dùng phép đối xứng cho các đường trắc địa của các nhóm compact. [@kobayashinomizu1963] chứng minh định lý de Rham.

Mathlib có các đại số Lie dưới dạng `LieAlgebra`, các đồng cấu của chúng dưới dạng `LieHom`, và các ma trận xác định dương dưới dạng `Matrix.PosDef`. Nó chưa có các không gian đối xứng [@mathlib2026].

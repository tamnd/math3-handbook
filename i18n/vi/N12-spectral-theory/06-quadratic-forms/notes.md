---
title: "Ghi chú"
source: content/N12-spectral-theory/06-quadratic-forms/notes.md
source_hash: "09fa2a4c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1934, Friedrichs chứng minh rằng một toán tử đối xứng bị chặn một phía có một mở rộng tự liên hợp với cùng cận dưới [@friedrichs1934], bằng cách dựng của @exr:qfrm-friedrichs1934. Phép dựng này dựa trên lý thuyết của Stone về các toán tử tự liên hợp không bị chặn [@stone1932]. Cuốn sách năm 1966 của Kato làm cho ngôn ngữ các dạng đóng trở thành chuẩn mực [@kato1966].

Năm 1947, Krein mô tả mọi mở rộng tự liên hợp không âm của một toán tử đối xứng dương. Chúng lập thành một khoảng với mở rộng Friedrichs ở trên cùng và mở rộng của chính ông ở dưới cùng [@krein1947]. Beurling và Deny nghiên cứu các không gian hàm mà trên đó các phép co như $u \mapsto |u|$ không làm tăng chuẩn [@beurlingdeny1958]; tiêu chuẩn của họ hình thành từ đó. Giá trị $9.6397238440$ của Fox, Henrici và Moler [@foxhenricimoler1967] trở thành một phép thử chuẩn cho các phương pháp số.

## Đi tiếp từ đây

Chương 7 thêm các thế vào $-\Delta$ bằng các tổng dạng. Chương 9 biến phần 1 của @thm:qfrm-representation thành nguyên lý min-max, cho mọi trị riêng. Phương pháp phần tử hữu hạn là phương pháp Galerkin của @prop:hilb-galerkin áp dụng cho dạng, và C10 phát triển nó cùng với các cận cho sai số.

## Sách khác

[@reedsimon1972, Section VIII.6] chứng minh định lý biểu diễn, và [@reedsimon1975, Section X.3] dựng mở rộng Friedrichs; định lý KLMN về các tổng dạng là Định lý X.17 trong đó. [@kato1966, Chapter VI] là tài liệu trình bày kinh điển. [@schmudgen2012, Chapters 10 and 14] xét các toán tử Laplace Dirichlet và Neumann trên các miền và lý thuyết của Krein, Vishik và Birman. [@teschl2014, Section 2.3] trình bày ngắn gọn, hướng tới các toán tử Schrödinger.

Mathlib có định lý Lax-Milgram cho các dạng cưỡng bức bị chặn (@exr:qfrm-lax-milgram), nhưng không có các dạng đóng không bị chặn và không có mở rộng Friedrichs [@mathlib2026].

---
title: "Ghi chú"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/notes.md
source_hash: "022b91ba"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. Noether và W. Schmeidler viết năm 1920 về các môđun đến từ các biểu thức vi phân tuyến tính và các biểu thức sai phân tuyến tính [@noetherschmeidler1920]. Hai ông xem tích tượng trưng của các biểu thức như vậy là tích trong một vành các đa thức không giao hoán. Như trong trường hợp giao hoán, một định lý cơ sở đúng cho các iđêan của vành này. O. Ore định nghĩa các đa thức trên một thể với quy tắc $x a = \bar a x + a'$ vào năm 1933 [@ore1933]. Ông chứng minh rằng một phép chia có dư luôn thực hiện được, và phép chia còn lại thực hiện được khi và chỉ khi ánh xạ $a \mapsto \bar a$ là toàn ánh. Ông cũng xây dựng thuật toán Euclid và sự phân tích thành nhân tử duy nhất sai khác quan hệ đồng dạng. Yu. I. Manin viết năm 1987 về các đại số Koszul và các nhóm lượng tử [@manin1987]. Trong bài báo của ông, mặt phẳng lượng tử và các ma trận lượng tử cỡ $2 \times 2$ là các vành hàm trên một không gian lượng tử. Ông ghi nhận rằng mô tả các ma trận lượng tử trong Mệnh đề 4 của ông là của Yu. Kobozev.

## Đi tiếp từ đây

Chương 11 nghiên cứu các môđun trên các đại số Weyl. Các mở rộng lặp với các tự đẳng cấu là các miền Noether (@sec:skpl-next), nên định lý Goldie của Chương 4 cho chúng một vành chia các thương.

## Sách khác

[@goodearlwarfield2004, Chapters 1 and 2] có các tiêu đề “A Few Noetherian Rings” (Một vài vành Noether) và “Skew Polynomial Rings” (Vành đa thức xoắn). [@kassel1995, Chapter IV] có tiêu đề “The Quantum Plane and Its Symmetries” (Mặt phẳng lượng tử và các đối xứng của nó). Mathlib có `SkewPolynomial R` cho một tự đồng cấu cho bởi một tác động của `Multiplicative ℕ`, không có đạo hàm; tài liệu của nó chỉ tới quy tắc tổng quát hơn của Ore với $\delta$ [@mathlib2026].

---
title: "Ghi chú"
source: content/D9-boolean-functions/09-invariance-principle/notes.md
source_hash: "aa0730eb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ghi chú này dựa theo các ghi chú của Chương 9 và Chương 11 của [@odonnell2014] và phần mở đầu của [@mosselodonnelloleszkiewicz2010]. Theo các ghi chú đó, mối liên hệ giữa toán tử nhiễu và khai triển Hermite bắt nguồn từ Mehler [@mehler1866]. Nelson chứng minh bất đẳng thức siêu co đầy đủ trong không gian Gauss năm 1973 [@nelson1973], và Gross đưa ra một chứng minh mới [@gross1975]. Ông chuyển bất đẳng thức Sobolev lôgarit từ hình lập phương sang không gian Gauss nhờ định lý giới hạn trung tâm, và suy ra tính siêu co từ bất đẳng thức đó.

Phương pháp thay thế bắt nguồn từ Lindeberg [@lindeberg1922]. Các ghi chú của O'Donnell nói rằng Rotar′ chứng minh một nguyên lý bất biến cho các đa thức bậc hai có độ ảnh hưởng nhỏ trong những năm 1970. Sau đó ông xét mọi bậc cố định, với các cải tiến vào năm 1979 [@rotar1979]. Cũng các ghi chú đó nói rằng các số hạng sai số của ông khó viết ra một cách tường minh. Mossel, O'Donnell và Oleszkiewicz kết hợp phương pháp thay thế với tính siêu co và thu được các sai số tường minh [@mosselodonnelloleszkiewicz2010]. Phần mở đầu của họ nhắc tới một bản thảo của Chatterjee về một nguyên lý bất biến có liên quan. Chatterjee công bố một dạng tổng quát của phương pháp Lindeberg [@chatterjee2006].

## Đi tiếp từ đây

Chương 10 dùng @prop:gsip-bounded, cùng với định lý Borell, để chứng minh định lý “hàm đa số là ổn định nhất”. P3 chứng minh định lý Lindeberg và định lý giới hạn trung tâm trong $\mathbb{R}^n$ mà @sec:gsip-hypercontractive dùng. N6 trình bày các không gian $L^p$ và các định lý giới hạn cho tích phân.

## Sách khác

Sách của O'Donnell bàn về không gian Gauss, các đa thức Hermite và nguyên lý bất biến trong Chương 11 [@odonnell2014].

Mathlib có phân phối Gauss `ProbabilityTheory.gaussianReal`, các đa thức Hermite theo quy ước của các nhà xác suất `Polynomial.hermite` và công thức Rodrigues của chúng `Polynomial.hermite_eq_deriv_gaussian` [@mathlib2026]. Chúng tôi không tìm thấy trong đó một cơ sở Hermite của $L^2$, một toán tử nhiễu Gauss hay một nguyên lý bất biến nào.

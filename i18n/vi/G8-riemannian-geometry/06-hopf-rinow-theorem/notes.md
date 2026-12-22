---
title: "Ghi chú"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/notes.md
source_hash: "56a57c5c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hopf và Rinow chứng minh định lý của họ năm 1931 cho các mặt [@hopfrinow1931]. Cohn-Vossen đưa nó sang các không gian mêtric tổng quát hơn trong bài báo [@cohnvossen1936]. Ghi chép của Bishop [@bishop2013, Section 8] cho biết chứng minh ngắn dựa trên các đường trắc địa của một điểm bắt nguồn từ bài báo của de Rham [@derham1952]. Myers và Steenrod nghiên cứu nhóm mọi ánh xạ bảo toàn khoảng cách [@myerssteenrod1939]. Nomizu và Ozeki làm cho mỗi mêtric trở nên đầy đủ nhờ một nhân tử [@nomizuozeki1961]. Định lý về các phép đẳng cự địa phương cũng được đặt theo tên của Ambrose [@ambrose1956].

## Đi tiếp từ đây

Chương 7 chứng minh rằng một đa tạp đầy đủ có một cận dưới dương của $\operatorname{Ric}$ thì compact. Chương 8 dùng @thm:hori-covering để chứng minh rằng $\exp_p$ là một ánh xạ phủ khi $K \le 0$. Chương đó cũng dùng các đường trắc địa của @exr:hori-deck làm trục của các phép đẳng cự. Chương 10 tìm các đa tạp đầy đủ có độ cong hằng. Các Chương 8 và 9 dùng các tia. G17 nghiên cứu các không gian độ dài không phải là đa tạp.

## Sách khác

[@lee2018, Chapter 6] và [@docarmo1992, Chapter 7] chứng minh định lý của Hopf và Rinow theo cách gần với Mục 6.3. [@petersen2016] bàn về tính đầy đủ trong Mục 5.7 và về các tia trong Mục 7.3. Về các không gian độ dài, xem [@bridsonhaefliger1999, Chapter I.3].

Mathlib có lớp `ProperSpace` cho các không gian mêtric có các hình cầu đóng compact, và có các phủ dưới dạng `IsCoveringMap`. Với `IsRiemannianManifold`, nó có thể nói rằng một khoảng cách đến từ một mêtric. Nó chưa có định lý của Hopf và Rinow [@mathlib2026].

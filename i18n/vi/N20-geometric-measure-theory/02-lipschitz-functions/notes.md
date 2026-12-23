---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/notes.md
source_hash: "fca77212"
translator: agent
reviewed_by: ""
---

## Lịch sử

Rademacher chứng minh định lý của ông năm 1919, trong một bài báo về các hàm nhiều biến và phép biến đổi các tích phân kép [@rademacher1919]. Bài báo năm 1923 của Stepanoff về vi phân toàn phần có dạng xét từng điểm một [@stepanoff1923]. Chứng minh ngắn trong @sec:lipf-stepanov là của Malý [@maly1999].

Năm 1934 có ba bài báo về mở rộng. McShane mở rộng miền xác định của một hàm [@mcshane1934], và Whitney mở rộng các hàm khả vi từ các tập đóng [@whitney1934]. Kirszbraun xét các ánh xạ co và ánh xạ Lipschitz giữa các không gian Euclid [@kirszbraun1934]. Valentine trở lại câu hỏi này năm 1945 [@valentine1945].

Câu hỏi về các tập có độ đo không thì mới hơn. Preiss nghiên cứu các điểm khả vi của các hàm Lipschitz năm 1990 [@preiss1990]. Preiss và Speight giải quyết trường hợp các ánh xạ vào các không gian có số chiều nhỏ hơn [@preisspeight2015]. De Philippis và Rindler thu được mệnh đề đảo của định lý Rademacher từ một định lý về các độ đo thỏa mãn một phương trình vi phân tuyến tính [@dephilippisrindler2016].

## Đi tiếp từ đây

Mục 3.3 cắt một ánh xạ Lipschitz thành các mảnh của @sec:lipf-linearization để chứng minh công thức diện tích. Mục 4.2 dùng @sec:lipf-lusin để phủ các tập khả trường bằng các mặt lớp $C^1$.

## Sách khác

[@federer1969] có các định lý này và những gì suy ra từ chúng cho diện tích. [@evansgariepy2015] có các định lý của Rademacher và Whitney, và có xấp xỉ bằng các ánh xạ lớp $C^1$. [@mattila1995] dùng ánh xạ Lipschitz trong hình học của các tập có số chiều bất kỳ. [@stein1970, Chapter VI] xét việc mở rộng từ các tập đóng và từ các miền.

Thư viện Mathlib [@mathlib2026] chứa định lý Rademacher dưới tên `LipschitzWith.ae_differentiableAt` và việc mở rộng các hàm thực dưới tên `LipschitzOnWith.extend_real`.

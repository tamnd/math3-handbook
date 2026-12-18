---
title: Ghi chú
source: content/N10-dynamical-systems/05-bifurcations/notes.md
source_hash: "77bcbd61"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1885, Poincaré nghiên cứu các hình cân bằng của một chất lỏng quay thay đổi thế nào khi tốc độ quay tăng. Ông đưa ra từ rẽ nhánh cho các điểm mà tại đó hai họ hình gặp nhau [@poincare1885a]. Định lý dạng chuẩn, @thm:bif-normal-form, xuất phát từ luận án của ông và các công trình sau này của ông về phương trình vi phân. Andronov và trường phái của ông ở Gorky nghiên cứu sự sinh ra của các quỹ đạo tuần hoàn trong mặt phẳng vào những năm 1930. Cuốn sách của họ [@andronov1966] chứa rẽ nhánh Hopf của các hệ phẳng, với hệ số Lyapunov và trường hợp dưới tới hạn.

Hopf chứng minh định lý cho các hệ giải tích trong số chiều bất kỳ vào năm 1942 [@hopf1942]. Marsden và McCracken dịch bài báo của ông, quy định lý về mặt phẳng bằng đa tạp tâm, và đưa ra công thức cho hệ số quyết định tính ổn định [@marsden1976]. Rẽ nhánh của một đường cong đóng bất biến từ một điểm bất động của một ánh xạ được Neimark tìm ra năm 1959 [@neimark1959] và được Sacker chứng minh chi tiết năm 1965 [@sacker1965]. Guckenheimer và Holmes [@guckenheimer1983] cùng Kuznetsov [@kuznetsov2004] đã biến các dạng chuẩn và các phép thử của chương này thành một bộ công cụ tiêu chuẩn.

## Đi tiếp đến đâu

Chương 6 nghiên cứu chuyển động trên đường tròn bất biến của @sec:bif-neimark-sacker, và các lưỡi của nó là các khoảng mà trên đó số quay bị khóa. Chương 7 đi theo các rẽ nhánh lật của ánh xạ logistic sau rẽ nhánh đầu tiên, tới dãy thác các lần nhân đôi chu kỳ và các hằng số Feigenbaum của nó. Các quỹ đạo đồng luân của @sec:bif-global là cái bóng phẳng của các điểm đồng luân hoành của Chương 3; trong số chiều cao hơn, một quỹ đạo đồng luân của một điểm yên-tiêu mang lại một móng ngựa, mà Chương 9 xây dựng.

## Sách khác

[@kuznetsov2004, Chapters 3 and 4] chứng minh các định lý gấp, lật, Hopf và Neimark-Sacker với cùng các phép thử, và cho các công thức của các hệ số trong số chiều bất kỳ. [@guckenheimer1983, Chapter 3] trình bày các dạng chuẩn và các rẽ nhánh đối chiều một, với hệ số Lyapunov của @eq:bif-lyapunov-coefficient. [@strogatz2018, Chapters 3 and 8] có nhiều ứng dụng ở mức thấp hơn.

Mathlib không có lý thuyết rẽ nhánh, không có dạng chuẩn của trường vectơ và không có hệ số Lyapunov [@mathlib2026]. Nó có định lý hàm ẩn, `ImplicitFunctionData` và `HasStrictFDerivAt.implicitFunction`, từ đó định lý yên-nút có thể bắt đầu, và @exr:bif-lean chứng minh trong Lean công thức cho các điểm bất động của ánh xạ logistic dùng trong @prop:bif-logistic-flip.

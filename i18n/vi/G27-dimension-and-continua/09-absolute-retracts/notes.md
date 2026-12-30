---
title: "Ghi chú"
source: content/G27-dimension-and-continua/09-absolute-retracts/notes.md
source_hash: "52d2dfe7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1932, Borsuk định nghĩa các co rút tuyệt đối và các co rút lân cận tuyệt đối cho các không gian mêtric compact. Ông chứng minh rằng các đa diện là các ANR và các ANR co rút được địa phương [@borsuk1932]. Năm 1935, Kuratowski nhúng đẳng cự mỗi không gian mêtric vào một không gian các hàm bị chặn [@kuratowski1935], và năm 1939 Wojdysławski dùng các phép nhúng như vậy cho các co rút [@wojdyslawski1939]. Năm 1951, Dugundji chứng minh định lý mở rộng của ông cho các ánh xạ vào các không gian lồi địa phương [@dugundji1951]. Cùng năm đó, Hanner chứng minh rằng các ANR địa phương là các ANR [@hanner1951]. Cuốn sách năm 1967 của Borsuk [@borsuk1967] và cuốn sách năm 1965 của Hu [@hu1965] tập hợp lý thuyết này. Năm 1977, West chứng minh rằng mỗi ANR compact có kiểu đồng luân của một phức CW hữu hạn, và kết quả này giải quyết một câu hỏi của Borsuk [@west1977]. Năm 1952, Higman nghiên cứu các tích tự do không hạn chế của các nhóm [@higman1952a], và năm 2000 Cannon và Conner mô tả nhóm của bông tai Hawaii bằng các từ vô hạn [@cannonconner2000].

## Đi tiếp từ đây

Chương về khối lập phương Hilbert chứng minh rằng $X \times Q$ đồng phôi với $Q$ với mỗi AR compact $X$, và nó đặc trưng hóa $Q$ trong số các AR compact bằng định lý Toruńczyk. Chương về chiều phủ chỉ ra rằng một không gian có chiều phủ không quá $n$ khi và chỉ khi mỗi ánh xạ từ một tập đóng vào $S^n$ đều mở rộng được. Vậy câu hỏi của @sec:anrs-opening với không gian đích $S^n$ đo chiều.

Trong Mathlib [@mathlib2026], tệp `Mathlib/Topology/TietzeExtension.lean` có lớp `TietzeExtension` gồm các không gian $Y$ sao cho các ánh xạ từ các tập đóng của các không gian chuẩn tắc vào $Y$ đều mở rộng được. Một chú thích ở đó nói rằng các co rút tuyệt đối chưa được định nghĩa. Tệp `Mathlib/Topology/Homotopy/LocallyContractible.lean` định nghĩa `LocallyContractibleSpace` như trong @prop:anrs-locally-contractible. Chương này gắn với Mathlib qua `ContinuousMap`, `ContractibleSpace`, `Path.Homotopy` và `FundamentalGroup`.

## Sách khác

Hu [@hu1965] và Borsuk [@borsuk1967] là các sách kinh điển về co rút. Sakai [@sakai2020] là một trình bày gần đây về các đa tạp vô hạn chiều, và sách này chứng minh định lý West về kiểu đồng luân của các ANR compact bằng các đa tạp khối lập phương Hilbert. Hatcher [@hatcher2002] làm việc với các phức CW thay cho các ANR.

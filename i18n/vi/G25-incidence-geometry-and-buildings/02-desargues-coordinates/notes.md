---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/notes.md
source_hash: "623a6049"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách năm 1899 của Hilbert hỏi định lý nào cần tiên đề nào. Sách này dựng tọa độ trong một mặt phẳng từ định lý Desargues, và cho thấy rằng các tọa độ đó giao hoán khi và chỉ khi định lý Pappus đúng [@hilbert1902]. Chứng minh bằng các nhóm ánh xạ ra đời muộn hơn. Artin đã đặt chứng minh này làm chương thứ hai của cuốn *Geometric Algebra* của ông [@artin1957]. Mục 2.4 của ta đi theo cùng con đường đó: trước hết là các phép tịnh tiến, rồi đến các ánh xạ của các phép tịnh tiến mà giữ nguyên các hướng.

Năm 1905, Hessenberg đã chứng minh rằng định lý Pappus kéo theo định lý Desargues [@hessenberg1905]. Bài báo của ông gọi định lý Pappus là định lý Pascal. Bezem và Hendriks kể lại những gì xảy ra sau đó [@bezemhendriks2008]. Chứng minh có một lỗ hổng: chứng minh này không dùng được khi một đỉnh của một tam giác nằm trên một cạnh của tam giác kia. Các tên mới cho các điểm tránh được các vị trí này, trừ khi một tam giác nội tiếp trong tam giác kia, và trường hợp đó cần một lập luận riêng. Cronheim đã lấp lỗ hổng này vào năm 1953 [@cronheim1953]. Bezem và Hendriks đã kiểm tra một chứng minh đầy đủ bằng trợ lý chứng minh Coq. Ở đây, một kiểm tra như vậy là một ý tốt, vì phần khó của chứng minh là danh sách các vị trí đặc biệt. Chương trình của chương này đi theo chứng minh của ta qua mọi hình của các mặt phẳng cấp $3$ và cấp $4$, và qua các hình có một tâm cố định trong mặt phẳng cấp $5$.

Baer đưa ra điều kiện về một tâm và một trục vào năm 1942, và ông đã chứng minh @thm:dsrg-baer [@baer1942]. Định lý Wedderburn về các vành chia hữu hạn cũng là từ năm 1905 [@wedderburn1905].

## Đi tiếp từ đây

Chương 3 cho thấy rằng định lý Desargues đúng trong mỗi không gian xạ ảnh có số chiều ít nhất là ba. Vậy chỉ các mặt phẳng mới có thể không có tọa độ trong một vành chia. Chương 4 tìm mọi phép cộng tuyến của $\mathbf{P}^2(D)$. Chương 6 bắt đầu với một mặt phẳng bất kỳ và cho nó tọa độ trong một vành tam phân. Với các mặt phẳng tịnh tiến, chương đó dùng hạt nhân của @def:dsrg-kernel, và ở đó $T$ có thể có số chiều lớn hơn $2$.

Mathlib có các vành chia là `DivisionRing`, các điểm của một không gian xạ ảnh là `Projectivization`, và các quaternion là `Quaternion` [@mathlib2026]. Mathlib không có định lý Desargues cho một mặt phẳng được cho bằng tiên đề, và không có các nhóm phép cộng tuyến có tâm.

## Các sách khác

Chương II của Artin [@artin1957] cho tọa độ của một mặt phẳng afin từ các phép tịnh tiến của nó, với nhiều nhận xét về vai trò của mỗi tiên đề. Hughes và Piper [@hughespiper1973] trình bày chi tiết các mặt phẳng $(C, l)$-bắc cầu và tọa độ của chúng. Beutelspacher và Rosenbaum [@beutelspacherrosenbaum1998] chứng minh các định lý về tọa độ trong mọi số chiều với nhịp độ chậm. Các bài giảng của Cameron [@cameronpps] ngắn hơn, và có thể đọc miễn phí.

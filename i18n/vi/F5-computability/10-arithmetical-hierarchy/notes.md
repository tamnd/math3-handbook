---
title: "Ghi chú"
source: content/F5-computability/10-arithmetical-hierarchy/notes.md
source_hash: "126cd949"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1943, Kleene phân loại các vị từ theo tiền tố lượng từ đứng trước một vị từ đệ quy, và chứng minh rằng mỗi mức lớn hơn mức bên dưới nó [@kleene1943]. Mostowski tìm ra phân loại này một cách độc lập [@mostowski1947]. Turing đưa vào máy có lời sấm năm 1939 [@turing1939]. Post định nghĩa các bậc và bước nhảy năm 1948 và phát biểu mối liên hệ của chúng với các lớp của Kleene [@post1948]. Shoenfield chứng minh bổ đề giới hạn tương đối với một lời sấm năm 1959 [@shoenfield1959]. Năm 1965, Putnam và Gold nghiên cứu các dự đoán đổi ý một số hữu hạn lần, dưới các tên vị từ thử và sai và đệ quy giới hạn [@putnam1965; @gold1965]. Các hệ ký hiệu số thứ tự của Kleene có từ năm 1938 [@kleene1938]; năm 1955 ông chỉ ra rằng các tập siêu số học chính là các tập $\Delta^1_1$ [@kleene1955].

## Đi tiếp từ đây

Chương 11 nghiên cứu các bậc Turing bên trong $\Sigma_1$ và bài toán Post. Chương 12 gặp một tập $\Pi_1$ gồm các xâu không nén được. Chương 13 biến một định nghĩa $\Sigma_1$ thành một phương trình đa thức duy nhất. F13 đo sức mạnh của các lý thuyết bằng các số thứ tự tính được.

## Sách khác

[@rogers1967] trình bày phân cấp và các tập siêu số học một cách không hình thức. [@soare2016] chứng minh tính đầy đủ của $\mathrm{Cof}$ và phát triển lý thuyết bậc Turing. [@mathlib2026] có tính toán với lời sấm dưới dạng `TuringReducible`, viết là `≤ᵀ`, với `TuringReducible.refl` và `TuringReducible.trans`, và có bài toán dừng dưới dạng `ComputablePred.halting_problem`.

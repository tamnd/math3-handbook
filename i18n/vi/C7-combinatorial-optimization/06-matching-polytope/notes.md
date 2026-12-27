---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/06-matching-polytope/notes.md
source_hash: "c2d91f17"
translator: agent
reviewed_by: ""
---

## Lịch sử

Birkhoff công bố định lý về các ma trận ngẫu nhiên kép năm 1946 [@birkhoff1946]. Von Neumann đi đến định lý này trong một bài báo năm 1953 về một trò chơi tương đương với bài toán phân công [@vonneumann1953]. Năm 1965, Edmonds mô tả các cặp ghép của mọi đồ thị bằng các bất đẳng thức tuyến tính, với thuật toán của ông làm chứng minh [@edmonds1965a]. Edmonds và Johnson nghiên cứu các $T$-nối và bài toán người đưa thư năm 1973 [@edmondsjohnson1973].

Năm 1974, Pulleyblank và Edmonds tìm ra những bất đẳng thức nào cho mặt tối đa [@pulleyblankedmonds1974]. Năm 1978, Cunningham và Marsh chứng minh rằng bài toán đối ngẫu có các nghiệm tối ưu nguyên [@cunninghammarsh1978]. Padberg và Rao tìm ra cách tính lát cắt lẻ nhỏ nhất năm 1982 [@padbergrao1982]. Định lý tổng quát về bài toán tách có từ năm 1981 [@grotschellovaszschrijver1981].

Năm 1991, Yannakakis liên hệ các mô tả mở rộng với các cách phân tích không âm, và chứng minh rằng không có bài toán quy hoạch tuyến tính *đối xứng* nào có cỡ đa thức mô tả được các cặp ghép hoặc các lộ trình [@yannakakis1991]. Fiorini và các đồng tác giả bỏ được từ “đối xứng” cho các lộ trình [@fiorini2015], và Rothvoss bỏ được nó cho các cặp ghép [@rothvoss2017]. Bổ đề cô lập lấy từ bài báo của Mulmuley, Vazirani và Vazirani năm 1987 [@mulmuley1987].

Một bài toán quy hoạch nửa xác định yêu cầu tìm một ma trận đối xứng không có trị riêng âm, và nó tổng quát hơn một bài toán quy hoạch tuyến tính. Đa diện cặp ghép hoàn hảo có thể là bóng của một bài toán quy hoạch nửa xác định nhỏ không? Một bản thảo của công ty OpenAI ngày 5 tháng 10 năm 2026 tuyên bố rằng điều này là không thể [@openai2026matchpsd]. Bản thảo nói rằng, với một $c' > 0$ nào đó và mỗi $n$ chẵn đủ lớn, mỗi mô tả chính xác thuộc loại này của $\operatorname{PM}(K_n)$ có cỡ ít nhất là $2^{c'n}$. Tính đến ngày 27 tháng 12 năm 2026, chúng tôi không tìm thấy bản nào đã qua bình duyệt, và không có gì trong cuốn sách này dùng đến tuyên bố ấy.

## Đi tiếp từ đây

Trong Chương 7, mọi bất đẳng thức bông hoa có được từ các bất đẳng thức của các đỉnh bằng một vòng làm tròn. Chương 12 dùng đa diện cặp ghép hoàn hảo và tập đa diện $T$-nối để chặn độ dài của một lộ trình.

## Sách khác

[@schrijver2003] trình bày trường hợp hai phía trong Chương 18, các đa diện cặp ghép trong Chương 25 và thuật toán trong Chương 26, các phủ cạnh trong Chương 27, và các $T$-nối trong Chương 29. [@kortevygen2018] có các đa diện này trong Chương 11, và các $T$-nối cùng với định lý Padberg-Rao trong Chương 12. Cuốn sách của Lovász và Plummer có các cặp ghép và quy hoạch tuyến tính trong Chương 7, các định thức trong Chương 8, và các thuật toán trong Chương 9 [@lovaszplummer1986].

Mathlib có định lý Birkhoff dưới tên `doublyStochastic_eq_convexHull_permMatrix` và các góc dưới tên `extremePoints_doublyStochastic` [@mathlib2026]. Theo những gì chúng tôi tìm thấy, nó không có đa diện cặp ghép của một đồ thị tổng quát.

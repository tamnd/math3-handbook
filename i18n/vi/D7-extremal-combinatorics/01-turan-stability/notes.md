---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/01-turan-stability/notes.md
source_hash: "0e39027d"
translator: agent
reviewed_by: ""
---

## Lịch sử

H. Rademacher chứng minh @thm:tstb-rademacher năm 1941 và không công bố. P. Erdős đưa ra một chứng minh ngắn và đi tiếp đến các đồ thị có nhiều hơn $\frac{n^2}{4}$ vài cạnh [@erdos1962]. J. W. Moon và L. Moser công bố bất đẳng thức của họ năm 1962 [@moonmoser1962]. L. Lovász và M. Simonovits tìm ra số nhỏ nhất các đồ thị con đầy đủ cho các đồ thị vượt số cạnh Turán vài cạnh [@lovaszsimonovits1983].

Cách dựng của @sec:tstb-majorization là của Erdős. Erdős và Simonovits tìm ra tính ổn định của các đồ thị cực trị vào khoảng năm 1966, và Simonovits biến nó thành một phương pháp tìm chính xác các đồ thị cực trị [@simonovits1968]. Z. Füredi công bố chứng minh ngắn của @sec:tstb-furedi năm 2015 [@furedi2015]. B. Andrásfai, P. Erdős và V. T. Sós chứng minh định lý về bậc nhỏ nhất năm 1974 [@andrasfai1974]. Chứng minh trong @sec:tstb-minimum-degree theo S. Brandt [@brandt2003]. A. E. Brouwer tìm ra số cạnh lớn nhất của một đồ thị không chứa $K_{r+1}$ và không phải là đồ thị $r$-phần trong một báo cáo về các số lotto [@brouwer1981].

Erdős hỏi một đồ thị không có tam giác có thể ở xa đồ thị hai phía đến đâu, và nêu giả thuyết $\frac{n^2}{25}$. Ông chứng minh các cận của @sec:tstb-bipartite-distance cùng với R. Faudree, J. Pach và J. Spencer năm 1988 [@erdosfaudree1988]. J. Balogh, F. C. Clemen và B. Lidický chứng minh $\frac{n^2}{23.5}$ năm 2021 [@balogh2021]. Kết quả của @exr:tstb-pentagon-map là của R. Häggkvist [@haggkvist1982]. Cận của @exr:tstb-large-cut là của C. S. Edwards [@edwards1973].

## Đi tiếp từ đây

Chương 2 đi từ các đồ thị đầy đủ đến mọi đồ thị bị cấm. Chương đó chứng minh siêu bão hòa cho mỗi đồ thị và siêu đồ thị bị cấm, và chứng minh định lý Erdős-Stone-Simonovits. Chương 5 suy ra định lý ổn định cho mọi đồ thị bị cấm từ @thm:tstb-stability bằng bổ đề xóa bỏ. Chương 10 có phương pháp đại số cờ, là phương pháp đã tìm ra các cận tốt nhất của @sec:tstb-bipartite-distance. Chương 11 chứng minh lại tính ổn định bằng giới hạn đồ thị. Chương 12 dùng @lem:tstb-far để chứng minh rằng hầu hết các đồ thị không có tam giác đều gần với đồ thị hai phía.

## Sách khác

Tài liệu [@bondy2008, Chapter 12] trình bày định lý Turán trong số các kết quả về tập độc lập và clique. Tài liệu [@zhao2023, Chapter 1] trình bày bài toán về một đồ thị con bị cấm từ những bước đầu đến nghiên cứu hiện nay. Bài báo của Füredi [@furedi2015] ngắn, và là một bài báo nghiên cứu đầu tiên tốt để đọc.

Mathlib có định lý Turán cùng trường hợp đẳng thức, `SimpleGraph.isTuranMaximal_iff_nonempty_iso_turanGraph`, với điều kiện $0 < r$, và cận cho số cạnh, `SimpleGraph.CliqueFree.card_edgeFinset_le` [@mathlib2026]. Định lý Andrásfai-Erdős-Sós là `SimpleGraph.colorable_of_cliqueFree_lt_minDegree`. Chứng minh của nó dùng cấu hình của @sec:tstb-minimum-degree dưới tên `SimpleGraph.IsFiveWheelLike`. Các định lý của Füredi và của Erdős và Simonovits về tính ổn định không có trong Mathlib.

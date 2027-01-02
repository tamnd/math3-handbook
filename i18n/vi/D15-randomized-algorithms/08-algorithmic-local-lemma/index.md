---
title: "Bổ đề địa phương dạng thuật toán: nén entropy, lấy mẫu lại và lấy mẫu chính xác"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/index.md
source_hash: "e536e585"
translator: agent
reviewed_by: ""
---

Một công thức có tám mệnh đề tuyển xếp thành một vòng, và mỗi mệnh đề tuyển có chung một biến với hai mệnh đề tuyển kề nó. Hãy rút các giá trị bằng đồng xu, và chừng nào còn một mệnh đề tuyển sai, hãy rút giá trị mới cho các biến của nó. Bổ đề địa phương của D4 nói rằng có một phép gán tốt, và thuật toán của Moser và Tardos tìm ra một phép gán như vậy rất nhanh. Chương này đưa ra một chứng minh thứ hai cho một dạng yếu hơn, bằng cách đếm bit: một lần chạy dài sẽ nén được các bit ngẫu nhiên, mà các bit ngẫu nhiên thì không nén được.

::: figure fig:alll-clauses {fig=d15-alll-clauses width=0.8}
Công thức vòng của @ex:alll-ring dưới dạng một đồ thị phụ thuộc. Mệnh đề tuyển $C_i$ là một đỉnh, và nó có chung biến $x_{2i+1}$ với $C_{i+1}$, với $x_{17} = x_1$. Nhãn của mỗi cạnh là biến chung.
:::

Sau đó chúng ta đòi hỏi nhiều hơn một phép gán tốt: chúng ta muốn một phép gán ngẫu nhiên đều. Nếu hai biến cố có chung một biến không bao giờ cùng xảy ra, thì một thay đổi nhỏ của thuật toán cho các mẫu chính xác. Thuật toán mới rút lại các biến của mọi biến cố đang xảy ra, theo từng lượt. Cách này cho các định hướng không có đỉnh hút phân phối đều của một đồ thị, và nó cũng cho lại thuật toán Wilson tìm cây khung.

## Mục tiêu

Học xong chương này, bạn có thể:

- chạy bằng tay thuật toán lấy mẫu lại và thủ tục Fix, và viết bản ghi của một lần chạy;
- chứng minh rằng các bit ngẫu nhiên không nén được, và dùng điều này để chặn thời gian chạy của một thuật toán;
- chứng minh rằng, tính trung bình, Fix dừng sau ít hơn $m + 1$ lần gọi khi mỗi mệnh đề tuyển gặp nhiều nhất $2^{k-3} - 1$ mệnh đề tuyển khác;
- tính các tổng $q_I$ của Shearer cho các đồ thị phụ thuộc nhỏ;
- chứng minh rằng lấy mẫu loại bỏ từng phần cho các mẫu chính xác trên các thể hiện cực biên;
- rút các định hướng không có đỉnh hút phân phối đều, và xem thuật toán Wilson như một lần lấy mẫu loại bỏ từng phần.

## Kiến thức cần có

Từ D4 Chương 5, bạn cần [[lovasz-local-lemma|bổ đề địa phương]] (@thm:lll-general, @cor:lll-symmetric), [[event-dependency-graph|đồ thị phụ thuộc của các biến cố]] (@def:lll-dependency-graph, @lem:lll-variables) và [[moser-tardos-algorithm|thuật toán của Moser và Tardos]] (@thm:lll-moser-tardos). D12 Chương 12 cho các công thức ở [[cnf-sat|dạng chuẩn hội]]. Từ P1, bạn cần [[conditional-probability|xác suất có điều kiện]] (Chương 2), [[independent-random-variables|các biến ngẫu nhiên độc lập]] (Chương 7) và [[rejection-sampler|bộ lấy mẫu loại bỏ]] (Chương 13). N6 Chương 7 cho độ đo tích. Từ D1, bạn cần [[spanning-tree|cây khung]] (Chương 11) và [[independent-set|tập độc lập]] của một đồ thị (Chương 13), và D3 Chương 7 cho [[graph-orientation|các định hướng]] của một đồ thị. Từ Chương 5, bạn cần [[wilson-algorithm|thuật toán Wilson]] với các chồng mũi tên của nó (@lem:rwg-popping, @thm:rwg-wilson), và từ Chương 1, bạn cần ý tưởng về một [[las-vegas-algorithm|thuật toán Las Vegas]].

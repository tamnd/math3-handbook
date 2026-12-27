---
title: "Tập đa diện và tính đối ngẫu của quy hoạch tuyến tính"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/index.md
source_hash: "1e85fa5f"
translator: agent
reviewed_by: ""
---

Ta chọn được bao nhiêu đỉnh trong một tam giác nếu không cạnh nào được có cả hai đầu được chọn? Một. Một bài toán quy hoạch tuyến tính cho cùng câu hỏi đó lại trả lời là một rưỡi. @fig:pldy-opening cho thấy vì sao. Bài toán có một góc với các tọa độ bằng một nửa, và chỉ cần thêm một bất đẳng thức là góc này bị cắt đi.

::: figure fig:pldy-opening {fig=c7-pldy-opening width=0.95}
Một đồ thị tam giác và hai đa diện lồi trong không gian. Bên trái: mỗi cạnh cho phép chọn nhiều nhất một đầu của nó. Ở giữa: các điểm với $x \ge 0$ và $x_i + x_j \le 1$ cho ba cạnh. Đa diện lồi này có năm góc. Góc được đánh dấu là $(1/2, 1/2, 1/2)$. Bên phải: bất đẳng thức $x_1 + x_2 + x_3 \le 1$ cắt góc đó đi, và bốn góc còn lại là các điểm nguyên.
:::

Hình này là kế hoạch của cả tập sách. Một bài toán tổ hợp trở thành một đa diện lồi, và các tập chấp nhận được của nó trở thành các góc. Nếu ta biết các bất đẳng thức của đa diện lồi, thì quy hoạch tuyến tính giải được bài toán, và tính đối ngẫu chứng minh câu trả lời. Cần những bất đẳng thức nào, làm sao chứng minh rằng không thiếu bất đẳng thức nào, và làm gì nếu số bất đẳng thức lớn theo hàm mũ?

Mục 2.1 sửa tam giác bằng tay. Mục 2.2 biến mọi bài toán có chi phí tuyến tính thành một đa diện lồi. Mục 2.3 trình bày tính đối ngẫu và bổ đề Farkas ở những dạng mà tập sách này dùng. Mục 2.4 và 2.5 nghiên cứu các mặt của một tập đa diện, từ những mặt nhỏ nhất đến các mặt tối đa. Mục 2.6 và 2.7 cho hai phép thử để biết các góc có nguyên không, một phép thử dùng các giá trị tối ưu và một phép thử dùng bài toán đối ngẫu. Mục 2.8 tối ưu hóa trên một đa diện lồi có quá nhiều bất đẳng thức, không thể viết ra hết. Mục 2.9 làm việc đó trong thực tế, bằng một vòng lặp mỗi lần thêm một bất đẳng thức.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một bài toán tổ hợp dưới dạng một bài toán quy hoạch tuyến tính trên bao lồi của các vectơ liên thuộc của nó;
- viết bài toán đối ngẫu của một bài toán có bất đẳng thức, phương trình và ẩn tự do, và dùng điều kiện bù;
- tìm các mặt của một tập đa diện cùng số chiều của chúng, và kiểm tra xem một bất đẳng thức có xác định một mặt tối đa không;
- chứng minh rằng một tập đa diện là nguyên bằng định lý Edmonds và Giles hoặc bằng một hệ nguyên đối ngẫu hoàn toàn, và nói vì sao tính nguyên đối ngẫu hoàn toàn thuộc về hệ chứ không thuộc về tập đa diện;
- phát biểu bài toán tách của một họ bất đẳng thức, và giải thích phương pháp ellipsoid dùng nó như thế nào;
- chạy một vòng lặp cắt với phương pháp đơn hình đối ngẫu bằng các phân số chính xác.

## Kiến thức cần có

Từ C4, bạn cần các tập đa diện và các [[extreme-point|điểm cực biên]] của chúng (@prop:cvxs-extreme-active), [[farkas-lemma-cones|bổ đề Farkas]] (@thm:cvxs-farkas), các [[linear-program|bài toán quy hoạch tuyến tính]] ở dạng chuẩn, [[simplex-method|phương pháp đơn hình]] (@alg:lpsx-tableau) và định lý đối ngẫu (@thm:lpsx-duality). Từ A1, bạn cần [[rank-of-matrix|hạng]] của một ma trận (@def:rank) và định thức. Mục 2.8 dùng các ma trận xác định dương.

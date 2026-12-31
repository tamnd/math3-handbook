---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/08-alll-known.md
source_hash: "daaeadd3"
translator: agent
reviewed_by: ""
---

Tìm một phép gán tốt là dễ dưới điều kiện $e\,p\,(d + 1) \le 1$ của @cor:lll-symmetric. Đếm các phép gán tốt, hay rút đều một phép gán tốt, thì khó hơn, và lấy mẫu loại bỏ từng phần chỉ chính xác trên các thể hiện cực biên.

Guo, Jerrum và Liu mở rộng lấy mẫu loại bỏ từng phần cho mọi thể hiện. Trong mỗi lượt, thuật toán tổng quát của họ rút lại một tập biến lớn hơn, được chọn sao cho phân phối của đầu ra vẫn chính xác [@guojerrumliu2019]. Với các tập độc lập của một đồ thị có một trọng số trên mỗi đỉnh, cách này cho một bộ lấy mẫu chính xác khi các trọng số nhỏ; @exr:alll-hard-core chạy nó trên một đường đi.

Moitra đưa ra một thuật toán tất định đếm gần đúng số phép gán thỏa mãn của một số công thức CNF [@moitra2019]. Trong các công thức này, mỗi mệnh đề tuyển có từ $k$ đến $2k$ biến, mỗi biến nằm trong nhiều nhất $d$ mệnh đề tuyển, và $k$ ít nhất khoảng $60$ lần lôgarit của $d$. Ở đây $k$ và $d$ là các hằng số. Cùng phương pháp đó cho một bộ lấy mẫu ngẫu nhiên gần với phân phối đều. Sự tồn tại của một phép gán tốt chỉ cần $k$ lớn hơn $\log_2 d$ một chút, nên vẫn còn một khoảng cách bằng một thừa số hằng.

Hai bản thảo năm 2026 tuyên bố các điều kiện yếu hơn nhiều. Liu, Wang, Yin, Zhang và Zhou tuyên bố có các thuật toán đếm gần đúng và lấy mẫu chính xác các nghiệm của các bài toán thỏa mãn ràng buộc tổng quát dưới điều kiện
$$
4\,e\,p\,(D + 1)^2 \le 1,
$$
trong đó $p$ là xác suất lớn nhất để một ràng buộc bị vi phạm và $D$ là bậc lớn nhất của đồ thị phụ thuộc [@liuetal2026]. Họ cũng tuyên bố rằng điều kiện này là chặt, sai khác các thừa số hằng, trừ khi NP = RP. Achlioptas tuyên bố có một bộ lấy mẫu gần đều dưới cùng điều kiện đó, với thuật toán đếm của Liu, Wang, Yin, Zhang và Zhou làm một thủ tục con [@achlioptas2026]. Tính đến ngày 2026-12-29, chưa bản thảo nào được phản biện, nên chúng tôi trình bày cả hai kết quả như các tuyên bố.

Chương sau, về các xích Markov, đưa ra một cách thứ hai để lấy mẫu: bắt đầu từ đâu cũng được, thực hiện nhiều thay đổi ngẫu nhiên nhỏ, và dừng khi phân phối đã gần với phân phối đích.

::: check chk:alll-known

1. So sánh điều kiện $4\,e\,p\,(D + 1)^2 \le 1$ với @eq:lll-symmetric. Với một công thức $k$-CNF có $p = 2^{-k}$, khi $D$ lớn, điều kiện này đòi hỏi thêm bao nhiêu biến trong mỗi mệnh đề tuyển?
:::

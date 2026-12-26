---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/02-decision-theory/summary.md
source_hash: "3d891ba4"
translator: agent
reviewed_by: ""
---

- Một bài toán quyết định gồm một mô hình, một tập các hành động và một hàm tổn thất. Hàm rủi ro là tổn thất trung bình của một quy tắc tại mỗi $\theta$ (@def:dcsn-problem, @def:dcsn-risk). Với một quy tắc chấp nhận được, không có quy tắc nào tốt hơn hẳn nó (@def:dcsn-admissible).
- Với tổn thất lồi, kỳ vọng có điều kiện khi biết một thống kê đủ ít nhất cũng tốt bằng quy tắc ban đầu (@thm:dcsn-rao-blackwell). Với mọi tổn thất, có một quy tắc ngẫu nhiên hóa chỉ dùng $T$ và có cùng rủi ro (@prop:dcsn-sufficient-rules).
- Một quy tắc Bayes làm tổn thất hậu nghiệm nhỏ nhất (@thm:dcsn-bayes). Nếu nó là duy nhất, sai khác các tập không đáng kể của cả mô hình, thì nó chấp nhận được (@prop:dcsn-bayes-admissible).
- Một quy tắc Bayes có rủi ro không nơi nào vượt quá rủi ro Bayes của nó là minimax (@thm:dcsn-minimax). Một ví dụ là $(X + \frac12 \sqrt n)/(n + \sqrt n)$ cho một tỉ lệ. Trung bình của dữ liệu chuẩn là minimax với mọi số chiều (@prop:dcsn-mean-minimax).
- Phương pháp Blyth chứng minh tính chấp nhận được bằng một dãy độ đo (@thm:dcsn-blyth). Trung bình chấp nhận được với $d = 1$ (@thm:dcsn-mean-admissible).
- Với $d \ge 3$, quy tắc James-Stein có tổng sai số bình phương trung bình nhỏ hơn $X$ với mọi $\theta$ (@thm:dcsn-james-stein). Sai số của một tọa độ có thể tăng.
- Với $\Theta$ hữu hạn, rủi ro lớn nhất nhỏ nhất bằng $r(\pi)$ lớn nhất (@thm:dcsn-minimax-finite), và mọi quy tắc chấp nhận được với các rủi ro hữu hạn là một quy tắc Bayes (@thm:dcsn-complete-class).
- Trong một họ vị trí, ước lượng Pitman là ước lượng đẳng biến tốt nhất (@thm:dcsn-pitman). Chơi lặp lại tìm ra một tiên nghiệm bất lợi nhất với sai số không quá $\sqrt{\ln k/(2N)}$ (@prop:dcsn-play).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R(\theta, \delta)$ | rủi ro của quy tắc $\delta$ tại $\theta$ | @sec:dcsn-risk |
| $r(\pi, \delta)$, $r(\pi)$ | rủi ro Bayes của $\delta$, và cận dưới đúng của nó trên mọi quy tắc | @sec:dcsn-bayes |
| $\rho(a \mid x)$ | tổn thất hậu nghiệm của hành động $a$ | @sec:dcsn-bayes |
| $\delta_{JS}$, $\delta_+$ | quy tắc James-Stein và phần dương của nó | @sec:dcsn-stein |
| $S$, $V$ | tập rủi ro và giá trị minimax với $\Theta$ hữu hạn | @sec:dcsn-finite |
| $\delta_P$ | ước lượng Pitman | @sec:dcsn-equivariance |

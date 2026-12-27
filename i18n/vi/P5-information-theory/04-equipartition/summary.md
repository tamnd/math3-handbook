---
title: "Tóm tắt"
source: content/P5-information-theory/04-equipartition/summary.md
source_hash: "6696ca36"
translator: agent
reviewed_by: ""
---

- Với các chữ cái độc lập, $\frac1n \log \frac1{p(X^n)} \to H(p)$ với xác suất một, và bất đẳng thức Chebyshev cho một cận của sai số với mỗi $n$ (@thm:aepr-iid).
- Tập điển hình có gần như toàn bộ xác suất và có khoảng $2^{nH}$ từ (@thm:aepr-typical-set). Đó không phải là tập các từ có xác suất lớn nhất (@pit:aepr-most-likely).
- Với mỗi xác suất lỗi cố định $\delta$ trong $(0, 1)$, các khối gồm $n$ chữ cái cần $nH + o(n)$ bit (@thm:aepr-source-coding). Số hạng tiếp theo là $\sqrt{nV} \, Q^{-1}(\delta)$ (@thm:aepr-second-order).
- Một lớp kiểu có $2^{nH(P)}$ từ và có xác suất $2^{-nD(P \,\Vert\, q)}$, sai khác một lũy thừa của $n$ (@lem:aepr-type-class). Một danh sách gồm $2^{nR}$ từ, sai khác một thừa số như vậy, dùng được cho mọi nguồn có $H < R$ (@thm:aepr-universal).
- Một nguồn dừng có tốc độ entropy, là giới hạn của $\frac1n H(X^n)$ và của $H(X_n \mid X^{n-1})$ (@thm:aepr-rate-exists).
- Với một xích Markov, tốc độ này là entropy trung bình của một hàng (@thm:aepr-markov-rate), và tính chất phân hoạch đều đúng với mỗi cách bắt đầu (@thm:aepr-markov-aep). Một hàm của một xích có các cận từ cả hai phía (@prop:aepr-hidden).
- Khi không có tính ergodic, giới hạn có thể là ngẫu nhiên (@ex:aepr-mixture). Với các nguồn ergodic, giới hạn là tốc độ entropy (@thm:aepr-smb, được phát biểu mà không chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V(p)$, $V$ | phương sai thông tin của phân phối $p$ | @sec:aepr-theorem |
| $T_\varepsilon^n$ | tập điển hình gồm các từ độ dài $n$ | @sec:aepr-typical |
| $N_n(\delta)$ | số ít nhất các từ có tổng xác suất ít nhất $1 - \delta$ | @sec:aepr-typical |
| $Q(t)$, $Q^{-1}(\delta)$ | xác suất để một biến chuẩn tắc lớn hơn $t$, và hàm ngược của nó | @sec:aepr-speed |
| $T(P)$ | lớp kiểu của $P$, gồm các từ độ dài $n$ có kiểu $P$ | @sec:aepr-types |
| $\overline H$ | tốc độ entropy của một nguồn dừng | @sec:aepr-rate |

---
title: Tóm tắt
source: content/F5-computability/02-turing-machines/summary.md
source_hash: "2dd24ff4"
translator: agent
reviewed_by: ""
---

- Turing phân tích một người tính toán theo quy tắc thành hữu hạn ký hiệu, hữu hạn trạng thái tinh thần, một tầm nhìn bị chặn, mỗi lần một thay đổi và các bước di chuyển bị chặn (@sec:turm-analysis, @fig:turm-machine). Cái còn lại là một máy với một bảng hữu hạn, một băng không có điểm cuối và một đầu đọc.
- Một máy Turing có một bảng chữ cái băng với ký hiệu trống $\sqcup$, một tập hữu hạn các trạng thái và một hàm chuyển bộ phận $\delta(q, a) = (b, D, p)$ (@def:turm-machine). Một cấu hình $u\,q\,v$ là trạng thái, băng và ô dưới đầu đọc, và một lần chạy dừng ở chỗ $\delta$ không xác định (@def:turm-configuration, @alg:turm-run). Một máy tính $f$ khi lần chạy của nó trên $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$ dừng đúng khi $f(x) \downarrow$, với $1^{f(x)}$ từ đầu đọc trở đi và phần còn lại trống (@def:turm-computable, @fig:turm-trace).
- Một biểu đồ không-thời gian vẽ một lần chạy từng hàng một (@fig:turm-opening, @fig:turm-copy). Succ cộng $1$ trong hệ nhị phân trong $2n + 2$ hoặc $2n + 3$ bước (@eq:turm-succ, @prop:turm-binary-successor). Copy mất $2(n + 1)^2$ bước, và Pal quyết định các xâu đối xứng trong nhiều nhất $\frac{(n + 1)(n + 2)}{2} + 1$ bước (@prop:turm-palindromes, @fig:turm-state-diagram).
- Một băng một chiều, hai ký hiệu, và nhiều băng tính cùng các hàm (@thm:turm-one-way, @prop:turm-two-symbols, @def:turm-multitape). Một băng mô phỏng $k$ băng bằng các rãnh, với chi phí $O((n + t)^2)$ bước cho $t$ bước (@alg:turm-multitape, @thm:turm-multitape, @fig:turm-multitape, @fig:turm-slowdown).
- Một máy Turing chạy một chương trình thanh ghi với các thanh ghi trong hệ đơn phân trên băng của nó. Một chương trình thanh ghi chạy một máy Turing với băng dưới dạng hai số trong cơ số $d$ (@thm:turm-simulates-regm, @thm:turm-regm-simulates, @fig:turm-regm-on-tape, @fig:turm-tape-as-numbers). Vậy máy Turing và máy thanh ghi tính cùng các hàm bộ phận (@thm:turm-equivalence), và hai thanh ghi là đủ khi đầu vào và đầu ra được mã hóa (@prop:turm-two-counters).
- $\Sigma(n)$ và $S(n)$ là số chữ số $1$ nhiều nhất và số bước nhiều nhất của một máy với $n$ trạng thái dừng trên băng trống (@def:turm-busy-beaver). Một phép tìm kiếm trên tất cả $\bigl(4(n + 1)\bigr)^{2n}$ máy cho các cận dưới, và $\Sigma(3) = 6$, $S(3) = 21$ (@alg:turm-busy-beaver, @fig:turm-busy-beaver). Chương 6 chứng minh rằng $\Sigma$ không tính được.

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sqcup$ | ký hiệu trống của một băng | @sec:turm-machine |
| $\Sigma(n)$ | số chữ số một nhiều nhất mà một máy với $n$ trạng thái để lại khi dừng | @sec:turm-busy-beaver |
| $S(n)$ | số bước nhiều nhất mà một máy với $n$ trạng thái thực hiện trước khi dừng | @sec:turm-busy-beaver |

---
title: Tóm tắt
source: content/F5-computability/06-halting-problem/summary.md
source_hash: "55771278"
translator: agent
reviewed_by: ""
---

- Một chỉ số của một hàm tính được $f$ là một số $e$ với $\varphi^{(k)}_e = f$, và $W_e$ là miền xác định của $\varphi_e$ (@def:halt-index, @fig:halt-numbering). Bổ đề độn cho một hàm đệ quy nguyên thủy $\operatorname{pad}$ với $\varphi_{\operatorname{pad}(e)} = \varphi_e$ và $\operatorname{pad}(e) > e$, nên mọi hàm tính được có vô hạn chỉ số (@prop:halt-padding).
- Hàm phổ dụng $\Phi_k(e, x) \simeq \varphi^{(k)}_e(x)$ tính được (@def:halt-universal, @thm:halt-universal). Trình thông dịch giữ các thanh ghi trong $G = 2^{R_0} 3^{R_1} 5^{R_2} \cdots$ và chạy một vòng cho mỗi bước của lần chạy (@alg:halt-universal, @fig:halt-universal, @fig:halt-universal-trace).
- Định lý s-m-n: một hàm đệ quy nguyên thủy $s^m_n$ cố định $m$ đầu vào đầu tiên của một chương trình, $\varphi^{(n)}_{s^m_n(e, a)}(y) \simeq \varphi^{(m + n)}_e(a, y)$ (@thm:halt-smn, @alg:halt-smn, @fig:halt-smn).
- Tập dừng $K = \{ e : \varphi_e(e) \downarrow \}$ không quyết định được, theo lập luận đường chéo, và $K_0 = \{ \pi(e, x) : \varphi_e(x) \downarrow \}$ cũng vậy, theo phép quy dẫn đầu tiên của tập sách (@def:halt-halting-set, @thm:halt-halting, @prop:halt-pairs, @fig:halt-opening, @fig:halt-diagonal).
- Không có hàm toàn phần tính được nào chặn được thời gian chạy trên $K$ (@prop:halt-time-bound). Hàm hải ly bận rộn $\Sigma$ cuối cùng vượt mọi hàm toàn phần tính được (@thm:halt-busy-beaver, @fig:halt-busy-beaver). Có những hàm bộ phận tính được không có mở rộng toàn phần tính được nào (@thm:halt-no-extension).
- Phép chạy đan xen chạy mọi tính toán theo lượt, nên một chương trình liệt kê được $W_e$ và $K$, mặc dù không có chương trình nào quyết định được $K$ (@alg:halt-dovetail, @prop:halt-dovetail, @fig:halt-dovetail).
- Trình biên dịch và trợ lý chứng minh chấp nhận một số chương trình và bác bỏ hoặc để ngỏ phần còn lại; bài toán Collatz là một câu hỏi dừng còn mở (@fig:halt-collatz).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W_e$ | miền xác định của $\varphi_e$, tập các đầu vào mà $P_e$ dừng trên đó | @sec:halt-indices |
| $\operatorname{pad}(e)$ | số của $P_e$ theo sau bởi một lệnh $\mathrm{halt}$, một chỉ số của cùng hàm đó | @sec:halt-indices |
| $\Phi_k(e, x)$ | hàm phổ dụng $k$ đối số, $\varphi^{(k)}_e(x)$ | @sec:halt-universal |
| $\Phi(e, x)$ | hàm phổ dụng một đối số, $\Phi_1(e, x)$ | @sec:halt-universal |
| $s^m_n(e, a)$ | số của $P_e$ với $m$ đầu vào đầu tiên được cố định bằng $a$ | @sec:halt-smn |
| $K$ | tập dừng, các số $e$ với $\varphi_e(e)$ xác định | @sec:halt-halting |
| $K_0$ | tập dừng cho các cặp, các số $\pi(e, x)$ với $\varphi_e(x)$ xác định | @sec:halt-halting |

---
title: Tóm tắt
source: content/F5-computability/01-register-machines/summary.md
source_hash: "c7bea6a9"
translator: agent
reviewed_by: ""
---

- Một thuật toán là một danh sách hữu hạn các lệnh tác động lên dữ liệu hữu hạn theo các bước rời rạc, mỗi bước được xác định bởi các lệnh và dữ liệu (@sec:rgm-algorithms). Bài toán quyết định của Hilbert đòi hỏi một thuật toán quyết định tính hằng đúng logic trong logic bậc nhất. Để chứng minh rằng không có thuật toán nào như vậy, ta cần một định nghĩa chính xác của mọi thuật toán.
- Một máy thanh ghi có các thanh ghi $R_0, R_1, \dots$ chứa các số tự nhiên, và một chương trình là một danh sách được đánh số các lệnh $\mathrm{inc}(r)$, $\mathrm{dec}(r, k)$ và $\mathrm{halt}$ (@def:rgm-machine, @def:rgm-program, @fig:rgm-instructions). Một cấu hình $(\ell; r_0, r_1, \dots)$ xác định cấu hình tiếp theo, và vết của một lần chạy liệt kê các cấu hình của nó (@def:rgm-configuration, @alg:rgm-run). Add dừng sau $3x + 3y + 2$ bước với $x + y$ (@prop:rgm-add, @fig:rgm-opening). Một lần chạy lặp lại một cấu hình thì không bao giờ dừng (@fig:rgm-never-halts).
- Một hàm bộ phận $f \colon A \rightharpoonup B$ xác định trên một tập con của $A$; $f(a) \downarrow$ và $f(a) \uparrow$ nói rằng nó xác định hay không, và $\simeq$ là đẳng thức Kleene (@def:rgm-partial-function). Một chương trình tính $f$ khi nó dừng trên $x$ đúng khi $f(x) \downarrow$, với $f(x)$ trong $R_0$, và $f$ là tính được khi có một chương trình tính nó (@def:rgm-computable). Mult mất $x(7y + 3) + 1$ bước (@prop:rgm-mult, @fig:rgm-flowchart), và Div tính thương và số dư, và không bao giờ dừng khi $y = 0$ (@prop:rgm-div, @fig:rgm-division).
- Các macro goto, clear, copy và call được khai triển thành các lệnh thường với các thanh ghi mới, và phần khai triển giữ nguyên các lần chạy (@alg:rgm-expand, @prop:rgm-macro, @fig:rgm-macro). Vậy các hàm tính được đóng với phép hợp.
- Phép ghép cặp $\pi(m, n) = T(m + n) + n$ và các thành phần của nó là tính được (@alg:rgm-pair, @thm:rgm-pairing-computable, @fig:rgm-pairing). Phép ghép cặp lặp mã hóa song ánh các dãy hữu hạn, với độ dài và các phần tử tính được (@thm:rgm-sequence-coding, @fig:rgm-prime-powers), và hệ cơ số $b$ song ánh mã hóa các xâu (@prop:rgm-strings). Vậy các số là tất cả dữ liệu mà một chương trình cần.
- Một tập là quyết định được khi hàm chỉ thị của nó là tính được (@def:rgm-decidable). Các số chẵn, các số nguyên tố và các công thức hằng đúng của logic mệnh đề là quyết định được, và các tập quyết định được đóng với phép lấy phần bù, phép hợp và phép giao (@thm:rgm-decidable-closure).
- Mọi số là số của đúng một chương trình $P_e$ (@prop:rgm-numbering). Có đếm được hàm tính được và không đếm được hàm $\mathbb{N} \to \{ 0, 1 \}$, và hàm đường chéo $d$ là toàn phần và không tính được (@thm:rgm-uncomputable-exists, @fig:rgm-counting).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \rightharpoonup B$ | một hàm bộ phận từ một tập tới một tập khác | @sec:rgm-computable |
| $f(a) \downarrow$ | xác định, nói về giá trị của một hàm bộ phận | @sec:rgm-computable |
| $f(a) \uparrow$ | không xác định, nói về giá trị của một hàm bộ phận | @sec:rgm-computable |
| $x \simeq y$ | đẳng thức Kleene, cả hai vế không xác định hoặc cả hai xác định và bằng nhau | @sec:rgm-computable |
| $\varphi_e$ | hàm bộ phận được tính bởi chương trình có số $e$ | @sec:rgm-counting |

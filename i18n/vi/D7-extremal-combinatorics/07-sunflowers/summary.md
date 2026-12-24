---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/07-sunflowers/summary.md
source_hash: "e63e5731"
translator: agent
reviewed_by: ""
---

- Các tập tạo thành một hoa hướng dương nếu mọi giao từng đôi của chúng bằng nhau. Số $f_r(w)$ là kích thước lớn nhất của một họ $w$-đều không chứa hoa hướng dương có $r$ cánh hoa (@def:sunf-extremal-number). Số này không quá $w! \, (r-1)^w$ (@thm:kkc-erdos-rado) và ít nhất là $(r-1)^w$, và $f_3(2) = 6$ (@ex:sunf-pairs).
- Tích của các họ đều không có hoa hướng dương mới, nên $f_r(w_1 + w_2) \ge f_r(w_1) \, f_r(w_2)$ (@prop:sunf-product). Nếu hai thành viên bất kỳ của một họ có giao khác rỗng, thì $r - 1$ bản sao rời nhau của họ đó không có hoa hướng dương mới (@prop:sunf-copies).
- Một họ có nhiều hơn $\kappa^w$ thành viên có một họ liên kết $\frac 1\kappa$-trải (@lem:sunf-spread-link).
- Nhiều hơn $(32 r (\lfloor \log_2 w \rfloor + 1))^w$ tập $w$ phần tử phân biệt thì chứa một hoa hướng dương có $r$ cánh hoa, với mọi $w \ge 1$ và $r \ge 2$ (@thm:sunf-log-bound). Với $r = 3$, cận này tốt hơn cận của Erdős và Rado khi và chỉ khi $w \ge 1431$ (@prop:sunf-crossing).
- Phương pháp hệ delta thay các hoa hướng dương có nhiều cánh hoa bằng lõi của chúng. Với $n \ge n_0(k, t)$, một họ $t$-giao nhau gồm các tập $k$ phần tử trong $[n]$ có không quá $\binom{n-t}{k-t}$ thành viên, và chỉ các hình sao đạt được số này (@thm:sunf-t-intersecting).
- Một cận $C^w$ cho mọi $w$ sẽ cho cận $4 \cdot 2^{(1-c)n}$ đối với các họ gồm các tập con của $[n]$ (@prop:sunf-cube). Khi không dùng giả thuyết nào, số mũ là $n - \frac{n}{192 r (\lfloor \log_2 n \rfloor + 1)}$ (@cor:sunf-cube-log).
- Entropy không quá lôgarit của số các giá trị, thỏa mãn quy tắc dây chuyền, và tính trung bình không tăng khi có thêm thông tin (@prop:sunf-entropy-rules). Vì vậy tần số của các điểm chặn kích thước của một họ (@prop:sunf-entropy-count).
- Với $0 \le x \le 1$, ta có $h(x^2) \ge \varphi x \, h(x)$ (@lem:sunf-entropy-inequality), và từ đó suy ra một dạng cho hai biến (@lem:sunf-two-variables).
- Trong mỗi họ hữu hạn đóng với phép hợp có ít nhất một thành viên khác rỗng, có một điểm nằm trong một tỉ phần ít nhất là $\frac{3 - \sqrt 5}{2} = 0.38196\ldots$ các thành viên (@thm:sunf-gilmer). Giả thuyết của Frankl nói là $\frac 12$ và còn mở (@rem:sunf-frankl).
- Một chương trình tham lam ngắn tìm được một hoa hướng dương trong mỗi họ có số thành viên lớn hơn cận của Erdős và Rado (@alg:sunf-find, @prop:sunf-find).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f_r(w)$ | số lớn nhất các tập $w$ phần tử không chứa hoa hướng dương có $r$ cánh hoa | @sec:sunf-opening |
| $\mathcal{F} * \mathcal{G}$ | tích: mọi hợp $A \cup B$ với $A \in \mathcal{F}$ và $B \in \mathcal{G}$ | @sec:sunf-lower |
| $\mathcal{F}_S$ | họ liên kết của tập $S$ trong $\mathcal{F}$ | @sec:sunf-spread |
| $\kappa$ | cơ số của một cận $\kappa^w$; họ liên kết là $\frac 1\kappa$-trải | @sec:sunf-spread |
| $a_r(w)$ | căn bậc $w$ của cận của Erdős và Rado | @sec:sunf-history |
| $b_r(w)$ | căn bậc $w$ của cận có lôgarit | @sec:sunf-history |
| $n_0(k, t)$ | kích thước của tập nền mà từ đó trở đi các hình sao là lớn nhất | @sec:sunf-delta-systems |
| $H(X)$ | entropy của biến ngẫu nhiên $X$, theo cơ số 2 | @sec:sunf-entropy |
| $H(X \mid Y)$ | entropy có điều kiện của $X$ khi biết $Y$ | @sec:sunf-entropy |
| $h(x)$ | entropy của một biến có hai giá trị với các xác suất $x$ và $1 - x$ | @sec:sunf-entropy |
| $\varphi$ | tỉ số vàng $\frac{1 + \sqrt 5}{2}$ | @sec:sunf-union-closed |
| $\lambda$ | số $\frac 1\varphi = \varphi - 1$ | @sec:sunf-union-closed |
| $\psi$ | số $\frac{3 - \sqrt 5}{2} = 2 - \varphi$ | @sec:sunf-union-closed |

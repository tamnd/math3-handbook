---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/summary.md
source_hash: "cd593ce4"
translator: agent
reviewed_by: ""
---

- Độ lệch địa phương $\delta(a) = A([0, a))/n - \lvert a \rvert_\times$ so sánh tỉ lệ các điểm trong một hộp với thể tích của hộp. Độ lệch sao $D^*_n$ là cận trên đúng của $\lvert \delta \rvert$, và độ lệch $L^2$ $D_2$ là chuẩn $L^2$ của $\delta$. Trong một biến, $D^*_n = \frac{1}{2n} + \max_i \lvert x_{(i)} - \frac{2i - 1}{2n} \rvert$ (@prop:qmcd-one-dimension), và trong mọi số chiều, công thức Warnock cho $D_2$ với khoảng $d n^2$ phép tính (@prop:qmcd-l2-formula).
- Sai số của trung bình không quá $D^*_n$ nhân với biến phân: $V(g)$ trong một biến (@thm:qmcd-koksma), và biến phân $V_{\mathrm{HK}}(f)$ theo nghĩa Hardy và Krause trong $d$ biến (@thm:qmcd-koksma-hlawka).
- Nghịch đảo cơ số $\varphi_b$ viết các chữ số của $i$ trong cơ số $b$ theo thứ tự ngược lại ở sau dấu chấm. Dãy van der Corput có $n D^*_n \le 1 + (b - 1)(\log n/\log b + 1)$ (@prop:qmcd-van-der-corput), và dãy Halton với các cơ số nguyên tố cùng nhau có $n D^*_n \le d + \prod_j (b_j - 1)(\log n/\log b_j + 1)$ (@thm:qmcd-halton-bound). Cận này lớn hơn nhiều so với các giá trị thật.
- Cận Roth: mọi tập gồm $n \ge 1$ điểm trong hình vuông có $D_2 \ge c \sqrt{\log n}/n$ với $c = 1/(64 \sqrt{2 \log 2})$ (@thm:qmcd-roth). Chứng minh dùng các hàm Haar $h_R$ của các hình chữ nhật nhị phân có diện tích $2^{-m}$ (@lem:qmcd-haar). Bậc của $D^*_n$ với $d \ge 3$ còn mở.
- Một lưới $(t, m, d)$ trong cơ số $b$ đặt đúng số điểm cần có vào mỗi khoảng sơ cấp có thể tích $b^{t-m}$ (@prop:qmcd-net-exact), và do đó $n D^*_n = O((\log n)^{d-1})$ (@prop:qmcd-net-bound). Các điểm Sobol' là các lưới chữ số trong cơ số 2, dựng từ các số chỉ hướng bằng một hệ thức truy hồi.
- Một quy tắc dàn hạng 1 lấy các điểm $\{k z/n\}$. Sai số của nó trên một chuỗi Fourier là tổng của các $\hat{f}(h)$ trên dàn đối ngẫu $L^\perp$ bỏ đi $0$ (@prop:qmcd-character-sum, @prop:qmcd-lattice-error). Với $n$ nguyên tố, cách dựng từng thành phần cho một sai số xấu nhất trong không gian Korobov có trọng có bậc gần $n^{-\alpha}$, với một hằng số không phụ thuộc vào $d$ khi $\sum_j \gamma_j^\lambda < \infty$ (@thm:qmcd-cbc).
- Một phép dịch ngẫu nhiên làm cho quy tắc dàn không chệch, và với một chuỗi Fourier khả tổng tuyệt đối, phương sai của nó là tổng của các $\lvert \hat{f}(h) \rvert^2$ trên $L^\perp \setminus \{0\}$ (@prop:qmcd-random-shift). Một vài phép dịch độc lập cho một khoảng tin cậy. Phép xáo trộn Owen giữ tính chất lưới, và với $f$ trơn, căn sai số bình phương trung bình của nó là $O(n^{-3/2} (\log n)^{(d-1)/2})$.
- Tựa Monte Carlo có ích khi hàm dưới dấu tích phân có số chiều hiệu dụng thấp, và các trọng số $\gamma_j$ là công cụ đo điều đó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Q_n(f)$ | trung bình $\frac{1}{n} \sum_{i<n} f(x_i)$ trên các điểm của $P$ | @sec:qmcd-discrepancy |
| $A(B)$ | số điểm của $P$ trong một hộp $B$, như trong $A([0, a))$ | @sec:qmcd-discrepancy |
| $\lvert a \rvert_\times$ | thể tích $a_1 \cdots a_d$ của hộp $[0, a)$ | @sec:qmcd-discrepancy |
| $\delta(a)$ | độ lệch địa phương $A([0, a))/n - \lvert a \rvert_\times$ | @sec:qmcd-discrepancy |
| $D^*_n$ | độ lệch sao, cận trên đúng của $\lvert \delta \rvert$ | @sec:qmcd-discrepancy |
| $D_2$ | độ lệch $L^2$, chuẩn $L^2$ của $\delta$ | @sec:qmcd-discrepancy |
| $V_{\mathrm{HK}}(f)$ | biến phân theo nghĩa Hardy và Krause, với neo $1$ | @sec:qmcd-koksma |
| $\varphi_b(i)$ | nghịch đảo cơ số của $i$ trong cơ số $b$ | @sec:qmcd-halton |
| $s_b(n)$ | tổng các chữ số của $n$ trong cơ số $b$ | @sec:qmcd-halton |
| $h_R$ | hàm Haar của một hình chữ nhật nhị phân $R$ | @sec:qmcd-lower |
| $m_k$ | các số nguyên của hệ thức truy hồi Sobol', với $v_k = m_k/2^k$ | @sec:qmcd-nets |
| $z$ | vectơ sinh của một quy tắc dàn hạng 1 | @sec:qmcd-lattice |
| $L^\perp$ | dàn đối ngẫu $\{ h \in \mathbb{Z}^d : h \cdot z \equiv 0 \pmod n \}$ | @sec:qmcd-lattice |
| $\gamma_j$ | trọng số của tọa độ $j$ trong không gian Korobov | @sec:qmcd-lattice |
| $r(h)$ | trọng số $\prod_{j : h_j \ne 0} \lvert h_j \rvert^{2\alpha}/\gamma_j$ trong chuẩn của không gian Korobov | @sec:qmcd-lattice |
| $e_n(z)$ | sai số xấu nhất của quy tắc dàn với vectơ $z$ | @sec:qmcd-lattice |
| $\Delta$ | một phép dịch ngẫu nhiên, có phân phối đều trên $[0, 1)^d$ | @sec:qmcd-randomized |
| $Q_n^\Delta(f)$ | quy tắc dịch $\frac{1}{n} \sum_{i<n} f(\{x_i + \Delta\})$ | @sec:qmcd-randomized |

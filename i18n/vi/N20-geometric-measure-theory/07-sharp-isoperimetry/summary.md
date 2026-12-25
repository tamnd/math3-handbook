---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/summary.md
source_hash: "40fcc771"
translator: agent
reviewed_by: ""
---

- Phép đối xứng hóa Steiner bảo toàn thể tích và không làm tăng chu vi. Nếu chu vi vẫn như cũ thì hầu hết mọi lát cắt là khoảng (@thm:isop-steiner).
- Với $|E| < \infty$, ta có $P(E) \ge n \omega_n^{1/n} |E|^{(n-1)/n}$ (@thm:isop-inequality). Chứng minh dùng ánh xạ tam giác của Knothe (@def:isop-knothe) và bất đẳng thức giữa trung bình cộng và trung bình nhân. Chỉ có hình cầu cho dấu bằng (@thm:isop-equality).
- Ta có $|A + B|^{1/n} \ge |A|^{1/n} + |B|^{1/n}$ (@thm:isop-brunn-minkowski). Dạng cho các hàm là @thm:isop-prekopa-leindler.
- Bất đẳng thức Sobolev với hằng số tốt nhất cho $p = 1$ tương đương với bất đẳng thức đẳng chu (@thm:isop-sobolev).
- Bản sắp xếp lại $u^*$ có cùng phân bố giá trị với $|u|$, và gradient của nó có chuẩn trong $L^p$ không lớn hơn (@thm:isop-polya-szego). Vậy hình cầu có trị riêng thứ nhất nhỏ nhất trong các tập mở bị chặn có cùng một thể tích (@thm:isop-faber-krahn).
- Biến phân bậc nhất của chu vi là tích phân của divergence tiếp tuyến (@thm:isop-first-variation). Một tập tới hạn có biên trơn thì có độ cong trung bình hằng (@cor:isop-critical).
- Nếu chu vi có một trọng số $f(\nu)$ thì hình Wulff thế chỗ hình cầu (@thm:isop-wulff).
- Phép đối xứng hóa lặp đi lặp lại làm cho một đa giác tròn dần (@alg:isop-steiner).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E^s$ | tập đối xứng hóa Steiner của một tập $E$ theo hướng $e_n$ | @sec:isop-steiner |
| $h_K$ | hàm tựa của một tập lồi $K$ | @sec:isop-inequality |
| $u^*$ | bản sắp xếp lại giảm đối xứng của $u$ | @sec:isop-rearrangement |
| $\operatorname{div}_E X$ | divergence tiếp tuyến của một trường $X$ trên $\partial^*E$ | @sec:isop-first-variation |
| $P_f(E)$ | chu vi của $E$ với trọng số $f(\nu_E)$ | @sec:isop-neighbors |
| $W$ | hình Wulff của một trọng số $f$ | @sec:isop-neighbors |

---
title: "Tóm tắt"
source: content/C6-signal-processing/10-compressed-sensing/summary.md
source_hash: "c208ac0a"
translator: agent
reviewed_by: ""
---

- Lấy mẫu nén khôi phục một vectơ thưa từ ít phép đo tuyến tính, bằng theo đuổi cơ sở với một ma trận đo cố định. Vectơ xuyên suốt với $8$ thành phần khác không trong $256$ được khôi phục từ $64$ phép đo ngẫu nhiên (@ex:cpsr-vector).
- Theo đuổi cơ sở khôi phục mọi vectơ $k$-thưa khi và chỉ khi ma trận có tính chất không gian null cấp $k$ (@def:cpsr-null-space-property, @thm:cpsr-null-space).
- Hằng số đẳng cự hạn chế $\delta_k$ đo xem một ma trận còn cách bao xa so với việc giữ nguyên độ dài của các vectơ $k$-thưa (@def:cpsr-isometry). Với các cột đơn vị, $\delta_k \le (k-1)\mu$ (@prop:cpsr-coherence). Ảnh của các vectơ thưa có giá rời nhau thì gần như trực giao (@lem:cpsr-disjoint).
- Nếu $\delta_{2k} < \frac13$, theo đuổi cơ sở khôi phục mọi vectơ $k$-thưa (@thm:cpsr-exact-recovery). Nếu $\delta_{2k} < \sqrt2 - 1$, sai số không vượt quá $C_0 \frac{\sigma_k(x)_1}{\sqrt k} + C_1 \varepsilon$ với mọi vectơ và với dữ liệu có sai số không quá $\varepsilon$ (@thm:cpsr-stable-recovery).
- Một ma trận ngẫu nhiên gần như giữ nguyên độ dài của một vectơ với xác suất cao (@lem:cpsr-concentration). Một lưới và cận hợp mở rộng điều này cho mọi vectơ $s$-thưa với $\frac{24}{\delta^2} \big( s \log \frac{9eN}{s} + \log \frac2\eta \big)$ hàng (@lem:cpsr-net, @lem:cpsr-subspace, @thm:cpsr-gaussian). Dấu ngẫu nhiên thỏa mãn cùng điều kiện đó (@prop:cpsr-signs).
- Để đúng với mọi vectơ $2k$-thưa, theo đuổi cơ sở cần ít nhất $\frac{1}{\log 9} k \log \frac{N}{4k}$ phép đo (@lem:cpsr-packing, @thm:cpsr-lower-bound). Phương pháp Prony chỉ cần $2k$ số chính xác, nhưng nó không ổn định (@prop:cpsr-prony, @alg:cpsr-prony).
- Các hàng ngẫu nhiên của ma trận Fourier cũng dùng được (@prop:cpsr-fourier). ADMM giải theo đuổi cơ sở với các bước ít tốn kém (@alg:cpsr-basis-pursuit), còn lấy ngưỡng cứng lặp nhân sai số với $2\delta_{3k}$ trong mỗi bước (@alg:cpsr-hard-thresholding, @thm:cpsr-hard-thresholding).
- Trong các thí nghiệm, thành công chuyển sang thất bại trong một miền hẹp gần $m = k \log \frac{eN}{k}$ (@fig:cpsr-transition).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h_S$ | vectơ trùng với $h$ trên $S$ và bằng 0 ở các chỗ khác | @sec:cpsr-opening |
| $S^c$ | tập các chỉ số không thuộc $S$ | @sec:cpsr-opening |
| $\delta_k$ | hằng số đẳng cự hạn chế cấp $k$ | @sec:cpsr-isometry |
| $C_0$, $C_1$ | các hằng số trong khôi phục ổn định | @sec:cpsr-stable |
| $\lVert w \rVert_A$ | chuẩn 1 nhỏ nhất của một vectơ có ảnh $w$ | @sec:cpsr-lower |
| $H_n$ | ma trận của các số $y_{i+j}$ trong phương pháp Prony | @sec:cpsr-lower |
| $H_k(u)$ | $k$ thành phần của $u$ có độ lớn lớn nhất, với 0 ở các thành phần khác | @sec:cpsr-algorithms |

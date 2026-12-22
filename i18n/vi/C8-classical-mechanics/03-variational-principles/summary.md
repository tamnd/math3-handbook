---
title: "Tóm tắt"
source: content/C8-classical-mechanics/03-variational-principles/summary.md
source_hash: "506b7ee2"
translator: agent
reviewed_by: ""
---

- Biến phân thứ nhất của $S(q) = \int L(q, q', t) \, dt$ là $\int (L_q \cdot h + L_v \cdot h') \, dt$ (@thm:varp-first-variation). Một đường cong là dừng khi nó triệt tiêu với mọi $h$ bằng $0$ tại hai đầu.
- Các đường cong dừng là các nghiệm của $\frac{d}{dt}L_v = L_q$ (@thm:varp-euler-lagrange). Khi $L$ không phụ thuộc vào $t$, $q' \cdot L_v - L$ không đổi (@prop:varp-beltrami).
- Đường xicloit là đồ thị đi xuống nhanh nhất, với thời gian $\theta_1\sqrt{r/g}$ (@prop:varp-brachistochrone). Thời gian của một sợi dây được tính bằng @alg:varp-descent-time.
- Các chuyển động của một hệ Lagrange là các đường cong dừng của tác dụng, với hai đầu và các thời điểm cố định (@thm:varp-hamilton-principle). Với dao động tử, tác dụng nhỏ nhất khi $T < \pi$, và không nhỏ nhất khi $T > \pi$ (@prop:varp-short-minimum). Phương pháp Newton tìm các điểm dừng của tác dụng rời rạc (@alg:varp-discrete-action).
- Dưới một ràng buộc $G(q) = c$, phương trình là phương trình của $L - \lambda K$, nếu $q$ không dừng đối với $G$ (@prop:varp-isoperimetric). Nửa đường tròn bao quanh diện tích lớn nhất phía trên một đường thẳng (@prop:varp-semicircle).
- Các chuyển động tự do là các đường cong dừng của độ dài, chạy với tốc độ không đổi (@prop:varp-free-motion). Các chuyển động có năng lượng $E$ là các đường cong dừng của độ dài theo $g_E = 2(E - U)g$, ở những chỗ $U < E$ (@thm:varp-jacobi-metric).
- Với hai đầu và năng lượng cố định, các chuyển động làm cho $\int \sum_i p_i \, dq^i$ dừng (@thm:varp-maupertuis). Tích phân này là độ dài theo $g_E$ (@cor:varp-maupertuis-jacobi). Ánh sáng có thời gian nhỏ nhất tuân theo định luật khúc xạ (@prop:varp-snell).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | một phiếm hàm, tác dụng | @sec:varp-first-variation, @sec:varp-hamilton |
| $h$, $\delta S(q)[h]$ | một trường biến phân và biến phân thứ nhất | @sec:varp-first-variation |
| $I(h)$ | biến phân thứ hai của dao động tử | @sec:varp-hamilton |
| $S_h$ | tác dụng rời rạc | @sec:varp-hamilton |
| $\lambda$ | nhân tử của một ràng buộc | @sec:varp-constraints |
| $g_E$, $Q_E$ | mêtric Jacobi và miền của nó | @sec:varp-geodesics |
| $S_0$ | tác dụng rút gọn | @sec:varp-maupertuis |

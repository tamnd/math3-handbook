---
title: "Tóm tắt"
source: content/G27-dimension-and-continua/04-covering-dimension/summary.md
source_hash: "9f4ea16b"
translator: agent
reviewed_by: ""
---

- Một không gian chuẩn tắc $X$ có $\dim X \le n$ khi mỗi phủ mở hữu hạn có một phủ mịn hơn mở hữu hạn có cấp không quá $n$. Một phủ mịn hơn như vậy không có điểm nào nằm trong $n + 2$ phần tử (@def:covd-order, @def:covd-dim).
- Trong một không gian có $\dim X \le n$, các phủ mở hữu hạn có các phủ co mở và các phủ co đóng có cấp không quá $n$, và một không gian con đóng có chiều không quá $\dim X$ (@lem:covd-shrink-order, @prop:covd-closed).
- Một không gian chuẩn tắc là hợp đếm được của các tập đóng có chiều không quá $n$ thì có chiều không quá $n$. Điều này cũng đúng với một phủ đóng hữu hạn địa phương (@thm:covd-countable-sum, @cor:covd-locfin-sum).
- Với một không gian chuẩn tắc, $\dim \beta X = \dim X$ (@prop:covd-beta).
- Một không gian chuẩn tắc có $\dim X \le n$ khi và chỉ khi $n + 1$ cặp tập đóng rời nhau bất kỳ luôn có các vách ngăn có giao rỗng. Điều này đúng khi và chỉ khi mỗi ánh xạ từ một không gian con đóng vào $S^n$ đều mở rộng được (@thm:covd-partitions, @thm:covd-spheres).
- Trong một không gian Hausdorff paracompact có $\dim X \le n$, mỗi phủ mở, hữu hạn hay không, có một phủ mịn hơn mở hữu hạn địa phương có cấp không quá $n$ (@thm:covd-dowker).
- Với các không gian Hausdorff compact, $\dim (X \times Y) \le \dim X + \dim Y$, nên $\dim [0, 1]^m \le m$ (@prop:covd-product, @cor:covd-cube). Chương về các không gian Euclid chứng minh dấu bằng.
- Một compactum có $\dim X \le n$ khi và chỉ khi với mỗi $\varepsilon > 0$, nó có một ε-ánh xạ vào một đa diện có chiều không quá $n$ (@thm:covd-epsilon-maps).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ord}(\mathcal{A})$ | cấp của một họ: số $n$ lớn nhất sao cho có $n + 1$ phần tử có giao khác rỗng | @sec:covd-definition |
| $\dim X$ | chiều phủ của một không gian chuẩn tắc $X$ | @sec:covd-definition |
| $\operatorname{Fr}$ | biên $\operatorname{Fr} V = \overline{V} \setminus V$ của một tập mở $V$ | @sec:covd-partitions |
| $S^n$ | mặt cầu $\{ y \in I^{n+1} : \lVert y \rVert_\infty = 1 \}$, biên của khối lập phương | @sec:covd-partitions |
| $\rho_c$ | phép chiếu xuyên tâm từ $\mathbb{R}^{n+1} \setminus \{ c \}$ lên $S^n$ | @sec:covd-partitions |

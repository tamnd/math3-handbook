---
title: Tóm tắt
source: content/N5-complex-analysis/05-laurent/summary.md
source_hash: "8669df4c"
translator: agent
reviewed_by: ""
---

- Một chuỗi Laurent $\sum_{n \in \mathbb{Z}} c_n (z - a)^n$ hội tụ trên một hình vành khăn $A(a; r, R)$, và tổng của nó chỉnh hình ở đó (@def:laur-laurent-series).
- Mỗi hàm chỉnh hình trên một hình vành khăn là tổng của đúng một chuỗi Laurent, với $c_n = \frac{1}{2\pi i} \oint f(\zeta) (\zeta - a)^{-n-1} d\zeta$ (@thm:laur-laurent, @prop:laur-uniqueness). Các hệ số thỏa $|c_n| \le M(\rho) \rho^{-n}$ (@prop:laur-coefficients).
- Chuỗi Laurent có được từ các chuỗi đã biết (@ex:laur-three-annuli). Các số Bernoulli là các hệ số của $z/(e^z - 1)$, và chúng cho chuỗi của $\cot z$ (@prop:laur-bernoulli). @alg:laur-coefficients tính các hệ số từ các giá trị trên một đường tròn.
- Một điểm bất thường cô lập là bỏ được, là cực điểm hay là cốt yếu, tùy theo phần chính bằng $0$, hữu hạn hay vô hạn (@def:laur-removable, @def:laur-pole, @def:laur-essential). Nó là bỏ được khi $f$ bị chặn gần nó (@thm:laur-riemann-removable).
- Tại một cực điểm cấp $m$, $f = g/(z - a)^m$ với $g(a) \ne 0$, và $|f| \to \infty$ (@thm:laur-pole-order). Các cực điểm của $f$ là các không điểm cùng cấp của $1/f$ (@prop:laur-reciprocal).
- Gần một điểm bất thường cốt yếu các giá trị trù mật trong $\mathbb{C}$ (@thm:laur-casorati-weierstrass), và theo Picard chúng bỏ qua nhiều nhất một giá trị (@thm:laur-picard).
- Tại $\infty$ vai trò của các lũy thừa dương và âm đổi chỗ (@def:laur-infinity). Một hàm nguyên có cực điểm tại $\infty$ là một đa thức (@thm:laur-entire-polynomial), và một hàm phân hình trên mặt cầu là hàm hữu tỉ (@thm:laur-rational).
- Một hàm hữu tỉ là một đa thức cộng các phần chính của nó (@cor:laur-partial-fractions).

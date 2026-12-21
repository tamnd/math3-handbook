---
title: "Tóm tắt"
source: content/G5-algebraic-topology/10-cup-products/summary.md
source_hash: "d046f113"
translator: agent
reviewed_by: ""
---

- Tích cup của một đối xích bậc $p$ và một đối xích bậc $q$ nhân giá trị của đối xích thứ nhất trên mặt trước $p$ chiều với giá trị của đối xích thứ hai trên mặt sau $q$ chiều. Nó thỏa công thức Leibniz, nên nó chuyển xuống đối đồng điều (@def:cup-cup, @prop:cup-leibniz).
- Vành đối đồng điều $H^*(X; R)$ có tính kết hợp và có phần tử đơn vị, tự nhiên theo các ánh xạ, tính được trên một phức Delta, và giao hoán phân bậc: $a b = (-1)^{p q} b a$ (@def:cup-ring, @thm:cup-properties, @thm:cup-commutative).
- Trên mặt xuyến, $\alpha \beta = \gamma = - \beta \alpha$ và các bình phương bằng không. Trên $M_g$, ma trận của tích trên $H^1$ có $g$ khối. Theo môđun $2$, lớp bậc $1$ của $\mathbb{R}P^2$ có bình phương khác $0$, và một lớp của chai Klein cũng vậy (@prop:cup-torus, @prop:cup-surfaces, @ex:cup-rp2, @ex:cup-klein).
- Trong một tổng nêm, tích của các lớp từ các hạng tử khác nhau bằng không (@prop:cup-wedge, @prop:cup-torus-not-wedge). Hai thuật toán tính các tích và ma trận trên $H^1$ (@alg:cup-aw, @alg:cup-table).
- Tích chéo $a \times b = p_1^* a \smile p_2^* b$ cho công thức Künneth $H^*(X; R) \otimes_R H^*(Y; R) \cong H^*(X \times Y; R)$ khi các nhóm của $Y$ là tự do hạng hữu hạn. Vậy $H^*(T^n)$ là một đại số ngoài (@def:cup-cross, @thm:cup-kunneth, @prop:cup-tn).
- Các vành $H^*(\mathbb{R}P^n; \mathbb{Z}/2)$ và $H^*(\mathbb{C}P^n)$ là các vành đa thức chặt cụt (@thm:cup-projective, @lem:cup-local).
- Một ánh xạ lẻ $S^n \to S^{n-1}$ sẽ cảm sinh một đồng cấu vành triệt tiêu $\alpha^n$. Vậy không có ánh xạ như thế, và mỗi ánh xạ $S^n \to \mathbb{R}^n$ nhận cùng một giá trị tại hai điểm xuyên tâm đối. Một siêu phẳng chia đôi $n$ tập trong $\mathbb{R}^n$ (@thm:cup-borsuk-ulam, @cor:cup-ham-sandwich).
- Bất biến Hopf của $f \colon S^{2n-1} \to S^n$ là bình phương của lớp bậc $n$ trong không gian $C_f$. Ánh xạ Hopf $h$ có $C_h = \mathbb{C}P^2$ và bất biến $\pm 1$, nên nó không đồng luân không (@def:cup-hopf-invariant, @thm:cup-hopf-map).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi \smile \psi$ | tích cup của hai đối xích hoặc của hai lớp | @sec:cup-product |
| $a \times b$ | tích chéo của các lớp của $X$ và $Y$, một lớp của $X \times Y$ | @sec:cup-kunneth |
| $H(f)$ | bất biến Hopf của một ánh xạ $f \colon S^{2n-1} \to S^n$ | @sec:cup-hopf |

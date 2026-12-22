---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/06-riemann-roch/summary.md
source_hash: "e3247176"
translator: agent
reviewed_by: ""
---

- Với một ước hữu hiệu $D$, các vi phân có thặng dư bằng không và có cực điểm cấp nhiều nhất $D(p) + 1$ lập thành một không gian số chiều $\deg D + g$. $2g$ điều kiện chu kỳ cho bất đẳng thức Riemann $l(D) \geq \deg D + 1 - g$ (@lem:rroc-second-kind, @thm:rroc-riemann-inequality).
- $H^1(D)$ là không gian các họ đuôi Laurent modulo các đuôi của các hàm phân hình. Khi thêm một điểm vào $D$, hoặc $l$ tăng $1$, hoặc $h^1$ giảm $1$ (@def:rroc-laurent-tail, @def:rroc-h1, @lem:rroc-add-point).
- $h^1(0) = g$. Một hàm có các phần chính cho trước tồn tại đúng khi tổng các thặng dư của $r_p \, \omega$ bằng $0$ với mỗi vi phân chỉnh hình $\omega$ (@prop:rroc-h1-zero, @cor:rroc-mittag-leffler).
- Định lý Riemann-Roch, dạng thứ nhất: $h^1(D)$ hữu hạn, và $l(D) - h^1(D) = \deg D + 1 - g$ (@thm:rroc-first-form).
- Đối ngẫu Serre: nhờ các thặng dư, không gian $\Omega(D)$ các vi phân với $\operatorname{div} \omega \geq D$ là đối ngẫu của $H^1(D)$. Vậy $h^1(D) = l(K - D)$ (@def:rroc-residue-pairing, @thm:rroc-serre-duality).
- Định lý Riemann-Roch: $l(D) - l(K - D) = \deg D + 1 - g$ với mọi ước $D$ (@thm:rroc-riemann-roch).
- $l(K) = g$. Nếu $\deg D > 2g - 2$ thì $l(D) = \deg D + 1 - g$ (@prop:rroc-canonical, @prop:rroc-large-degree).
- Mỗi mặt compact giống $0$ song chỉnh hình với $\mathbb{P}^1$. Mỗi mặt giống $1$ song chỉnh hình với một đường bậc ba phẳng trơn $y^2 = x^3 + Ax + B$ (@thm:rroc-genus-zero, @prop:rroc-genus-one-cubic).
- Trên một đường cong phẳng trơn bậc $d \geq 3$, mọi vi phân chỉnh hình đều có dạng $P \, dx/f_y$ với $\deg P \leq d - 3$. Không đường cong nào như vậy là $\mathbb{P}^1$ (@prop:rroc-plane-differentials, @prop:rroc-cubic-genus).
- Định lý Clifford: nếu $l(D) > 0$ và $l(K - D) > 0$ thì $2(l(D) - 1) \leq \deg D$ (@prop:rroc-clifford).
- Tại mỗi điểm có $g$ khoảng trống, và $n$ là một khoảng trống đúng khi có một vi phân chỉnh hình có cấp $n - 1$ tại đó. Tổng trọng số của các điểm Weierstrass bằng $g^3 - g$ (@def:rroc-gap, @prop:rroc-gaps, @def:rroc-weierstrass-point, @thm:rroc-weierstrass-weight, @alg:rroc-semigroup).
- Trên một mặt siêu eliptic, các điểm Weierstrass là $2g + 2$ điểm phân nhánh của ánh xạ vào $\mathbb{P}^1$, mỗi điểm có trọng số $g(g - 1)/2$. Đường bậc bốn Fermat có $12$ điểm Weierstrass trọng số $2$, còn đường bậc bốn Klein có $24$ điểm trọng số $1$ (@prop:rroc-hyperelliptic-weierstrass, @ex:rroc-fermat, @ex:rroc-klein).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W(D)$ | với $D \geq 0$, các vi phân có thặng dư bằng không và có cực điểm cấp nhiều nhất $D(p) + 1$ tại các điểm của $D$ | @sec:rroc-inequality |
| $r(D)$ | hạng của các chu kỳ của các vi phân trong $W(D)$ | @sec:rroc-inequality |
| $\mathcal{M}(X)$ | trường các hàm phân hình trên $X$ | @sec:rroc-laurent-tails |
| $\mathcal{R}$, $\mathcal{R}(D)$ | các họ mầm hàm phân hình, và các họ với $\operatorname{ord}_p r_p \geq -D(p)$ | @sec:rroc-laurent-tails |
| $\mathcal{T}(D)$ | không gian các ước đuôi Laurent cho $D$ | @sec:rroc-laurent-tails |
| $H^1(D)$, $h^1(D)$ | đối đồng điều thứ nhất của $D$, và số chiều của nó | @sec:rroc-laurent-tails |
| $\Omega(D)$ | các vi phân với $\operatorname{div} \omega \geq D$, cùng với $0$ | @sec:rroc-serre-duality |
| $\langle r, \omega \rangle$ | tổng các thặng dư của $r_p \, \omega$ | @sec:rroc-serre-duality |
| $w(p)$ | trọng số của điểm $p$ | @sec:rroc-weierstrass |
| $W_z$ | định thức Wronski của một cơ sở của $\Omega(X)$ trong bản đồ $z$ | @sec:rroc-weierstrass |

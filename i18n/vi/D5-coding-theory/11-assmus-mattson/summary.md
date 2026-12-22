---
title: "Tóm tắt"
source: content/D5-coding-theory/11-assmus-mattson/summary.md
source_hash: "e2d9de31"
translator: agent
reviewed_by: ""
---

- Một thiết kế $t$-$(v, k, \lambda)$ là một tập các tập con $k$ phần tử của $v$ điểm, trong đó mỗi tập con $t$ phần tử nằm trong $\lambda \ge 1$ khối. Khi đó mỗi tập con $s$ phần tử với $s \le t$ nằm trong $\lambda_s = \lambda \binom{v-s}{t-s} / \binom{k-s}{t-s}$ khối.
- Bất đẳng thức Fisher: một thiết kế $2$-$(v, k, \lambda)$ với $2 \le k < v$ có ít nhất $v$ khối.
- Giả sử một nhóm đối xứng của một mã có thể biến mỗi tập con $t$ vị trí thành mỗi tập con khác như vậy. Khi đó giá của các từ có mỗi trọng số $w \ge t$ tạo thành một $t$-thiết kế.
- Định lý Assmus-Mattson: cho $1 \le t < d$, và giả sử $C^{\perp}$ có nhiều nhất $d - t$ trọng số khác không khác nhau không vượt quá $n - t$. Khi đó với $q = 2$, giá của các từ có mỗi trọng số khác không của $C$ tạo thành một $t$-thiết kế. Với $q > 2$, điều này đúng với các trọng số không vượt quá $v_0$.
- Mã $\mathcal{G}_{24}$ cho $S(5, 8, 24)$ với 759 khối, mã $\mathcal{G}_{23}$ cho $S(4, 7, 23)$ với 253 khối, mã $\mathcal{G}_{12}$ cho $S(5, 6, 12)$ với 132 khối, và mã $\mathcal{G}_{11}$ cho $S(4, 5, 11)$ với 66 khối.
- Không có mặt phẳng xạ ảnh cấp 10, mặc dù các điều kiện chia hết đều thỏa. Chứng minh dùng một mã và một tính toán dài.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{supp}(c)$ | giá của từ mã $c$ | @sec:asm-opening |
| $t\text{-}(v, k, \lambda)$ | bộ tham số của một thiết kế | @sec:asm-designs |
| $\lambda_s$ | số khối đi qua $s$ điểm cho trước | @sec:asm-designs |
| $S(t, k, v)$ | một hệ Steiner | @sec:asm-designs |
| $C^T$, $D_T$ | mã $C$ đục lỗ trên $T$, và mã đối ngẫu của nó | @sec:asm-theorem |
| $v_0$ | trọng số lớn nhất mà tại đó các giá bằng nhau kéo theo các từ là bội của nhau | @sec:asm-theorem |

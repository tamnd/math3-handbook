---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/summary.md
source_hash: "27bf682c"
translator: agent
reviewed_by: ""
---

- Các phép phản xạ $r_i(\lambda) = \lambda - \langle \lambda, \alpha_i^\vee \rangle\alpha_i$ sinh ra nhóm Weyl $W$ của $\mathfrak{g}(A)$ (@def:rirt-weyl-group). Trong một biểu diễn bất kỳ mà các $e_i$ và $f_i$ lũy linh địa phương, các không gian trọng của $\lambda$ và $w\lambda$ đẳng cấu (@lem:rirt-integrable-invariant). Vậy $W$ hoán vị các nghiệm và giữ nguyên bội của chúng (@thm:rirt-weyl-roots).
- Một nghiệm là nghiệm thực nếu nó là $w\alpha_i$, và là nghiệm ảo trong trường hợp còn lại (@def:rirt-real-imaginary). $r_i$ hoán vị các nghiệm dương khác $\alpha_i$ (@lem:rirt-simple-permutes), và các dây nghiệm không có chỗ trống (@prop:rirt-string).
- $\ell(w)$ là số các nghiệm dương mà $w$ biến thành âm, và điều kiện trao đổi đúng (@prop:rirt-length). $W$ là một nhóm Coxeter với $m_{ij} = 2, 3, 4, 6, \infty$ khi $a_{ij}a_{ji} = 0, 1, 2, 3, \ge 4$ (@thm:rirt-coxeter).
- Nón Tits $X = \bigcup_w w(C)$ là lồi, mỗi $W$-quỹ đạo trong $X$ cắt $C$ tại đúng một điểm, và $X$ gồm các $h$ mà chỉ có hữu hạn $\alpha > 0$ âm trên $h$ (@prop:rirt-tits). $W$ hữu hạn khi và chỉ khi $A$ thuộc kiểu hữu hạn (@cor:rirt-finite-weyl).
- Một nghiệm thực có bội $1$, trong số các bội của nó chỉ có $\pm\alpha$ là nghiệm, nó có một đối nghiệm và một phép phản xạ, và khi $A$ đối xứng hóa được, nó có bình phương độ dài dương (@prop:rirt-real).
- Các nghiệm ảo dương là các ảnh qua $W$ của tập $\mathcal{K}$ gồm các phần tử khác không $\alpha \in Q_+$ có giá liên thông và có mọi $\langle \alpha, \alpha_i^\vee \rangle \le 0$ (@thm:rirt-imaginary). Khi $A$ đối xứng hóa được, một nghiệm là nghiệm ảo khi và chỉ khi $(\alpha \mid \alpha) \le 0$ (@cor:rirt-imaginary-length). Với một ma trận afin không phân tích được, các nghiệm ảo là các $n\delta$, $n \neq 0$ (@cor:rirt-affine-imaginary).
- Với $X_\ell^{(1)}$, các nghiệm thực là các $\beta + n\delta$ với $\beta \in \dot\Delta$; với $A_2^{(2)}$, chúng là các $(x, y)$ có $x - 2y = \pm 1$, hoặc $x - 2y = \pm 2$ và $4 \mid x$ (@prop:rirt-affine-real).
- Với $X_\ell^{(1)}$, $W = T \rtimes \dot W$ với $T \cong M = \mathbb{Z}\dot W\theta$ (@thm:rirt-affine-weyl). Trên $\langle \lambda, K \rangle = 1$ modulo $\delta$, $W$ tác động bằng các ánh xạ afin và có đúng một phần tử đưa $A_0$ đến mỗi hốc (@prop:rirt-alcoves).
- Với $(2, -3; -3, 2)$, các nghiệm thực dương là các cặp Fibonacci $(F_{2k}, F_{2k+2})$ và $(F_{2k+2}, F_{2k})$, và các nghiệm ảo dương là các điểm của $Q_+$ có $q < 0$ (@sec:rirt-hyperbolic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_i$ | phép phản xạ đơn của $\mathfrak{h}^*$ và của $\mathfrak{h}$ ứng với chỉ số $i$ | @sec:rirt-weyl |
| $W$ | nhóm Weyl của $\mathfrak{g}(A)$, sinh bởi các $r_i$ | @sec:rirt-weyl |
| $\Delta^{\mathrm{re}}$, $\Delta^{\mathrm{im}}$ | các nghiệm thực và các nghiệm ảo | @sec:rirt-weyl |
| $\alpha^\vee$, $r_\alpha$ | đối nghiệm và phép phản xạ của một nghiệm thực $\alpha$ | @sec:rirt-coxeter |
| $\ell(w)$ | độ dài của $w$ theo các phần tử sinh $r_i$ | @sec:rirt-coxeter |
| $N(w)$ | các nghiệm dương $\alpha$ có $w\alpha < 0$ | @sec:rirt-coxeter |
| $m_{ij}$ | cấp của $r_ir_j$ | @sec:rirt-coxeter |
| $\mathfrak{h}_{\mathbb{R}}$ | dạng thực của $\mathfrak{h}$ | @sec:rirt-tits |
| $C$, $X$ | buồng cơ bản và nón Tits | @sec:rirt-tits |
| $\mathcal{K}$ | các phần tử khác không $\alpha \in Q_+$ có giá liên thông và có mọi $\langle \alpha, \alpha_i^\vee \rangle \le 0$ | @sec:rirt-imaginary |
| $\dot\Delta$, $\dot W$, $\dot Q$ | các nghiệm, nhóm Weyl và dàn nghiệm của $\alpha_1, \dots, \alpha_\ell$ | @sec:rirt-affine-real |
| $\theta$ | nghiệm cao nhất của $\dot\Delta$, bằng $\delta - \alpha_0$ | @sec:rirt-affine-real |
| $t_\beta$ | phép tịnh tiến theo $\beta$ | @sec:rirt-affine-weyl |
| $M$, $T$ | dàn $\mathbb{Z}\dot W\theta$ và nhóm các $t_\beta$, $\beta \in M$ | @sec:rirt-affine-weyl |
| $H_{\beta, k}$, $A_0$ | tường $(x \mid \beta) = k$ và hốc cơ bản | @sec:rirt-affine-weyl |
| $q(x, y)$ | dạng $x^2 - 3xy + y^2$ của $(2, -3; -3, 2)$ | @sec:rirt-hyperbolic |

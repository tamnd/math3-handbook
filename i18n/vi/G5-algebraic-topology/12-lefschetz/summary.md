---
title: "Tóm tắt"
source: content/G5-algebraic-topology/12-lefschetz/summary.md
source_hash: "79c3b896"
translator: agent
reviewed_by: ""
---

- Số Lefschetz $L(f) = \sum_k (-1)^k \operatorname{tr} f_*$ là tổng đan dấu của các vết của $f_*$ trên đồng điều hữu tỉ. Nó là một số nguyên và là một bất biến đồng luân, $L(\mathrm{id}) = \chi$, và một ánh xạ của $S^n$ có $L(f) = 1 + (-1)^n \deg f$ (@def:lef-number, @prop:lef-homotopy-invariance, @eq:lef-sphere).
- Theo công thức vết Hopf, các vết của một ánh xạ xích tế bào cho cùng tổng đan dấu như các vết trên đồng điều. Vậy $L(f)$ tính được từ các ô (@thm:lef-hopf-trace, @alg:lef-number).
- Một xấp xỉ đơn hình $g$ của $f$ thỏa mãn $f(\operatorname{St} v) \subseteq \operatorname{St} g(v)$ với mỗi đỉnh $v$. Nó đồng luân với $f$ và gần với nó, và nó tồn tại sau đủ nhiều phép chia trọng tâm của miền xác định (@def:lef-simplicial-approximation, @lem:lef-approximation-close, @thm:lef-simplicial-approximation).
- Nếu $X$ là một co rút của một phức đơn hình hữu hạn và $L(f) \neq 0$ thì $f$ có một điểm bất động. Các không gian như vậy mà co rút được và các không gian $\mathbb{R}P^{2n}$ và $\mathbb{C}P^{2n}$ có tính chất điểm bất động, và một ánh xạ của $S^n$ với $\deg f \neq (-1)^{n+1}$ có một điểm bất động (@thm:lef-lefschetz, @prop:lef-brouwer, @prop:lef-even-projective, @prop:lef-sphere-degree).
- Một ánh xạ tuyến tính $f_A$ của mặt xuyến $T^n$ có $L(f_A) = \det(I - A)$, và nó có đúng $|\det(I - A)|$ điểm bất động khi số này khác $0$. Ánh xạ con mèo có một điểm bất động, và $f_{A^2}$ có năm (@thm:lef-torus, @prop:lef-cat-map, @alg:lef-torus).
- Một ánh xạ đồng luân với ánh xạ đồng nhất của một không gian có $\chi \neq 0$ có một điểm bất động, và mỗi dòng trên một không gian như vậy có một điểm dừng. Một tác động tự do của một nhóm hữu hạn có $L(g) = 0$ với $g \neq 1$, nên chỉ các nhóm có cấp nhiều nhất $2$ mới tác động tự do được trên $S^{2n}$ (@thm:lef-euler, @cor:lef-flow, @prop:lef-free-action).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L(f)$ | số Lefschetz của một ánh xạ $f \colon X \to X$ | @sec:lef-number |
| $\operatorname{St}$ | sao mở $\operatorname{St} v$ của một đỉnh $v$ | @sec:lef-simplicial-approximation |
| $N(f)$ | số Nielsen của $f$ | @sec:lef-tori |

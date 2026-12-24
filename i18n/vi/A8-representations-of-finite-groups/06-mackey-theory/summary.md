---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/06-mackey-theory/summary.md
source_hash: "1d34b75d"
translator: agent
reviewed_by: ""
---

- Các lớp kép $HgK$ phân hoạch $G$, và $|HgK| = |H|\,|K|/|H \cap gKg^{-1}|$ (@def:mck-double-coset, @prop:mck-double-coset-size).
- Công thức Mackey: $\operatorname{Res}_K\operatorname{Ind}_H\psi = \sum_{s}\operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^s\psi$ trên $K \backslash G / H$, với $K_s = K \cap sHs^{-1}$ (@thm:mck-formula, @cor:mck-intertwining).
- $\operatorname{Ind}\psi$ bất khả quy đúng khi $\psi$ bất khả quy và ${}^s\psi$, $\psi$ rời nhau trên $H_s$ với $s \notin H$. Với $H$ chuẩn tắc, điều kiện là ${}^s\psi \ne \psi$ (@thm:mck-criterion, @prop:mck-normal-criterion).
- Clifford: $\operatorname{Res}_N\chi = e(\theta_1 + \dots + \theta_t)$ với $t = [G : I_G(\theta)]$, và phép cảm sinh từ $I_G(\theta)$ là một song ánh trên các đặc trưng nằm trên $\theta$ (@thm:mck-clifford, @prop:mck-clifford-correspondence, @cor:mck-index-two).
- Với $A \rtimes H$ trong đó $A$ abel, các đặc trưng bất khả quy đến từ các quỹ đạo trên $\hat A$ và các nhóm nhỏ (@thm:mck-little-group, @prop:mck-affine-group).
- $\mathrm{GL}_2$ trên một trường có $q$ phần tử có $q - 1$ đặc trưng với mỗi bậc $1$ và $q$, $(q - 1)(q - 2)/2$ đặc trưng bậc $q + 1$, và $q(q - 1)/2$ đặc trưng cusp bậc $q - 1$ (@thm:mck-principal-series, @thm:mck-gl2-degrees).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H \backslash G / K$ | tập các lớp kép HgK | @sec:mck-opening |
| ${}^s\psi$ | liên hợp của $\psi$ bởi $s$, một hàm lớp trên $sHs^{-1}$ | @sec:mck-formula |
| $K_s$ | giao của $K$ và $sHs^{-1}$ | @sec:mck-formula |
| $I_G(\theta)$ | nhóm quán tính của một đặc trưng $\theta$ của một nhóm con chuẩn tắc | @sec:mck-clifford |
| $\operatorname{Irr}(G \mid \theta)$ | các đặc trưng bất khả quy của $G$ nằm trên $\theta$ | @sec:mck-clifford |
| $\operatorname{Aff}(F)$ | nhóm afin gồm các ánh xạ $x \mapsto ax + b$ của một trường hữu hạn | @sec:mck-little-group |
| $\mathrm{St}$ | đặc trưng Steinberg của GL2 trên một trường hữu hạn | @sec:mck-gl2 |
| $W(\alpha, \beta)$ | đặc trưng chuỗi chính cảm sinh từ $B$ | @sec:mck-gl2 |

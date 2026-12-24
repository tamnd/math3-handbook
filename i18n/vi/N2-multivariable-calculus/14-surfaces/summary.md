---
title: Tóm tắt
source: content/N2-multivariable-calculus/14-surfaces/summary.md
source_hash: "96a4b311"
translator: agent
reviewed_by: ""
---

- Một mặt tham số hóa là một ánh xạ $\mathbf{r}(u, v)$ thuộc lớp $C^1$ từ một miền $D$ của mặt phẳng vào $\mathbb{R}^3$ (@def:parametrized-surface). Đồ thị, mặt cầu, mặt trụ, mặt nón, mặt xuyến và mặt tròn xoay đều có những phép tham số hóa như vậy.
- Vectơ pháp tuyến của một mảnh là $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ (@def:normal-vector). Mảnh là chính quy nếu nó là đơn ánh và có $\mathbf{N} \ne \mathbf{0}$ bên trong $D$ (@def:regular-surface-patch), và khi đó $\mathbf{N}$ trực giao với mặt phẳng tiếp xúc sinh bởi $\mathbf{r}_u$ và $\mathbf{r}_v$. Một đồ thị có $\mathbf{N} = (-f_x, -f_y, 1)$, và mặt cầu bán kính $a$ có $\mathbf{N} = a \sin\varphi \, \mathbf{r}$.
- Diện tích của một mặt là $\iint_D \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA$, tích phân của phần tử diện tích $dS$ (@def:surface-area). Mặt cầu có diện tích $4\pi a^2$, một đồ thị có diện tích $\iint_D \sqrt{1 + f_x^2 + f_y^2} \, dA$, và một mặt xuyến có diện tích $4\pi^2 a R$ (@prop:sphere-area, @prop:graph-surface-area).
- Các khối đa diện nội tiếp không xác định được diện tích: các đèn lồng Schwarz trong một mặt trụ có diện tích tiến đến mỗi số $\ge 2\pi$, hoặc đến $\infty$, vì các mặt của chúng không nhất thiết tiến gần các mặt phẳng tiếp xúc (@prop:schwarz-lantern).
- Tích phân mặt của một hàm là $\iint_S f \, dS = \iint_D f(\mathbf{r}) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA$ (@def:surface-integral-scalar). Nó cho khối lượng, giá trị trung bình và khối tâm của các vỏ mỏng.
- Một định hướng là một cách chọn liên tục một vectơ pháp tuyến đơn vị $\mathbf{n}$ (@def:orientation-surface). Mặt cầu, mặt xuyến và đồ thị là định hướng được, còn dải Möbius thì không (@prop:mobius-not-orientable).
- Thông lượng của $\mathbf{F}$ qua một mặt định hướng là $\iint_S \mathbf{F} \cdot d\mathbf{S} = \iint_D \mathbf{F}(\mathbf{r}) \cdot (\mathbf{r}_u \times \mathbf{r}_v) \, dA = \iint_S \mathbf{F} \cdot \mathbf{n} \, dS$ (@def:flux-integral). Trường nghịch đảo bình phương có thông lượng $4\pi$ ra khỏi mỗi mặt cầu quanh gốc tọa độ.
- Khi đổi tham số bằng $\boldsymbol{\phi}$, pháp tuyến được nhân với $\det D\boldsymbol{\phi}$ (@lem:surf-normal-reparametrization). Vậy diện tích và tích phân mặt không phụ thuộc vào mảnh, và thông lượng chỉ phụ thuộc vào định hướng (@thm:surface-area-reparametrization, @thm:flux-reparametrization).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $dS$ | phần tử diện tích của một mặt, độ dài của $\mathbf{r}_u \times \mathbf{r}_v$ nhân với $du \, dv$ | @sec:surf-area |
| $d\mathbf{S}$ | phần tử diện tích vectơ của một mặt định hướng, $(\mathbf{r}_u \times \mathbf{r}_v) \, du \, dv$, bằng $\mathbf{n} \, dS$ | @sec:surf-flux |

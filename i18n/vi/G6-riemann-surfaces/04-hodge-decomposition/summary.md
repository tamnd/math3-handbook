---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/04-hodge-decomposition/summary.md
source_hash: "da73f24f"
translator: agent
reviewed_by: ""
---

- Một vi phân điều hòa là một $1$-dạng đóng $\omega$ với $\star \omega$ đóng. Ở mức địa phương, nó bằng $du$ với $u$ điều hòa, và nó bằng $\alpha + \bar\beta$ với $\alpha$ và $\beta$ chỉnh hình. Trên một xuyến, các vi phân điều hòa là các dạng $a \, dx + b \, dy$ (@def:hodg-harmonic-differential, @prop:hodg-harmonic-local, @prop:hodg-harmonic-split, @prop:hodg-torus).
- Không gian $L^2(X)$ là bổ sung đầy đủ của các $1$-dạng trơn có giá compact. Trong một không gian tích trong đầy đủ, mỗi không gian con đóng có một phần bù trực giao (@def:hodg-square-integrable, @lem:hodg-embed, @thm:hodg-projection).
- Bổ đề Weyl: một phần tử của $L^2(X)$ trực giao với mọi $df$ và $\star df$ là một vi phân điều hòa trơn. Chứng minh lấy trung bình trên các đĩa nhỏ (@thm:hodg-weyl, @prop:hodg-smooth-parts).
- Trên mọi mặt Riemann, một dạng trơn có chuẩn hữu hạn bằng $h + df + \star dg$ với các phần trực giao với nhau. Trên một mặt compact, mỗi dạng đóng bằng một vi phân điều hòa duy nhất cộng với một dạng khớp, và vi phân này có chuẩn nhỏ nhất trong lớp của nó (@thm:hodg-decomposition, @prop:hodg-closed-split).
- Trên một mặt compact giống $g$, ta có $\dim \mathcal{H}(X) = 2g$ và $\dim \Omega(X) = g$. Một dạng $\eta$ kiểu $(0, 1)$ bằng $\bar\partial f$ khi và chỉ khi $\int_X \eta \wedge \omega = 0$ với mọi $\omega \in \Omega(X)$ (@thm:hodg-dimension, @cor:hodg-dbar, @alg:hodg-discrete-hodge).
- Với mỗi điểm $p$ và $n \ge 1$, có một vi phân loại hai có phần chính $dz/z^{n+1}$ tại $p$ và không có cực điểm nào khác. Với $p \ne q$, có một vi phân loại ba chỉ có các cực điểm đơn tại $p$ và $q$, với thặng dư $1$ và $-1$ (@thm:hodg-singularities, @def:hodg-second-kind, @def:hodg-third-kind).
- Trên một mặt compact giống $g$, các hàm có cực điểm cấp không quá $n_i$ tại $p_i$ tạo thành một không gian có số chiều ít nhất là $\sum n_i + 1 - g$. Vậy có một hàm có cực điểm duy nhất là $p$, với cấp không quá $g + 1$. Các hàm phân hình tách các điểm và cho các bản đồ (@thm:hodg-functions-exist, @prop:hodg-separate).
- Nguyên lý Dirichlet: một hàm điều hòa trên đĩa, trơn đến tận biên, có năng lượng nhỏ nhất trong các hàm trơn có cùng giá trị biên với nó (@prop:hodg-dirichlet-principle, @alg:hodg-relax).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H^1(X; \mathbb{C})$ | các $1$-dạng phức đóng modulo các dạng khớp | @sec:hodg-harmonic |
| $A^1_c(X)$ | các $1$-dạng phức trơn có giá compact | @sec:hodg-l2 |
| $L^2(X)$ | bổ sung đầy đủ của $A^1_c(X)$, các $1$-dạng bình phương khả tích | @sec:hodg-l2 |
| $C^\infty_c(X)$ | các hàm phức trơn có giá compact | @sec:hodg-l2 |
| $E$ | bao đóng của các dạng $df$ với $f \in C^\infty_c(X)$ | @sec:hodg-l2 |
| $E^\star$ | bao đóng của các dạng $\star df$ với $f \in C^\infty_c(X)$ | @sec:hodg-l2 |
| $\mathcal{H}(X)$ | không gian các vi phân điều hòa có chuẩn hữu hạn | @sec:hodg-l2 |
| $\rho_\varepsilon$ | một trọng số xuyên tâm trên đĩa bán kính $\varepsilon$ có tích phân bằng $1$ | @sec:hodg-weyl |
| $E(u)$ | năng lượng Dirichlet của $u$ | @sec:hodg-functions |

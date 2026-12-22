---
title: "Tóm tắt"
source: content/G13-schemes/01-locally-ringed-spaces/summary.md
source_hash: "c4b0231c"
translator: agent
reviewed_by: ""
---

- Một đường thẳng cắt parabol $y = x^2$ theo một vành có số chiều $2$ trên $k$. Một tiếp tuyến cho $k[x]/(x^2)$, ở đó một hàm khác $0$ có thể chỉ có giá trị $0$ (@ex:lrs-parabola, @pit:lrs-values).
- Một bó trên một cơ sở đóng đối với các giao hữu hạn mở rộng thành đúng một bó, có cùng các thớ. Các cấu xạ cũng mở rộng được (@thm:lrs-basis).
- Các bó trên các tập của một phủ mở dán được với nhau khi các đẳng cấu trên các phần giao thỏa mãn điều kiện đối chu trình (@thm:lrs-glue-sheaves). Hai bó đẳng cấu với nhau trên mỗi tập của một phủ không nhất thiết đẳng cấu với nhau (@ex:lrs-twisted).
- Giá của một lát cắt là một tập đóng (@prop:lrs-support).
- Thớ của $f^{-1}\mathcal{G}$ tại $x$ là $\mathcal{G}_{f(x)}$, nên $f^{-1}$ là khớp. Ảnh trực tiếp $f_\ast$ là khớp trái, và nó là khớp đối với phép bao hàm của một tập con đóng (@prop:lrs-exact).
- Một không gian vành địa phương là một không gian với một bó vành mà các thớ đều là vành địa phương. Kéo lùi qua một cấu xạ của một hàm có giá trị $0$ tại $f(x)$ là một hàm có giá trị $0$ tại $x$ (@prop:lrs-vanish).
- Các không gian vành địa phương và các cấu xạ của chúng dán được dọc theo các tập mở (@thm:lrs-glue-spaces, @prop:lrs-glue-morphisms).
- Tập $X_f$ là tập mở lớn nhất mà trên đó $f$ có nghịch đảo (@prop:lrs-invertible).
- Các phần tử lũy đẳng của $\Gamma(X, \mathcal{O}_X)$ ứng với các tập con vừa mở vừa đóng của $X$ (@prop:lrs-idempotents).
- Trên một không gian hữu hạn, các lát cắt trên một tập mở là hạt nhân của một ma trận (@alg:lrs-sections).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $k[\varepsilon]$ | vành $k[x]/(x^2)$, trong đó $\varepsilon$ là lớp của $x$ | @sec:lrs-opening |
| $\Gamma(U, \mathcal{F})$ | các lát cắt của $\mathcal{F}$ trên $U$ | @sec:lrs-basis |
| $s_x$ | mầm của lát cắt $s$ tại $x$ | @sec:lrs-basis |
| $\{s, \eta\}$ | không gian với một điểm đóng $s$ và một điểm mở $\eta$ | @sec:lrs-basis |
| $\varphi_{ij}$ | một đẳng cấu từ mảnh $i$ đến mảnh $j$ | @sec:lrs-gluing |
| $\mathcal{T}$ | dạng xoắn của $\underline{\mathbb{Z}}$ trên một đường tròn | @sec:lrs-gluing |
| $\operatorname{supp} s$ | giá của $s$ | @sec:lrs-gluing |
| $\mathcal{O}_X$, $\mathcal{O}_{X,x}$ | bó cấu trúc, và thớ của nó tại $x$ | @sec:lrs-ringed |
| $f^\flat$, $f^\flat_x$ | phép kéo lùi của một cấu xạ $f$, và ánh xạ của nó trên các thớ | @sec:lrs-ringed |
| $\mathcal{C}_X$ | bó các hàm thực liên tục | @sec:lrs-ringed |
| $\mathfrak{m}_x$, $\kappa(x)$ | iđêan tối đại của $\mathcal{O}_{X,x}$, và trường thặng dư, nơi chứa các giá trị $h(x)$ | @sec:lrs-local |
| $X_f$ | tập mở gồm các điểm $x$ với $f(x) \ne 0$ | @sec:lrs-values |
| $U_x$ | tập mở nhỏ nhất quanh $x$ trong một không gian hữu hạn | @sec:lrs-computing |
| $r_{xy}$ | ma trận của phép thu hẹp từ $U_x$ đến $U_y$ | @sec:lrs-computing |

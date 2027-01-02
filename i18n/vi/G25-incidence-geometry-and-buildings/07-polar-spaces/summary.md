---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/summary.md
source_hash: "eeb65c17"
translator: agent
reviewed_by: ""
---

- Mặt bậc hai $u_1 v_1 = u_2 v_2$ trong $\mathbf{P}^3(F)$ là một lưới gồm $|F| + 1$ hàng và $|F| + 1$ cột, và một điểm không nằm trên một đường thẳng cộng tuyến với đúng một điểm của đường thẳng đó (@ex:shlt-grid).
- Một không gian cực theo tiên đề là một không gian tuyến tính bộ phận có một đường thẳng, trong đó mỗi đường thẳng có ít nhất ba điểm (@def:shlt-polar-space). Một điểm không nằm trên một đường thẳng cộng tuyến với một điểm hoặc với mọi điểm của đường thẳng đó, và không có điểm nào cộng tuyến với mọi điểm. Hạng của không gian cực là độ dài của dãy dài nhất gồm các không gian con kỳ dị (@def:shlt-rank). Với hạng $2$, trường hợp "tất cả" không bao giờ xảy ra (@prop:shlt-rank-two).
- Các không gian con hoàn toàn kỳ dị của một dạng thay phiên hoặc dạng Hermite không suy biến, hoặc của một dạng toàn phương như trong trường hợp (c), tạo thành một không gian cực (@thm:shlt-forms). Hạng của không gian cực này là số chiều lớn nhất $r$ của một không gian con hoàn toàn kỳ dị.
- Mỗi không gian con kỳ dị của một không gian cực theo tiên đề là một không gian xạ ảnh (@thm:shlt-singular).
- Với hạng hữu hạn $n$, một điểm nằm ngoài một không gian con kỳ dị tối đại $M$ nhìn thấy một siêu phẳng của $M$ (@thm:shlt-maximal). Mọi không gian con kỳ dị tối đại có số chiều $n - 1$, và có hai không gian con kỳ dị tối đại rời nhau. Phần dư của một điểm là một không gian cực có hạng $n - 1$ (@prop:shlt-residue).
- Một dạng trên $\mathbb{F}_q$ tách thành $r$ mặt phẳng hyperbolic và một không gian không có vectơ kỳ dị nào (@lem:shlt-split). Với $e = d + c$, có $(q^n - 1)(q^{n + e - 1} + 1)/(q - 1)$ điểm kỳ dị và $\prod_{i = 0}^{n - 1} (q^{i + e} + 1)$ không gian con hoàn toàn kỳ dị tối đại (@thm:shlt-counts).
- Các không gian con hoàn toàn kỳ dị tối đại của $x_1 y_1 + \dots + x_n y_n$ chia thành hai họ, và mỗi không gian con có số chiều $n - 1$ nằm trong một phần tử của mỗi họ (@thm:shlt-two-families).
- Tương ứng Klein $\kappa(\langle u, v \rangle) = \langle u \wedge v \rangle$ biến các đường thẳng của $\mathbf{P}^3(F)$ lên các điểm của mặt bậc hai Klein. Hai đường thẳng cắt nhau khi và chỉ khi ảnh của hai đường thẳng đó cộng tuyến, và hai họ mặt phẳng là các hình sao và các tập đường thẳng của một mặt phẳng (@thm:shlt-klein). Trên một vành chia, các đường thẳng của $\mathbf{P}^3(D)$ vẫn tạo thành một không gian cực có hạng $3$ (@prop:shlt-line-space).
- Tits chứng minh rằng một không gian cực có hạng ít nhất $4$ đến từ một dạng hoặc một dạng giả toàn phương (@thm:shlt-tits, chỉ phát biểu, không chứng minh). Với hạng $3$, có thêm hai loại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x \sim y$ | $x$ và $y$ cộng tuyến | @sec:shlt-axioms |
| $x^\perp$, $X^\perp$ | các điểm cộng tuyến với $x$, với mỗi điểm của $X$ | @sec:shlt-axioms |
| $\langle X \rangle$ | không gian con nhỏ nhất chứa $X$ | @sec:shlt-axioms |
| $n$ | hạng của một không gian cực | @sec:shlt-axioms |
| $B$ | một dạng thay phiên hoặc dạng Hermite, hoặc dạng song tuyến tính của $Q$ | @sec:shlt-forms |
| $Q$ | một dạng toàn phương | @sec:shlt-forms |
| $\sigma$ | tự đẳng cấu của trường của một dạng Hermite | @sec:shlt-forms |
| $r$ | số chiều lớn nhất của một không gian con hoàn toàn kỳ dị | @sec:shlt-forms |
| $p \perp L$ | $p$ cộng tuyến với mọi điểm của $L$ | @sec:shlt-singular |
| $e$ | số $d + c$ của một họ dạng | @sec:shlt-counts |
| $P_n$, $M_n$ | số điểm và số không gian con tối đại với hạng $n$ | @sec:shlt-counts |
| $\mathcal{M}$ | các không gian con hoàn toàn kỳ dị có số chiều $n$ | @sec:shlt-klein |
| $c(U, U')$ | $n - \dim(U \cap U')$ | @sec:shlt-klein |
| $\kappa$ | tương ứng Klein | @sec:shlt-klein |
| $e_{ij}$ | vectơ cơ sở $e_i \wedge e_j$ của $\Lambda^2 E$ | @sec:shlt-klein |
| $[p, W]$ | các đường thẳng đi qua $p$ trong mặt phẳng $W$ | @sec:shlt-klein |
| $K_0$ | tập các phần tử $x + \sigma(x)$ | @sec:shlt-classification |

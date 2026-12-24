---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/09-polynomial-method/summary.md
source_hash: "4d27e61f"
translator: agent
reviewed_by: ""
---

- Tập mũ là một tập trong $\mathbb{F}_3^n$ không chứa đường thẳng nào. Các giá trị lớn nhất $c(n)$ với $n \le 6$ là $2, 4, 9, 20, 45, 112$. Ta đã chứng minh bốn giá trị đầu (@prop:capm-small-caps, @prop:capm-twenty, @exr:capm-dimension-four).
- Một đa thức có hệ số khác 0 tại một đơn thức bậc cao nhất thì không thể bằng 0 trên toàn bộ một lưới có các cạnh lớn hơn các số mũ (@thm:capm-nullstellensatz). Hệ số này là một tổng có trọng số của các giá trị trên lưới.
- Nếu các siêu phẳng trong $\mathbb{R}^n$ phủ mọi đỉnh của hình lập phương trừ đúng một đỉnh, thì có ít nhất $n$ siêu phẳng (@thm:capm-cube-cover).
- Các đa thức trên $\mathbb{F}_p$ không có số hạng tự do, với tổng các bậc nhỏ hơn số biến, có một nghiệm chung khác 0 (@thm:capm-chevalley). Vậy một đồ thị có bậc trung bình lớn hơn 4 và bậc lớn nhất không vượt quá 5 có một đồ thị con chính quy bậc 3 (@thm:capm-regular-subgraph).
- Hạng lát của một hàm khác 0 đúng trên đường chéo của $A \times A \times A$ là $\lvert A \rvert$ (@lem:capm-diagonal). Một đa thức bậc thấp là tổng của ít lát (@lem:capm-low-degree).
- Vậy $\lvert A \rvert \le 3M(n) \le 3 \cdot 2.7552^n$ với mỗi tập mũ $A \subseteq \mathbb{F}_3^n$ (@thm:capm-ellenberg-gijswijt).
- Một họ các tập con của $[n]$ không có hoa hướng dương ba cánh có không quá $3(n+1) \big( \frac{3}{2^{2/3}} \big)^n$ thành viên (@thm:capm-naslund-sawin). Cơ số là $1.8898\ldots$
- Tích của các tập mũ là tập mũ (@prop:capm-product). Vậy các tốc độ $c(n)^{1/n}$ có một giới hạn $\gamma$ với $c(n) \le \gamma^n \le 2.7552^n$ (@cor:capm-limit). Một hợp của các tích cho $\gamma \ge 2.2099$ (@ex:capm-dimension-150). Cận dưới tốt nhất đã được công bố là $2.2202$.
- Cùng cận trên đó đúng cho các danh sách có ba màu (@prop:capm-three-colors), và với các danh sách ấy thì cơ số $2.7551\ldots$ là đúng (@rem:capm-sharp). Vậy một cận tốt hơn cho các tập mũ cần một ý tưởng mới.
- Một phép tìm kiếm nhờ tính đối xứng tìm được các tập mũ lớn nhất với số chiều từ 1 đến 3 (@alg:capm-search).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c(n)$ | số điểm lớn nhất của một tập mũ trong $\mathbb{F}_3^n$ | @sec:capm-opening |
| $w_S(a)$ | trọng số của điểm $a$ của tập hữu hạn $S$ | @sec:capm-nullstellensatz |
| $F^A$ | không gian vectơ gồm mọi hàm từ $A$ đến $F$ | @sec:capm-slice-rank |
| $T(x, y, z)$ | đa thức nhận ra các đường thẳng, hoặc các hoa hướng dương | @sec:capm-cap-sets |
| $\lvert \alpha \rvert$ | tổng của các số mũ $\alpha_1, \dots, \alpha_n$ | @sec:capm-cap-sets |
| $M(n)$ | số đơn thức có các số mũ không vượt quá 2 và bậc không vượt quá $\frac{2n}{3}$ | @sec:capm-cap-sets |
| $\gamma$ | giới hạn của các tốc độ $c(n)^{1/n}$ | @sec:capm-constructions |
| $\mathcal{B}$ | mười bộ ba trong $[6]$ cho tập mũ có 112 điểm | @sec:capm-constructions |
| $\theta$ | giá trị nhỏ nhất $2.75510\ldots$ của $u^{-2/3}(1 + u + u^2)$ | @sec:capm-limits |

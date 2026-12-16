---
title: "Đồ thị và ma trận"
source: content/D3-graph-theory/10-graphs-and-matrices/index.md
source_hash: "c4e796eb"
translator: agent
reviewed_by: ""
---

Đồ thị đầy đủ $K_4$ có bao nhiêu cây khung? @fig:gmx-opening liệt kê chúng: có 16 cây. Với một đồ thị hai mươi đỉnh, không thể liệt kê như vậy, nhưng một định thức cỡ 19 cho ngay con số đó. G. Kirchhoff tìm ra điều này năm 1847, khi ông giải các phương trình của một mạng điện [@kirchhoff1847].

::: figure fig:gmx-opening {fig=d3-gmx-opening width=0.7}
16 cây khung của $K_4$. Mỗi hình vuông nhỏ cho thấy bốn đỉnh của $K_4$, ba cạnh của một cây có màu và ba cạnh còn lại màu xám nhạt. Bốn cây là hình sao. Trong mười hai đường đi, bốn đường đi dọc theo ba cạnh của hình vuông, bốn đường dùng một đường chéo và bốn đường dùng cả hai đường chéo.
:::

A1 đã dùng các ma trận của một đồ thị để đếm hành trình và tìm các thành phần liên thông. Chương này dùng chúng theo hai cách. Thứ nhất, các định thức đếm cây khung và chu trình Euler, và chúng phát hiện cặp ghép hoàn hảo. Thứ hai, các trị riêng chặn sắc số, số độc lập, đường kính và độ liên thông.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm phổ của các đồ thị quen thuộc;
- chứng minh định lý ma trận-cây bằng công thức Cauchy-Binet, và đếm cây khung bằng một định thức hoặc bằng các trị riêng;
- đếm các cây có hướng về gốc của một đồ thị có hướng, và các chu trình Euler của nó bằng định lý BEST;
- kiểm tra một đồ thị có cặp ghép hoàn hảo hay không bằng một ma trận Tutte ngẫu nhiên, và chặn sai số bằng bổ đề Schwartz-Zippel;
- chặn trị riêng lớn nhất, nhận ra đồ thị hai phía qua phổ của chúng, và dùng tính đan xen;
- chặn sắc số và số độc lập bằng các trị riêng, và chặn độ liên thông bằng độ liên thông đại số.

## Kiến thức cần có

Từ A1 bạn cần [[determinant|định thức]] (@thm:det-formula), [[minor|định thức con]] và [[cofactor|phần bù đại số]] (@prop:adjugate), đa thức đặc trưng (@prop:eig-charpoly-coefficients), [[eigenvalue|trị riêng]] của [[symmetric-matrix|ma trận đối xứng]] (@thm:spectral-real) và [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh). Bạn cũng cần [[adjacency-matrix|ma trận kề]] cùng với hành trình (@thm:walks). Bạn cần [[incidence-matrix|ma trận liên thuộc]] và [[graph-laplacian|ma trận Laplace]] (@prop:lap-incidence, @prop:laplacian-form, @thm:laplacian-components). Từ D1 bạn cần [[spanning-tree|cây khung]] (@thm:tree-characterizations), đồ thị hai phía (@thm:bipartite-odd-cycle) và [[finite-probability-space|không gian xác suất hữu hạn]]. Từ tập này bạn cần độ liên thông $\kappa(G)$ (@def:kcon-connectivity), cận của Szekeres và Wilf (@thm:vcol-szekeres-wilf), và đồ thị de Bruijn (@def:dig-de-bruijn-graph).

Trong chương này một đồ thị $G$ có các đỉnh $1, \dots, n$ và $m$ cạnh, và nó không có khuyên và không có cạnh bội trừ khi ta nói khác. Ta viết các trị riêng của ma trận kề $A$ của nó là $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$, và các trị riêng của ma trận Laplace $L$ của nó là $\mu_1 \le \mu_2 \le \dots \le \mu_n$. A1 viết $\lambda$ cho cả hai; ở đây hai chữ cái giữ chúng tách biệt.

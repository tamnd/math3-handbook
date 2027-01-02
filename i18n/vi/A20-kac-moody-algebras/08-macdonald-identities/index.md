---
title: "Các đồng nhất thức Macdonald và tích ba Jacobi"
source: content/A20-kac-moody-algebras/08-macdonald-identities/index.md
source_hash: "ee1d039e"
translator: agent
reviewed_by: ""
---

Tích Euler $(1 - q)(1 - q^2)(1 - q^3)\cdots$ gần như không có số hạng nào, và lập phương của nó còn có ít số hạng hơn nữa. Năm 1972 Macdonald tìm ra các đồng nhất thức loại này cho mọi hệ nghiệm afin, và sau đó Kac xem chúng là các đồng nhất thức mẫu thức của các đại số afin. Chương này đọc đồng nhất thức mẫu thức của Chương 7 cho các ma trận afin. Với $\widehat{\mathfrak{sl}}_2$, nó cho tích ba Jacobi, và từ tích ba Jacobi ta có các đồng nhất thức của Euler, Jacobi và Gauss. Với một đại số kiểu $X_\ell^{(1)}$, nó cho đồng nhất thức Macdonald, một công thức cho lũy thừa $\varphi(q)^{\dim \dot{\mathfrak{g}}}$, và công thức lạ của Freudenthal và de Vries.

::: figure fig:macd-opening {fig=a20-macd-opening width=0.9}
Các hệ số của $q^n$ với $n \le 30$. (a) $\varphi(q) = \prod_{n \ge 1}(1 - q^n)$. Chỉ có $9$ hệ số khác $0$, và chúng bằng $\pm 1$. (b) $\varphi(q)^3$. Chỉ có $8$ hệ số khác $0$; chúng là $1, -3, 5, -7, 9, -11, 13, -15$ tại $n = 0, 1, 3, 6, 10, 15, 21, 28$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- khai triển tích Euler và lập phương của nó bằng tay, và nói được vì sao các dấu triệt tiêu nhau;
- chứng minh tích ba Jacobi như là đồng nhất thức mẫu thức của $\widehat{\mathfrak{sl}}_2$, với nhóm Weyl, các dấu và các số mũ của nó;
- suy ra các đồng nhất thức của Euler, Jacobi và Gauss bằng các phép thế, và chứng minh rằng mỗi phép thế là hợp lệ;
- chứng minh đồng nhất thức Macdonald cho một đại số afin kiểu $X_\ell^{(1)}$ từ các phép tịnh tiến $t_\beta$;
- tính $\varphi(q)^{\dim \dot{\mathfrak{g}}}$ từ công thức số chiều Weyl, chẳng hạn $\varphi(q)^8$ từ $\mathfrak{sl}_3$;
- chứng minh công thức lạ $|\dot\rho|^2 = h^\vee \dim \dot{\mathfrak{g}}/12$ bằng toán tử Laplace;
- rút ra tích năm từ $A_2^{(2)}$, và các vế tích của các đẳng thức Rogers-Ramanujan từ các đặc trưng ở mức $3$.

## Kiến thức cần có

Từ Chương 7 bạn cần đồng nhất thức mẫu thức (@thm:wkch-denominator), dấu $\varepsilon(w) = \det w$ (@lem:wkch-sign) và sự chuyên biệt hóa chính (@prop:wkch-principal). Từ Chương 4 bạn cần @lem:rirt-chamber, các phép tịnh tiến $t_\beta$ (@lem:rirt-translations) và nhóm Weyl afin (@thm:rirt-affine-weyl). Từ Chương 5 bạn cần các nghiệm của $X_\ell^{(1)}$ (@prop:afla-roots), vectơ Weyl $\rho = \dot\rho + h^\vee\Lambda_0$ (@prop:afla-weights) và đại số $A_2^{(2)}$ (@prop:afla-a22). Từ Chương 3 bạn cần vectơ Weyl (@def:ivbf-weyl-vector, @eq:ivbf-rho). Từ A9 bạn cần [[weyl-character-formula|công thức đặc trưng]] Weyl (@thm:wchf-character-formula), [[weyl-denominator|đồng nhất thức mẫu thức]] (@prop:wchf-denominator), [[weyl-dimension-formula|công thức số chiều]] (@thm:wchf-dimension) và giá trị của phần tử Casimir (@prop:wchf-casimir-value). Bạn cũng cần các chuỗi lũy thừa hình thức theo một biến và theo hai biến.

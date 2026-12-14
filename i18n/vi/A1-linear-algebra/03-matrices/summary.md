---
title: Tóm tắt
source: content/A1-linear-algebra/03-matrices/summary.md
source_hash: "73d3a9aa"
translator: agent
reviewed_by: ""
---

- Một ma trận $A$ cỡ $m \times n$ là một bảng số, và nó tác động lên $\mathbb{R}^n$. Vectơ $A\mathbf{x}$ là tổ hợp của các cột của $A$ với hệ số là các thành phần của $\mathbf{x}$. Các cột là ảnh của $\mathbf{e}_1, \dots, \mathbf{e}_n$, nên chúng xác định ánh xạ.
- Phép quay, phép đối xứng, phép trượt, phép kéo giãn và phép chiếu của mặt phẳng đều là ma trận. Mỗi phép giữ cho các đường lưới thẳng, song song và cách đều nhau.
- Tích $AB$ là ma trận của “trước $B$, sau $A$” (@thm:product-composition). Các cột của nó là $A\mathbf{b}_j$, và nó cũng có thể được tính theo phần tử, theo hàng, hoặc như một tổng các tích cột nhân hàng. Nói chung $AB \neq BA$.
- Ma trận vuông $A$ khả nghịch khi có một $B$ sao cho $AB = BA = I$. Với ma trận vuông, chỉ cần một trong hai đẳng thức (@thm:one-sided-inverse). Nghịch đảo của một tích là $(AB)^{-1} = B^{-1}A^{-1}$, theo thứ tự ngược lại.
- Mỗi phép biến đổi hàng là phép nhân bên trái với một ma trận sơ cấp. Một ma trận vuông khả nghịch khi và chỉ khi nó là tích của các ma trận sơ cấp, khi và chỉ khi dạng bậc thang rút gọn của nó là $I$, và phép khử Gauss-Jordan trên $[\,A \;\, I\,]$ tìm ra nghịch đảo.
- Phép chuyển vị biến hàng thành cột, và $(AB)^{\mathsf T} = B^{\mathsf T}A^{\mathsf T}$. Ma trận $A^{\mathsf T}A$ đối xứng với mọi $A$.
- Có thể cắt ma trận thành các khối và nhân theo từng khối, khi các nhát cắt khớp nhau. Phép nhân theo ô tận dụng tốt bộ nhớ của máy tính.
- Nếu phép khử không cần đổi chỗ hàng thì $A = LU$, với các hệ số nhân nằm trong $L$ và kết quả của phép khử nằm trong $U$. Khi có đổi chỗ hàng, $PA = LU$. Một lần phân tích giải được nhiều hệ, mỗi hệ bằng hai lần giải hệ tam giác.
- Với ma trận kề $A$ của một đồ thị, phần tử $(i, j)$ của $A^k$ đếm số đường đi độ dài $k$ từ $i$ tới $j$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $AB$ | tích ma trận, trước $B$ rồi đến $A$ | @sec:product |
| $I_n$ | ma trận đơn vị cỡ $n \times n$ | @sec:product |
| $I$ | ma trận đơn vị, khi cỡ của nó đã rõ | @sec:product |
| $A^{-1}$ | nghịch đảo của $A$ | @sec:inverses |
| $P_{ij}$ | ma trận sơ cấp đổi chỗ hàng $i$ và hàng $j$ | @sec:elementary-matrices |
| $D_i(c)$ | ma trận sơ cấp nhân hàng $i$ với $c \neq 0$ | @sec:elementary-matrices |
| $E_{ij}(c)$ | ma trận sơ cấp của $R_i \to R_i + cR_j$ | @sec:elementary-matrices |
| $A^{\mathsf T}$ | ma trận chuyển vị của $A$ | @sec:transpose |

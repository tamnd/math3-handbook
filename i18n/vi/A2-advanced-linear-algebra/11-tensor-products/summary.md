---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/11-tensor-products/summary.md
source_hash: "ce65db67"
translator: agent
reviewed_by: ""
---

- Một ánh xạ song tuyến tính tuyến tính theo từng đối số khi đối số kia được cố định (@def:tp-bilinear). Nó được xác định bởi các giá trị của nó trên các cặp vectơ cơ sở, và các giá trị này có thể chọn tùy ý (@prop:tp-bilinear-basis).
- Tích tensor $V \otimes W$ cùng với ánh xạ song tuyến tính $(v, w) \mapsto v \otimes w$ biến mỗi ánh xạ song tuyến tính trên $V \times W$ thành đúng một ánh xạ tuyến tính trên $V \otimes W$ (@def:tp-tensor-product). Nó tồn tại, dưới dạng một thương của một không gian tự do, và duy nhất sai khác một đẳng cấu duy nhất (@thm:tp-universal).
- Các tensor thuần $v \otimes w$ sinh ra $V \otimes W$ (@prop:tp-sum-of-pure), nhưng phần lớn các tensor không thuần (@pit:tp-not-pure).
- Nếu $e_i$ và $f_j$ là các cơ sở thì các $e_i \otimes f_j$ lập thành một cơ sở, và $\dim(V \otimes W) = \dim V \dim W$ (@thm:tp-basis). Một tensor trong $F^m \otimes F^n$ là một ma trận $m \times n$, và hạng tensor của nó là hạng của ma trận đó (@def:tp-tensor-rank, @prop:tp-rank-matrix).
- Tích tensor giao hoán, kết hợp, có $F$ là đơn vị và phân phối đối với tổng trực tiếp, sai khác các đẳng cấu tự nhiên (@thm:tp-isomorphisms).
- Với ba thừa số, hạng khó tính, phụ thuộc vào trường, và có thể nhảy khi qua giới hạn (@eq:tp-w-tensor).
- Ma trận của $S \otimes T$ (@prop:tp-map-product) là tích Kronecker $A \otimes B$ (@def:tp-kronecker, @thm:tp-kronecker-matrix). Các tích, nghịch đảo, vết, trị riêng và định thức của nó đến từ các thừa số (@prop:tp-kronecker-rules, @prop:tp-kronecker-eigen, @prop:tp-kronecker-det).
- Đẳng thức vec $\operatorname{vec}(AXB) = (B^{\mathsf T} \otimes A)\operatorname{vec} X$ biến các phương trình ma trận thành các hệ tuyến tính (@prop:tp-vec), và cho một cách nhân nhanh với một ma trận Kronecker (@alg:tp-vec-trick). Phương trình Sylvester $AX + XB = C$ có đúng một nghiệm khi $A$ và $-B$ không có trị riêng chung (@cor:tp-sylvester).
- Trong trường hợp hữu hạn chiều, $V^{*} \otimes W \cong \operatorname{Hom}(V, W)$ qua $\alpha \otimes w \mapsto (v \mapsto \alpha(v) w)$ (@thm:tp-hom). Hạng của tensor là hạng của ánh xạ.
- Phép co $\alpha \otimes v \mapsto \alpha(v)$ cho vết mà không cần cơ sở (@def:tp-contraction, @prop:tp-trace-contraction), và phép hợp thành các ánh xạ cũng là một phép co.
- Phức hóa $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$ là một không gian phức có cùng số chiều với $V$, và $T_{\mathbb{C}} = \mathrm{id} \otimes T$ có cùng ma trận với $T$ (@def:tp-complexification, @prop:tp-complex-basis). Một vectơ riêng $x + iy$ ứng với một trị riêng không thực $a + ib$ cho một mặt phẳng thực mà trên đó $T$ tác động bởi $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$ (@prop:tp-real-plane).
- Một ánh xạ song tuyến tính là một tensor trong $U^{*} \otimes V^{*} \otimes W$, và hạng của nó là số nhỏ nhất các tích mà một thuật toán song tuyến tính cần (@eq:tp-bilinear-algorithm). Bảy tích của Strassen cho thấy tensor $\langle 2, 2, 2 \rangle$ của phép nhân ma trận $2 \times 2$ có hạng không quá 7 (@prop:tp-strassen); Winograd đã chứng minh nó đúng bằng 7.
- Áp dụng cho các khối, đẳng thức Strassen nhân các ma trận $n \times n$ bằng $O(n^{\log_2 7})$ phép tính (@alg:tp-strassen). Mọi cận cho hạng của $\langle m, m, m \rangle$ đều chặn số mũ $\omega$ (@def:tp-omega, @thm:tp-rank-omega). Các cận tốt nhất trong @fig:tp-omega-bounds là $2 \le \omega < 2.3714$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V \otimes W$ | tích tensor của các không gian vectơ $V$ và $W$ | @sec:tp-construction |
| $v \otimes w$ | tensor thuần của $v \in V$ và $w \in W$ | @sec:tp-construction |
| $x^{\otimes 3}$ | tensor $x \otimes x \otimes x$ | @sec:tp-bases |
| $S \otimes T$ | tích tensor của hai ánh xạ tuyến tính | @sec:tp-kronecker |
| $A \otimes B$ | tích Kronecker của hai ma trận, với các khối $a_{ij} B$ | @sec:tp-kronecker |
| $\operatorname{vec} X$ | các cột của ma trận $X$ xếp chồng thành một cột | @sec:tp-kronecker |
| $V \otimes_{\mathbb{R}} W$ | tích tensor trên $\mathbb{R}$, khi cần nêu tên trường | @sec:tp-extension |
| $V_{\mathbb{C}}$, $T_{\mathbb{C}}$ | phức hóa của một không gian thực và của một ánh xạ tuyến tính thực | @sec:tp-extension |
| $x + iy$ | phần tử $1 \otimes x + i \otimes y$ của $V_{\mathbb{C}}$ | @sec:tp-extension |
| $\langle m, n, p \rangle$ | tensor của tích một ma trận $m \times n$ với một ma trận $n \times p$ | @sec:tp-rank |
| $M_1, \dots, M_7$ | bảy tích của Strassen | @sec:tp-rank |
| $\omega$ | số mũ của phép nhân ma trận | @sec:tp-rank |

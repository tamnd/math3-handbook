---
title: "Tóm tắt"
source: content/A10-homological-algebra/05-ext-tor/summary.md
source_hash: "d35ef69a"
translator: agent
reviewed_by: ""
---

- $\operatorname{Tor}_i^R(M, N)$ và $\operatorname{Ext}_R^i(M, N)$ là các hàm tử dẫn xuất của $\otimes$ và $\operatorname{Hom}$. Ta có thể lấy giải thức của biến nào cũng được (@thm:exto-tor-balance, @thm:exto-ext-balance).
- $N$ phẳng đúng khi $\operatorname{Tor}_1^R(R/I, N) = 0$ với mọi iđêan phải hữu hạn sinh $I$ (@thm:exto-flat). $\operatorname{pd} M \leq n$ đúng khi $\operatorname{Ext}_R^{n+1}(M, -) = 0$ (@prop:exto-dimension).
- $\operatorname{Ext}^1(A, B)$ là nhóm các lớp mở rộng của $A$ bởi $B$ với tổng Baer (@thm:exto-extensions, @thm:exto-baer-sum). $\operatorname{Ext}^n(A, B)$ gồm các lớp của các dãy khớp có $n$ số hạng ở trong (@thm:exto-yoneda), và tích là dãy ghép (@prop:exto-yoneda-product).
- Phức Koszul của một dãy chính quy là một giải thức (@thm:exto-koszul-regular). Trên $S = k[x_1, \dots, x_n]$ nó tính $\operatorname{Tor}_i^S(k, M)$, và nhóm này là $0$ với $i > n$ (@cor:exto-koszul-tor).
- Các môđun cyclic quyết định chiều toàn cục (@thm:exto-cyclic-test), và $\operatorname{gl.dim} R[x] = \operatorname{gl.dim} R + 1$ (@thm:exto-polynomial-ring).
- Mỗi môđun hữu hạn sinh trên $k[x_1, \dots, x_n]$ có một giải thức tự do hữu hạn sinh có độ dài không quá $n$ (@thm:exto-hilbert). Giải thức phân bậc tối tiểu có $\beta_{ij} = \dim_k \operatorname{Tor}_i^S(k, M)_j$ (@prop:exto-minimal-graded).
- Trên một miền iđêan chính, $H(C \otimes D)$ và $H(C \otimes M)$ được cho bởi $\otimes$ và $\operatorname{Tor}_1$, và $H(\operatorname{Hom}(C, M))$ bởi $\operatorname{Hom}$ và $\operatorname{Ext}^1$. Các dãy là tự nhiên, còn các phép chẻ của chúng thì không (@thm:exto-kunneth, @thm:exto-universal-coefficients).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Tor}_i^R(M, N)$ | các hàm tử dẫn xuất trái của tích tensor | @sec:exto-tor |
| $\operatorname{Ext}^i_R(M, N)$ | các hàm tử dẫn xuất phải của Hom | @sec:exto-ext |
| $\varepsilon_n$ | dấu $(-1)^{n(n+1)/2}$ | @sec:exto-ext |
| $c(\xi)$ | lớp của một mở rộng | @sec:exto-extensions |
| $K(x_1, \dots, x_n)$ | phức Koszul của một dãy | @sec:exto-koszul |
| $H_i(x_1, \dots, x_n; M)$ | đồng điều Koszul với hệ số trong $M$ | @sec:exto-koszul |
| $\operatorname{gl.dim} R$ | chiều toàn cục của một vành | @sec:exto-global |
| $S(-a)$ | môđun phân bậc tự do với một phần tử sinh ở bậc $a$ | @sec:exto-hilbert |
| $\beta_{ij}$ | các số Betti phân bậc của một môđun | @sec:exto-hilbert |

---
title: "Các nhóm không abel"
source: content/N8-fourier-analysis/09-finite-abelian-groups/08-fagr-link-a8.md
source_hash: "4a2a2527"
translator: agent
reviewed_by: ""
---

Bạn đọc của A8 biết một biến đổi Fourier cho mỗi nhóm hữu hạn.

## Các ma trận cỡ một {#sec:fagr-a8-link link=A8}

Cho $G$ là một nhóm hữu hạn, không nhất thiết abel, được viết như một tích. Một đặc trưng của $G$ với các giá trị có môđun $1$ chỉ thấy một phần của một nhóm như vậy: $\chi(xy) = \chi(yx)$, nên $\chi$ không phân biệt được $xy$ với $yx$. A8 thay các số $\chi(x)$ bằng các ma trận. Biến đổi Fourier của nó (@def:msk-fourier) là
$$ \hat f(\rho) = \sum_{x \in G} f(x) \rho(x) $$
với mỗi biểu diễn bất khả quy $\rho$ của $G$, và $f$ được khôi phục bằng @thm:chor-fourier-inversion dưới dạng một tổng các vết, với cỡ $d_\rho$ của các ma trận làm một thừa số. Chứng minh ở đó dùng các hệ thức trực giao @thm:chor-orthogonality. Với các đặc trưng cỡ một, chúng là @thm:fagr-orthogonality của ta.

Cho $G$ là abel. Khi đó mọi biểu diễn bất khả quy có $d_\rho = 1$, và chúng là các đặc trưng $\rho \in \hat G$. Biến đổi của A8 không có liên hợp và không có thừa số $\frac{1}{|G|}$, nên
$$ \hat f(\rho) \text{ trong A8} \; = \; |G| \, \hat f(\overline{\rho}) \text{ trong Mục 9.3.} $$ {#eq:fagr-a8}
Công thức nghịch đảo của A8 trở thành $f(x) = \frac{1}{|G|} \sum_\rho \rho(x^{-1}) \sum_y f(y) \rho(y)$. Với $\chi = \overline{\rho}$ ta có $\rho(x^{-1}) = \chi(x)$, và theo @eq:fagr-a8 đây là @eq:fagr-inversion. Công thức thứ hai của nó là đẳng thức Plancherel theo cùng cách đó. Số các đặc trưng ở đây là $|G|$ vì $\sum_\rho d_\rho^2 = |G|$ và mỗi $d_\rho$ bằng $1$.

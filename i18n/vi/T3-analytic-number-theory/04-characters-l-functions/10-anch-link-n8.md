---
title: "Liên kết: Đặc trưng của các nhóm abel hữu hạn"
source: content/T3-analytic-number-theory/04-characters-l-functions/10-anch-link-n8.md
source_hash: "0e731864"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của N8, Giải tích Fourier. Các chương sau không cần mục này.

## Đặc trưng của các nhóm abel hữu hạn {#sec:anch-n8-link link=N8}

Chương 9 của N8 định nghĩa một đặc trưng của một nhóm abel hữu hạn $G$ là một hàm $\chi \colon G \to \mathbb{C}$ với $|\chi| = 1$, biến phép toán của $G$ thành phép nhân (@def:fagr-character). Với $G = (\mathbb{Z}/q\mathbb{Z})^\times$, mở rộng bằng giá trị $0$, đó là các hàm của @def:anch-character (@def:fagr-dirichlet-character).

| Ở đây | Trong N8 |
|---|---|
| $\varphi(q)$ đặc trưng modulo $q$ (@thm:anch-count) | $\hat G$ có số phần tử bằng $G$ (@thm:fagr-dual-size) |
| các tích với các môđun nguyên tố cùng nhau | các đặc trưng của $G \times H$ (@prop:fagr-product) |
| hệ thức @eq:anch-orthogonality-n | @thm:fagr-orthogonality |
| một lớp dưới dạng một trung bình (@eq:anch-class-sum) | @prop:fagr-progression |

Các sóng $n \mapsto e(\frac{an}{q})$ là các đặc trưng của nhóm cộng $\mathbb{Z}/q\mathbb{Z}$ (@prop:fagr-cyclic-characters). Theo ký hiệu của @def:fagr-fourier cho nhóm này, biến đổi Fourier của một đặc trưng nguyên thủy $\chi$ tại sóng có số hiệu $a$ là
$$ \hat\chi(a) = \frac1q \sum_{n \bmod q} \chi(n) \, e\Big( \frac{-an}{q} \Big) = \frac{\chi(-1) \, g(\chi)}{q} \, \overline{\chi(a)} , $$
theo @eq:anch-gauss-shift. Công thức nghịch đảo @thm:fagr-inversion là @eq:anch-chi-expansion. Đẳng thức Plancherel (@thm:fagr-plancherel) có dạng $\frac{\varphi(q)}{q} = \varphi(q) \frac{|g(\chi)|^2}{q^2}$, và đây chính là $|g(\chi)| = \sqrt q$.

Theo các chỉ số trong @eq:anch-index-form, các tổng $\sum_a c_a \chi(a)$ với mọi $\chi$ là các biến đổi Fourier trên một tích của các nhóm cyclic. Vì thế ý tưởng của biến đổi Fourier nhanh (@thm:fagr-fft) cho phép tính tất cả các tổng này cùng một lúc.

N8 chứng minh định lý Dirichlet, chỉ còn thiếu một điểm: $L(1, \chi) \neq 0$ với $\chi \neq \chi_0$. Chương 5 của cuốn sách này chứng minh điều đó.

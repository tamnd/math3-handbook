---
title: "Các dạng đóng từ độ cong"
source: content/G8-riemannian-geometry/02-levi-civita-connection/10-lcc-link-g11.md
source_hash: "ee1158ab"
translator: agent
reviewed_by: ""
---

Mục này nhìn trước về các lớp đặc trưng. Không mục nào về sau của sách dùng đến nó.

## Các đa thức theo độ cong {#sec:lcc-g11-link}

Theo @prop:lcc-bianchi, dạng $\frac{i}{2\pi} \operatorname{tr} \Omega$ đóng với mỗi phân thớ phức $E$, và lớp của nó không phụ thuộc vào liên thông. Trên phân thớ tự nhiên trên $\mathbb{C}P^1$, tích phân của nó là $-1$, theo @eq:lcc-tautological-integral. Với mỗi phân thớ phức trên một mặt đóng có định hướng, tích phân này là một số nguyên, như G11 chứng minh. Lớp này là lớp Chern thứ nhất của $E$.

Vết là một ví dụ về một đa thức $f$ trên các ma trận với $f(a^{-1} B a) = f(B)$. Các ví dụ khác là $\operatorname{tr}(B^k)$ và các hệ số của $\det(1 + tB)$. Vì các $2$-dạng giao hoán với nhau, $f(\Omega)$ có nghĩa. Theo đồng nhất thức Bianchi, nó đóng:
$$ d \operatorname{tr}(\Omega^k) = k \operatorname{tr}(d\Omega \wedge \Omega^{k - 1}) = k \operatorname{tr}\big( (\Omega \wedge \omega - \omega \wedge \Omega) \wedge \Omega^{k - 1} \big) = 0 . $$
Chern và Weil đã tìm ra ánh xạ đưa $f$ đến lớp của $f(\Omega)$. Từ ánh xạ này, G11 dựng các lớp đặc trưng của các phân thớ vectơ. Một đa thức nữa, căn bậc hai của định thức trên các ma trận phản đối xứng, dẫn đến định lý Gauss-Bonnet-Chern.

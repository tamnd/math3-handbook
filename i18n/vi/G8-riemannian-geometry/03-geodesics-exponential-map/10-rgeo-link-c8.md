---
title: "Chuyển động tự do trên một đa tạp"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/10-rgeo-link-c8.md
source_hash: "492bf110"
translator: agent
reviewed_by: ""
---

## Các phương trình Hamilton {#sec:rgeo-c8-link link=C8}

Trong cơ học cổ điển, phương trình đường trắc địa là chuyển động của một hạt có động năng và không có thế năng. Mêtric đồng nhất $TM$ với $T^*M$ bằng $v \mapsto \xi = \langle v, \cdot \rangle$, nên $\xi_i = g_{ij} v^j$ trong một bản đồ. Năng lượng $\frac12 |v|^2$ trở thành hàm
$$ H(x, \xi) = \tfrac12 \, g^{ij}(x) \, \xi_i \xi_j . $$ {#eq:rgeo-hamiltonian}
Dùng dạng symplectic chính tắc của $T^*M$. Theo @eq:dfm-hamilton-equations, các đường cong tích phân của $X_H$ thỏa mãn
$$ \dot{x}^i = g^{ij} \xi_j , \qquad \dot{\xi}_k = -\tfrac12 \, \partial_k g^{ij} \, \xi_i \xi_j = \tfrac12 \, \partial_k g_{ij} \, \dot{x}^i \dot{x}^j . $$ {#eq:rgeo-hamilton}
Ở đây ta đã dùng $\partial_k g^{ij} = -g^{ia} \, \partial_k g_{ab} \, g^{bj}$. Phương trình thứ nhất nói rằng $\xi$ ứng với vectơ $\dot{x}$. Khi đó phương trình thứ hai là $\frac{d}{dt}(g_{kj} \dot{x}^j) = \frac12 \partial_k g_{ij} \dot{x}^i \dot{x}^j$. Cùng với @eq:lcc-christoffel, đây là @eq:rgeo-geodesic. Vậy dòng trắc địa là dòng Hamilton của $H$.

Theo @thm:dfm-hamiltonian-flow, dòng này bảo toàn $H$, và đó chính là tính không đổi của tốc độ. Nó cũng bảo toàn dạng thể tích $\omega^n$ của $T^*M$ và mỗi tập mức của $H$. Hai điều này cùng nhau cho một độ đo trơn trên phân thớ tiếp xúc đơn vị $UM$ mà dòng bảo toàn. Nếu $M$ compact, khối lượng toàn phần của độ đo này hữu hạn. Một trường Killing $X$ cho hàm $\xi(X)$, tuyến tính theo động lượng và không đổi dọc theo dòng. Đây là @prop:rgeo-killing-clairaut, một trường hợp của định lý Noether: mỗi phép đối xứng cho một đại lượng bảo toàn.

Động lực học của dòng phụ thuộc vào độ cong. Trên một xuyến phẳng, hai đường trắc địa ở gần nhau tách xa nhau nhiều nhất là tuyến tính theo thời gian. Trên một mặt compact có độ cong $-1$, chúng tách xa nhau theo hàm mũ, và hầu hết mọi đường trắc địa đều trù mật. N10 nghiên cứu các dòng như vậy.

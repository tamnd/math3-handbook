---
title: "Liên kết: các đường cong giống một"
source: content/G6-riemann-surfaces/06-riemann-roch/07-rroc-link-t4.md
source_hash: "7467d2d8"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của T4. Các chương sau không phụ thuộc vào mục này.

## Các đường bậc ba không kỳ dị không hữu tỉ {#sec:rroc-link-t4-cubics link=T4}

Cho $\mathbb{K}$ là một trường con của $\mathbb{C}$. Trong T4, một đường cong giống một trên $\mathbb{K}$ là một đường bậc ba phẳng không kỳ dị $C$ xác định trên $\mathbb{K}$ (@def:ctor-genus-one). Các điểm phức của nó lập thành một đường cong phẳng xạ ảnh trơn $C(\mathbb{C})$ bậc $3$. Theo @prop:rroc-cubic-genus, đây là một mặt Riemann compact giống $1$, nên tên gọi khớp với tôpô. Theo chiều ngược lại, @prop:rroc-genus-one-cubic cho thấy mỗi mặt Riemann compact giống $1$ là một đường cong như vậy trên $\mathbb{C}$.

T4 chứng minh rằng $y^2 = x^3 - x$ không có tham số hóa bằng các hàm hữu tỉ trên $\mathbb{Q}$ (@thm:cubc-not-rational), bằng một lập luận về các điểm hữu tỉ của nó. Mục 1.6 ở đó nói rằng trường hợp tổng quát cần đến giống. Sau đây là lập luận cho các trường con của $\mathbb{C}$.

*Một tham số hóa sẽ là một ánh xạ từ mặt cầu.* Cho $f(x, y) = 0$ là phương trình afin của $C$. Giả sử $\varphi, \psi \in \mathbb{K}(t)$ không cùng là hằng và $f(\varphi, \psi) = 0$. Chúng là các hàm phân hình trên $\mathbb{P}^1$. Như trong phần 1 của @thm:divl-linear-system-map, ánh xạ $t \mapsto (\varphi(t) : \psi(t) : 1)$ mở rộng thành một ánh xạ chỉnh hình $\mathbb{P}^1 \to C(\mathbb{C})$, và ánh xạ này khác hằng. Điều này mâu thuẫn với @prop:rroc-cubic-genus.

*Trường hàm.* Do đó trường hàm $\mathbb{K}(x, y)$ của $C$ không bằng $\mathbb{K}(t)$ với bất kỳ $t$ nào, như trong @cor:cubc-function-field. Thật vậy, nếu ngược lại thì $x = \varphi(t)$ và $y = \psi(t)$ sẽ là một tham số hóa như vậy. Ngay cả trên $\mathbb{C}$, đường cong cũng không có tham số hóa hữu tỉ, nên lý do không phải là thiếu điểm. Trên một trường có đặc số $p > 0$, khẳng định cũng đúng, nhưng khi đó giống phải được định nghĩa mà không dùng tôpô, và chứng minh của ta không áp dụng được.

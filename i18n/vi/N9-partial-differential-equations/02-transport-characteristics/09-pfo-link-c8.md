---
title: "Liên kết: thể tích trong không gian pha"
source: content/N9-partial-differential-equations/02-transport-characteristics/09-pfo-link-c8.md
source_hash: "f8972deb"
translator: agent
reviewed_by: ""
---

## Thể tích trong không gian pha {#sec:pfo-c8-link link=C8}

Mục tùy chọn này nối chương với C8 Cơ học cổ điển. Phần còn lại của cuốn sách không phụ thuộc vào mục này.

Cho $H(q, p)$ là một hàm lớp $C^3$ trên $\mathbb{R}^n \times \mathbb{R}^n$, năng lượng của một hệ cơ học với các vị trí $q$ và các động lượng $p$. Các phương trình Hamilton là
$$ q_i' = \frac{\partial H}{\partial p_i} , \qquad p_i' = -\frac{\partial H}{\partial q_i} \qquad (1 \le i \le n) . $$
Đó là các phương trình của dòng của trường $b = (H_p, -H_q)$ trên không gian $\mathbb{R}^{2n}$ của mọi cặp $(q, p)$, gọi là không gian pha. Trường $b$ thuộc lớp $C^2$, và theo tính đối xứng của đạo hàm cấp hai (@thm:schwarz)
$$ \operatorname{div} b = \sum_{i=1}^n \Big( \frac{\partial^2 H}{\partial q_i \partial p_i} - \frac{\partial^2 H}{\partial p_i \partial q_i} \Big) = 0 . $$
Giả sử mọi nghiệm tồn tại với mọi thời gian. Khi đó $J_t = 1$ theo @eq:pfo-jacobian, và @prop:pfo-continuity với $\rho_0 = 1$ nói rằng dòng bảo toàn thể tích của mọi tập đo được trong không gian pha. Đây là định lý Liouville của cơ học.

Bây giờ lấy nhiều bản sao của hệ, với các trạng thái ban đầu phân bố theo một mật độ $\rho_0(q, p)$ lớp $C^1$. Mật độ tại thời điểm $t$ là nghiệm của
$$ \rho_t + H_p \cdot \nabla_q \rho - H_q \cdot \nabla_p \rho = 0 , $$ {#eq:pfo-liouville}
phương trình này vừa là phương trình liên tục vừa là phương trình vận chuyển, vì $\operatorname{div} b = 0$. Vậy mật độ là hằng dọc theo mỗi quỹ đạo: một người quan sát đi cùng một bản sao luôn thấy cùng một mật độ của các bản sao khác.

Với dao động tử $H = \frac12 (p^2 + q^2)$, dòng là phép quay của mặt phẳng, và các tập không đổi hình dạng. Với con lắc, $H = \frac12 p^2 - \cos q$, vận tốc góc phụ thuộc vào năng lượng, như trong chuyển động trượt của @ex:pfo-shear. Một hình tròn nhỏ các trạng thái ban đầu bị kéo ra thành một đường xoắn ốc dài và mảnh, với cùng một diện tích tại mọi thời điểm. C8 nghiên cứu các hệ như vậy. Chương về cơ học Hamilton của nó chứng minh định lý Liouville và rút ra các hệ quả của định lý.

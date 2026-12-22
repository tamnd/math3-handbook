---
title: "Liên kết: các chu kỳ của một đường cong eliptic"
source: content/G6-riemann-surfaces/07-abel-jacobi/08-ajac-link-t4.md
source_hash: "716a3554"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của T4. Các chương sau không phụ thuộc vào mục này.

## Lôgarit eliptic là một ánh xạ Abel-Jacobi {#sec:ajac-link-t4-periods link=T4}

Cho $E$ là một đường cong eliptic trên $\mathbb{C}$ với điểm $O$ tại vô cùng và vi phân bất biến $\omega$. Ở dạng lưới, nó là $Y^2 = 4X^3 - g_2 X - g_3$ với $\omega = dX/Y$. Như trong @ex:ajac-cubic, $E(\mathbb{C})$ là một mặt Riemann compact giống $1$, và $\omega$ là một cơ sở của các vi phân chỉnh hình của nó.

*Các chu kỳ.* T4 định nghĩa tập $\Lambda_E$ bằng các đường đi kín trong $E(\mathbb{C})$ tránh bốn điểm (@def:ctor-periods). Một phép đồng luân bên trong các đĩa nhỏ đẩy một đường đi kín ra xa hữu hạn điểm, và nó không làm thay đổi tích phân của một vi phân chỉnh hình. Vậy $\Lambda_E$ là lưới chu kỳ $\Lambda$ của chương này, và $\mathbb{C}/\Lambda_E$ là đa tạp Jacobi của $E(\mathbb{C})$. Một ma trận chu kỳ là $\tau = \omega_2/\omega_1$ với một cơ sở $\omega_1, \omega_2$ của $\Lambda_E$ có $\operatorname{Im} \tau > 0$.

*Ánh xạ.* Ánh xạ Abel-Jacobi $A(P) = \int_O^P \omega$ với điểm gốc $O$ là nghịch đảo của phép tham số hóa bởi $\wp$ và $\wp'$. Trên các điểm thực, nó là lôgarit eliptic của @sec:ctor-real.

*Luật nhóm.* Cho một đường thẳng khác đường thẳng tại vô cùng cắt $E$ tại $P$, $Q$ và $R$, tính cả bội (một trong số đó có thể là $O$). Cho $\ell$ là thương của phương trình của đường thẳng đó cho phương trình của đường thẳng tại vô cùng. Khi đó $\operatorname{div} \ell = P + Q + R - 3O$, và @thm:ajac-abel cho $A(P) + A(Q) + A(R) = 0$. Vậy $A$ biến quy tắc cho ba điểm trên một đường thẳng thành phép cộng trong $\mathbb{C}/\Lambda_E$. Vì $A$ đơn ánh (@thm:ajac-embedding), đây là một chứng minh thứ hai cho tính kết hợp của quy tắc dây cung và tiếp tuyến trên $\mathbb{C}$.

*Các ánh xạ.* Cho $f \colon E \to E'$ là một ánh xạ chỉnh hình giữa các đường cong eliptic với $f(O) = O'$. Khi đó $f^* \omega' = \alpha \omega$ với một $\alpha \in \mathbb{C}$ nào đó, vì $\Omega(E)$ có số chiều $1$. Lấy tích phân dọc theo một đường đi từ $O$ tới $P$ cho $A'(f(P)) = \alpha \, A(P)$. Vậy $f$ là phép nhân với $\alpha$ trên các đa tạp Jacobi, như @thm:ctor-maps khẳng định, và nó tôn trọng các luật nhóm.

---
title: "Cơ học Hamilton trên $T^*Q$"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/index.md
source_hash: "32c00b4a"
translator: agent
reviewed_by: ""
---

Vì sao chân dung pha của con lắc dùng góc $q$ và động lượng $p$, chứ không dùng góc và vận tốc? Với con lắc trong @fig:hmec-opening hai bức tranh chỉ khác nhau ở tỉ lệ của trục đứng. Với phần lớn các hệ chúng khác nhau nhiều hơn. Một dòng theo các biến $(q, p)$ giữ nguyên diện tích của mọi miền trạng thái, còn theo các biến $(q, v)$ thì không nhất thiết như vậy. Chương này chuyển cơ học từ các vận tốc sang các động lượng.

::: figure fig:hmec-opening {fig=c8-hmec-opening width=0.9}
Chân dung pha của con lắc $H = \frac12p^2 - \cos q$ trong mặt phẳng của $q$ và $p$. Các quỹ đạo chạy theo chiều kim đồng hồ quanh trạng thái nghỉ. Đường phân lưu $p = \pm 2\cos(q/2)$ tách các dao động (phần tô bóng) khỏi các chuyển động quay. Các trạng thái bên trong nó lập thành một miền có diện tích $16$.
:::

Một động lượng là một đối vectơ: nó nhận một vận tốc và cho một số. Vậy các trạng thái $(q, p)$ lập thành phân thớ đối tiếp xúc $T^*Q$. Đạo hàm của $L$ theo vận tốc đưa $TQ$ sang $T^*Q$, và nó biến các phương trình Lagrange thành các phương trình Hamilton. Chúng có cấp một, và một hàm $H$ cho tất cả các phương trình đó. Phân thớ $T^*Q$ có một $2$-dạng $\omega$ mà mọi dòng như vậy đều giữ nguyên. Từ đó ta có định lý Liouville về thể tích của không gian pha, và định lý Poincaré nói rằng trong một miền bị chặn có những trạng thái quay lại hết lần này đến lần khác.

## Mục tiêu

Sau chương này, bạn có thể:

- tính ánh xạ Legendre của một Lagrangian, và nói khi nào nó là một song ánh có nghịch đảo trơn;
- tìm biến đổi Legendre của một hàm lồi, bằng tay và bằng phương pháp Newton;
- chuyển từ $L$ sang $H$ và ngược lại, và viết các phương trình Hamilton của một hệ;
- giải thích vì sao các phương trình này có cùng một dạng trong mọi bản đồ của $Q$, và đọc chúng trên mặt cầu;
- chứng minh rằng một dòng Hamilton giữ nguyên thể tích của không gian pha, và thấy ma sát làm nó co lại như thế nào;
- tính diện tích của một miền trạng thái được một dòng mang đi;
- chứng minh định lý hồi quy Poincaré, và nói định lý này không khẳng định điều gì;
- viết hàm Hamilton của một hành tinh, của một điện tích trong từ trường, và của một con lắc cầu.

## Kiến thức cần có

Từ Chương 2 bạn cần các phương trình Lagrange trên $TQ$ (@thm:lagm-coordinate-free), các hệ tự nhiên (@def:lagm-natural-system) và hàm năng lượng (@def:lagm-energy-function). Từ G4 bạn cần [[cotangent-bundle|phân thớ đối tiếp xúc]] với các bản đồ tự nhiên của nó (@def:tgt-cotangent-bundle), dạng chính tắc $\omega$ (@thm:dfm-symplectic-canonical) và các dòng (@thm:vff-fundamental-flows). Từ N4 bạn cần [[hamiltonian-system|các hệ Hamilton]] (@def:lyap-hamiltonian), phương trình biến phân (@thm:dep-differentiable) và thể tích của một miền chuyển động (@prop:dep-volume). Từ N2 bạn cần [[convex-function-rn|các hàm lồi]] trên $\mathbb{R}^n$ và phép đổi biến (@thm:change-of-variables).

---
title: "Động lượng trên một khoảng"
source: content/N12-spectral-theory/02-self-adjointness/01-sadj-opening.md
source_hash: "2c5f460b"
translator: agent
reviewed_by: ""
---

Cho $\mathcal{H} = L^2(0, 1)$ và $A_c = -i \frac{d}{dx}$ với miền xác định $C_c^\infty(0, 1)$, trù mật trong $\mathcal{H}$. Đây là $-i$ nhân với toán tử $A_c$ của @eq:ubd-four-domains, và ta giữ các tên của Chương 1 theo cùng cách. Với $u, v \in C_c^\infty(0, 1)$, tích phân từng phần không có số hạng biên, nên
$$ \langle v, A_c u \rangle = \int_0^1 \overline{v} \, (-i u') \, dx = \int_0^1 \overline{(-i v')} \, u \, dx = \langle A_c v, u \rangle . $$ {#eq:sadj-momentum-symmetric}
Một toán tử có tính chất này gọi là đối xứng. Liệu $A_c$, như một ma trận đối xứng, có một cơ sở trực chuẩn gồm các vectơ riêng không?

Nó hoàn toàn không có vectơ riêng: nếu $-i u' = z u$ thì $u = c e^{izx}$, và hàm này có giá compact trong $(0, 1)$ chỉ khi $c = 0$. Vấn đề nằm ở miền xác định. Ta hãy mở rộng nó tới các hàm không nhất thiết triệt tiêu ở hai đầu mút. Cố định $\theta \in [0, 2\pi)$ và cho $A_\theta = -i \frac{d}{dx}$ trên
$$ D(A_\theta) = \{ u \in H^1(0, 1) : u(1) = e^{i\theta} u(0) \} . $$ {#eq:sadj-momentum-theta}
Với $u, v \in D(A_\theta)$, tích phân từng phần cho $\langle v, A_\theta u \rangle - \langle A_\theta v, u \rangle = -i \big( \overline{v(1)} u(1) - \overline{v(0)} u(0) \big) = -i \, \overline{v(0)} u(0) \big( |e^{i\theta}|^2 - 1 \big) = 0$. Vậy $A_\theta$ cũng đối xứng, và $A_c \subset A_\theta$ (các hàm trong $C_c^\infty(0, 1)$ triệt tiêu ở cả hai đầu mút). Bây giờ $-i u' = \lambda u$ với $u(1) = e^{i\theta} u(0)$ có nghiệm $u = e^{i\lambda x}$ đúng khi $e^{i\lambda} = e^{i\theta}$. Các trị riêng là $\lambda_k = \theta + 2\pi k$, $k \in \mathbb{Z}$, với các hàm riêng $e^{i(\theta + 2\pi k)x} = e^{i\theta x} e^{2\pi i k x}$. Phép nhân với $e^{i\theta x}$ là unita trên $L^2(0, 1)$, và các hàm $e^{2\pi i k x}$ lập thành một hệ trực chuẩn đầy đủ theo N8. Vậy các hàm riêng của $A_\theta$ lập thành một [[complete-orthonormal-system|hệ trực chuẩn đầy đủ]], và $A_\theta$ là đường chéo với các trị riêng thực $\theta + 2\pi k$. @fig:sadj-opening cho thấy chúng khi $\theta$ di chuyển.

Mở rộng miền xác định một lần nữa, tới toàn bộ $H^1(0, 1)$, và gọi toán tử này là $A_{\max}$. Khi đó mọi $z \in \mathbb{C}$ là một trị riêng, với hàm riêng $e^{izx}$. Với $z = i$, hàm riêng $e^{-x}$ cho $\langle e^{-x}, A_{\max} e^{-x} \rangle = i \lVert e^{-x} \rVert^2$, không là số thực, nên $A_{\max}$ không đối xứng.

Vậy ta có một dây chuyền $A_c \subset A_\theta \subset A_{\max}$ gồm ba toán tử với cùng công thức. Theo @exr:ubd-boundary-spectrum với $\alpha = e^{-i\theta}$, phổ của $A_\theta$ là $\theta + 2\pi \mathbb{Z}$, và $\sigma(A_{\max}) = \mathbb{C}$ theo @prop:ubd-spectrum-examples. Toán tử $A_c$ không đóng (@ex:ubd-cc-not-closed). Bao đóng $\bar A_c$ của nó có miền xác định $H^1_0(0, 1)$ gồm các $u \in H^1(0, 1)$ với $u(0) = u(1) = 0$ (@exr:ubd-closure-cc), và phổ của nó là $\mathbb{C}$, vì ảnh của $\bar A_c - z$ trực giao với $e^{i \bar z x}$.

Toán tử nào trong các $A_\theta$ là động lượng của một hạt trên $[0, 1]$? Mỗi toán tử đều là như vậy: $A_\theta$ mô tả một hạt trên một vòng tròn, ở đó một từ thông qua vòng thêm pha $e^{i\theta}$ sau mỗi lượt đi quanh. Toán học không thể chọn giữa chúng, nhưng có thể cho ta biết rằng có đúng một đường tròn các lựa chọn. Toán tử cực tiểu $A_c$ có hai “khiếm khuyết”, mà @ex:sadj-momentum-indices đếm bằng các chỉ số khuyết $(1, 1)$, và @sec:sadj-extensions biến chúng thành đường tròn các điều kiện.

::: check chk:sadj-opening
1. Các trị riêng của $A_\pi$ là gì, và những trị riêng nào có giá trị tuyệt đối nhỏ nhất?
2. $\frac{1}{2}$ có là một trị riêng của $\bar A_c$ không? Nó có nằm trong phổ của $\bar A_c$ không?
:::

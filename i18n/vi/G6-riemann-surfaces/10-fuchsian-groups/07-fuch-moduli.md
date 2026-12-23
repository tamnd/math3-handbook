---
title: "Moduli"
source: content/G6-riemann-surfaces/10-fuchsian-groups/07-fuch-moduli.md
source_hash: "9d2fab76"
translator: agent
reviewed_by: ""
---

Một mặt compact có giống $g \geq 1$ không được xác định bởi $g$. Mục này hỏi có bao nhiêu mặt có giống $g$. Với $g = 1$, ta có câu trả lời đầy đủ.

## Các xuyến

::: proposition prop:fuch-moduli-tori (Không gian các xuyến) {lean="none: chứng minh nâng một ánh xạ song chỉnh hình giữa các xuyến thành một ánh xạ afin của mặt phẳng, và Mathlib không có phép nâng như vậy"}
Ánh xạ $\tau \mapsto \mathbb{C}/\Lambda_\tau$ cho một song ánh từ $H/\operatorname{PSL}(2, \mathbb{Z})$ lên tập các xuyến sai khác ánh xạ song chỉnh hình. Vậy $j$ cho một song ánh từ tập này lên $\mathbb{C}$.
:::

::: proof
Mỗi lưới đồng dạng với một $\Lambda_\tau$ nào đó với $\tau \in H$, và các lưới đồng dạng cho các xuyến song chỉnh hình với nhau. Ngược lại, cho $f \colon \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$ là song chỉnh hình. Hợp của nó với $\mathbb{C} \to \mathbb{C}/\Lambda$ nâng lên thành một ánh xạ $\tilde{f} \colon \mathbb{C} \to \mathbb{C}$, và một phép nâng của $f^{-1}$ cho một ánh xạ ngược sai khác một phép tịnh tiến. Vậy $\tilde{f}(z) = az + b$. Với $\omega \in \Lambda$, hiệu $\tilde{f}(z + \omega) - \tilde{f}(z) = a \omega$ nằm trong $\Lambda'$. Vậy $a \Lambda \subset \Lambda'$, và lập luận tương tự cho $f^{-1}$ cho $a \Lambda = \Lambda'$. Theo @prop:ell-similar-lattices, các lưới $\Lambda_\tau$ và $\Lambda_{\tau'}$ đồng dạng đúng khi $\tau$ và $\tau'$ nằm trên cùng một quỹ đạo. Khẳng định cuối cùng là @prop:fuch-j-invariant.
:::

Vậy các xuyến phụ thuộc vào một tham số phức. Xuyến vuông và xuyến lục giác là hai điểm eliptic $i$ và $\rho$. Chúng là các xuyến có thêm những tự đẳng cấu cố định $0$.

## Giống ít nhất là hai

Cho $\mathcal{M}_g$ là tập các mặt Riemann compact có giống $g$ sai khác ánh xạ song chỉnh hình, gọi là **không gian moduli các mặt Riemann** có giống $g$. Riemann đã tìm ra rằng một mặt có giống $g \geq 2$ phụ thuộc vào $3g - 3$ tham số phức. Số này cũng có được từ định lý Riemann-Roch. Một *vi phân bậc hai chỉnh hình* về mặt địa phương có dạng $f(z) \, dz^2$ với $f$ chỉnh hình. Sau khi chia cho $\omega^2$, với một vi phân chỉnh hình $\omega \neq 0$ có $K = (\omega)$, chúng là các hàm trong $L(2K)$.

::: proposition prop:fuch-moduli-count (Vi phân bậc hai) {lean="none: chứng minh dùng định lý Riemann-Roch, mà Mathlib không có"}
Trên một mặt Riemann compact có giống $g \geq 2$, các vi phân bậc hai chỉnh hình tạo thành một không gian vectơ có số chiều $l(2K) = 3g - 3$.
:::

::: proof
Theo @prop:rroc-canonical, ta có $\deg 2K = 4g - 4$, lớn hơn $2g - 2$. Vậy $l(2K) = 4g - 4 + 1 - g = 3g - 3$ theo @prop:rroc-large-degree.
:::

Với $g = 1$, ta có $K = 0$ và $l(2K) = 1$, lại là số tham số. Ta phát biểu các sự kiện sau mà không chứng minh. Các vi phân bậc hai của $X$ mô tả các thay đổi nhỏ của cấu trúc phức của $X$ [@teichmuller1940], và $\mathcal{M}_g$ là một không gian có số chiều phức $3g - 3$. Nó có các điểm kỳ dị tại một số mặt có tự đẳng cấu, giống như $H/\operatorname{PSL}(2, \mathbb{Z})$ có các điểm đặc biệt tại $i$ và $\rho$. Người ta loại bỏ chúng bằng phép đánh dấu. Một *phép đánh dấu* của $X$ là một phép đồng phôi $M_g \to X$ bảo toàn hướng, sai khác đồng luân. **Không gian Teichmüller** $\mathcal{T}_g$ là tập các mặt được đánh dấu sai khác các ánh xạ song chỉnh hình tôn trọng phép đánh dấu. Với $g \geq 2$, nó đồng phôi với $\mathbb{R}^{6g - 6}$, và $\mathcal{M}_g$ là thương của nó theo một nhóm rời rạc. Với $g = 1$, không gian $\mathcal{T}_1$ là $H$, và nhóm là $\operatorname{PSL}(2, \mathbb{Z})$.

Các tọa độ của Fenchel và Nielsen [@fenchelnielsen2003] làm cho số $6g - 6$ hiện ra rõ ràng. Ta cũng phát biểu chúng mà không chứng minh. Một mặt có giống $g$ cùng với mêtric hyperbolic của nó có thể được cắt dọc theo $3g - 3$ đường trắc địa đóng rời nhau thành $2g - 2$ *chiếc quần*. Mỗi chiếc quần là một mặt cầu có ba lỗ (@fig:fuch-pants). Mỗi chiếc quần có ba đường cong biên, và $\frac{1}{2} \cdot 3 (2g - 2) = 3g - 3$. Ba độ dài xác định một chiếc quần, và mọi bộ độ dài đều có thể xảy ra. Tại mỗi đường cong có thêm một số nữa, là độ xoắn. Tổng cộng có $3g - 3$ độ dài và $3g - 3$ độ xoắn. Các diện tích phù hợp với @thm:fuch-area. Một chiếc quần gồm hai lục giác có các góc vuông. Theo @cor:fuch-polygon-area, mỗi lục giác có diện tích $4 \pi - 3 \pi = \pi$, nên mặt có diện tích $2 \pi (2g - 2)$.

::: figure fig:fuch-pants {fig=g6-fuch-pants width=0.95}
(a) Ba đường trắc địa đóng trên một mặt có giống $2$. (b) Chúng cắt mặt thành hai chiếc quần. Các độ dài $\ell_1, \ell_2, \ell_3$ và ba độ xoắn (các mũi tên) xác định mặt cùng với phép đánh dấu của nó. Các độ xoắn là các số thực có tính cả các vòng quay trọn.
:::

::: check chk:fuch-moduli
1. Hai xuyến $\mathbb{C}/(\mathbb{Z} + 2i \mathbb{Z})$ và $\mathbb{C}/(\mathbb{Z} + \frac{i}{2} \mathbb{Z})$ có song chỉnh hình với nhau không?
2. Các mặt có giống $3$ có bao nhiêu tham số thực? Cần bao nhiêu đường trắc địa để cắt một mặt như vậy thành các chiếc quần, và có bao nhiêu chiếc quần?
:::

---
title: "Biểu diễn của SU(2) và SO(3)"
source: content/G12-lie-groups/06-representations-su2/index.md
source_hash: "9062031b"
translator: agent
reviewed_by: ""
---

Một vật rắn bị kéo giãn một chút. Tại mỗi điểm, sự thay đổi hình dạng là một dạng toàn phương theo ba tọa độ, $Q = ax^2 + by^2 + cz^2 + 2dyz + 2ezx + 2fxy$, với sáu hệ số. Nếu bạn quay các trục, cả sáu số đều thay đổi. Nhưng chúng không trộn vào nhau một cách tùy ý. Tổng $a + b + c$ không đổi, và ở bậc nhất nó đo sự thay đổi thể tích. Phần còn lại của dạng, $Q - \frac13(a + b + c)(x^2 + y^2 + z^2)$, có năm hệ số tự do, và các hệ số này chỉ trộn lẫn với nhau (@fig:sutw-opening).

::: figure fig:sutw-opening {fig=g12-sutw-opening width=1.0}
Mặt ellipsoid $\frac32x^2 + y^2 + \frac12z^2 = 1$ và hai phần của dạng toàn phương của nó. Phần thứ nhất là $x^2 + y^2 + z^2$, không phép quay nào làm nó thay đổi. Phần thứ hai là $\frac12(x^2 - z^2)$, có vết $0$. Trên phần tô đậm của mặt cầu, nó dương.
:::

Vậy sáu số tách thành một và năm. Năm số ấy có thể tách tiếp không? Mục 6.1 chỉ ra rằng không. Sau đó ta đặt câu hỏi tổng quát. Các phép quay tác động lên một không gian vectơ, chẳng hạn lên các dạng bậc ba hoặc lên các hàm trên một mặt cầu. Không gian đó tách thành các phần nhỏ nhất nào?

Mục 6.3 liệt kê mọi biểu diễn bất khả quy của $SU(2)$ và $SO(3)$: có một biểu diễn cho mỗi số chiều, hoặc cho mỗi số chiều lẻ. Mục 6.4 tìm các phần của một biểu diễn từ một hàm duy nhất, đặc trưng của nó. Sau đó ta tách các tích tensor và các hàm trên mặt cầu, và ta tính các ma trận. Mục Liên kết thu hẹp các biểu diễn vào các nhóm hữu hạn của A8.

## Mục tiêu

Sau chương này, bạn có thể:

- tính một đặc trưng, và đọc từ nó các phần bất khả quy;
- tách một tích tensor;
- tách một đa thức trên $\mathbb{R}^3$ thành các phần điều hòa;
- tính ma trận của một phép quay trong mỗi biểu diễn bất khả quy;
- xác định một biểu diễn có kiểu thực, kiểu phức hay kiểu quaternion.

## Kiến thức cần có

Các Chương 1, 2 và 5. Từ G4 Chương 12: ánh xạ $SU(2) \to SO(3)$. Từ A9 Chương 2: các môđun bất khả quy của $\mathfrak{sl}_2$. Từ N3 Chương 14: định lý Stone-Weierstrass.

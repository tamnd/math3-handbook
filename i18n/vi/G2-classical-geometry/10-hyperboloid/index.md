---
title: Mô hình hyperboloid và nhóm Lorentz
source: content/G2-classical-geometry/10-hyperboloid/index.md
source_hash: "e8b90fed"
translator: agent
reviewed_by: ""
---

Mặt cầu đơn vị của Chương 7 là tập các vectơ $x$ của $\mathbb{R}^3$ với $x_1^2 + x_2^2 + x_3^2 = 1$. Hãy đổi một dấu và giải $x_1^2 + x_2^2 - x_3^2 = -1$ thay vào đó. Các nghiệm tạo thành một hyperboloid hai tầng, và tầng trên của nó được vẽ trong @fig:hyb-opening. Trên tầng này ta dựng một mặt phẳng trong đó một đường thẳng có nhiều đường song song qua một điểm.

::: figure fig:hyb-opening {fig=g2-hyb-opening width=0.8}
Tầng trên của hyperboloid $x_1^2 + x_2^2 - x_3^2 = -1$ bên trong nón ánh sáng $x_1^2 + x_2^2 = x_3^2$. Các cạnh của tam giác $PQR$ được cắt ra từ tầng bởi các mặt phẳng qua $0$, giống như các cạnh của một tam giác cầu được cắt ra từ mặt cầu.
:::

Cách dựng này chép lại mặt cầu. Dạng Lorentz $x_1 y_1 + x_2 y_2 - x_3 y_3$ thay thế tích vô hướng, các đường thẳng được cắt ra bởi các mặt phẳng qua $0$, và các chuyển động là các ma trận giữ nguyên dạng. Khi đó phần lớn các chứng minh của Chương 7 lại dùng được, với $\cosh$ và $\sinh$ thay cho $\cos$ và $\sin$.

Kết quả là mặt phẳng hyperbolic $\mathbf{H}^2$. Nó thỏa mọi tiên đề của một mặt phẳng Hilbert trừ tiên đề Playfair, nên tiên đề song song không suy ra được từ các tiên đề còn lại. Tổng các góc của mỗi tam giác nhỏ hơn $\pi$. Ta kết thúc bằng một gói Go mà Chương 11 và 12 dùng lại.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với dạng Lorentz, khoảng cách và đường thẳng trong mô hình hyperboloid;
- kiểm tra một ma trận có thuộc $\mathrm{O}^+(2,1)$ hay không, và chứng minh rằng các ma trận này là các phép đẳng cự của $\mathbf{H}^2$;
- viết mỗi phép đẳng cự thành tích của nhiều nhất ba phép phản xạ, và phân loại nó theo vết;
- giải một tam giác hyperbolic, và chứng minh rằng tổng các góc của nó nhỏ hơn $\pi$;
- tìm các đường thẳng qua một điểm không gặp một đường thẳng cho trước, và tính góc song song;
- giải thích vì sao tiên đề song song độc lập với các tiên đề khác của một mặt phẳng Hilbert.

## Kiến thức cần có

Từ A2 bạn cần các dạng song tuyến tính đối xứng (@def:form-bilinear), ký số (@def:form-signature) và luật quán tính Sylvester (@thm:form-sylvester). Từ A1 bạn cần tích có hướng (@def:cross-product) và các ma trận trực giao (@def:orthogonal-matrix). Từ N1 bạn cần $\cosh$ và $\sinh$ (@def:cosh, @def:sinh), và từ A3 các tác động nhóm (@def:act-action). Từ Chương 1 bạn cần các tiên đề của một mặt phẳng Hilbert (@def:hax-hilbert-plane). Chương 7 là khuôn mẫu cho cả chương, nhất là @sec:sph-isometries và @sec:sph-trigonometry.

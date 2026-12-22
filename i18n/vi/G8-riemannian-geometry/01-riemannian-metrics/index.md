---
title: "Mêtric Riemann"
source: content/G8-riemannian-geometry/01-riemannian-metrics/index.md
source_hash: "de0bb077"
translator: agent
reviewed_by: ""
---

Hãy lấy một hình vuông và dán các cạnh đối diện của nó lại. Kết quả là một mặt xuyến có hình học của mặt phẳng ở gần mỗi điểm: một tam giác nhỏ trên nó có tổng các góc bằng $\pi$. Bề mặt của một chiếc nhẫn cũng là một mặt xuyến, nhưng độ cong Gauss $K$ của nó nhận cả giá trị dương lẫn giá trị âm (@fig:rmet-opening). Hai mặt này vi phôi với nhau, nhưng không có ánh xạ nào giữa chúng bảo toàn mọi độ dài. Vậy độ dài là một cấu trúc thêm vào trên một đa tạp trơn, gọi là một mêtric Riemann.

::: figure fig:rmet-opening {fig=g8-rmet-opening width=0.95}
Hai mêtric trên mặt xuyến. (a) Mặt tròn xoay với các bán kính $2$ và $0.8$. Độ cong của nó đi từ $K = 0.4464$ trên đường tròn ngoài đến $K = -1.0417$ trên đường tròn trong. (b) Hình vuông cạnh $2\pi$ với các cạnh đối diện được dán lại, có $K = 0$ tại mỗi điểm. Đường khép kín trên nó có hệ số góc $2$.
:::

G4 đã định nghĩa mêtric Riemann, độ dài của một đường cong và khoảng cách giữa hai điểm. Chương này dựng các ví dụ của cuốn sách bằng tích, tích cong và thương theo các nhóm phép đẳng cự.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một mêtric trong một bản đồ và trong một khung trực chuẩn;
- quyết định xem một mêtric tròn xoay $dr^2 + f(r)^2 d\theta^2$ có trơn tại $r = 0$ hay không;
- đẩy một mêtric xuống theo một phép ngập có các thớ là quỹ đạo của các phép đẳng cự;
- đặt mêtric lên các không gian xạ ảnh, các không gian thấu kính và các xuyến, và quyết định khi nào hai xuyến phẳng đẳng cự với nhau;
- chuyển qua lại giữa ba mô hình của không gian hyperbolic;
- nhận ra các đa tạp thuần nhất và đẳng hướng, và dựng một mêtric song bất biến trên một nhóm Lie compact;
- tính thể tích mà không cần định hướng, và tính khoảng cách trên một lưới.

## Kiến thức cần có

Từ G4, bạn cần mêtric Riemann, độ dài, khoảng cách và phép đẳng cự (@def:tlie-riemannian-metric, @def:tlie-length, @def:tlie-riemannian-distance, @def:tlie-isometry). Bạn cũng cần phép ngập (@def:sie-submersion), tích phân của các dạng (@def:stk-integral) và nhóm Lie với các tác động của chúng (@def:lgp-lie-group, @def:lgp-smooth-action). Từ G5, bạn cần ánh xạ phủ và các tác động sinh ra chúng (@def:covr-covering, @def:covr-action). Từ G3, bạn cần độ cong Gauss và mặt phẳng hyperbolic (@thm:egr-theorema-egregium, @def:ccs-hyperbolic-plane).

Trong cuốn sách này, $M$ là một đa tạp trơn liên thông có số chiều $n \ge 1$ và không có biên, trừ khi ta nói khác, và $g$ là một mêtric Riemann trên nó. Ta viết $\langle X, Y \rangle = g(X, Y)$ và $|X| = \sqrt{\langle X, X \rangle}$. Mặt cầu bán kính $r$ quanh $0$ trong $\mathbb{R}^{n+1}$ là $S^n(r)$, với mêtric cảm sinh của nó, và $S^n = S^n(1)$. Vi phân của $F$ tại $p$ là $dF_p$, hay $dF$ nếu điểm đã rõ.

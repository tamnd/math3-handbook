---
title: Dạng cơ bản thứ nhất của G3
source: content/G4-manifolds/07-tensors-lie-derivative/08-tlie-link-g3.md
source_hash: "68f78e59"
translator: agent
reviewed_by: ""
---

G3 đo độ dài, góc và diện tích trên một mặt trong không gian bằng dạng cơ bản thứ nhất của nó, và đã chứng minh rằng độ cong Gauss chỉ phụ thuộc vào dạng này. Mục này đọc các kết quả đó như những phát biểu về mêtric cảm sinh của @sec:tlie-metrics.

## Dạng cơ bản thứ nhất là mêtric cảm sinh {#sec:tlie-link-g3-form link=G3}

Cho $S$ là một mặt chính quy. G3 định nghĩa [[first-fundamental-form|dạng cơ bản thứ nhất]] tại $\mathbf{p}$ là tích vô hướng của $\mathbb{R}^3$ trên mặt phẳng tiếp xúc (@def:ffm-first-fundamental-form). Đây là mêtric cảm sinh của @prop:tlie-induced-metric trên $S$, xem như một $2$-đa tạp nhúng. Với một tham số hóa $\mathbf{x}$, các hệ số $E$, $F$ và $G$ là các thành phần $g_{11}$, $g_{12}$ và $g_{22}$ của mêtric $\mathbf{x}^* \bar{g}$ trong các tọa độ $(u, v)$, theo @eq:tlie-induced-components. Ký hiệu cổ điển $ds^2 = E \, du^2 + 2F \, du \, dv + G \, dv^2$ chính là @eq:tlie-metric-components với các tích đối xứng của @eq:tlie-symmetric-product. Các hệ số của mặt cầu trong @eq:ffm-sphere là mêtric tròn $\cos^2\varphi \, d\theta^2 + d\varphi^2$ trong bản đồ kinh độ và vĩ độ, và G3 đã phát biểu dạng chiếu nổi @eq:tlie-round-metric.

Một [[isometry-of-surfaces|phép đẳng cự giữa các mặt]] (@def:ffm-isometry) là một vi phôi có vi phân giữ nguyên tích vô hướng. Đây là một phép đẳng cự giữa các đa tạp Riemann theo nghĩa của @def:tlie-isometry, đối với hai mêtric cảm sinh. Một [[local-isometry|phép đẳng cự địa phương]] (@def:ffm-local-isometry) là một ánh xạ trơn $F$ với $F^* \bar{g}_{\bar S} = g_S$, không nhất thiết là đơn ánh. @thm:ffm-isometry-criterion nói rằng một ánh xạ là một phép đẳng cự địa phương khi hai bản đồ có cùng $E$, $F$ và $G$. Theo ngôn ngữ của chương này, hai bản đồ kéo lùi hai mêtric về cùng một trường tensor trên $U$, theo @eq:tlie-pullback-tensor.

## Độ cong từ mêtric {#sec:tlie-link-g3-curvature link=G3}

[[theorema-egregium|Theorema Egregium]] (@thm:egr-theorema-egregium) tính [[gauss-curvature|độ cong Gauss]] từ $E$, $F$, $G$ và các đạo hàm của chúng. Công thức này không dùng đến mặt trong không gian. Vì vậy nó xác định một hàm $K$ cho mọi mêtric Riemann trên một $2$-đa tạp, và các phép đẳng cự giữ nguyên hàm này. G3 đã đi bước đầu tiên với [[abstract-surface-metric|mặt trừu tượng]] của @def:egr-abstract-metric, một tập mở của $\mathbb{R}^2$ cùng với một mêtric. Một $2$-đa tạp Riemann là một không gian được dán từ các tập như vậy bằng các phép đổi tọa độ giữ nguyên mêtric.

Xuyến dẹt của @ex:egr-flat-torus là hình vuông $[0, 1]^2$ với các cạnh đối diện được dán lại và mêtric $du^2 + dv^2$. Xuyến dẹt của @eq:tlie-flat-torus là xuyến này được co giãn với hệ số $2\pi$ theo mỗi hướng. G3 đã chỉ ra rằng nó không đẳng cự với một mặt trong $\mathbb{R}^3$. Ở đây nó là một đa tạp con nhúng của $\mathbb{R}^4$ với mêtric cảm sinh. Chứng minh của @ex:tlie-killing-tori dùng Theorema Egregium cho xuyến tròn xoay, và @exr:tlie-tori-not-isometric dùng nó để phân biệt hai mêtric.

G8 phát triển độ cong của một đa tạp Riemann có số chiều bất kỳ, với đường trắc địa, liên thông Levi-Civita và tensor độ cong. Độ cong Gauss của G3 là trường hợp số chiều $2$.

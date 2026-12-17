---
title: "Đường cong trong không gian: độ xoắn và định lý cơ bản"
source: content/G3-curves-and-surfaces/01-space-curves/index.md
source_hash: "4bc91631"
translator: agent
reviewed_by: ""
---

Đường cong của @fig:scv-opening nằm trên một mặt cầu bán kính 2, và nó tự cắt một lần, tại điểm $(2, 0, 0)$. Tại mỗi điểm trong bốn điểm, nó mang hệ khung Frenet của mình: tiếp tuyến $\mathbf{T}$, pháp tuyến chính $\mathbf{N}$ và trùng pháp tuyến $\mathbf{B}$. Đồ thị bên cạnh cho hai hàm số của tham số. Đó là độ cong $\kappa$, cho biết đường cong uốn nhanh đến đâu, và độ xoắn $\tau$, cho biết đường cong rời khỏi mặt phẳng mà nó đang uốn trong đó nhanh đến đâu. Chương này chứng minh rằng hai hàm số này là toàn bộ thông tin có được. Một đường cong với $\kappa > 0$ được xác định bởi $\kappa$ và $\tau$, sai khác một phép quay và một phép tịnh tiến, và mọi cặp hàm số với $\kappa > 0$ đều đến từ một đường cong.

::: figure fig:scv-opening {fig=g3-scv-opening width=1.0}
Đường cong Viviani $(1 + \cos t, \sin t, 2\sin(t/2))$ trên mặt cầu bán kính 2, với hệ khung Frenet của nó tại bốn điểm, cùng độ cong $\kappa$ (nét liền) và độ xoắn $\tau$ (nét đứt) của nó như các hàm số của $t$. Các đường nét chấm đánh dấu bốn giá trị tham số của các hệ khung.
:::

Cuốn N2 đã gặp hệ khung, độ cong và độ xoắn của một đường cong theo độ dài cung, và các phương trình Frenet gắn chúng với nhau. Ở đây ta tính chúng với một tham số bất kỳ, xem xét hình dạng của một đường cong gần một điểm, rồi chứng minh định lý cơ bản của đường cong. Chứng minh của nó cần một định lý về phương trình vi phân tuyến tính, và ta cũng chứng minh định lý đó. Các mục cuối dùng định lý này: cho các đường cong trên một mặt cầu, cho các đường đinh ốc và cho các cặp đường cong có chung pháp tuyến, và trong một chương trình vẽ một đường cong từ độ cong và độ xoắn của nó.

## Mục tiêu

Sau chương này bạn có thể:

- tính $\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$, $\kappa$ và $\tau$ của một đường cong với một tham số chính quy bất kỳ;
- viết khai triển Taylor của một đường cong trong hệ khung Frenet của nó và đọc ra hình dạng của ba hình chiếu của nó;
- chứng minh rằng $\kappa$ bất biến qua các phép dời hình và $\tau$ đổi dấu qua một phép phản xạ;
- chứng minh sự tồn tại và duy nhất nghiệm cho một hệ phương trình vi phân tuyến tính bằng phép lặp Picard;
- chứng minh định lý cơ bản của đường cong, và nhận ra một đường đinh ốc từ $\kappa$ và $\tau$ hằng;
- kiểm tra xem một đường cong có nằm trên một mặt cầu hay là một đường đinh ốc tổng quát, và tính các đường thân khai và đường túc bế;
- dựng lại một đường cong từ $\kappa$ và $\tau$ bằng phương pháp Runge-Kutta và giữ cho hệ khung của nó trực chuẩn.

## Kiến thức cần có

Từ N2 bạn cần [[regular-curve|các đường cong chính quy]], [[arc-length|độ dài cung]] và [[reparametrization|phép tham số hóa lại]] theo độ dài cung (@thm:arc-length-parametrization), cùng [[curvature|độ cong]], [[frenet-frame|hệ khung Frenet]] và [[torsion|độ xoắn]] của một đường cong trong không gian với các phương trình Frenet (@thm:frenet-equations), tất cả trong Chương 3. Từ A1 bạn cần [[cross-product|tích có hướng]] (@prop:cross-rules và @prop:cross-orthogonal), [[determinant|định thức]] và [[orthogonal-matrix|các ma trận trực giao]] (@prop:orth-matrix-group). Từ N1 bạn cần [[uniform-convergence|hội tụ đều]], tiêu chuẩn M của Weierstrass (@thm:weierstrass-m-test) và [[picard-iteration|phép lặp Picard]] cho một phương trình (@thm:picard-lindelof).

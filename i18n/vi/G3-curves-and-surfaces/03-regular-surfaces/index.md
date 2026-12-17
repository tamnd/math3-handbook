---
title: "Mặt chính quy: bản đồ, mặt phẳng tiếp xúc và định hướng"
source: content/G3-curves-and-surfaces/03-regular-surfaces/index.md
source_hash: "c72aab3e"
translator: agent
reviewed_by: ""
---

Mặt cầu và mặt xuyến là các mặt, nhưng không mặt nào là ảnh của một mảnh duy nhất của cuốn N2 là một đối một với nghịch đảo liên tục. Cả hai đều compact, còn một tập mở của mặt phẳng thì không. Chương này định nghĩa một mặt chính quy là một tập được phủ bởi các mảnh như vậy, mỗi mảnh khớp với tập đó gần một điểm. @fig:rsf-opening cho thấy một bản đồ như vậy trên mặt xuyến. Với định nghĩa này, mặt cầu, mọi đồ thị và mọi tập mức của một giá trị chính quy đều là các mặt chính quy, còn mặt nón không chính quy tại đỉnh của nó.

::: figure fig:rsf-opening {fig=g3-rsf-opening width=1.0}
Một bản đồ tọa độ của mặt xuyến. Hình chữ nhật tham số $U$ (bên trái) được ánh xạ lên một mảnh mở $\mathbf{x}(U)$ của mặt xuyến (bên phải). Các đường lưới của $U$ trở thành các đường tọa độ.
:::

Định nghĩa này làm cho giải tích trên một mặt trở nên khả thi. Hai bản đồ sai khác nhau một phép đổi tham số trơn, nên một hàm trên một mặt là trơn khi nó trơn trong một bản đồ quanh mỗi điểm. Mỗi điểm có một mặt phẳng tiếp xúc, gồm vận tốc của các đường cong đi qua nó, và một ánh xạ trơn có một vi phân giữa các mặt phẳng tiếp xúc. Một định hướng là một cách chọn liên tục pháp tuyến đơn vị, và dải Möbius không có định hướng nào. Một bộ sưu tập các mặt tròn xoay, mặt kẻ và mặt ống, cùng một mục về lưới và pháp tuyến bằng máy tính, khép lại chương. Các chương sau đo độ dài, diện tích và độ cong trên các mặt được định nghĩa ở đây.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định nghĩa mặt chính quy, và kiểm tra nó bằng các bản đồ cho mặt cầu, mặt xuyến và dải Möbius;
- chứng minh rằng đồ thị của các hàm trơn và tập mức của các giá trị chính quy là các mặt chính quy, và mọi mặt chính quy địa phương là một đồ thị;
- chứng minh rằng một phép đổi tham số là một vi phôi, và định nghĩa các hàm trơn và ánh xạ trơn trên các mặt;
- mô tả mặt phẳng tiếp xúc theo ba cách, tính nó cho đồ thị, tập mức và bản đồ, và tính vi phân của một ánh xạ trơn;
- chứng minh rằng một mặt định hướng được đúng khi nó có một tập bản đồ với các Jacobi dương, và các tập mức là định hướng được;
- viết các mặt tròn xoay, mặt kẻ và mặt ống dưới dạng mặt chính quy, và tìm nơi chúng không còn chính quy;
- tính pháp tuyến và lưới của một bản đồ, kiểm tra tính chính quy trên một lưới và ước lượng diện tích, và nói được những gì các phép kiểm tra này không chứng minh.

## Kiến thức cần có

Từ cuốn N2 bạn cần các tập [[open-set|mở]], các tập [[compact-set|compact]] và các tập [[path-connected|liên thông đường]] (@prop:path-connected-ivt), tính liên tục của ánh xạ trên các tập con của $\mathbb{R}^n$ (@def:continuous-rn), và [[jacobian-matrix|ma trận Jacobi]]. Bạn cần định lý hàm ngược (@thm:inverse-function) và định lý [[implicit-function|hàm ẩn]] (@thm:implicit-function) cùng với [[regular-value|các giá trị chính quy]] và [[tangent-space-level-set|các không gian tiếp xúc]] của tập mức. Bạn cũng cần [[diffeomorphism|các vi phôi]], [[regular-surface-patch|các mảnh mặt chính quy]], [[torus|mặt xuyến]], [[surface-of-revolution|các mặt tròn xoay]], [[mobius-band|dải Möbius]] và [[surface-orientation|các định hướng]] của mặt (@def:orientation-surface). Với mặt ống, bạn cần [[frenet-frame|hệ khung Frenet]] của một đường cong và các phương trình của nó (@eq:cur-frenet), từ cuốn N2 và Chương 1. Từ cuốn A1 bạn cần [[cross-product|tích có hướng]] và định thức.

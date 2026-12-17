---
title: Đa tạp trơn
source: content/G4-manifolds/01-smooth-manifolds/index.md
source_hash: "22af8ce7"
translator: agent
reviewed_by: ""
---

Bốn không gian trong @fig:smf-opening là các không gian thử của cuốn sách này. Mặt cầu $S^2$ và mặt xuyến $T^2$ nằm trong $\mathbb{R}^3$, và ta có thể nhìn thấy chúng. Hai không gian còn lại khó hình dung hơn. Mặt phẳng xạ ảnh thực $\mathbb{R}P^2$ là tập các đường thẳng qua $0$ trong $\mathbb{R}^3$, và nhóm các phép quay $SO(3)$ là tập các phép quay của không gian. Hình vẽ $\mathbb{R}P^2$ như một đĩa mà các điểm biên đối nhau là một điểm, và vẽ $SO(3)$ như một quả cầu mà các điểm biên đối nhau là một điểm. Các hình ảnh này không nằm trong $\mathbb{R}^3$ theo một cách tự nhiên. Cả bốn không gian có một điểm chung: gần mỗi điểm, chúng trông như một mảnh của mặt phẳng hay của không gian, và ta có thể làm vi tích phân ở đó.

::: figure fig:smf-opening {fig=g4-smf-opening width=1.0}
Bốn không gian thử. (a) Mặt cầu $S^2$. (b) Mặt xuyến $T^2$. (c) Mặt phẳng xạ ảnh thực: một đĩa mà các điểm biên $p$ và $-p$ được dán với nhau, như các mũi tên tương ứng cho thấy. (d) Nhóm các phép quay: vectơ $t\mathbf{n}$ của quả cầu bán kính $\pi$ là phép quay một góc $t$ quanh trục $\mathbf{n}$, và các điểm biên $\pi\mathbf{n}$ và $-\pi\mathbf{n}$ là cùng một phép quay.
:::

Một bản đồ là một ánh xạ từ một mảnh của một không gian vào một tập mở của $\mathbb{R}^n$. G1 dùng bản đồ để định nghĩa đa tạp tôpô. Để làm vi tích phân, ta cần nhiều hơn: nơi hai bản đồ chồng lên nhau, phép chuyển từ bản đồ này sang bản đồ kia phải trơn. Một họ các bản đồ như vậy là một tập bản đồ trơn, và một đa tạp trơn là một không gian cùng với một tập bản đồ trơn. Chương này đưa ra các định nghĩa, kiểm tra chúng trên bốn không gian thử, và dựng thêm nhiều ví dụ: tích, không gian xạ ảnh, đa tạp Grassmann và đa tạp có biên. Các chương sau làm vi tích phân trên những không gian này.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao một đa tạp phải Hausdorff và đếm được thứ hai, với đường thẳng có hai gốc và đường thẳng dài làm ví dụ;
- tính ánh xạ chuyển của hai bản đồ và kiểm tra xem hai bản đồ có tương thích trơn không;
- mô tả tập bản đồ cực đại của một tập bản đồ trơn, và chứng minh rằng các bản đồ $x$ và $x^3$ của $\mathbb{R}$ cho hai cấu trúc trơn;
- dựng một đa tạp trơn từ một tập hợp và một họ ánh xạ bằng bổ đề bản đồ;
- đưa ra các tập bản đồ trơn cho các tập mở, đồ thị, tích, các mặt cầu $S^n$, các mặt xuyến $T^n$, các không gian xạ ảnh thực và các đa tạp Grassmann;
- mô tả $SO(3)$ bằng trục và góc và bằng phép biến đổi Cayley, và liên hệ nó với $\mathbb{R}P^3$;
- định nghĩa đa tạp có biên và tìm biên và phần trong của nó;
- tính các ánh xạ chuyển và ma trận Jacobi của chúng tại các điểm mẫu bằng một chương trình.

## Kiến thức cần có

Từ G1, bạn cần [[topological-manifold|đa tạp tôpô]] (@def:ury-manifold), [[hausdorff-space|không gian Hausdorff]] (@def:tcpt-hausdorff), [[second-countable|không gian thỏa tiên đề đếm được thứ hai]] (@def:sax-second-countable), [[subspace-topology|tôpô con]] và [[product-topology|tôpô tích]], [[quotient-topology|tôpô thương]] (@def:spq-quotient) và [[orbit-space|không gian quỹ đạo]] (@def:spq-orbit-space), và [[top-homeomorphism|phép đồng phôi]] (@def:tmap-homeomorphism). Từ N2, bạn cần [[smooth-function|ánh xạ trơn]] trên các tập mở của $\mathbb{R}^n$, [[jacobian-matrix|ma trận Jacobi]], [[diffeomorphism|vi phôi]] giữa các tập mở và định lý hàm ngược (@thm:inverse-function). Từ A1, bạn cần [[orthogonal-matrix|ma trận trực giao]] (@prop:orth-matrix-group) và [[determinant|định thức]].

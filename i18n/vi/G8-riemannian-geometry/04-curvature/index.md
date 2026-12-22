---
title: "Độ cong"
source: content/G8-riemannian-geometry/04-curvature/index.md
source_hash: "7e7a3f17"
translator: agent
reviewed_by: ""
---

Trong chương này, $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$ với liên thông Levi-Civita $\nabla$, và với dấu này, mặt cầu đơn vị có độ cong $+1$. Câu hỏi là một mêtric còn lại những gì khi bạn được chọn tọa độ. Tại một điểm, bạn có thể đưa ma trận $(g_{ij})$ về ma trận đơn vị, và làm cho các đạo hàm cấp một của nó bằng không. Các đạo hàm cấp hai thì quá nhiều. @fig:rcur-count đếm chúng.

::: figure fig:rcur-count {fig=g8-rcur-count width=1.0}
Các số mô tả một mêtric tại một điểm. (a) Các giá trị $g_{ij}$, các đạo hàm cấp một và cấp hai của chúng với $n = 2, 3, 4$ (các cột), cùng phần của mỗi nhóm mà một phép đổi tọa độ có thể khử (màu xám). (b) Phần còn lại sau phép đổi tốt nhất, với $n = 2$ đến $6$. Không còn gì trong hai nhóm đầu, và còn $\frac{1}{12} n^2(n^2 - 1)$ số trong nhóm thứ ba.
:::

Với $n = 2$ còn lại một số, và đó là độ cong Gauss. Với $n = 3$ có $6$ số, và với $n = 4$ có $20$ số. Chúng là các thành phần của một tensor.

Các Mục 4.2 đến 4.4 tìm ra tensor này, các giá trị của nó trên các mặt phẳng và các trung bình của nó. Các Mục 4.5 và 4.6 đọc nó từ các hình cầu nhỏ và từ các đa tạp con. Các Mục 4.7 và 4.8 tính nó, và Mục 4.9 chứng minh định lý Gauss-Bonnet.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định xem một mêtric có phẳng không;
- tính độ cong thiết diện, độ cong Ricci và độ cong vô hướng của các tích, các tích cong và các mêtric bảo giác;
- tách tensor độ cong thành phần vô hướng, phần Ricci và phần Weyl của nó;
- đọc độ cong từ các hình cầu nhỏ và từ một dạng cơ bản thứ hai;
- tính độ cong của các mêtric song bất biến và của đáy của một phép ngập Riemann;
- chứng minh định lý Gauss-Bonnet cho một mặt compact trừu tượng.

## Kiến thức cần có

Từ Chương 1 và 2, bạn cần tích cong, [[riemannian-submersion|phép ngập Riemann]], [[levi-civita-connection|liên thông Levi-Civita]] và [[curvature-of-connection|độ cong của một liên thông]]. Từ Chương 3, bạn cần ánh xạ mũ (@def:rgeo-exp), tọa độ chuẩn tắc (@prop:rgeo-normal-coordinates) và các hình cầu nhỏ (@thm:rgeo-locally-shortest). Từ G3, bạn cần [[gauss-curvature|độ cong Gauss]] và [[second-fundamental-form|dạng cơ bản thứ hai]] của một mặt trong $\mathbb{R}^3$. Từ G4, bạn cần định lý Stokes, phân hoạch đơn vị và phép tam giác phân. Từ A2, bạn cần bình phương ngoài của một không gian vectơ.

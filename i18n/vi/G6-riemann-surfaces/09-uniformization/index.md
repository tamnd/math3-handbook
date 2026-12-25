---
title: "Định lý đơn trị hóa"
source: content/G6-riemann-surfaces/09-uniformization/index.md
source_hash: "3a4682d9"
translator: agent
reviewed_by: ""
---

Có rất nhiều mặt Riemann, nhưng chỉ ba trong số đó là đơn liên: mặt cầu $\mathbb{P}^1$, mặt phẳng $\mathbb{C}$ và đĩa $\mathbb{D}$ (@fig:unfm-opening). Đó là định lý đơn trị hóa. Chương này chứng minh định lý bằng các thế vị. Một điện tích điểm trên mặt cho một hàm điều hòa thực, và hàm điều hòa này cho một ánh xạ chỉnh hình vào đĩa. Khi không thể có một điện tích như vậy, một lưỡng cực cho một ánh xạ vào mặt cầu. Từ đó suy ra rằng mỗi mặt Riemann là thương của một trong ba mô hình, và có một mêtric với độ cong hằng.

::: figure fig:unfm-opening {fig=g6-unfm-opening width=1}
Ba mặt Riemann đơn liên. (a) Mặt cầu, với độ cong dương. (b) Mặt phẳng, với độ cong $0$. (c) Đĩa với mêtric hyperbolic của nó, có độ cong âm. Các đường cong là các đường trắc địa trong các mêtric của Mục 9.7, vẽ nét đứt ở mặt sau của mặt cầu.
:::

Mục 9.1 chứng tỏ rằng ba mô hình khác nhau và trình bày kế hoạch của chứng minh. Mục 9.2 định nghĩa các hàm điều hòa dưới trên một mặt, và Mục 9.3 dựng các hàm điều hòa từ chúng. Mục 9.4 xác định những mặt nào có hàm Green, tức là thế vị của một điện tích điểm. Mục 9.5 chứng minh định lý. Mục 9.6 liệt kê các mặt Riemann không được phủ bởi đĩa, và Mục 9.7 nghiên cứu các mêtric bảo giác và chứng minh định lý Picard. Mục 9.8 là một liên kết tới định lý Gauss-Bonnet.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với các hàm điều hòa dưới, và áp dụng nguyên lý cực đại trên một mặt;
- dùng phương pháp Perron để dựng các hàm điều hòa, trên một mặt và trên một lưới với gói Go `uniformize`;
- quyết định với các mặt đơn giản xem chúng có hàm Green hay không;
- giải thích chứng minh của định lý đơn trị hóa trong cả hai trường hợp của nó;
- tìm mô hình phủ một mặt Riemann cho trước;
- tính độ cong của một mêtric bảo giác và các khoảng cách trong nửa mặt phẳng;
- chứng minh định lý Picard nhỏ bằng một ánh xạ phủ.

## Kiến thức cần có

Từ cuốn sách này, bạn cần dạng địa phương của các ánh xạ chỉnh hình (@thm:rsurf-local-normal-form), toán tử $\star$ (@def:sdf-star), ánh xạ chu kỳ (@thm:sdf-period-map) và các vi phân có cực điểm cho trước (@thm:hodg-singularities). Từ N5, bạn cần bài toán Dirichlet và nguyên lý Harnack cho đĩa (@thm:harm-dirichlet-disc, @thm:harm-harnack-principle), định lý ánh xạ Riemann (@thm:rmt-riemann-mapping), bổ đề Schwarz-Pick (@thm:conf-schwarz-pick) và định lý Liouville (@thm:cif-liouville). Từ G5, bạn cần các phép nâng và các không gian phủ đơn liên (@cor:covr-simply-connected-lift, @thm:covr-universal), và từ G4, bạn cần định lý Stokes (@thm:stk-stokes). Không chứng minh nào dùng các Chương 6 đến 8.

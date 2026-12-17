---
title: "Mặt có độ cong hằng và định lý Hilbert"
source: content/G3-curves-and-surfaces/12-constant-curvature/index.md
source_hash: "3c44c235"
translator: agent
reviewed_by: ""
---

Mặt phẳng, mặt trụ và mặt cầu có độ cong Gauss hằng, và một mảnh nhỏ của mỗi mặt có thể trượt trên mặt mà không bị kéo giãn. Chương này hỏi những mặt nào khác có độ cong hằng, và chúng có thể lớn tới đâu. Với $K = 1$ có các mặt hình con suốt và các mặt phình bên cạnh mặt cầu. Với $K = -1$ có mặt giả cầu, mặt được quét bởi một đường tractrix, và @fig:ccs-opening cho thấy một số đường trắc địa của nó. Định lý Minding nói rằng hai mặt có cùng độ cong hằng là đẳng cự địa phương. Vậy mỗi mảnh nhỏ của mặt giả cầu là một mảnh của một mô hình, mặt phẳng hyperbolic, mà ta viết như nửa mặt phẳng trên với mêtric $(du^2 + dv^2)/v^2$.

::: figure fig:ccs-opening {fig=g3-ccs-opening width=1.0}
Trái: mặt giả cầu, với một số đường trắc địa của nó. Phải: cùng các đường trắc địa đó trong nửa mặt phẳng $v > 1$ của mặt phẳng hyperbolic, nơi chúng là các nửa đường tròn có tâm trên trục $u$ và các đường thẳng đứng. Ánh xạ giữa hai hình bảo toàn độ dài và góc.
:::

Nửa sau của chương mang tính toàn cục. Định lý Liebmann nói rằng một mặt compact liên thông có độ cong hằng là một mặt cầu, và một bổ đề của Hilbert về các giá trị cực trị của các độ cong chính cho một chứng minh ngắn. Định lý Hilbert nói rằng không có mặt đầy đủ nào trong không gian có $K = -1$. Vậy mặt phẳng hyperbolic không phải là một mặt trong $\mathbb{R}^3$, và mặt giả cầu phải có một cạnh. Chứng minh đi theo các đường tiệm cận, chúng tạo thành một lưới các hình thoi mà góc của chúng là nghiệm của phương trình sine-Gordon, và nó so sánh hai diện tích. Mục cuối điểm tên những gì đến sau Hilbert: định lý Efimov cho $K \le -\delta < 0$, và định lý Nash và Kuiper, cho các phép nhúng đẳng cự chỉ thuộc lớp $C^1$.

## Mục tiêu

Sau chương này bạn có thể:

- tìm mọi mặt tròn xoay có độ cong hằng $1$, $0$ hoặc $-1$, và tính đường tractrix và mặt giả cầu;
- chứng minh định lý Minding bằng tọa độ cực trắc địa, và viết các phép đẳng cự địa phương tường minh giữa các mặt có cùng độ cong hằng;
- tính độ cong, các đường trắc địa và diện tích các tam giác của nửa mặt phẳng hyperbolic, và ánh xạ mặt giả cầu vào nó;
- chứng minh bổ đề Hilbert, định lý Liebmann và định lý nói rằng một mặt compact có $K > 0$ và độ cong trung bình hằng là một mặt cầu;
- chứng minh rằng các đường tiệm cận của một mặt có $K = -1$ tạo thành một lưới Chebyshev mà góc của nó là nghiệm của phương trình sine-Gordon, và mỗi tứ giác của lưới có diện tích nhỏ hơn $2\pi$;
- theo dõi chứng minh định lý Hilbert và chỉ ra những bước nào được phát biểu mà không chứng minh;
- giải phương trình sine-Gordon trên một lưới, dựng mặt có $K = -1$ từ nghiệm, và kiểm tra độ cong của nó bằng máy tính.

## Kiến thức cần có

Bạn cần mặt tròn xoay và độ cong Gauss $K = -\varphi''/\varphi$ của chúng (@prop:gcv-revolution), dạng cơ bản thứ nhất (@def:ffm-first-fundamental-form) và các phép đẳng cự địa phương (@def:ffm-local-isometry, @thm:ffm-isometry-criterion). Từ Chương 5 bạn cần các độ cong chính (@def:gmap-principal-curvatures), các điểm rốn (@thm:gmap-umbilical) và các đường tiệm cận (@def:gmap-asymptotic). Từ Chương 7 bạn cần các ký hiệu Christoffel, các phương trình Codazzi-Mainardi (@thm:egr-codazzi), công thức Brioschi (@thm:egr-brioschi), các công thức cho $K$ trong tọa độ trực giao và trong tọa độ đẳng nhiệt (@thm:egr-orthogonal, @thm:egr-isothermal) và các mặt trừu tượng (@def:egr-abstract-metric). Từ Chương 8 bạn cần các đường trắc địa (@def:geo-geodesic), ánh xạ mũ (@def:geo-exponential-map) và tọa độ cực trắc địa với phương trình của @thm:geo-jacobi-polar. Các tam giác dùng định lý Gauss-Bonnet địa phương (@thm:lgb-angle-sum). Từ cuốn N1 bạn cần [[hyperbolic-cosine|hàm côsin hyperbolic]] và [[hyperbolic-sine|hàm sin hyperbolic]], và từ cuốn N2 [[surface-of-revolution|mặt tròn xoay]], [[mixed-partial-derivative|đạo hàm riêng hỗn hợp]] và [[surface-area|diện tích của một mặt]].

---
title: Đổi biến
source: content/N2-multivariable-calculus/11-change-of-variables/index.md
source_hash: "509f9f2e"
translator: agent
reviewed_by: ""
---

Diện tích của một hình tròn bán kính $R$ là một tích phân kép, và định lý Fubini cho nó dưới dạng $\int_{-R}^{R} 2\sqrt{R^2 - x^2} \, dx$, một tích phân cần đến phép đổi biến lượng giác. Trong tọa độ cực, hình tròn là hình chữ nhật $0 \le r \le R$, $0 \le \theta \le 2\pi$, và diện tích là $\int_0^{2\pi} \int_0^R r \, dr \, d\theta = \pi R^2$ chỉ trong một dòng. Thừa số $r$ là điều mới. Một hình chữ nhật nhỏ có các cạnh $dr$ và $d\theta$ trong mặt phẳng $(r, \theta)$ biến thành một ô cong nhỏ trong mặt phẳng $(x, y)$ có các cạnh $dr$ và $r \, d\theta$, nên diện tích của nó lớn hơn $r$ lần (@fig:cov-polar-area-element).

::: figure fig:cov-polar-area-element {fig=n2-polar-area-element width=0.6}
Lưới tọa độ cực, với các đường tròn $r = \text{const}$ và các tia $\theta = \text{const}$. Hình chữ nhật cực được tô $r \le \rho \le r + \Delta r$, $\theta \le \phi \le \theta + \Delta\theta$ có các cạnh $\Delta r$ và xấp xỉ $r \, \Delta\theta$, nên diện tích của nó xấp xỉ $r \, \Delta r \, \Delta\theta$. Các hình chữ nhật cực ở xa gốc tọa độ lớn hơn, với cùng $\Delta r$ và $\Delta\theta$.
:::

Với một biến, quy tắc đổi biến nói rằng $\int_{\varphi(a)}^{\varphi(b)} f(x) \, dx = \int_a^b f(\varphi(t)) \, \varphi'(t) \, dt$. Thừa số $\varphi'(t)$ là tỉ lệ mà $\varphi$ kéo giãn độ dài gần $t$. Với nhiều biến, một ánh xạ $\boldsymbol{\Phi}$ kéo giãn các hộp nhỏ thành những hình gần với hình bình hành, và thừa số đo sự thay đổi thể tích là $|\det J_{\boldsymbol{\Phi}}|$, giá trị tuyệt đối của định thức Jacobi. Định lý của chương này nói rằng
$$ \int_{\boldsymbol{\Phi}(D)} f = \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$

Ta bắt đầu với các ánh xạ tuyến tính, nơi A1 đã chứng minh rằng thể tích được nhân với $|\det A|$, rồi chuyển sang tích phân. Sau đó ta phát biểu định lý cho các ánh xạ thuộc lớp $C^1$ có ánh xạ ngược thuộc lớp $C^1$, và chứng minh nó: các hộp nhỏ biến thành những tập gần với các hình bình hành của đạo hàm. Phần còn lại của chương dùng định lý này. Tọa độ cực cho tích phân của $e^{-x^2 - y^2}$ trên mặt phẳng trong vài dòng, và do đó cho một chứng minh thứ hai của $\int e^{-x^2} \, dx = \sqrt\pi$. Tọa độ trụ và tọa độ cầu xử lý các hình trụ, hình nón và quả cầu. Một công thức truy hồi cho thể tích của quả cầu trong $\mathbb{R}^n$, thể tích này tăng đến số chiều 5 rồi giảm về 0. Cuối cùng, các phép đổi biến tuyến tính cho tích phân của $e^{-\mathbf{x} \cdot A \mathbf{x}}$ trên $\mathbb{R}^n$, hằng số của phân phối chuẩn $n$ chiều.

## Mục tiêu

Sau chương này bạn có thể:

- tính thể tích của ảnh của một tập qua một ánh xạ tuyến tính, và đổi biến bằng một ánh xạ tuyến tính trong một tích phân;
- phát biểu định lý đổi biến, giải thích thừa số $|\det J_{\boldsymbol{\Phi}}|$, và theo dõi chứng minh;
- tính tích phân kép và tích phân bội ba trong tọa độ cực, tọa độ trụ và tọa độ cầu;
- tính tích phân của $e^{-x^2}$ trên đường thẳng bằng một tích phân kép trong tọa độ cực;
- tính thể tích của quả cầu đơn vị trong $\mathbb{R}^n$, và giải thích vì sao nó dần tới 0;
- tính các tích phân Gauss trên $\mathbb{R}^n$ với một ma trận đối xứng xác định dương.

## Kiến thức cần có

Bạn cần tích phân trên các tập đo được Jordan và định lý Fubini (@def:jordan-measurable, @def:integral-over-region, @thm:fubini-box, @thm:fubini-region) cùng tích phân suy rộng (@sec:mult-improper) từ Chương 10. Từ Chương 4 bạn cần ma trận Jacobi (@def:jacobian-matrix), và từ Chương 5 bạn cần quy tắc dây chuyền (@thm:chain-rule-rn) cùng các ánh xạ tọa độ cực và tọa độ cầu (@def:polar-map, @def:spherical-map). Chứng minh trong @sec:cov-theorem dùng định lý hàm ngược của Chương 8 (@thm:inverse-function) và bất đẳng thức giá trị trung bình (@thm:mean-value-inequality). Từ A1 bạn cần định thức như một thể tích (@thm:det-volume) và dạng chéo của một ma trận đối xứng (@thm:spectral-real).

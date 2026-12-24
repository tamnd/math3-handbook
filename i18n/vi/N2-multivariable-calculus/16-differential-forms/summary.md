---
title: Tóm tắt
source: content/N2-multivariable-calculus/16-differential-forms/summary.md
source_hash: "607d69f1"
translator: agent
reviewed_by: ""
---

- Bốn định lý của tập này, định lý cơ bản của giải tích cho tích phân đường, định lý Green, định lý Stokes và định lý Gauss, có cùng một hình thức: $\int_{\partial M} \omega = \int_M d\omega$ (@eq:df-stokes-general).
- Một 1-dạng trên một tập mở $U$ cho tại mỗi điểm một hàm tuyến tính trên các vectơ, $\omega = a_1 \, dx_1 + \dots + a_n \, dx_n$ (@def:differential-1-form). Vi phân của một hàm là 1-dạng $df = \sum_i \partial_i f \, dx_i$. Một 1-dạng được lấy tích phân dọc theo một đường cong bằng @eq:df-line-integral, và $\int_{\boldsymbol{\gamma}} df = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a))$.
- Một $k$-dạng là một tổng $\sum_I a_I \, dx_I$ trên các danh sách tăng $I$ (@def:k-form). Giá trị của $dx_I$ trên $k$ vectơ là một định thức $k \times k$, một thể tích có dấu (@eq:df-dx-list). Tích ngoài song tuyến tính và kết hợp, và nó đổi dấu khi hai 1-dạng đổi chỗ cho nhau, nên $\alpha \wedge \alpha = 0$ với một 1-dạng $\alpha$ (@prop:df-wedge-rules).
- Đạo hàm ngoài là $d(a \, dx_I) = da \wedge dx_I$ (@def:exterior-derivative). Trong không gian, nó cho gradient, rot và độ phân kỳ (@eq:df-grad-curl-div). Nó thỏa mãn quy tắc tích @eq:df-d-product và $d(d\omega) = 0$ (@thm:d-squared-zero), điều này chứa $\operatorname{curl} \nabla f = \mathbf{0}$ và $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
- Một dạng là đóng khi $d\omega = 0$ và là khớp khi $\omega = d\eta$ (@def:closed-form, @def:exact-form). Mỗi dạng khớp đều đóng.
- Kéo lùi $\boldsymbol{\varphi}^{*} \omega$ thế $\boldsymbol{\varphi}$ vào các hệ số và đặt $d\varphi_i$ vào chỗ của $dy_i$ (@def:pullback-form). Nó giao hoán với tích ngoài và với $d$ (@thm:pullback-commutes-d). Trên các dạng bậc cao nhất, nó nhân với định thức Jacobi (@eq:df-pullback-det), điều này cho công thức đổi biến trong ngôn ngữ của các dạng (@eq:df-cov-forms).
- Một $k$-lập phương kỳ dị là một ánh xạ trơn $c$ trên $[0, 1]^k$, và $\int_c \omega = \int_{[0,1]^k} c^{*} \omega$ (@def:singular-cube, @def:integral-form-cube). Biên $\partial c$ là xích của $2k$ mặt với các dấu $(-1)^{i + \alpha}$ (@eq:df-cube-boundary).
- Định lý Stokes cho các xích lập phương: $\int_{\partial c} \omega = \int_c d\omega$ (@thm:stokes-cube). Chứng minh chỉ dùng định lý Fubini, định lý cơ bản của giải tích và phép kéo lùi.
- Bổ đề Poincaré: trên một tập mở hình sao, mỗi dạng đóng là khớp. Toán tử nón $K$ cho một dạng $\eta$ với $d\eta = \omega$ (@thm:poincare-lemma-forms, @eq:df-homotopy-formula). Trên các tập có lỗ, điều này không đúng: dạng góc $d\theta$ trên mặt phẳng bỏ đi gốc tọa độ và dạng thông lượng của trường nghịch đảo bình phương trên không gian bỏ đi gốc tọa độ là đóng và không khớp.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $dx_{i}$ | 1-dạng biến một vectơ thành tọa độ thứ $i$ của nó, $dx_i$; với một danh sách tăng $I$, $dx_I$ là tích ngoài của các $dx_i$ với $i$ thuộc $I$ | @sec:df-one-forms |
| $\alpha \wedge \beta$ | tích ngoài của hai dạng vi phân | @sec:df-k-forms |
| $d\omega$ | đạo hàm ngoài của một dạng vi phân $\omega$ | @sec:df-exterior-derivative |
| $\boldsymbol{\varphi}^{*} \omega$ | kéo lùi của một dạng vi phân $\omega$ bởi một ánh xạ trơn $\boldsymbol{\varphi}$ | @sec:df-pullback |
| $\partial A$ | biên của một hình lập phương kỳ dị $A$, tức xích các mặt của nó với các dấu $(-1)^{i + \alpha}$ | @sec:df-stokes-cubes |

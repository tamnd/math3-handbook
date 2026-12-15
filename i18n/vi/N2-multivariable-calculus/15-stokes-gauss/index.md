---
title: Các định lý Stokes và Gauss
source: content/N2-multivariable-calculus/15-stokes-gauss/index.md
source_hash: "bde3ce08"
translator: agent
reviewed_by: ""
---

Định lý Green của Chương 13 có hai dạng. Ở dạng thứ nhất, lưu số của một trường phẳng quanh biên của một miền bằng tích phân của rot vô hướng trên miền đó. Ở dạng thứ hai, thông lượng của trường qua biên bằng tích phân của độ phân kỳ. Chương này nâng cả hai dạng lên không gian.

Dạng thứ nhất trở thành định lý Stokes. Một mặt $S$ trong không gian có một bờ, là một đường cong đóng $\partial S$. Định lý nói rằng lưu số của một trường $\mathbf{F}$ quanh $\partial S$ bằng thông lượng của một trường mới, rot của $\mathbf{F}$, qua $S$:
$$ \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} . $$
Vế trái chỉ phụ thuộc vào bờ. Vậy mọi mặt có cùng bờ, chẳng hạn nửa mặt cầu và hình tròn phẳng của @fig:sg-same-boundary, có cùng thông lượng của $\operatorname{curl} \mathbf{F}$.

::: figure fig:sg-same-boundary {fig=n2-stokes-same-boundary width=0.7}
Hai mặt có cùng đường tròn biên: nửa trên của mặt cầu đơn vị và hình tròn đơn vị trong mặt phẳng $xy$. Cả hai có pháp tuyến hướng lên, được vẽ tại một vài điểm, và đường tròn chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống. Theo định lý Stokes, thông lượng của một rot qua nửa mặt cầu bằng thông lượng qua hình tròn.
:::

Dạng thứ hai trở thành định lý Gauss, còn gọi là định lý divergence. Một khối $E$ có một mặt kín $\partial E$ làm biên. Định lý nói rằng thông lượng của $\mathbf{F}$ ra khỏi $E$ bằng tích phân bội ba của độ phân kỳ trên $E$:
$$ \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E \operatorname{div} \mathbf{F} \, dV . $$
Nó giải thích các con số của Chương 14: thông lượng $4\pi$ của trường nghịch đảo bình phương, và thông lượng 3 ra khỏi hình lập phương đơn vị.

Ta chứng minh định lý Stokes cho một mặt cho bởi một ánh xạ trên một hình chữ nhật, từ định lý Green và quy tắc dây chuyền. Ta chứng minh định lý Gauss cho một hình hộp và cho một khối nằm giữa hai đồ thị, từ định lý Fubini. Các dạng tổng quát, cho các mặt và các khối gồm nhiều mảnh, ta phát biểu cùng với các giả thiết của chúng. Chứng minh đầy đủ của chúng cần ngôn ngữ đa tạp của tập G4. Sau đó ta dùng các định lý trong vật lý: định luật Gauss cho điện trường, và các phương trình nói rằng khối lượng và nhiệt lượng được bảo toàn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính rot và độ phân kỳ của một trường trong không gian, và giải thích chúng như mật độ lưu số và mật độ nguồn;
- phát biểu và chứng minh định lý Stokes cho một mảnh mặt trên một hình chữ nhật, và định hướng biên của một mặt;
- dùng định lý Stokes để thay một tích phân đường bằng một thông lượng, hoặc thay một mặt bằng một mặt dễ hơn có cùng bờ;
- phát biểu và chứng minh định lý Gauss cho một hình hộp và cho một khối sơ cấp, và dùng nó để tính thông lượng;
- suy ra định luật Gauss cho điện trường, phương trình liên tục và phương trình truyền nhiệt;
- chứng minh rằng $\operatorname{curl} \nabla f = \mathbf{0}$ và $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$, và tìm một thế vectơ cho một trường không có độ phân kỳ.

## Kiến thức cần có

Từ Chương 4, bạn cần đạo hàm riêng và gradient (@def:partial-derivative, @def:gradient), và từ Chương 5, quy tắc dây chuyền (@thm:chain-rule-rn). Từ Chương 6, bạn cần định lý Schwarz về các đạo hàm riêng hỗn hợp và toán tử Laplace (@thm:schwarz, @def:harmonic). Từ Chương 10, bạn cần định lý Fubini trên các hình hộp và trên các khối nằm giữa hai đồ thị (@thm:fubini-box, @thm:fubini-region).

Từ Chương 12, bạn cần tích phân đường và trường gradient (@def:line-integral-vector, @thm:gradient-theorem, @thm:poincare-lemma). Từ Chương 13, bạn cần định lý Green (@thm:green-rectangle, @thm:green-general, @prop:green-flux-form). Từ Chương 14, bạn cần mảnh mặt, định hướng và tích phân thông lượng (@def:regular-surface-patch, @def:orientation-surface, @def:flux-integral).

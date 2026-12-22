---
title: Bước đầu về dạng vi phân
source: content/N2-multivariable-calculus/16-differential-forms/index.md
source_hash: "a446ec83"
translator: agent
reviewed_by: ""
---

Định lý gradient, định lý Green, định lý Stokes và định lý Gauss, mỗi định lý đều nói rằng tích phân của một đạo hàm trên một tập bằng một tích phân trên biên của tập đó. Các đạo hàm khác nhau: gradient, rot vô hướng, rot và độ phân kỳ. Các tích phân khác nhau: dọc theo đường cong, trên miền phẳng, qua mặt và trên khối. Chương này viết bốn định lý thành một định lý,
$$ \int_M d\omega = \int_{\partial M} \omega , $$
trong ngôn ngữ của dạng vi phân (@fig:df-stokes-unified).

::: figure fig:df-stokes-unified {fig=n2-stokes-unified width=1.0}
Một định lý với bốn số chiều của tập. Từ trái sang phải: một đường cong với hai điểm mút, một miền phẳng với đường cong biên của nó, một mặt trong không gian với bờ của nó, và một khối với mặt biên của nó. Dưới mỗi hình là dạng $\omega$ được lấy tích phân trên biên: một hàm, 1-dạng $P \, dx + Q \, dy$, một dạng công và một dạng thông lượng. Đạo hàm $d\omega$ được lấy tích phân trên tập.
:::

Một dạng vi phân bậc $k$ là thứ mà ta lấy tích phân trên một tập có số chiều $k$. Một dạng bậc 1 là một biểu thức $P \, dx + Q \, dy + R \, dz$, như trong các tích phân đường của Chương 12. Một dạng bậc 2 đo các hình bình hành nhỏ bằng diện tích có dấu, với tích ngoài $dx \wedge dy = -dy \wedge dx$. Một toán tử $d$ duy nhất, đạo hàm ngoài, biến các dạng bậc $k$ thành các dạng bậc $k + 1$. Trong không gian, nó là gradient, rot hoặc độ phân kỳ, tùy theo bậc. Quy tắc $d(d\omega) = 0$ chứa cả hai đồng nhất thức $\operatorname{curl} \nabla f = \mathbf{0}$ và $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ của Chương 15.

Các dạng ứng xử tốt dưới các ánh xạ trơn. Kéo lùi của một dạng bởi một ánh xạ thế ánh xạ vào dạng, và công thức đổi biến của Chương 11 trở thành phát biểu rằng tích phân bất biến qua phép kéo lùi. Với phép kéo lùi, ta định nghĩa tích phân của một dạng trên ảnh trơn của một hình lập phương, và ta chứng minh định lý Stokes cho các hình lập phương như vậy chỉ bằng một phép tính. Cuối chương, ta phát biểu bổ đề Poincaré, nói rằng trên một tập hình sao, mỗi dạng đóng là khớp. Việc nó không còn đúng trên các tập có lỗ dẫn đến tập G4 Đa tạp.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao bốn định lý của giải tích vectơ có cùng một hình thức, và gọi tên dạng và đạo hàm trong mỗi định lý;
- tính toán với 1-dạng và $k$-dạng, tính giá trị của chúng trên các vectơ, và lấy tích phân một 1-dạng dọc theo một đường cong;
- tính tích ngoài và dùng quy tắc $\beta \wedge \alpha = (-1)^{kl} \alpha \wedge \beta$;
- tính đạo hàm ngoài, chứng minh $d \circ d = 0$, và chuyển grad, rot và div thành $d$ trong $\mathbb{R}^3$;
- tính kéo lùi, và viết công thức đổi biến dưới dạng tính bất biến của một tích phân qua phép kéo lùi;
- lấy tích phân một dạng trên một hình lập phương kỳ dị, tính biên của một hình lập phương, và chứng minh định lý Stokes cho các hình lập phương;
- phát biểu bổ đề Poincaré, và chỉ ra bằng dạng góc rằng một dạng đóng không nhất thiết là khớp.

## Kiến thức cần có

Từ Chương 4 đến 6, bạn cần đạo hàm toàn phần (@def:total-derivative), quy tắc dây chuyền (@thm:chain-rule-rn) và định lý Schwarz về các đạo hàm riêng hỗn hợp (@thm:schwarz). Từ Chương 10 và 11, bạn cần định lý Fubini trên các hình hộp (@thm:fubini-box) và định lý đổi biến (@thm:change-of-variables).

Từ Chương 12, bạn cần tích phân đường (@def:line-integral-vector), định lý gradient (@thm:gradient-theorem), các tập hình sao và bổ đề Poincaré cho trường vectơ (@def:star-shaped, @thm:poincare-lemma). Bạn cũng cần dạng góc (@prop:angle-form-not-exact). Từ Chương 13, bạn cần định lý Green (@thm:green-general), và từ Chương 14, tích phân thông lượng (@def:flux-integral). Từ Chương 15, bạn cần định lý Stokes và định lý Gauss (@thm:stokes-surface, @thm:gauss-general), cùng các quy tắc $\operatorname{curl} \nabla f = \mathbf{0}$ và $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ (@prop:curl-grad-zero, @prop:div-curl-zero). Từ A1, bạn cần định thức như một thể tích có dấu (@def:determinant, @thm:det-volume).

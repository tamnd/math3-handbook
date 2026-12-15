---
title: Nhân tử Lagrange
source: content/N2-multivariable-calculus/09-lagrange/index.md
source_hash: "10177667"
translator: agent
reviewed_by: ""
---

Trên đường tròn $x^2 + y^2 = 2$, tích $xy$ lớn nhất ở đâu? Điểm cần tìm phải nằm trên đường tròn, nên đây không phải là câu hỏi về các điểm tới hạn của Chương 7: gradient của $xy$ chỉ bằng không tại gốc tọa độ, mà gốc tọa độ không nằm trên đường tròn. @fig:lag-tangency cho thấy điều xảy ra thay vào đó. Các đường mức $xy = c$ là các hyperbol. Với $c$ nhỏ chúng cắt đường tròn, và với $c$ lớn chúng không gặp đường tròn. Giá trị lớn nhất của $c$ mà đường tròn đạt tới là $c = 1$, và tại các điểm đạt giá trị đó, hyperbol $xy = 1$ tiếp xúc với đường tròn.

::: figure fig:lag-tangency {fig=n2-lagrange-tangency width=0.5}
Đường tròn $x^2 + y^2 = 2$ và các đường mức của $f(x, y) = xy$. Các đường nét đứt $xy = \pm\tfrac12$ cắt đường tròn. Các đường $xy = 1$ và $xy = -1$ tiếp xúc với đường tròn tại $(\pm 1, \pm 1)$, nơi $f$ đạt giá trị lớn nhất 1 và giá trị nhỏ nhất $-1$ trên đường tròn.
:::

Tại nơi hai đường cong tiếp xúc, chúng có cùng tiếp tuyến, nên các pháp tuyến của chúng cũng trùng nhau. Pháp tuyến của một đường mức có hướng của gradient, theo @prop:chain-gradient-level-set. Vậy tại điểm tốt nhất, gradient của $xy$ và gradient của $x^2 + y^2$ nằm trên một đường thẳng: vectơ này bằng một bội $\lambda$ của vectơ kia. Joseph-Louis Lagrange đã biến hình ảnh này thành một phương pháp. Để tìm các giá trị cực trị của $f$ trên tập $g = c$, hãy giải các phương trình $\nabla f = \lambda \nabla g$ và $g = c$ để tìm điểm và số $\lambda$, gọi là nhân tử. Phương pháp không cần tham số hóa tập đó, và nó dùng được trong mọi số chiều và với nhiều ràng buộc.

Chương này chứng minh phương pháp từ định lý hàm ẩn của Chương 8, trước hết với một ràng buộc và sau đó với nhiều ràng buộc. Chương chỉ ra nơi phương pháp thất bại: tại các điểm mà gradient của ràng buộc bằng không. Sau đó chương dùng phương pháp để tìm hình hộp lớn nhất nằm trong một elipxoit và điểm gần nhất của một đường cong, và để chứng minh bất đẳng thức giữa các trung bình. Các trị riêng của một ma trận đối xứng xuất hiện như các giá trị cực trị của một dạng toàn phương trên mặt cầu. Chương kết thúc với các ràng buộc là bất đẳng thức, $g \le c$, và dấu của nhân tử.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các giá trị cực trị của một hàm trên một đường cong, một mặt hoặc một tập mức, với một hoặc nhiều ràng buộc, bằng phương pháp Lagrange;
- chứng minh định lý Lagrange từ định lý hàm ẩn, và giải thích điều kiện đặt lên gradient của các ràng buộc;
- tìm các điểm mà phương pháp có thể thất bại, và xử lý chúng;
- dùng nhân tử để chứng minh các bất đẳng thức và để tìm các trị riêng của một ma trận đối xứng;
- tìm các giá trị cực trị trên một miền $g \le c$ từ phần trong và biên, với dấu của nhân tử.

## Kiến thức cần có

Từ tập này bạn cần gradient (@def:gradient), quy tắc dây chuyền (@thm:chain-rule-rn), lớp $C^1$ (@def:class-c1-rn), và điểm tới hạn cùng quy tắc Fermat trong $\mathbb{R}^n$ (@def:critical-point, @thm:fermat-rn). Bạn cũng cần định lý hàm ẩn cho hai biến và trong trường hợp tổng quát (@thm:implicit-function-two-variables, @thm:implicit-function), và định lý giá trị cực trị trên các tập compact (@thm:extreme-value-rn). Từ N1 bạn cần quy tắc Fermat cho một biến (@thm:fermat-extremum). Từ A1 bạn cần không gian hàng và không gian null cùng tính trực giao của chúng (@prop:fundamental-orthogonality, @thm:complement), và ma trận đối xứng và dạng toàn phương (@def:symmetric-matrix, @def:quadratic-form, @thm:spectral-real).

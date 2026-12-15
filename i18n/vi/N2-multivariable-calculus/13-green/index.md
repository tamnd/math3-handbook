---
title: Định lý Green
source: content/N2-multivariable-calculus/13-green/index.md
source_hash: "263f91a8"
translator: agent
reviewed_by: ""
---

Định lý cơ bản của giải tích nói rằng $\int_a^b f'(x) \, dx = f(b) - f(a)$. Tích phân của một đạo hàm trên một khoảng chỉ phụ thuộc vào giá trị của hàm tại hai đầu mút, là biên của khoảng. Định lý Green là cùng phát biểu đó ở số chiều cao hơn một. Tích phân kép của một tổ hợp các đạo hàm riêng trên một miền của mặt phẳng chỉ phụ thuộc vào giá trị của trường trên đường cong biên của miền:
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$

@fig:green-circulation-cells cho thấy ý tưởng. Cắt miền thành những hình vuông nhỏ và đi quanh mỗi hình vuông ngược chiều kim đồng hồ. Mỗi cạnh bên trong được dùng hai lần, mỗi lần theo một chiều, nên các đóng góp của nó triệt tiêu nhau. Chỉ còn lại các cạnh trên biên của miền. Với mỗi hình vuông nhỏ, tích phân đường quanh nó gần bằng diện tích của nó nhân với số $\partial Q / \partial x - \partial P / \partial y$ tại tâm của nó, và tổng của các số hạng này là một tổng Riemann của tích phân kép.

::: figure fig:green-circulation-cells {fig=n2-circulation-cells width=0.8}
Một miền được cắt thành các hình vuông của một lưới có cạnh $1/2$. Mỗi hình vuông mang một vòng mũi tên nhỏ ngược chiều kim đồng hồ. Trên một cạnh chung của hai hình vuông, hai mũi tên chỉ ngược chiều nhau và các tích phân đường của chúng triệt tiêu nhau. Đường cong đậm là biên của hợp các hình vuông, với các mũi tên còn lại.
:::

Ta chứng minh định lý trước hết cho một hình chữ nhật, ở đó nó suy ra từ định lý Fubini và định lý cơ bản của giải tích. Rồi ta chứng minh nó cho các miền của Chương 10 bị chặn bởi hai đồ thị theo cả hai hướng, và cho các miền mà ta có thể cắt thành hữu hạn mảnh như vậy. Điều này bao gồm các miền có lỗ, chẳng hạn một hình vành khăn. Định lý tổng quát cho một miền bị chặn bởi một đường cong đóng đơn $C^1$ từng khúc cần định lý đường cong Jordan, và ta phát biểu nó mà không chứng minh. Sau đó ta dùng định lý để tính diện tích bằng tích phân đường, đó là cách hoạt động của một máy đo diện tích và của công thức dây giày cho đa giác. Cuối cùng, ta đọc định lý lần thứ hai, như một phát biểu về thông lượng của một trường qua một đường cong.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu định lý Green và định hướng biên của một miền, kể cả khi miền có lỗ;
- chứng minh định lý cho một hình chữ nhật và cho một miền sơ cấp, và giải thích vì sao các cạnh bên trong triệt tiêu nhau;
- dùng định lý theo cả hai chiều, để tính tích phân đường bằng tích phân kép và tích phân kép bằng tích phân đường;
- tính diện tích của một miền bằng một tích phân đường, và diện tích của một đa giác bằng công thức dây giày;
- tính lưu số của một trường quanh một đường cong và thông lượng của nó qua đường cong, và liên hệ chúng với rot vô hướng và độ phân kỳ.

## Kiến thức cần có

Từ N1, bạn cần định lý cơ bản của giải tích và quy tắc đổi biến (@thm:ftc-second, @thm:substitution). Từ Chương 4, bạn cần các đạo hàm riêng (@def:partial-derivative).

Từ Chương 10, bạn cần tích phân kép trên một hộp và trên một miền, định lý Fubini cho cả hai, và tính cộng tính của tích phân (@def:riemann-integral-box, @def:integral-over-region, @thm:fubini-box, @thm:fubini-region, @prop:volume-additive). Từ Chương 12, bạn cần các trường vectơ và tích phân đường của chúng dọc theo các đường cong $C^1$ từng khúc (@def:vector-field, @def:line-integral-vector), tác động của một phép tham số hóa lại và của một phép đổi chiều (@thm:line-integral-reparametrization), và số vòng quấn (@def:winding-number).

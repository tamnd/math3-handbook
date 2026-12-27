---
title: "Cánh mỏng"
source: content/N24-integral-equations/07-singular-equations/01-siec-opening.md
source_hash: "8bbac660"
translator: agent
reviewed_by: ""
---

Một tấm phẳng dài cắt mặt phẳng của hình vẽ theo đoạn thẳng từ $-1$ đến 1 trên trục $x$. Không khí đến từ bên trái với tốc độ $U$, và hướng của dòng khí tạo với tấm phẳng một góc nhỏ $\alpha$. Vậy ở xa tấm phẳng, vận tốc là $U(\cos\alpha, \sin\alpha)$, và với $\alpha$ nhỏ, ta lấy $U(1, \alpha)$. Không khí không thể đi xuyên qua tấm phẳng, nên phải chảy vòng quanh nó. Ta tìm dòng chảy và tìm lực tác dụng lên tấm phẳng.

Mô hình này không có độ nhớt. Trong một dòng chảy như thế, vận tốc tiếp tuyến của không khí ở phía trên tấm phẳng có thể khác với vận tốc tiếp tuyến ở phía dưới. Bước nhảy giống như một lớp gồm các xoáy nhỏ nằm cạnh nhau trên tấm phẳng, gọi là một *lớp xoáy* (@fig:siec-wing). Gọi $\gamma(t) \, dt$ là cường độ của các xoáy nằm giữa $t$ và $t + dt$, dương nếu các xoáy quay theo chiều kim đồng hồ. Một xoáy cường độ $\kappa$ quay theo chiều kim đồng hồ làm cho không khí chuyển động trên các đường tròn quanh xoáy, với tốc độ $\frac{\kappa}{2\pi r}$ ở khoảng cách $r$. Vậy tại một điểm $x$ của tấm phẳng ở bên phải $t$, các xoáy tại $t$ đẩy không khí xuống dưới, với tốc độ $\frac{\gamma(t) \, dt}{2\pi (x - t)}$. Với $x$ ở bên trái $t$, các xoáy này đẩy không khí lên trên, và cũng công thức ấy đúng nếu tính cả dấu của nó.

Tại tấm phẳng, vận tốc phải nằm ngang. Dòng khí có thành phần thẳng đứng $\alpha U$, và các xoáy phải triệt tiêu thành phần này:
$$ \frac{1}{2\pi} \operatorname{PV} \int_{-1}^1 \frac{\gamma(t)}{x - t} \, dt = \alpha U \qquad (-1 < x < 1) . $$ {#eq:siec-airfoil}
Đây là **phương trình cánh máy bay** (airfoil equation) của tấm phẳng. Giá trị chính có một lý do vật lý: các xoáy ở gần $x$ về hai phía đẩy không khí tại $x$ với cùng một lực theo hai hướng ngược nhau.

::: figure fig:siec-wing {fig=n24-siec-wing width=0.95}
Bên trái: các đường dòng quanh tấm phẳng ứng với nghiệm thứ nhất của @ex:siec-plate và $\alpha = 0.2$. Bên phải: lớp xoáy tạo ra dòng chảy này. Diện tích của một hình tròn cho thấy cường độ $\gamma$. Cường độ này lớn ở mép trước và bằng 0 ở mép sau.
:::

::: example ex:siec-plate (Hai nghiệm)
Ta đã biết hai giá trị chính từ Mục 6.8. Theo @eq:plem-inverse-root,
$$ \operatorname{PV} \int_{-1}^1 \frac{1}{\sqrt{1 - t^2}} \cdot \frac{dt}{t - x} = 0 , \qquad \operatorname{PV} \int_{-1}^1 \frac{t}{\sqrt{1 - t^2}} \cdot \frac{dt}{t - x} = \int_{-1}^1 \frac{dt}{\sqrt{1 - t^2}} = \pi , $$ {#eq:siec-two-integrals}
trong đó giá trị thứ hai suy ra từ giá trị thứ nhất và từ $\frac{t}{t - x} = 1 + \frac{x}{t - x}$. Vậy với mọi số $A$ và $C$, hàm $\gamma(t) = \frac{A t + C}{\sqrt{1 - t^2}}$ cho $\frac{1}{2\pi} \operatorname{PV} \int \frac{\gamma(t)}{x - t} \, dt = -\frac A2$. Do đó @eq:siec-airfoil đúng với $A = -2\alpha U$ và với mỗi $C$. Với $C = 2\alpha U$ và với $C = 0$, ta được
$$ \gamma_1(x) = 2\alpha U \sqrt{\frac{1 - x}{1 + x}} , \qquad \gamma_2(x) = -2\alpha U \, \frac{x}{\sqrt{1 - x^2}} . $$ {#eq:siec-plate-solutions}
:::

Tự nhiên chọn nghiệm nào? Phần toán học của @eq:siec-airfoil không quyết định điều này, nên ta cần thêm một dữ kiện. Trong các thí nghiệm, không khí rời mép sau sắc nhọn một cách êm, và tốc độ ở đó hữu hạn. Quy tắc này là *điều kiện Kutta*. Hàm $\frac{A t + C}{\sqrt{1 - t^2}}$ bị chặn ở gần $x = 1$ chỉ khi $C = -A$, nên điều kiện này chọn $\gamma_1$. Ở mép trước, $\gamma_1$ không bị chặn. Một cánh thật có mép trước tròn, và mô hình tuyến tính sai ở gần điểm này.

## Lực nâng

*Lưu số* của dòng chảy quanh tấm phẳng là tổng của mọi xoáy,
$$ \int_{-1}^1 \gamma_1(x) \, dx = 2\alpha U \int_{-1}^1 \frac{1 - x}{\sqrt{1 - x^2}} \, dx = 2\pi \alpha U . $$ {#eq:siec-circulation}
Theo định luật Kutta-Joukowski, một kết quả vật lý mà ta thừa nhận không chứng minh, lực nâng tác dụng lên một đoạn cánh có độ dài 1 bằng $\rho U$ nhân với lưu số. Ở đây $\rho$ là khối lượng riêng của không khí. Các kỹ sư chia lực nâng cho $\frac12 \rho U^2$ và cho bề rộng của cánh, ở đây là 2. Số thu được là *hệ số lực nâng*
$$ C_L = \frac{\rho U \cdot 2\pi\alpha U}{\frac12 \rho U^2 \cdot 2} = 2\pi\alpha . $$ {#eq:siec-lift}
Với $\alpha = 5^\circ = 0.0873$, hệ số này là $0.548$. Số $2\pi$ không phụ thuộc vào kích thước của tấm phẳng, cũng không phụ thuộc vào tốc độ. Công thức chỉ đúng với $\alpha$ nhỏ. Ở những góc lớn hơn, không khí không còn chảy sát mặt trên của tấm phẳng, và mô hình sai. Về lý thuyết cánh, xem [@glauert1983].

Nghiệm $\gamma_2$ là hàm lẻ, nên lưu số của nó bằng 0, và nghiệm này không cho lực nâng. Nếu không có điều kiện tại mép sau, thì mô hình không trả lời được câu hỏi của ta.

## Ta cần hiểu điều gì

Phương trình @eq:siec-airfoil đặt ra ba câu hỏi.

1. *Những hàm nào được phép?* Các nghiệm không bị chặn, và $\gamma_1$ không bình phương khả tích ở gần $-1$.
2. *Có bao nhiêu nghiệm?* Ta đã tìm được một họ nghiệm với một tham số $C$. Còn có những nghiệm khác không?
3. *Có nghiệm với mỗi vế phải không?* Với một cánh cong, vế phải là một hàm của $x$.

Trên một đường cong kín, các câu trả lời dễ hơn, vì ở đó không có đầu mút và ta dùng được $S^2 = I$. Ta bắt đầu từ trường hợp ấy. Các câu trả lời cho @eq:siec-airfoil có trong Mục 7.5. Ở đó ta cũng tìm lực nâng của các cánh cong.

::: check chk:siec-opening
1. Số $C$ nào trong @ex:siec-plate cho một nghiệm bị chặn ở gần mép trước $x = -1$? Hệ số lực nâng của nghiệm này là bao nhiêu?
2. Có nghiệm nào dạng $\frac{At + C}{\sqrt{1 - t^2}}$ bị chặn ở cả hai mép không?
3. Các nghiệm và $C_L$ thay đổi thế nào nếu bề rộng của tấm phẳng là $2h$ thay cho 2?
:::

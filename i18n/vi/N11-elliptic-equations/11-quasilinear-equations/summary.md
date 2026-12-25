---
title: "Tóm tắt"
source: content/N11-elliptic-equations/11-quasilinear-equations/summary.md
source_hash: "2fe4dbc7"
translator: agent
reviewed_by: ""
---

- Đồ thị của $u$ là một màng xà phòng nếu $\operatorname{div} \frac{\nabla u}{W} = 0$ (@def:eql-minimal-surface). Giữa hai vòng có bán kính $1$ và $R$, với mỗi độ cao không vượt quá $\operatorname{arcosh} R$ có đúng một màng đối xứng tròn (@ex:eql-catenoid).
- Với $Qu = - \sum a_{ij}(\nabla u) \, \partial_{ij} u$, hiệu của hai nghiệm thỏa mãn một phương trình tuyến tính. Vậy ta có thể so sánh các nghiệm, bài toán Dirichlet có nhiều nhất một nghiệm, và $\min g \le u \le \max g$ (@thm:eql-comparison, @cor:eql-unique).
- Giả sử $T$ liên tục và compact. Nếu mọi nghiệm của $x = t \, T(x)$ với $0 \le t \le 1$ nằm trong cùng một hình cầu, thì $T$ có một điểm bất động (@thm:eql-leray-schauder). Với bài toán Dirichlet, chỉ cần một cận trong $C^{1,\gamma}(\bar U)$ cho mọi $tg$ (@thm:eql-reduction).
- Các hàm afin là nghiệm của mọi phương trình $Qu = 0$. Nếu tại mỗi điểm biên có hai mặt phẳng với độ dốc không vượt quá $K$ kẹp sợi dây ở giữa, thì $|u(x) - u(x_0)| \le K |x - x_0|$ (@prop:eql-boundary-gradient). Trên một miền lồi đều với bán kính $R$, điều này đúng với $K = \sup |\nabla g| + R \sup |D^2 g|$ (@lem:eql-bounded-slope).
- Ta cũng có thể so sánh một nghiệm với bản tịnh tiến của nó. Vì thế cận của độ dốc tại biên cũng đúng ở bên trong (@prop:eql-gradient-maximum).
- Nếu $\operatorname{div} \nabla G(\nabla u) = 0$ và $|\nabla u| \le K$, thì các đạo hàm của $u$ là nghiệm của các phương trình tuyến tính với hệ số đo được và bị chặn. Định lý De Giorgi-Nash-Moser cho một cận của $[\nabla u]_\gamma$, tới biên (@thm:eql-gradient-holder).
- Trên một miền trơn và lồi đều, mỗi sợi dây trơn mang đúng một màng. Màng này trơn, và nó có diện tích nhỏ nhất trong mọi đồ thị (@thm:eql-minimal-surface). Điều này cũng đúng với mọi mật độ $G$ có ma trận $D^2 G$ xác định dương (@cor:eql-divergence-type).
- Trên hình vành khăn $1 < |x| < R$, không màng nào có độ cao $0$ ở vòng ngoài vượt lên trên $\operatorname{arcosh} R$ (@prop:eql-annulus). Một màng không thể bám vào một điểm riêng lẻ (@cor:eql-puncture). Một vế phải mạnh cũng có thể làm cho bài toán không có nghiệm (@ex:eql-one-dimension).
- Phép lặp đóng băng hệ số làm giảm diện tích trong mỗi bước, và ở cuối, mỗi bước nhân sai số với một thừa số không vượt quá $\frac{M^2}{1 + M^2}$ (@prop:eql-frozen, @eq:eql-frozen-rate). Với phương pháp Newton, sai số mới có cỡ bình phương của sai số cũ. Cả hai phương pháp cũng tìm được một cực tiểu trên lưới khi phương trình không có nghiệm (@ex:eql-no-film).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W$ | số $\sqrt{1 + s^2}$ của một đồ thị có độ dốc $s$, diện tích của nó trên một đơn vị diện tích | @sec:eql-opening |
| $\mathcal{A}(u)$ | diện tích đồ thị của hàm $u$ | @eq:eql-area |
| $c$ | hằng số của một màng giữa hai vòng, lực kéo thẳng đứng của nó chia cho $2 \pi$ | @eq:eql-first-integral |
| $\operatorname{arcosh} x$ | hàm ngược của $\cosh$ với giá trị không âm, bằng $\log\bigl(x + \sqrt{x^2 - 1}\bigr)$ với $x \ge 1$ | @eq:eql-catenoid |
| $Q$ | một toán tử eliptic tựa tuyến tính với các hệ số phụ thuộc vào gradient, viết là Qu | @def:eql-quasilinear |
| $T$ | ánh xạ của định lý Leray-Schauder, với bài toán Dirichlet là nghiệm ứng với các hệ số $a_{ij}(\nabla v)$, viết là $Tv$ | @eq:eql-frozen-problem |
| $l^\pm$ | hai hàm afin kẹp giá trị biên tại một điểm biên | @eq:eql-bounded-slope |
| $K$ | một cận của độ dốc của các mặt phẳng tại biên, và do đó của gradient của nghiệm | @eq:eql-bounded-slope |
| $V_g$ | các hàm liên tục, tuyến tính trên mỗi tam giác của một lưới và có giá trị biên cho trước | @sec:eql-computing |

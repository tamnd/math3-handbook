---
title: Quy tắc dây chuyền
source: content/N2-multivariable-calculus/05-chain-rule/index.md
source_hash: "3ff0f1c1"
translator: agent
reviewed_by: ""
---

Một người đi bộ đi theo một con đường trên sườn đồi. Độ cao của mặt đất là một hàm $f(x, y)$ của vị trí, và vị trí là một hàm $\boldsymbol{\gamma}(t)$ của thời gian. Người đó leo lên nhanh đến mức nào? Với một biến, quy tắc dây chuyền của N1 trả lời những câu hỏi như vậy bằng tích của hai đạo hàm. Với nhiều biến, các đạo hàm là ánh xạ tuyến tính, và tích trở thành phép hợp. @fig:chain-curve cho câu trả lời với một con đường: tốc độ leo là tích vô hướng của gradient của độ cao với vận tốc của người đi bộ.

::: figure fig:chain-curve {fig=n2-chain-curve width=0.95}
Một hàm dọc theo một đường cong. (a) Các đường mức $x^2 + 2y^2 = c$ (các elip), đường tròn đơn vị $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$, và tại $\boldsymbol{\gamma}(\pi/4)$ là gradient $\nabla f$ và vận tốc $\boldsymbol{\gamma}'$. Ở đó đường tròn cắt các đường mức theo hướng đi ra, nên $f$ tăng. (b) Đồ thị của $\varphi(t) = f(\boldsymbol{\gamma}(t)) = 1 + \sin^2 t$, với tiếp tuyến có hệ số góc $\nabla f \cdot \boldsymbol{\gamma}' = 1$ tại $t = \pi/4$.
:::

Chương này chứng minh quy tắc dây chuyền cho đạo hàm toàn phần. Nó viết quy tắc theo ba cách: như phép hợp các ánh xạ tuyến tính, như tích các ma trận Jacobi, và ở dạng cổ điển với các tổng theo các biến trung gian. Với quy tắc này ta tính đạo hàm dọc theo các đường cong và chứng minh rằng gradient trực giao với các tập mức. Định lý giá trị trung bình của N1 vẫn đúng cho các hàm nhận giá trị thực, nhưng với các ánh xạ vào $\mathbb{R}^m$ chỉ còn lại một bất đẳng thức, và bất đẳng thức này là công cụ mà các chương sau sử dụng. Đồng nhất thức Euler cho các hàm thuần nhất là một ứng dụng đầu tiên. Chương kết thúc với tọa độ cực, tọa độ trụ, tọa độ cầu và các ma trận Jacobi của chúng.

## Mục tiêu

Sau chương này bạn có thể:

- tính đạo hàm của một hàm hợp như phép hợp các ánh xạ tuyến tính và như tích các ma trận Jacobi;
- dùng dạng cổ điển của quy tắc dây chuyền với một cây các biến, và lấy đạo hàm của một hàm dọc theo một đường cong;
- chặn độ thay đổi của một ánh xạ bằng bất đẳng thức giá trị trung bình, và biết khi nào cận này không còn đúng;
- kiểm tra tính thuần nhất của một hàm bằng đồng nhất thức Euler;
- chuyển đổi giữa tọa độ Descartes, tọa độ cực, tọa độ trụ và tọa độ cầu, và biến đổi các đạo hàm riêng.

## Kiến thức cần có

Từ Chương 4 bạn cần đạo hàm toàn phần và ma trận Jacobi (@def:total-derivative, @def:jacobian-matrix, @thm:jacobian-represents-derivative), gradient (@def:gradient), và sự kiện rằng các đạo hàm riêng liên tục cho một đạo hàm (@thm:c1-implies-differentiable). Từ Chương 1 bạn cần chuẩn toán tử (@def:operator-norm) và bất đẳng thức @eq:rn-operator-inequality của nó, và từ Chương 2 các tập lồi và liên thông đường (@def:path-connected). Từ A1 bạn cần tích ma trận và liên hệ của nó với phép hợp (@def:matrix-product, @thm:composition-matrix), và định thức của một tích (@thm:det-product). Từ N1 bạn cần quy tắc dây chuyền và định lý giá trị trung bình (@thm:chain-rule, @thm:mean-value, @prop:zero-derivative-constant).

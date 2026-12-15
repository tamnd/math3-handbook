---
title: Đạo hàm riêng và đạo hàm toàn phần
source: content/N2-multivariable-calculus/04-total-derivative/index.md
source_hash: "84f98928"
translator: agent
reviewed_by: ""
---

Một hàm một biến có đạo hàm, một con số duy nhất cho hệ số góc của đồ thị của nó. Một hàm hai biến có đồ thị là một mặt, và một mặt có độ dốc theo mỗi hướng. Trong chương này ta tìm khái niệm đạo hàm đúng đắn cho một ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$.

@fig:tot-tangent-plane cho thấy đồ thị của một hàm hai biến và mặt phẳng gần nó nhất ở gần một điểm. Mặt phẳng này là đồ thị của xấp xỉ tuyến tính của hàm, và ánh xạ tuyến tính trong đó là đạo hàm của hàm tại điểm đó.

::: figure fig:tot-tangent-plane {fig=n2-tangent-plane width=0.75}
Đồ thị của $f(x, y) = 1.8 - x^2/2 - 0.4\,y^2$ và mặt phẳng tiếp xúc của nó tại điểm nằm trên $(0.4, -0.5)$, là $z = 1.62 - 0.4\,(x - 0.4) + 0.4\,(y + 0.5)$. Gần điểm đó mặt phẳng và đồ thị ở gần nhau, và chúng tách xa nhau khi ta đi ra xa điểm đó.
:::

Ý tưởng đầu tiên là mỗi lần chỉ di chuyển dọc theo một trục. Điều này cho các đạo hàm riêng, và tổng quát hơn là các đạo hàm theo hướng. Chúng dễ tính, nhưng chúng nói quá ít: một hàm có thể có mọi đạo hàm riêng tại một điểm mà vẫn nhảy tại đó. Khái niệm đúng đắn đến từ N1, nơi $f'(a)$ là con số làm cho $f(a) + f'(a)h$ là xấp xỉ tuyến tính tốt nhất của $f(a + h)$. Với một ánh xạ của $\mathbb{R}^n$ ta giữ lại phép xấp xỉ và thay con số bằng một ánh xạ tuyến tính. Ánh xạ tuyến tính này là đạo hàm toàn phần. Ma trận của nó là ma trận các đạo hàm riêng, và với một hàm có giá trị trong $\mathbb{R}$ nó là gradient, vectơ chỉ theo hướng tăng nhanh nhất.

## Mục tiêu

Sau chương này bạn có thể:

- tính đạo hàm riêng, đạo hàm theo hướng, gradient và ma trận Jacobi;
- giải thích bằng một ví dụ vì sao các đạo hàm riêng không làm cho một hàm khả vi;
- chứng minh từ định nghĩa rằng một ánh xạ khả vi, và dùng sự kiện rằng các đạo hàm riêng liên tục làm cho nó khả vi;
- tìm hướng tăng nhanh nhất của một hàm và mặt phẳng tiếp xúc của một đồ thị.

## Kiến thức cần có

Từ N1 bạn cần đạo hàm và xấp xỉ tuyến tính của nó (@def:derivative, @prop:linear-approximation), và định lý giá trị trung bình (@thm:mean-value). Từ A1 bạn cần các ánh xạ tuyến tính và ma trận của chúng (@def:linear-map, @thm:matrix-of-map) và tích vô hướng (@def:dot-product).

Từ Chương 1 bạn cần chuẩn, bất đẳng thức Cauchy-Schwarz và chuẩn toán tử (@def:euclidean-norm, @eq:rn-cauchy-schwarz, @def:operator-norm). Từ Chương 2 bạn cần tập mở, giới hạn và tính liên tục trong $\mathbb{R}^n$ (@def:open-set, @def:top-function-limit, @def:continuous-rn).

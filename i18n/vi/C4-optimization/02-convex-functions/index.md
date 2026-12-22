---
title: "Hàm lồi"
source: content/C4-optimization/02-convex-functions/index.md
source_hash: "9d083706"
translator: agent
reviewed_by: ""
---

Ba ngôi làng nằm trên một con đường thẳng, tại các cột cây số 1, 2 và 6. Họ muốn đào một cái giếng trên đường. Giếng nên ở đâu để tổng khoảng cách từ các làng đến giếng là nhỏ nhất? Với giếng tại $x$, tổng đó là
$$ f(x) = \lvert x - 1 \rvert + \lvert x - 2 \rvert + \lvert x - 6 \rvert . $$ {#eq:cvxf-wells}
Đồ thị trong @fig:cvxf-opening là một đường gấp khúc với các góc tại 1, 2 và 6, và độ dốc của nó trên bốn đoạn là $-3$, $-1$, $1$ và $3$. Độ dốc chỉ tăng từ trái sang phải, nên đồ thị chỉ cong lên trên: $f$ là lồi. Cực tiểu nằm tại góc $x = 2$, ngôi làng ở giữa, với $f(2) = 5$.

::: figure fig:cvxf-opening {fig=c4-cvxf-opening width=0.8}
Tổng khoảng cách @eq:cvxf-wells, với miền phía trên đồ thị được tô màu. Năm đường thẳng qua $(2, 5)$ với các độ dốc $-1$, $-\frac12$, $0$, $\frac12$ và $1$ nằm dưới đồ thị. Đường nằm ngang cho thấy $f \ge 5$.
:::

Tại cực tiểu, $f$ không có đạo hàm, nên phép thử $f'(x) = 0$ không áp dụng được. Các đường thẳng nằm dưới đồ thị thay thế nó. Độ dốc của hai đoạn tại $2$ là $-1$ và $1$, nên mỗi đường thẳng qua $(2, 5)$ với độ dốc giữa $-1$ và $1$ nằm dưới đồ thị. Đường nằm ngang là một trong số chúng, và nó chứng minh rằng $f(x) \ge 5$ với mọi $x$. Theo ngôn ngữ của @sec:cvxf-subgradients, $0$ là một dưới gradient của $f$ tại $2$, và điều này chứng tỏ $2$ là một điểm cực tiểu.

Chương này nghiên cứu hàm lồi trên $\mathbb{R}^n$. @sec:cvxf-definition nối chúng với các tập lồi của Chương 1 qua tập trên đồ thị, miền phía trên đồ thị, và @sec:cvxf-operations cùng @sec:cvxf-first-order cho các cách chứng minh tính lồi. @sec:cvxf-strong-smooth chặn mức độ cong của một hàm bằng hai hằng số $\mu$ và $L$, hai hằng số điều khiển tốc độ của các phương pháp gradient ở Chương 6. @sec:cvxf-subgradients bàn về các hàm có góc, @sec:cvxf-conjugate mô tả một hàm lồi bằng các đường thẳng nằm dưới đồ thị của nó, và @sec:cvxf-quasiconvex bàn về các hàm có tập mức dưới lồi.

Các chương trình nằm trong `examples/C4/convfn/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh một hàm là lồi từ định nghĩa, từ tập trên đồ thị của nó, bằng các quy tắc cho tổng, cực đại và hợp, hoặc bằng ma trận Hesse của nó;
- tìm các hằng số $\mu$ và $L$ của một hàm lồi mạnh và trơn, và dùng bổ đề giảm;
- tính dưới gradient và dưới vi phân, và kiểm tra một điểm có là cực tiểu hay không bằng $0 \in \partial f(x)$;
- tính liên hợp của các hàm chuẩn, và dùng bất đẳng thức Fenchel-Young;
- tính một liên hợp trên một lưới trong thời gian tuyến tính;
- quyết định một hàm có tựa lồi hay lõm loga hay không.

## Kiến thức cần có

Từ N1 bạn cần các [[convex-function|hàm lồi]] một biến và bất đẳng thức Jensen (@def:convex-function, @prop:jensen-finite). Từ N2 bạn cần [[gradient|gradient]] và [[hessian-matrix|ma trận Hesse]] (@def:gradient, @def:hessian), bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) và quy tắc Fermat (@thm:fermat-rn). Bạn cũng cần các [[convex-function-rn|hàm lồi]] nhiều biến cùng các phép thử và cực tiểu của chúng (@def:convex-function-rn, @prop:ext-convex-tangent, @prop:ext-convex-hessian, @thm:convex-critical-global), và sự tồn tại cực tiểu của các hàm bức (@prop:ext-coercive-min). Từ N3 bạn cần [[lipschitz-map|ánh xạ Lipschitz]] (@def:mcont-lipschitz). Từ A1 bạn cần các ma trận [[positive-semidefinite|nửa xác định dương]] (@def:positive-semidefinite), thương Rayleigh (@thm:rayleigh), phân tích giá trị kỳ dị (@thm:svd) và [[condition-number|số điều kiện]] (@def:condition-number). Từ A2 bạn cần định lý Courant-Fischer (@thm:man-courant-fischer). Từ Chương 1 bạn cần tổ hợp lồi và tập đa diện (@lem:cvxs-combinations, @prop:cvxs-intersection-halfspaces), phép chiếu, siêu phẳng tách và siêu phẳng tựa (@thm:cvxs-projection, @eq:cvxs-obtuse, @thm:cvxs-separation, @thm:cvxs-supporting).

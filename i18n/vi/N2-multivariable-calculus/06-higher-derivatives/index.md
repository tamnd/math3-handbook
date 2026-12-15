---
title: Đạo hàm cấp cao và công thức Taylor
source: content/N2-multivariable-calculus/06-higher-derivatives/index.md
source_hash: "f85cd463"
translator: agent
reviewed_by: ""
---

Gần một điểm mà mặt đất bằng phẳng, đó là đáy của một thung lũng, đỉnh của một ngọn đồi, hay một đèo núi? Gradient bằng không ở cả ba trường hợp, nên đạo hàm cấp một không phân biệt được chúng. Với một biến, đạo hàm cấp hai quyết định giữa cực tiểu và cực đại. Với hai biến có ba hình dạng, được cho trong @fig:hder-hessian-shapes, và đạo hàm cấp hai là một ma trận: ma trận Hesse của các đạo hàm riêng cấp hai.

::: figure fig:hder-hessian-shapes {fig=n2-hessian-shapes width=0.95}
Ba hình dạng của một hàm bậc hai gần một điểm tới hạn. (a) Một cái bát, $x^2 + y^2$, với ma trận Hesse $\operatorname{diag}(2, 2)$. (b) Một cái chỏm, $-x^2 - y^2$, với $\operatorname{diag}(-2, -2)$. (c) Một yên ngựa, $x^2 - y^2$, với $\operatorname{diag}(2, -2)$: nó đi lên dọc theo trục $x$ và đi xuống dọc theo trục $y$.
:::

Chương này nghiên cứu các đạo hàm riêng cấp cao. Định lý Schwarz chứng tỏ rằng thứ tự của hai đạo hàm riêng không quan trọng khi chúng liên tục, nên ma trận Hesse đối xứng, và một ví dụ của Peano cho thấy điều kiện này là cần thiết. Công thức Taylor của N1 sau đó được chuyển sang nhiều biến, bằng cách thu hẹp lên một đoạn thẳng: trước hết là cấp hai, với ma trận Hesse, rồi đến mọi cấp, với đa chỉ số. Chương kết thúc với toán tử Laplace, là vết của ma trận Hesse, và với các hàm điều hòa, có giá trị bằng trung bình của các giá trị lân cận.

## Mục tiêu

Sau chương này bạn có thể:

- tính các đạo hàm riêng cấp hai và ma trận Hesse, và biết khi nào các đạo hàm riêng hỗn hợp bằng nhau;
- làm việc với các lớp $C^k$ và $C^\infty$ của các hàm nhiều biến;
- viết công thức Taylor cấp hai với ma trận Hesse, và ước lượng sai số của nó;
- viết công thức Taylor cấp cao với đa chỉ số;
- tính toán tử Laplace, kiểm tra tính điều hòa của các hàm, và xấp xỉ toán tử Laplace trên một lưới.

## Kiến thức cần có

Từ Chương 4 bạn cần các đạo hàm riêng và gradient (@def:partial-derivative, @def:gradient), ma trận Jacobi (@def:jacobian-matrix) và lớp $C^1$ (@def:class-c1-rn, @thm:c1-implies-differentiable). Từ Chương 5 bạn cần quy tắc dây chuyền dọc theo một đường cong (@eq:chain-along-curve) và phương pháp đoạn thẳng của @sec:chain-mvt. Từ N1 bạn cần định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange), các lớp $C^k$ một biến (@def:class-ck), và tiêu chuẩn đạo hàm cấp hai (@thm:second-derivative-test). Từ A1 bạn cần dạng toàn phương (@def:quadratic-form) và ma trận đối xứng (@def:symmetric-matrix).

---
title: "Điều kiện tối ưu và định lý KKT"
source: content/C4-optimization/03-optimality-kkt/index.md
source_hash: "ae1b5d49"
translator: agent
reviewed_by: ""
---

Tìm điểm của miền
$$ x^2 + y^2 \le 5 , \qquad y \le 1 $$ {#eq:kkt-running}
tại đó $f(x, y) = -x - 2y$ nhỏ nhất. Miền này là một hình tròn bán kính $\sqrt5$ bị cắt phần trên bởi đường thẳng $y = 1$. Các đường mức $x + 2y = c$ của $f$ là các đường thẳng song song, và $f$ giảm khi $c$ tăng. Trong @fig:kkt-opening, hãy dời một đường mức lên trên và sang phải cho đến khi nó rời khỏi miền. Điểm cuối cùng mà nó chạm tới là góc $(2, 1)$, nơi đường tròn gặp đường thẳng. Vậy giá trị nhỏ nhất là $f(2, 1) = -4$.

::: figure fig:kkt-opening {fig=c4-kkt-opening width=0.75}
Miền @eq:kkt-running, được tô màu, với các đường mức $x + 2y = c$ của hàm mục tiêu cho $c = 0, 2, 4$ và $5$. Đường $c = 4$ chỉ chạm miền tại góc $(2, 1)$. Đường $c = 5$ chạm hình tròn đầy đủ tại $(1, 2)$, nhưng điểm này đã bị cắt bỏ.
:::

Nếu không có nhát cắt, cực tiểu sẽ nằm tại $(1, 2)$, nơi $-\nabla f = (1, 2)$ hướng theo pháp tuyến hướng ra ngoài của đường tròn. Đó là quy tắc Lagrange của N2, Chương 9. Tại góc, hai ràng buộc thỏa mãn với dấu bằng, và quy tắc thay đổi. Vectơ $-\nabla f(2, 1) = (1, 2)$ không là bội của một pháp tuyến, mà là một tổ hợp của cả hai pháp tuyến với các trọng số không âm:
$$ (1, 2) = \tfrac14 \, (4, 2) + \tfrac32 \, (0, 1) . $$
Ở đây $(4, 2)$ là gradient của $x^2 + y^2$ tại $(2, 1)$ và $(0, 1)$ là gradient của $y$. Các trọng số $\frac14$ và $\frac32$ là các nhân tử của hai ràng buộc. Chúng cũng đo giá cả. Nếu nhát cắt dời lên thành $y \le 1 + \varepsilon$, góc mới nằm gần $(2 - \frac{\varepsilon}{2}, 1 + \varepsilon)$, và giá trị nhỏ nhất giảm khoảng $\frac32 \varepsilon$.

Chương này biến hình vẽ thành các định lý. @sec:kkt-problems đặt ra các bài toán và các sự kiện về sự tồn tại của cực tiểu. @sec:kkt-unconstrained nhắc lại các phép thử của N2 khi không có ràng buộc. @sec:kkt-convex-set xét một tập chấp nhận được lồi bằng nón tiếp xúc và nón pháp tuyến. @sec:kkt-theorem chứng minh định lý của Karush, Kuhn và Tucker, định lý mà N2, Mục 9.5 đã phát biểu và chỉ phác thảo chứng minh, và @sec:kkt-second-order bổ sung các điều kiện bậc hai. @sec:kkt-convex chỉ ra rằng với các bài toán lồi, các điều kiện cũng là đủ, và điều kiện Slater làm cho chúng là cần. @sec:kkt-worked giải bốn bài toán bằng các điều kiện.

Các chương trình nằm trong `examples/C4/kkt/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài toán ở dạng chuẩn, và quyết định có tồn tại điểm cực tiểu hay không và bài toán có lồi hay không;
- kiểm tra một điểm có là cực tiểu khi không có ràng buộc bằng gradient và các trị riêng của ma trận Hesse;
- viết điều kiện bậc một trên một tập lồi bằng nón pháp tuyến, và dưới dạng một điểm bất động của phép chiếu;
- kiểm tra một điều kiện chính quy của ràng buộc, viết các điều kiện KKT, và giải chúng theo từng trường hợp của tập tích cực;
- quyết định bằng nón tới hạn một điểm KKT có là điểm cực tiểu địa phương ngặt hay không;
- dùng điều kiện Slater và tính đủ của các điều kiện KKT cho các bài toán lồi;
- giải bài toán danh mục đầu tư của Markowitz và bài toán rót nước.

## Kiến thức cần có

Từ N2 bạn cần [[gradient|gradient]] và [[hessian-matrix|ma trận Hesse]] (@def:gradient, @def:hessian), định lý giá trị cực trị (@thm:extreme-value-rn) và các [[coercive-function|hàm bức]] (@prop:ext-coercive-min). Bạn cũng cần quy tắc Fermat và phép thử đạo hàm bậc hai (@thm:fermat-rn, @thm:second-derivative-test-rn), và các [[lagrange-multiplier|nhân tử Lagrange]] cùng [[lagrange-function|hàm Lagrange]], các đường cong với vận tốc cho trước và nhân tử như một tốc độ biến thiên (@thm:lagrange-several-constraints, @def:lagrange-multiplier, @lem:lag-tangent-curves, @prop:lag-multiplier-rate, @rem:lag-kkt). Từ A1 bạn cần các ma trận [[positive-definite|xác định dương]] và [[positive-semidefinite|nửa xác định dương]] (@def:positive-definite, @def:positive-semidefinite), định lý phổ (@thm:spectral-real) và [[sample-covariance|ma trận hiệp phương sai]]. Từ A2 bạn cần luật quán tính Sylvester (@thm:form-sylvester). Từ Chương 1 bạn cần [[convex-projection|phép chiếu]] lên một tập lồi đóng (@thm:cvxs-projection, @eq:cvxs-obtuse), [[dual-cone|nón đối ngẫu]] (@def:cvxs-dual-cone), bổ đề Farkas và định lý Gordan (@thm:cvxs-farkas, @cor:cvxs-gordan), và sự tách các tập lồi rời nhau (@prop:cvxs-disjoint-separation). Từ Chương 2 bạn cần điều kiện bậc một cho hàm lồi (@thm:cvxf-first-order) và nón pháp tuyến như một dưới vi phân (@eq:cvxf-normal-cone).

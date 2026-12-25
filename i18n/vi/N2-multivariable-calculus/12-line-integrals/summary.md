---
title: Tóm tắt
source: content/N2-multivariable-calculus/12-line-integrals/summary.md
source_hash: "4707bfae"
translator: agent
reviewed_by: ""
---

- Một trường vectơ trên một tập mở $U \subseteq \mathbb{R}^n$ là một ánh xạ $\mathbf{F} \colon U \to \mathbb{R}^n$ đặt một mũi tên tại mỗi điểm (@def:vector-field). Một đường dòng là một đường cong có vận tốc tại mỗi thời điểm bằng mũi tên tại vị trí của nó (@def:flow-line). Trường hấp dẫn là một trường xuyên tâm: nó chỉ về tâm và độ dài của nó chỉ phụ thuộc vào khoảng cách (@ex:li-gravity).
- Một đường cong là trơn từng khúc nếu nó liên tục và thuộc lớp $C^1$ trên mỗi khúc của một phân hoạch (@def:piecewise-smooth-curve). Tích phân đường theo độ dài cung là $\int_{\boldsymbol{\gamma}} f \, ds = \int_a^b f(\boldsymbol{\gamma}(t)) \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ (@def:line-integral-scalar). Nó cho diện tích của một bức rào và khối lượng của một sợi dây.
- Tích phân đường của một trường vectơ là $\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt$ (@def:line-integral-vector). Nó là công của lực $\mathbf{F}$ dọc theo đường cong. Nó tuyến tính theo $\mathbf{F}$ và cộng được theo các khúc của đường cong (@prop:li-rules). Hai đường đi có cùng hai đầu có thể cho các giá trị khác nhau (@ex:li-two-paths). Đừng nhầm lẫn $ds$ và $d\mathbf{r}$ (@pit:li-ds-or-dr).
- Một phép đổi tham số giữ chiều không làm thay đổi tích phân nào. Một phép đổi tham số đảo chiều làm đổi dấu $\int \mathbf{F} \cdot d\mathbf{r}$ nhưng không đổi dấu $\int f \, ds$ (@thm:line-integral-reparametrization). Hai đường cong khác nhau có cùng vết không nhất thiết cho cùng một giá trị (@pit:li-not-reparametrization).
- Định lý gradient: $\int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a))$ (@thm:gradient-theorem). Một trường xuyên tâm $g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ là một gradient (@prop:li-central). Với một lực có hàm thế, động năng cộng thế năng giữ nguyên (@rem:li-energy).
- Một trường là bảo toàn nếu nó là gradient của một hàm thế (@def:conservative-field). Trên một tập mở liên thông đường, điều này xảy ra khi và chỉ khi các tích phân đường chỉ phụ thuộc vào hai đầu, hoặc khi và chỉ khi mọi đường cong đóng cho giá trị 0 (@thm:conservative-iff-path-independent). Một trường bảo toàn thuộc lớp $C^1$ là đóng: $\partial F_i / \partial x_j = \partial F_j / \partial x_i$ (@prop:li-conservative-closed). Trên một tập hình sao, một trường đóng là bảo toàn, và tích phân dọc theo các đoạn thẳng xuất phát từ tâm cho một hàm thế (@thm:poincare-lemma).
- Trường góc $\mathbf{A} = (-y, x) / (x^2 + y^2)$ đóng trên mặt phẳng bỏ đi gốc tọa độ, nhưng tích phân của nó quanh đường tròn đơn vị bằng $2\pi$, nên nó không bảo toàn (@prop:angle-form-not-exact). Một trường đóng không nhất thiết bảo toàn khi tập có một lỗ (@pit:li-closed-not-enough).
- Số vòng quấn $w(\boldsymbol{\gamma}, \mathbf{p}) = \frac{1}{2\pi} \oint_{\boldsymbol{\gamma}} \mathbf{A}_{\mathbf{p}} \cdot d\mathbf{r}$ đếm số lần một đường cong đóng đi quanh $\mathbf{p}$ (@def:winding-number). Nó là một số nguyên (@thm:winding-integer). Nó đổi dấu khi đường cong bị đảo chiều, và nó bằng 0 với các điểm ở xa đường cong (@prop:li-winding-rules).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $ds$ | phần tử độ dài cung của một đường cong, tốc độ nhân dt | @sec:li-integrals |
| $d\mathbf{r}$ | phần tử đường vectơ của một đường cong, vận tốc nhân dt | @sec:li-integrals |
| $\oint$ | một tích phân đường dọc theo một đường cong đóng | @sec:li-reparametrization |
| $\mathbf{A}$ | trường góc $(-y, x)/(x^2 + y^2)$ trên mặt phẳng bỏ đi gốc tọa độ | @sec:li-winding |
| $w(\gamma, \mathbf{p})$ | số vòng quấn của một đường cong đóng quanh một điểm | @sec:li-winding |

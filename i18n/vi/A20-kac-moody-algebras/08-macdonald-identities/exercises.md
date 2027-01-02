---
title: "Bài tập"
source: content/A20-kac-moody-algebras/08-macdonald-identities/exercises.md
source_hash: "fa672724"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác, $\dot{\mathfrak{g}}$ là một đại số Lie đơn với dạng chuẩn hóa, ký hiệu là ký hiệu của @sec:macd-affine, và $\varphi(q) = \prod_{n \ge 1}(1 - q^n)$.

::: exercise exr:macd-pentagonal-exponents {level=1}
Tính các số mũ $j(3j - 1)/2$ của @eq:macd-euler với $j = \pm 1, \pm 2, \pm 3, \pm 4$, cùng với dấu của chúng. So sánh chúng với @eq:macd-euler-expansion.
:::

::: exercise exr:macd-theta-four {level=1}
Đặt $u = q$ và $v = q^3$ trong @eq:macd-triple. Chỉ ra rằng
$$ \prod_{n \ge 1} (1 - q^{4n-3})(1 - q^{4n-1})(1 - q^{4n}) = \sum_{j \in \mathbb{Z}} (-1)^j q^{j(2j - 1)} , $$
và viết cả hai vế đến $q^{15}$.
:::

::: exercise exr:macd-partition-numbers {level=1}
Cho $p(n)$ là số các phân hoạch của $n$, với $p(0) = 1$. Chỉ ra rằng $\varphi(q) \sum_{n \ge 0} p(n) q^n = 1$. Từ @eq:macd-euler, suy ra rằng với $n \ge 1$
$$ p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + p(n - 12) + p(n - 15) - \cdots , $$
với $p(m) = 0$ khi $m < 0$, và tính $p(n)$ với $n \le 12$.
:::

::: exercise exr:macd-rho-sln {level=1}
Với $\mathfrak{sl}_n$, lấy các nghiệm $\varepsilon_i - \varepsilon_j$ trong không gian con $\sum_i y_i = 0$ của $\mathbb{R}^n$, với tích trong chuẩn. Tìm $\dot\rho$, và kiểm tra rằng $|\dot\rho|^2 = n(n^2 - 1)/12$, đúng như bảng của @sec:macd-strange nói.
:::

::: exercise exr:macd-triangular-sum {level=2}
Chỉ ra rằng
$$ \sum_{j \ge 0} q^{j(j+1)/2} = \prod_{n \ge 1} \frac{1 - q^{2n}}{1 - q^{2n-1}} . $$
Đặt $v = -1$ và $u = -q$ trong đồng nhất thức $G = H$ của chứng minh của @cor:macd-jacobi.
:::

::: exercise exr:macd-cube-derivative {level=2}
Đặt $u = q/z$ và $v = z$ trong @eq:macd-triple, và viết kết quả dưới dạng $(1 - z)\,G(z)$. Lấy đạo hàm theo $z$ rồi đặt $z = 1$, và như vậy chứng minh lại @eq:macd-cube. Nói rõ mỗi bước diễn ra trong vành nào.
:::

::: exercise exr:macd-phi8-pairs {level=2}
Viết @eq:macd-eta cho $\mathfrak{sl}_3$ thành một tổng trên các cặp $(a, b) \in \mathbb{Z}^2$, với $\beta = a\alpha_1 + b\alpha_2$. Chỉ ra rằng số mũ là $a + b + 3(a^2 - ab + b^2)$, và viết hệ số thành một đa thức theo $a$ và $b$.
:::

::: exercise exr:macd-phi8-zeros {level=2}
Tìm mọi $n \le 30$ sao cho hệ số của $q^n$ trong $\varphi^8$ bằng $0$. Chỉ ra rằng với mỗi số như vậy, không có $\beta$ nào có $n(\beta) = n$. Với các $n$ không $\equiv 3 \pmod 4$, hãy xét các số $9n + 3$ modulo $5$. Còn lại một $n$, và với $n$ đó, $9n + 3$ chia hết cho $4$.
:::

::: exercise exr:macd-dimensions {level=2}
Liệt kê các số chiều không quá $80$ của các đại số Lie đơn trên $\mathbb{C}$. Đây là các lũy thừa $\varphi^m$ với $m \le 80$ mà @thm:macd-eta bao quát. Những $m \le 80$ nào xuất hiện với hai kiểu khác nhau?
:::

::: exercise exr:macd-trace-sln {level=2}
Với $\mathfrak{sl}_n$, trong các tọa độ của @exr:macd-rho-sln, chỉ ra rằng $\sum_{i < j} (\lambda_i - \lambda_j)^2 = n|\lambda|^2$ với mọi $\lambda$ có $\sum_i \lambda_i = 0$. Giải thích vì sao đây là @eq:macd-trace cho $\mathfrak{sl}_n$.
:::

::: exercise exr:macd-triangular {level=2}
Chỉ ra rằng hệ số của $q^n$ trong $\varphi^3$ khác $0$ khi và chỉ khi $n$ là một số tam giác $j(j + 1)/2$, và khi đó hệ số này bằng $\pm(2j + 1)$.
:::

::: exercise exr:macd-eta-check {level=2 compute=true}
Viết một chương trình tính vế phải của @eq:macd-eta đến $q^{20}$ với mọi kiểu đơn có hạng không quá $4$, và so sánh nó với lũy thừa của $\varphi$. Dùng cận mà @eq:macd-exponent cho với $|\dot\rho + h^\vee\beta|$, và so sánh kết quả của bạn với phép kiểm thử `TestEta`.
:::

::: exercise exr:macd-b2 {level=3}
Lấy $B_2$ với các nghiệm $\pm\varepsilon_1 \pm \varepsilon_2$, $\pm\varepsilon_1$, $\pm\varepsilon_2$, như trong @chk:macd-strange. Đặt $X = 3 + 6a$ và $Y = 1 + 6b$. Chỉ ra rằng
$$ \varphi(q)^{10} = \sum \frac{XY(X^2 - Y^2)}{24}\, q^{(X^2 + Y^2 - 10)/24} , $$
trong đó tổng chạy trên các cặp $(a, b) \in \mathbb{Z}^2$ với $a + b$ chẵn. Tính năm hệ số đầu tiên.
:::

::: exercise exr:macd-cube-root {level=3}
Cho $\omega$ là một căn bậc ba nguyên thủy của đơn vị. Với $\mathfrak{sl}_3$, áp dụng cho @eq:macd-identity đồng cấu $e^\lambda \mapsto \omega^{(\lambda \mid \dot\rho)}$. Chỉ ra rằng vế trái trở thành $\varphi(q^3)^3/\varphi(q)$, và rằng
$$ \frac{\varphi(q^3)^3}{\varphi(q)} = \sum_{a, b \in \mathbb{Z}} q^{3(a^2 - ab + b^2) + a + b} . $$
:::

::: exercise exr:macd-quintuple-triple {level=3}
Chứng minh @eq:macd-quintuple từ tích ba. Nhân vế trái với $\prod_{n \ge 1}(1 - q^{2n})$, và viết kết quả thành tích của hai tổng mà @eq:macd-triple và @eq:macd-jacobi-form cho. Sau đó tính hệ số của mỗi lũy thừa của $z$ bằng @eq:macd-triple thêm một lần nữa.
:::

::: exercise exr:macd-lean-euler {level=2 lean=true}
Mathlib chứng minh định lý số ngũ giác Euler dưới tên `PowerSeries.WithPiTopology.tprod_one_sub_X_pow`, với các hệ số cho bởi `PowerSeries.coeff_pentagonalSeries_pentagonal`. Dùng chúng để chứng minh trong Lean rằng hệ số của $X^5$ trong $\prod_{n \ge 1}(1 - X^n)$ bằng $1$ và hệ số của $X^2$ bằng $-1$, đúng như @eq:macd-euler nói.
:::

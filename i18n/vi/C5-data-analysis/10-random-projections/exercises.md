---
title: "Bài tập"
source: content/C5-data-analysis/10-random-projections/exercises.md
source_hash: "72ea3dc4"
translator: agent
reviewed_by: ""
---

::: exercise exr:jll-mean-variance {level=1}
Cho $f(x) = Gx/\sqrt{k}$ là một phép chiếu ngẫu nhiên Gauss và $x \in \mathbb{R}^d$ cố định. Hãy dùng @eq:jll-chi để chứng minh rằng $\operatorname{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$ và rằng phương sai của $\lVert f(x) \rVert^2$ là $2 \lVert x \rVert^4 / k$. Cần bao nhiêu hàng để độ lệch chuẩn của tỉ số $\lVert f(x) \rVert^2 / \lVert x \rVert^2$ không vượt quá 0.1?
:::

::: exercise exr:jll-million {level=1}
Hãy kiểm tra rằng @eq:jll-bound đòi hỏi 11842 hàng khi $n = 10^6$ và $\varepsilon = 0.1$. Nó đòi hỏi bao nhiêu hàng khi $n = 10^6$ và $\varepsilon = 0.2$, và khi $n = 10^9$ và $\varepsilon = 0.1$? Thay đổi nào tốn nhiều hàng hơn: số điểm gấp một nghìn lần, hay độ méo giảm một nửa?
:::

::: exercise exr:jll-sign-proxy {level=1}
Cho $X$ là một dấu ngẫu nhiên. Hãy chứng minh rằng $X \in \operatorname{subG}(1)$ mà không dùng bổ đề Hoeffding: so sánh chuỗi lũy thừa của $\cosh t$ và của $e^{t^2/2}$ theo từng số hạng.
:::

::: exercise exr:jll-uniform-proxy {level=1}
Cho $U$ có phân phối đều trên $[-1, 1]$.

1. Chứng minh rằng $\operatorname{E} e^{tU} = \sinh(t)/t$ với $t \ne 0$.
2. So sánh chuỗi lũy thừa của $\sinh(t)/t$ và của $e^{t^2/6}$ theo từng số hạng, và chứng minh rằng $U \in \operatorname{subG}(\frac13)$.
3. Chứng minh rằng không có phương sai đại diện nào nhỏ hơn $\frac13$ thỏa mãn.
:::

::: exercise exr:jll-coins {level=1}
Tung một đồng xu cân đối 1000 lần và gọi $S$ là số lần ra mặt ngửa. Hãy dùng @eq:jll-hoeffding để chặn $P(\lvert S - 500 \rvert \ge 50)$. Tìm số nguyên nhỏ nhất $s$ sao cho cận của $P(\lvert S - 500 \rvert \ge s)$ không vượt quá 0.01. So sánh $s$ với độ lệch chuẩn của $S$.
:::

::: exercise exr:jll-variance-proxy {level=2}
Cho $X \in \operatorname{subG}(\sigma^2)$. Hãy khai triển cả hai vế của @eq:jll-subgaussian theo lũy thừa của $t$ gần $t = 0$, và chứng minh rằng $\operatorname{E} X^2 \le \sigma^2$. Chứng minh thêm rằng riêng bất đẳng thức @eq:jll-subgaussian đã buộc $\operatorname{E} X = 0$.
:::

::: exercise exr:jll-tail-moments {level=2}
Cho $X$ là một biến ngẫu nhiên với $P(\lvert X \rvert \ge s) \le 2 e^{-s^2/2}$ với mọi $s \ge 0$. Hãy dùng $\operatorname{E} X^2 = \int_0^\infty 2s \, P(\lvert X \rvert \ge s) \, ds$ để chứng minh rằng $\operatorname{E} X^2 \le 4$. Theo @prop:jll-subgaussian-tail, điều này đúng với mọi $X \in \operatorname{subG}(1)$. @exr:jll-variance-proxy cho cận nào tốt hơn?
:::

::: exercise exr:jll-independence {level=2}
Cho $X$ và $X'$ là các dấu ngẫu nhiên độc lập.

1. Chứng minh rằng $X + X'$ thuộc $\operatorname{subG}(2)$.
2. Chứng minh rằng $X + X = 2X$ có $\operatorname{E} e^{t \cdot 2X} = \cosh 2t$, và rằng $\cosh 2t > e^{t^2}$ với $t \ne 0$ nhỏ. Kết luận rằng $2X$ không thuộc $\operatorname{subG}(2)$.
3. Phương sai đại diện nhỏ nhất của $2X$ là bao nhiêu?
:::

::: exercise exr:jll-signs-mean {level=2}
Cho $R$ là một ma trận $k \times d$ gồm các dấu ngẫu nhiên độc lập, và cho $x \in \mathbb{R}^d$. Chứng minh rằng $\operatorname{E} \lVert Rx \rVert^2 / k = \lVert x \rVert^2$ và rằng
$$ \operatorname{Var} \frac{\lVert Rx \rVert^2}{k} = \frac{2}{k} \Big( \lVert x \rVert^4 - \sum_{j=1}^d x_j^4 \Big) . $$
Hãy so sánh kết quả này với phương sai trong trường hợp Gauss của @exr:jll-mean-variance. Với những $x$ nào thì một phép chiếu dấu giữ nguyên chính xác $\lVert x \rVert^2$?
:::

::: exercise exr:jll-inner-products {level=2}
Cho $f$ là một ánh xạ tuyến tính với $(1 - \varepsilon) \lVert v \rVert^2 \le \lVert f(v) \rVert^2 \le (1 + \varepsilon) \lVert v \rVert^2$ với $v = x + y$ và $v = x - y$. Hãy dùng đẳng thức $4 x^{\mathsf T} y = \lVert x + y \rVert^2 - \lVert x - y \rVert^2$ để chứng minh rằng
$$ \lvert f(x)^{\mathsf T} f(y) - x^{\mathsf T} y \rvert \le \frac{\varepsilon}{2} \big( \lVert x \rVert^2 + \lVert y \rVert^2 \big) . $$
Phải áp dụng @thm:jll-lemma cho tập điểm nào để ánh xạ giữ mọi tích trong $x_i^{\mathsf T} x_j$ của $n$ vectơ đơn vị với sai lệch không quá $\varepsilon$?
:::

::: exercise exr:jll-lean-mgf {level=2 lean=true}
Trong Lean với Mathlib, `gaussianReal μ v` là phân phối chuẩn trên $\mathbb{R}$ với trung bình $\mu$ và phương sai $v \ge 0$. Biểu thức `mgf id P t` là hàm sinh mômen của phân phối $P$ tại $t$. Hãy chứng minh @prop:mgf-normal ở dạng này, rồi trường hợp của phân phối chuẩn tắc, chính là phần 1 của @prop:jll-gaussian-bounded với dấu bằng. Hãy dùng bổ đề `mgf_id_gaussianReal` của Mathlib.

```lean
import Mathlib.Probability.Distributions.Gaussian.Real

open ProbabilityTheory

theorem jll_mgf_normal (μ : ℝ) (v : NNReal) (t : ℝ) :
    mgf id (gaussianReal μ v) t = Real.exp (μ * t + v * t ^ 2 / 2) := by
  sorry

theorem jll_mgf_std_normal (t : ℝ) :
    mgf id (gaussianReal 0 1) t = Real.exp (t ^ 2 / 2) := by
  sorry
```
:::

::: lean exr:jll-lean-mgf
:::

::: exercise exr:jll-chi-best {level=3}
Cho $Q \sim \chi^2(k)$ và $0 < \varepsilon < 1$.

1. Chứng minh rằng hàm $\lambda \mapsto e^{-\lambda (1 + \varepsilon) k} (1 - 2\lambda)^{-k/2}$ trên $(0, \frac12)$ đạt giá trị nhỏ nhất tại $\lambda = \varepsilon / (2(1 + \varepsilon))$. Vậy @eq:jll-chi-upper là cận tốt nhất mà phương pháp Chernoff cho.
2. Làm tương tự cho đuôi dưới, và chứng minh rằng cận tốt nhất là $\exp\big( \frac{k}{2} (\varepsilon + \ln(1 - \varepsilon)) \big)$.
3. Chứng minh rằng cận của đuôi dưới là cận nhỏ hơn, và giải thích vì sao số hạng bậc ba trong @eq:jll-chi-tail đến từ đuôi trên.
:::

::: exercise exr:jll-beta {level=3}
Cho $\beta > 0$ và $k \ge (4 + 2\beta) \ln n / (\varepsilon^2/2 - \varepsilon^3/3)$. Hãy sửa chứng minh của @thm:jll-lemma để chứng minh rằng phép chiếu ngẫu nhiên Gauss thỏa mãn @eq:jll-keep với mọi cặp với xác suất ít nhất $1 - n^{-\beta}$. Điều này đòi hỏi bao nhiêu hàng cho các ảnh bitmap với $\varepsilon = 0.5$ và $\beta = 1$?
:::

::: exercise exr:jll-net-lower {level=3}
Một $\rho$-lưới của quả cầu đơn vị $B$ của $\mathbb{R}^d$ là một tập hữu hạn $T \subseteq B$ sao cho với mỗi $y \in B$ có một $t \in T$ với $\lVert y - t \rVert < \rho$.

1. Hãy so sánh thể tích để chứng minh rằng mỗi $\rho$-lưới của $B$ có ít nhất $\rho^{-d}$ điểm.
2. Sửa chứng minh của @thm:jll-net để chứng minh rằng $B$ có một $\rho$-lưới với nhiều nhất $(1 + 2/\rho)^d$ điểm.
3. Kết luận rằng, với $\rho < 1$ cố định, kích thước nhỏ nhất của một $\rho$-lưới của $B$ tăng theo hàm mũ của $d$.
:::

::: exercise exr:jll-sketch-coefficients {level=3}
Trong bối cảnh của @thm:jll-sketch, cho $\hat r = X \hat b - y$.

1. Chứng minh rằng $X(\tilde b - \hat b)$ trực giao với $\hat r$, và rằng $\lVert X \tilde b - y \rVert^2 = \lVert X (\tilde b - \hat b) \rVert^2 + \lVert \hat r \rVert^2$.
2. Suy ra rằng $\lVert X (\tilde b - \hat b) \rVert^2 \le \frac{2\varepsilon}{1 - \varepsilon} \lVert \hat r \rVert^2$.
3. Dùng giá trị kỳ dị nhỏ nhất của $X$ để chặn $\lVert \tilde b - \hat b \rVert$. Vì sao các hệ số có thể dịch chuyển xa khi $X$ có điều kiện xấu, ngay cả khi phần dư gần như nhỏ nhất?
:::

::: exercise exr:jll-random-subspace {level=4 source=dasgupta2003}
Johnson và Lindenstrauss chiếu lên một không gian con ngẫu nhiên. Lấy một vectơ đơn vị cố định và một không gian con ngẫu nhiên phân phối đều có số chiều $k$. Theo tính đối xứng, bình phương độ dài của hình chiếu trực giao của vectơ lên không gian con có cùng phân phối với $L = y_1^2 + \dots + y_k^2$, trong đó $y = g / \lVert g \rVert$ và $g \in \mathbb{R}^d$ có các phần tử độc lập có phân phối chuẩn tắc. Hãy thừa nhận điều này.

1. Chứng minh rằng $L = Q_1 / (Q_1 + Q_2)$, trong đó $Q_1 \sim \chi^2(k)$ và $Q_2 \sim \chi^2(d - k)$ độc lập, và rằng $\operatorname{E} L = k/d$.
2. Cho $0 < a < 1$. Chứng minh rằng $Q_1 \le (1 + a) k$ và $Q_1 + Q_2 \ge (1 - a) d$ cùng nhau cho $L \le \frac{1 + a}{1 - a} \cdot \frac{k}{d}$.
3. Chọn $a$ với $\frac{1 + a}{1 - a} = 1 + \varepsilon$, và dùng @thm:jll-chi-squared để chặn $P\big( L > (1 + \varepsilon) k/d \big)$. Xử lý đuôi dưới theo cách tương tự.
4. Suy ra một phiên bản của @thm:jll-lemma cho ánh xạ $x \mapsto \sqrt{d/k} \, Px$, trong đó $P$ là phép chiếu trực giao lên một không gian con ngẫu nhiên có số chiều $k$.
:::

::: exercise exr:jll-achlioptas {level=4 source=achlioptas2003}
Cho $r \in \mathbb{R}^d$ có các phần tử là các dấu ngẫu nhiên độc lập, cho $g \in \mathbb{R}^d$ có các phần tử độc lập có phân phối chuẩn tắc, và cho $\lVert x \rVert = 1$. Cho $Y = (r^{\mathsf T} x)^2$.

1. Khai triển $(r^{\mathsf T} x)^{2q}$ và $(g^{\mathsf T} x)^{2q}$ bằng định lý đa thức. Dùng $\operatorname{E} r_j^{2a} = 1 \le \operatorname{E} g_j^{2a}$ và việc các mômen bậc lẻ bằng không để chứng minh rằng $\operatorname{E} Y^q \le \operatorname{E} (g^{\mathsf T} x)^{2q}$ với mỗi $q \ge 1$.
2. Suy ra rằng $\operatorname{E} e^{tY} \le (1 - 2t)^{-1/2}$ với $0 \le t < \frac12$. Kết luận rằng đuôi trên của @thm:jll-chi-squared đúng cho $\lVert Rx \rVert^2$, trong đó $R$ là một ma trận dấu $k \times d$.
3. Chứng minh rằng $\operatorname{E} Y = 1$ và $\operatorname{E} Y^2 \le 3$. Dùng $e^{-u} \le 1 - u + u^2/2$ với $u \ge 0$ để chứng minh rằng $P(\lVert Rx \rVert^2 \le (1 - \varepsilon) k) \le \big( e^{\lambda (1 - \varepsilon)} (1 - \lambda + \frac32 \lambda^2) \big)^k$ với mỗi $\lambda > 0$.
4. Achlioptas chứng minh rằng lựa chọn $\lambda = \varepsilon / (2(1 + \varepsilon))$ làm cho biểu thức này không vượt quá $e^{-k(\varepsilon^2/2 - \varepsilon^3/3)/2}$. Hãy thừa nhận điều này, và chứng minh @prop:jll-signs cho các dấu.
:::

::: exercise exr:jll-bitmaps-draws {level=2 compute=true}
Hãy lặp lại @fig:jll-distortion cho 20 ma trận Gauss và 20 ma trận dấu với các hạt giống khác nhau, tại $k = 40, 80, \dots, 400$. Với mỗi $k$ và mỗi loại, hãy vẽ độ méo nhỏ nhất, độ méo trung vị và độ méo lớn nhất của 20 lần rút, cùng với đường cong của @thm:jll-lemma. Có lần rút nào với 360 hàng có độ méo trên 0.5 không? Một loại ma trận có tốt hơn loại kia không?
:::

## Cùng trao đổi

- Bổ đề đúng với $n$ điểm bất kỳ trong số chiều bất kỳ, nhưng trên các ảnh bitmap thì các thành phần chính giữ khoảng cách tốt hơn. Khi nào bạn sẽ chọn một ánh xạ bỏ qua dữ liệu thay vì một ánh xạ học từ dữ liệu?
- Một phép chiếu ngẫu nhiên cho một câu trả lời khác với mỗi hạt giống. Một kết quả phụ thuộc vào một lần rút ngẫu nhiên có chấp nhận được trong một báo cáo không, và báo cáo nên nói gì về lần rút đó?
- Cận của bổ đề lớn hơn nhiều so với số hàng mà các ảnh bitmap cần. Một bảo đảm cho tập điểm xấu nhất có hữu ích không khi dữ liệu còn xa trường hợp xấu nhất?

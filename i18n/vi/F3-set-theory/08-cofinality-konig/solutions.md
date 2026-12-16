---
title: Lời giải
source: content/F3-set-theory/08-cofinality-konig/solutions.md
source_hash: "db727f24"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cof-cofinality
1. $\operatorname{cf} (\omega \cdot 3 + 2) = 1$, vì đó là một số thứ tự kế tiếp. $\operatorname{cf} \omega^2 = \omega$, với tập đồng cuối gồm các $\omega \cdot n$. $\operatorname{cf} (\omega^\omega + \omega^2) = \omega$, với tập đồng cuối gồm các $\omega^\omega + \omega \cdot n$.
2. Các tập con chứa $\omega$.
3. Cả hai đều đồng cuối: mỗi số nằm dưới một số chẵn lớn hơn và một số nguyên tố lớn hơn.
:::

::: answer chk:cof-regular
1. $\aleph_{17}$ và $\aleph_{\omega + 5}$ là các bản số kế tiếp, nên chúng chính quy. $\operatorname{cf} \aleph_{\omega^2} = \operatorname{cf} \omega^2 = \omega$, nên $\aleph_{\omega^2}$ kỳ dị.
2. $\operatorname{cf} \aleph_{\omega_1 + \omega} = \operatorname{cf} (\omega_1 + \omega) = \omega$.
3. Trong chặn của hợp, nơi ta chọn một đơn ánh từ mỗi $\gamma \in X$ vào $\kappa$.
:::

::: answer chk:cof-konig
1. Ở cột $0$ giá trị được đánh dấu là $0$, nên $d(0) = 1$. Ở cột $1$ giá trị được đánh dấu là $0$, nên $d(1) = 1$. Vậy $d = (1, 1)$.
2. Tổng là $6$ và tích là $24$.
3. Nó chọn $d(i) \in L_i \setminus D_i$, nó dùng việc tích $P$ khác rỗng, và nó so sánh $|S|$ với $|P|$.
:::

::: answer chk:cof-corollaries
1. Theo @cor:cof-cof-power, $\operatorname{cf} 2^{\aleph_1} > \aleph_1$. Theo @prop:cof-aleph-omega, $\operatorname{cf} \aleph_{\omega_1} = \operatorname{cf} \omega_1 = \aleph_1$.
2. Không: $\operatorname{cf} \aleph_{\omega_1} = \aleph_1 > \aleph_0$.
3. @thm:cof-power-cof, với $\operatorname{cf} \aleph_\omega = \aleph_0$.
:::

::: answer chk:cof-continuum
1. Có: $\mathsf{CH}$ là trường hợp $\kappa = \aleph_0$ của $\mathsf{GCH}$.
2. Hàm thứ nhất thỏa cả hai điều kiện: nó không bao giờ giảm, và $\aleph_{n + 2}$ chính quy và lớn hơn $\aleph_n$. Hàm thứ hai giảm, nên nó không thỏa điều kiện thứ nhất.
3. $\aleph_{\omega + 1}$.
:::

::: answer chk:cof-gch
1. $\aleph_\omega^{\aleph_0} = \aleph_{\omega + 1}$ theo phần 2. $\aleph_\omega^{\aleph_\omega} = \aleph_{\omega + 1}$ theo phần 1. $\aleph_1^{\aleph_0} = \aleph_1$ và $\aleph_{\omega_1}^{\aleph_0} = \aleph_{\omega_1}$ theo phần 3, vì $\aleph_0 < \aleph_1$ nằm dưới cả hai độ đồng cuối.
2. Không: $2^{\aleph_0} \ge \aleph_1$.
3. $\aleph_2^{\aleph_0} = \aleph_2 \cdot \aleph_1^{\aleph_0}$, và $\aleph_1^{\aleph_0} = \aleph_1 \cdot 2^{\aleph_0} = 2^{\aleph_0}$. Vậy $\aleph_2^{\aleph_0} = \aleph_2 \cdot 2^{\aleph_0}$.
:::

## Bài tập

::: solution exr:cof-small-ordinals
$0$, $1$, $1$, $\omega$, $\omega$, $\omega$, $\omega$ và $\omega_1$. Với $\omega_1 \cdot 2 = \omega_1 + \omega_1$, một tập con $X$ là đồng cuối đúng khi tập các $\xi$ có $\omega_1 + \xi \in X$ đồng cuối trong $\omega_1$. Vậy $\operatorname{cf} (\omega_1 \cdot 2) = \operatorname{cf} \omega_1 = \omega_1$.
:::

::: solution exr:cof-which-regular
Các bản số $\aleph_0$, $\aleph_5$, $\aleph_{\omega + 1}$ và $\aleph_{\omega_1 + 1}$ là chính quy. Các bản số $\aleph_\omega$ và $\aleph_{\omega \cdot 2}$ kỳ dị, có độ đồng cuối $\aleph_0$. Bản số $\aleph_{\omega_1}$ kỳ dị, có độ đồng cuối $\aleph_1$.
:::

::: solution exr:cof-cofinal-subsets
Chỉ có $\{\omega + n^2 : n < \omega\}$ và $(\omega + \omega) \setminus \omega$ là đồng cuối. Phần tử $\omega + 2$ nằm trên $\{\omega\}$ và $\{\omega + 1\}$, và $\omega$ nằm trên mỗi số chẵn.
:::

::: solution exr:cof-finite-sums
1. $6 < 24$, và $0 < 1$.
2. Cả hai đều bằng $4$.
3. Tổng là $\aleph_0$ và tích là $1$, nên tổng lớn hơn. Trong phần 2 và phần 3, điều kiện $\kappa_i < \lambda_i$ không thỏa.
:::

::: solution exr:cof-cof-cof
Đặt $\theta = \operatorname{cf} \alpha$ và $\eta = \operatorname{cf} \theta$, và cho $f : \theta \to \alpha$ và $g : \eta \to \theta$ là các ánh xạ tăng chặt và đồng cuối. Ánh xạ $f \circ g : \eta \to \alpha$ tăng chặt. Nó đồng cuối: với $\beta < \alpha$, có $\xi < \theta$ với $f(\xi) \ge \beta$, và có $\zeta < \eta$ với $g(\zeta) \ge \xi$, nên $f(g(\zeta)) \ge f(\xi) \ge \beta$. Vậy $\theta \le \eta$. Ngoài ra $\eta \le \theta$, vì $\operatorname{cf} \theta \le \theta$. Vậy $\eta = \theta$.
:::

::: solution exr:cof-aleph-indices
Theo @prop:cof-aleph-omega: $\operatorname{cf} \omega_{\omega + \omega} = \operatorname{cf} (\omega + \omega) = \omega$, và $\operatorname{cf} \omega_{\omega_1} = \operatorname{cf} \omega_1 = \omega_1$. Ngoài ra $\operatorname{cf} \omega_{\omega_\omega} = \operatorname{cf} \omega_\omega = \omega$. Bản số $\omega_{\omega_1 + 1}$ là một bản số kế tiếp, nên nó chính quy, và độ đồng cuối của nó là $\omega_{\omega_1 + 1}$.
:::

::: solution exr:cof-konig-finite
Với $n = 0$, tổng là $0$ và tích là $1$. Giả sử $\sum_{i < n} \kappa_i \le P - 1$, trong đó $P = \prod_{i < n} \lambda_i \ge 1$. Khi đó $\kappa_n \le \lambda_n - 1$, nên
$$\sum_{i \le n} \kappa_i \le P + \lambda_n - 2 \le P \lambda_n - 1,$$
vì $P \lambda_n - P - \lambda_n + 1 = (P - 1)(\lambda_n - 1) \ge 0$.
:::

::: solution exr:cof-omega1-omega
$\omega_1 \cdot \omega$ là cận trên nhỏ nhất của các $\omega_1 \cdot n$, và chúng tạo thành một tập đồng cuối có kiểu $\omega$. Vậy độ đồng cuối của nó là $\omega$. Tiếp theo, $\omega \cdot \omega_1$ là cận trên nhỏ nhất của các $\omega \cdot \xi$ với $\xi < \omega_1$. Mỗi số này đếm được, nên nó nằm dưới $\omega_1$. Vậy $\omega \cdot \omega_1 = \omega_1$, và độ đồng cuối của nó là $\omega_1$.
:::

::: solution exr:cof-compute
1. Mỗi số có độ đồng cuối $\omega$. Với $\omega^2 \cdot 3$: $\omega^2 \cdot 2$, $\omega^2 \cdot 2 + \omega$, $\omega^2 \cdot 2 + \omega \cdot 2$, $\omega^2 \cdot 2 + \omega \cdot 3$. Với $\omega^3 + \omega$: $\omega^3$, $\omega^3 + 1$, $\omega^3 + 2$, $\omega^3 + 3$. Với $\omega^5$: $0$, $\omega^4$, $\omega^4 \cdot 2$, $\omega^4 \cdot 3$. Với $\omega^\omega$: $1$, $\omega$, $\omega^2$, $\omega^3$.
2. Dưới $\omega^\omega$ các số mũ là số tự nhiên. Nếu số mũ cuối là $0$ thì $\alpha$ là một số thứ tự kế tiếp, và độ đồng cuối của nó là $1$. Nếu số mũ đó dương thì $\alpha$ là một số thứ tự giới hạn, và @alg:cof-ordinal cho một dãy đồng cuối có kiểu $\omega$.
:::

::: solution exr:cof-strong-limits
1. $\aleph_0 < \aleph_1$, và $2^{\aleph_0} \ge \aleph_1$.
2. Mục 8.6 chỉ ra rằng $\beth_\omega$ là một bản số giới hạn mạnh. Các $\beth_n$ đồng cuối trong $\beth_\omega$, nên $\operatorname{cf} \beth_\omega = \omega < \beth_\omega$.
3. Mỗi $\lambda < \aleph_\omega$ không vượt quá một $\aleph_n$ nào đó, và $2^{\aleph_n} = \aleph_{n + 1} < \aleph_\omega$.
:::

::: solution exr:cof-successor-countable
Giả sử $X \subseteq \omega_1$ đếm được và đồng cuối. Khi đó $\omega_1 = \bigcup_{\gamma \in X} \gamma$, và mỗi $\gamma \in X$ là một số thứ tự đếm được. Theo @prop:cho-countable-union, hợp đếm được này của các tập đếm được là đếm được. Nhưng $\omega_1$ không đếm được. Chứng minh của @prop:cho-countable-union dùng tiên đề chọn đếm được để chọn, với mỗi $\gamma \in X$, một cách liệt kê $\gamma$.
:::

::: solution exr:cof-aleph-omega-power
1. Tổng không vượt quá $\aleph_0 \cdot \aleph_\omega = \aleph_\omega$. Nó ít nhất bằng $|\bigcup_n \omega_n| = \aleph_\omega$.
2. Định lý König cho $\aleph_\omega = \sum_n \aleph_n < \prod_n \aleph_{n + 1} \le \prod_n \aleph_\omega = \aleph_\omega^{\aleph_0}$.
3. Đây chính là chứng minh của @thm:cof-power-cof với $\kappa = \aleph_\omega$, với các mảnh $\omega_n$ của @fig:cof-konig-pieces.
:::

::: solution exr:cof-continuum-values
$\operatorname{cf} \aleph_{\omega + \omega} = \operatorname{cf} (\omega + \omega) = \omega$, và $\operatorname{cf} 2^{\aleph_0} > \omega$. Tổng quát, các kết quả chứng minh $2^{\aleph_0} \ne \aleph_\alpha$ với $\alpha = 0$ và với mỗi số thứ tự giới hạn $\alpha$ có $\operatorname{cf} \alpha = \omega$. Với một số thứ tự kế tiếp $\alpha$, hoặc một số thứ tự giới hạn $\alpha$ có độ đồng cuối không đếm được, @rem:cof-easton cho một mô hình trong đó $2^{\aleph_0} = \aleph_\alpha$.
:::

::: solution exr:cof-hausdorff-powers
1. Quy nạp theo $n$. Với $n = 0$, $\aleph_0^{\aleph_0} = 2^{\aleph_0} = \aleph_0 \cdot 2^{\aleph_0}$. Khi đó $\aleph_{n + 1}^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n \cdot 2^{\aleph_0} = \aleph_{n + 1} \cdot 2^{\aleph_0}$.
2. Tích của hai bản số vô hạn là bản số lớn hơn (@prop:crd-max).
3. Dưới $\mathsf{GCH}$, $\aleph_n \cdot 2^{\aleph_0} = \aleph_n \cdot \aleph_1$. Số này bằng $\aleph_1$ khi $n = 0$ và bằng $\aleph_n$ khi $n \ge 1$, đúng như phần 1 hoặc phần 3 của @prop:cof-gch-powers nói.
:::

::: solution exr:cof-two-to-aleph-omega
@cor:cof-cof-power với $\kappa = \aleph_\omega$ cho $\operatorname{cf} 2^{\aleph_\omega} > \aleph_\omega$. Nhưng $\operatorname{cf} \aleph_{\omega \cdot 2} = \aleph_0$ và $\operatorname{cf} \aleph_{\omega_1} = \aleph_1$, và cả hai đều không vượt quá $\aleph_\omega$.
:::

::: solution exr:cof-konig-paper
Đặt $\lambda_n = \kappa_{n + 1}$. Khi đó $\kappa_n < \lambda_n$, và @thm:cof-konig cho $\sum_n \kappa_n < \prod_n \kappa_{n + 1}$. Vì $\kappa_0 \ge 1$, ánh xạ thêm giá trị $0$ vào vị trí $0$ là một đơn ánh từ $\prod_n \kappa_{n + 1}$ vào $\prod_n \kappa_n$. Nếu $\kappa_0 = 0$ thì tích $\prod_n \kappa_n$ bằng $0$. Với $\kappa_n = \aleph_n$, dạng yếu cho $\aleph_\omega = \sum_n \aleph_n < \prod_n \aleph_n \le \aleph_\omega^{\aleph_0}$. Phần đọc bài báo không có đáp án cố định.
:::

::: solution exr:cof-hausdorff-paper
1. Sắp thứ tự tốt $L$ nhờ tiên đề chọn. Bằng đệ quy, gọi $x_\xi$ là phần tử nhỏ nhất, theo thứ tự tốt, nằm trên mỗi $x_\eta$ với $\eta < \xi$ theo thứ tự của $L$, và dừng lại khi không còn phần tử nào như thế. Các $x_\xi$ tăng trong $L$, và khi phép đệ quy dừng, không có phần tử nào của $L$ nằm trên tất cả chúng.
2. Các chứng minh của @lem:cof-any-map và @prop:cof-cof-cof vẫn đúng khi thay $\alpha$ bằng $L$.
3. $\operatorname{cf} \mathbb{Q} = \operatorname{cf} \mathbb{R} = \omega$, với tập đồng cuối $\omega$; một tập hữu hạn thì bị chặn. Độ đồng cuối của $\mathbb{Q}$ theo sau là $\omega_1$ là $\omega_1$, vì một tập con đồng cuối phải đồng cuối trong phần $\omega_1$.
:::

::: solution exr:cof-easton-paper
1. Nếu $\kappa \le \lambda$ thì một tập có lực lượng $\lambda$ chứa một tập có lực lượng $\kappa$, nên $2^\kappa \le 2^\lambda$. Điều kiện thứ hai là @cor:cof-cof-power.
2. $(\aleph_2, \aleph_2)$ thỏa cả hai. $(\aleph_3, \aleph_2)$ giảm. Trong $(\aleph_{\omega_1}, \aleph_{\omega_1})$, giá trị tại $\aleph_1$ có độ đồng cuối $\aleph_1$, không lớn hơn $\aleph_1$. $(\aleph_{\omega_1}, \aleph_{\omega_1 + 1})$ thỏa cả hai: $\operatorname{cf} \aleph_{\omega_1} = \aleph_1 > \aleph_0$, và $\aleph_{\omega_1 + 1}$ chính quy.
:::

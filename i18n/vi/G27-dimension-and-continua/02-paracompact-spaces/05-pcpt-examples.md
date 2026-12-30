---
title: "Ví dụ và tích"
source: content/G27-dimension-and-continua/02-paracompact-spaces/05-pcpt-examples.md
source_hash: "030af436"
translator: agent
reviewed_by: ""
---

Định lý Michael cho tính paracompact của các không gian Lindelöf chính quy. Tích thì xấu hơn: tích của hai không gian paracompact có thể không paracompact, còn tích của một không gian paracompact với một không gian compact thì luôn paracompact.

## Không gian Lindelöf và đường thẳng Sorgenfrey

Mục 2.3 đã chỉ ra rằng một không gian Lindelöf chính quy là paracompact (@def:sax-lindelof). Các không gian chính quy có một cơ sở đếm được cũng vậy, và các không gian chính quy σ-compact cũng vậy, vì trong cả hai loại không gian này mỗi phủ mở có một phủ con đếm được.

::: example ex:pcpt-sorgenfrey (Đường thẳng Sorgenfrey là paracompact)
Đường thẳng Sorgenfrey $\mathbb{R}_{\ell}$ là Lindelöf (@prop:sax-sorgenfrey) và chính quy (@sec:sax-normal). Vậy nó paracompact theo điều kiện (2) của @thm:pcpt-michael. Nó cũng Hausdorff, nên nó chuẩn tắc. G1 đã chứng minh điều này theo một cách khác.

Bình phương $\mathbb{R}_{\ell}^2$ của nó là Hausdorff và không chuẩn tắc (@prop:sax-sorgenfrey-plane). Theo định lý Dieudonné, nó không paracompact. Vậy tích của hai không gian Hausdorff paracompact không nhất thiết paracompact. Mục 2.1 đã cho một phủ mở cụ thể của $\mathbb{R}_{\ell}^2$ không có phủ mịn hơn mở hữu hạn địa phương nào.
:::

## Một nhân tử compact

Tích của hai không gian compact là compact (@thm:tcpt-finite-product). Cùng chứng minh đó, với bổ đề ống, vẫn dùng được khi một nhân tử chỉ paracompact.

::: theorem thm:pcpt-product-compact (Tích của paracompact và compact) {lean="none: Mathlib has it as an instance in Mathlib.Topology.Compactness.Paracompact; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Cho $X$ paracompact và $Y$ compact. Khi đó $X \times Y$ paracompact. Nếu $X$ và $Y$ cũng Hausdorff thì $X \times Y$ paracompact và Hausdorff, do đó chuẩn tắc.
:::

::: proof
Cho $\mathcal{W}$ là một phủ mở của $X \times Y$. Cố định $x \in X$. Mỗi điểm $(x, y)$ nằm trong một tập của $\mathcal{W}$, nên nằm trong một hộp mở $G \times H$ bên trong tập đó, với $G$ mở trong $X$ và $H$ mở trong $Y$. Lát cắt $\{ x \} \times Y$ đồng phôi với $Y$, nên nó compact, và hữu hạn hộp mở $G_1 \times H_1, \dots, G_k \times H_k$ như vậy phủ nó. Ở đây ta dùng tính compact của $Y$.

Hợp $N$ của các hộp này là một tập mở chứa lát cắt. Bổ đề ống (@thm:tcpt-tube), một lần nữa nhờ tính compact của $Y$, cho một tập mở $O_x \ni x$ với $O_x \times Y \subseteq N$ (@fig:pcpt-tube). Vậy $O_x \times Y$ được phủ bởi $k$ hộp mở, và mỗi hộp nằm trong một tập của $\mathcal{W}$. Gọi các tập này là $W_{x, 1}, \dots, W_{x, k}$, với $k = k(x)$.

Các tập $O_x$ tạo thành một phủ mở của $X$. Ở đây ta dùng tính paracompact của $X$: cho $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương, và với mỗi $V \in \mathcal{V}$, chọn $x = x(V)$ với $V \subseteq O_x$. Xét các tập mở
$$ (V \times Y) \cap W_{x(V), i} , \qquad V \in \mathcal{V} , \ 1 \le i \le k(x(V)) . $$
Mỗi tập nằm trong một tập của $\mathcal{W}$. Chúng phủ $X \times Y$: nếu $(a, b) \in X \times Y$, chọn $V \ni a$; khi đó $(a, b) \in O_{x(V)} \times Y$, và tập này được phủ bởi các tập $W_{x(V), i}$. Chúng tạo thành một họ hữu hạn địa phương: một điểm $(a, b)$ có một lân cận $M \times Y$, trong đó $M$ chỉ giao hữu hạn tập $V \in \mathcal{V}$, và mỗi $V$ chỉ cho hữu hạn tập.

Nếu $X$ và $Y$ Hausdorff thì $X \times Y$ cũng vậy, và định lý Dieudonné (@thm:metz-paracompact-normal) cho thấy nó chuẩn tắc.
:::

::: figure fig:pcpt-tube {fig=g27-pcpt-tube width=0.8}
Chứng minh của @thm:pcpt-product-compact. Lát cắt $\{ x \} \times Y$ được phủ bởi ba hộp mở $G_i \times H_i$, mỗi hộp nằm trong một tập của $\mathcal{W}$. Ống $O_x \times Y$, được tô màu, nằm trong hợp của chúng. Sau đó một phủ mịn hơn hữu hạn địa phương của phủ bởi các tập $O_x$ cho hữu hạn mảnh trên mỗi tập của nó.
:::

Chứng minh không cần tiên đề tách nào. Mathlib tự động suy ra `ParacompactSpace (X × Y)` từ `[ParacompactSpace X] [CompactSpace Y]`, và cũng không cần giả thiết tách nào. Dieudonné chứng minh định lý này năm 1944 [@dieudonne1944], như Dowker ghi chú trong một bài báo chứng minh kết quả tương tự cho các phủ đếm được [@dowker1951].

Không có tính compact thì định lý sai, như mặt phẳng Sorgenfrey cho thấy. Với một nhân tử compact, định lý cho những không gian paracompact mới từ những không gian cũ: hình trụ $X \times I$ trên mỗi không gian Hausdorff paracompact $X$ là paracompact và Hausdorff. @exr:pcpt-dowker chỉ ra rằng với các phủ đếm được, tính chuẩn tắc của $X \times I$ đã nói lên một điều về $X$.

::: check chk:pcpt-examples
1. Vì sao lát cắt $\{ x \} \times Y$ compact?
2. Tích $[0, \omega_1) \times [0, 1]$ có paracompact không?
3. Chỉ ra rằng $\mathbb{R}_{\ell} \times [0, 1]$ paracompact và Hausdorff.
:::

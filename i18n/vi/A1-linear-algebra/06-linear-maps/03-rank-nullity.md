---
title: Định lý hạng và số khuyết
source: content/A1-linear-algebra/06-linear-maps/03-rank-nullity.md
source_hash: "f2a4f672"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính có thể làm mất thông tin, và có thể bỏ sót một phần tập đích. Hạt nhân đo lượng thông tin bị mất, còn ảnh đo phần mà ánh xạ đạt tới. Khi tập nguồn hữu hạn chiều, kích thước của hai không gian này được liên kết bởi một đẳng thức. Đó là định lý được dùng nhiều nhất về ánh xạ tuyến tính.

::: definition def:rank-of-map (Hạng của ánh xạ tuyến tính)
Cho $T \colon V \to W$ là ánh xạ tuyến tính, với $\operatorname{im} T$ hữu hạn chiều. **Hạng của ánh xạ tuyến tính** $T$ là số chiều của ảnh của nó, $\operatorname{rank} T = \dim \operatorname{im} T$.
:::

::: lean def:rank-of-map
:::

::: definition def:nullity (Số khuyết)
Cho $T \colon V \to W$ là ánh xạ tuyến tính, với $\ker T$ hữu hạn chiều. **Số khuyết** của $T$ là số chiều của hạt nhân của nó, $\dim \ker T$.
:::

::: lean def:nullity
:::

Với ánh xạ của ma trận $A$, ảnh là không gian cột, và theo @alg:pivot-columns-basis, số chiều của nó là số phần tử trụ. Vậy hạng của ánh xạ chính là hạng của ma trận theo @def:rank, và ký hiệu $\operatorname{rank} A$ mang cùng một nghĩa theo cả hai cách hiểu. Hạt nhân là không gian null, và theo @thm:rank-nullity của Chương 2, số chiều của nó là số $n - r$ các nghiệm đặc biệt.

## Định lý

Ở Chương 2, ta đã đếm cho một ma trận: $r$ cột trụ và $n - r$ cột tự do, nên $r + (n - r) = n$. Phép đếm này đúng với mọi ánh xạ tuyến tính, với một chứng minh dùng cơ sở thay cho phần tử trụ.

::: theorem thm:rank-nullity-maps (Định lý hạng và số khuyết)
Cho $V$ là không gian vectơ hữu hạn chiều, và $T \colon V \to W$ là ánh xạ tuyến tính. Khi đó ảnh của $T$ hữu hạn chiều, và
$$ \dim V = \dim \ker T + \dim \operatorname{im} T . $$ {#eq:rank-nullity-maps}
:::

::: proof
Hạt nhân là một không gian con của $V$, nên theo @prop:subspace-dimension, nó có một cơ sở $\mathbf{k}_1, \dots, \mathbf{k}_q$, với $q = \dim \ker T$. Theo @thm:basis-exists, ta có thể bổ sung danh sách độc lập tuyến tính này thành một cơ sở $\mathbf{k}_1, \dots, \mathbf{k}_q, \mathbf{v}_1, \dots, \mathbf{v}_r$ của $V$, nên $\dim V = q + r$. Ta chứng minh rằng $T\mathbf{v}_1, \dots, T\mathbf{v}_r$ là một cơ sở của $\operatorname{im} T$. Khi đó $\dim \operatorname{im} T = r$, và định lý được chứng minh.

Chúng sinh ra ảnh. Mỗi $\mathbf{v}$ thuộc $V$ bằng $\sum a_i\mathbf{k}_i + \sum b_j\mathbf{v}_j$, nên theo @eq:linear-combination-map, $T\mathbf{v} = \sum a_i\,T\mathbf{k}_i + \sum b_j\,T\mathbf{v}_j = \sum b_j\,T\mathbf{v}_j$, vì $T\mathbf{k}_i = \mathbf{0}$.

Chúng độc lập tuyến tính. Giả sử $\sum b_j\,T\mathbf{v}_j = \mathbf{0}$. Khi đó $T(\sum b_j\mathbf{v}_j) = \mathbf{0}$, nên $\sum b_j\mathbf{v}_j$ thuộc hạt nhân, và nó là một tổ hợp $\sum a_i\mathbf{k}_i$. Từ đó $\sum a_i\mathbf{k}_i - \sum b_j\mathbf{v}_j = \mathbf{0}$. Danh sách các $\mathbf{k}_i$ và $\mathbf{v}_j$ là một cơ sở, nên mọi $a_i$ và mọi $b_j$ đều bằng 0.
:::

Chứng minh cho ta nhiều hơn phép đếm. Các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_r$ bổ sung một cơ sở của hạt nhân thành một cơ sở của toàn không gian được $T$ biến thành một cơ sở của ảnh. Vậy $T$ bỏ đi $q$ hướng của hạt nhân và giữ lại $r$ hướng còn lại mà không mất mát gì.

Nói bằng lời: số chiều của tập nguồn bằng số khuyết cộng với hạng. Mỗi chiều của $V$ hoặc bị mất trong hạt nhân, hoặc được giữ lại trong ảnh. Tập đích $W$ không tham gia vào phép đếm, và nó thậm chí có thể vô hạn chiều.

::: example ex:rank-nullity (Đếm số chiều)
1. Phép lấy đạo hàm $D \colon \mathcal{P}_3 \to \mathcal{P}_3$ có hạt nhân là các hằng số và ảnh là $\mathcal{P}_2$: $4 = 1 + 3$.
2. Vết $\mathbb{R}^{2 \times 2} \to \mathbb{R}$ không phải ánh xạ không, nên ảnh của nó là $\mathbb{R}$, có số chiều 1. Hạt nhân của nó có số chiều $4 - 1 = 3$, khớp với ba phần tử tự do $a$, $b$, $c$ của @ex:kernel-image.
3. Ánh xạ $A \mapsto A - A^{\mathsf T}$ trên $\mathbb{R}^{3 \times 3}$ có hạt nhân là tập các ma trận đối xứng, có số chiều 6. Vậy ảnh của nó có số chiều $9 - 6 = 3$. Ảnh nằm trong không gian các ma trận có $A^{\mathsf T} = -A$, không gian này cũng có số chiều 3, nên ảnh chính là toàn bộ không gian đó.
:::

Ví dụ cuối cho thấy cách dùng điển hình của định lý: ta tìm hạt nhân, việc này thường dễ, rồi định lý cho số chiều của ảnh, điều thường khó thấy hơn. @fig:rank-nullity theo dõi các lũy thừa của phép lấy đạo hàm, ở đó cả hai số thay đổi từng bước một.

::: figure fig:rank-nullity {fig=a1-rank-nullity width=0.75}
Hạng và số khuyết của các lũy thừa $D^k$ của phép lấy đạo hàm trên $\mathcal{P}_3$, với $k = 0, \dots, 4$. Hạt nhân của $D^k$ là $\mathcal{P}_{k-1}$, gồm các đa thức bậc nhỏ hơn $k$, và ảnh là $\mathcal{P}_{3-k}$. Mỗi thanh có độ dài $\dim \mathcal{P}_3 = 4$: khi $k$ tăng, mỗi bước số khuyết lấy thêm một chiều từ hạng.
:::

## Điều mà phép đếm ngăn cấm

Định lý hạng và số khuyết loại bỏ nhiều ánh xạ trước cả khi ta nhìn vào chúng. Ảnh của $T$ là một không gian con của $W$, nên số chiều của nó không vượt quá $\dim W$. Hạt nhân bằng $\{\mathbf{0}\}$ khi và chỉ khi số chiều của nó bằng 0.

::: corollary cor:dimension-bounds (Cận của số chiều)
Cho $V$ và $W$ hữu hạn chiều, và $T \colon V \to W$ là ánh xạ tuyến tính. Nếu $T$ là đơn ánh thì $\dim V \le \dim W$. Nếu $T$ là toàn ánh thì $\dim V \ge \dim W$.
:::

::: proof
Nếu $T$ là đơn ánh thì theo @prop:kernel-injective, hạt nhân là $\{\mathbf{0}\}$, nên theo @prop:subspace-dimension, $\dim V = \dim \operatorname{im} T \le \dim W$. Nếu $T$ là toàn ánh thì ảnh là $W$, nên $\dim V = \dim \ker T + \dim W \ge \dim W$.
:::

::: lean cor:dimension-bounds
:::

Vậy một ánh xạ tuyến tính không thể biến $\mathbb{R}^3$ vào $\mathbb{R}^2$ mà không mất mát, và không thể phủ kín $\mathbb{R}^3$ từ $\mathbb{R}^2$. Với ma trận, khẳng định thứ nhất là @cor:more-unknowns của Chương 2: một ma trận cỡ $m \times n$ với $n > m$ có hạt nhân khác $\{\mathbf{0}\}$, nên $A\mathbf{x} = \mathbf{0}$ có nghiệm khác $\mathbf{0}$. Khẳng định thứ hai nói rằng một hệ $A\mathbf{x} = \mathbf{b}$ có nhiều phương trình hơn số ẩn sẽ vô nghiệm với một $\mathbf{b}$ nào đó.

Khi hai số chiều bằng nhau, hai tính chất trở thành một.

::: corollary cor:injective-iff-surjective (Đơn ánh là toàn ánh)
Cho $V$ và $W$ có cùng số chiều hữu hạn $n$, và $T \colon V \to W$ là ánh xạ tuyến tính. Khi đó $T$ là đơn ánh khi và chỉ khi nó là toàn ánh. Đặc biệt, điều này đúng với mọi toán tử trên một không gian hữu hạn chiều.
:::

::: proof
Theo @prop:kernel-injective, $T$ là đơn ánh khi và chỉ khi $\dim \ker T = 0$. Theo @eq:rank-nullity-maps, điều này xảy ra khi và chỉ khi $\dim \operatorname{im} T = n$. Theo @prop:subspace-dimension, một không gian con của $W$ có số chiều $n = \dim W$ là toàn bộ $W$, nên điều này xảy ra khi và chỉ khi $T$ là toàn ánh.
:::

::: lean cor:injective-iff-surjective
:::

Với một ma trận vuông, điều này nói rằng $A\mathbf{x} = \mathbf{b}$ có nghiệm với mọi $\mathbf{b}$ khi và chỉ khi $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{0}$. Sự tồn tại nghiệm với mọi vế phải và tính duy nhất là cùng một tính chất. @thm:invertible-matrix tập hợp điều này cùng các dạng khác của tính khả nghịch.

::: example ex:interpolation-map (Nội suy)
Cho $a_0, a_1, \dots, a_n$ là $n + 1$ số khác nhau, và cho $E \colon \mathcal{P}_n \to \mathbb{R}^{n+1}$ biến $p$ thành bộ giá trị $(p(a_0), \dots, p(a_n))$ của nó. Mỗi giá trị là một phép lấy giá trị, nên $E$ tuyến tính. Nếu $Ep = \mathbf{0}$ thì $p$ có $n + 1$ nghiệm, mà một đa thức bậc không quá $n$ có nhiều hơn $n$ nghiệm thì là đa thức không. Vậy $E$ là đơn ánh. Cả hai không gian đều có số chiều $n + 1$, nên theo @cor:injective-iff-surjective, $E$ cũng là toàn ánh. Do đó với mọi giá trị $b_0, \dots, b_n$, có đúng một đa thức bậc không quá $n$ với $p(a_i) = b_i$ với mọi $i$.
:::

Ta không hề xây dựng đa thức đó. Tính duy nhất, vốn dễ chứng minh, cho ta sự tồn tại mà không tốn công. Lối suy luận này xuất hiện thường xuyên: với một toán tử trên không gian hữu hạn chiều, chứng minh được rằng $T\mathbf{v} = \mathbf{0}$ kéo theo $\mathbf{v} = \mathbf{0}$ là đủ để biết mọi phương trình $T\mathbf{v} = \mathbf{w}$ đều có nghiệm.

::: pitfall pit:infinite-dimension
@cor:injective-iff-surjective cần giả thiết hữu hạn chiều. Trên không gian mọi dãy số, phép dịch phải $R$ là đơn ánh nhưng không là toàn ánh, vì không ảnh nào bắt đầu bằng một thành phần khác không. Phép dịch trái $L$ là toàn ánh nhưng không là đơn ánh, vì $L(1, 0, 0, \dots) = \mathbf{0}$. Phép lấy tích phân $J$ trên không gian $\mathcal{P}$ của mọi đa thức là đơn ánh, nhưng không là toàn ánh.
:::

::: pitfall pit:rank-nullity-target
Định lý hạng và số khuyết đếm số chiều của tập nguồn, không phải của tập đích. Với $T \colon \mathbb{R}^2 \to \mathbb{R}^5$, hạng không vượt quá 2, và $\dim \ker T + \dim \operatorname{im} T = 2$, chứ không phải 5.
:::

Trong thư viện Lean của cuốn sách này, định lý hạng và số khuyết của Chương 2 cho ma trận là định lý `Math3.A1.rank_add_finrank_ker`, còn định lý của mục này cho ánh xạ tuyến tính được suy ra từ `LinearMap.finrank_range_add_finrank_ker` của Mathlib. Mỗi định lý trong hai định lý Lean này nhắc đến định lý kia trong chuỗi tài liệu (docstring) của nó.

::: lean thm:rank-nullity-maps
:::

::: check chk:rank-nullity
1. Ánh xạ tuyến tính $T \colon \mathbb{R}^5 \to \mathbb{R}^3$ là toàn ánh. Hạt nhân của nó có số chiều bằng bao nhiêu?
2. Một ánh xạ tuyến tính từ $\mathcal{P}_4$ vào $\mathbb{R}^{2 \times 2}$ có thể là đơn ánh không?
3. Tìm hạng và số khuyết của ánh xạ $p \mapsto p(1)$ từ $\mathcal{P}_3$ vào $\mathbb{R}$.
:::

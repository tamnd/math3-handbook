---
title: "Xấp xỉ đơn hình"
source: content/G5-algebraic-topology/12-lefschetz/03-lef-simplicial-approximation.md
source_hash: "97273462"
translator: agent
reviewed_by: ""
---

Công thức vết Hopf cần một ánh xạ tế bào, và @thm:cell-approximation cho ta một ánh xạ như vậy sai khác một phép đồng luân, nhưng không có chứng minh. Với định lý điểm bất động, ta cần kiểm soát nhiều hơn: ánh xạ mới phải ở gần ánh xạ cũ. Mục này chứng minh rằng một ánh xạ giữa các phức đơn hình ở gần một ánh xạ đơn hình, sau một phép chia nhỏ miền xác định của nó.

## Ánh xạ đơn hình và sao

Cho $\mathcal{K}$ là một phức đơn hình hữu hạn trên tập đỉnh $V = \{ 0, \ldots, m \}$, với không gian $|\mathcal{K}| \subseteq \mathbb{R}^{m+1}$ của nó (@def:shom-simplicial-complex). Một điểm $x \in |\mathcal{K}|$ có các tọa độ $x_v \ge 0$, với $\sum_v x_v = 1$. Ta gọi **giá của một điểm** $x$ là tập $\{ v : x_v > 0 \}$, một đơn hình của $\mathcal{K}$. Gọi $|s|$ là đơn hình đóng, tức là bao lồi của các điểm $e_v$ với $v \in s$. Khi đó $x$ nằm trong $|s|$ khi và chỉ khi giá của nó là một mặt của $s$.

::: definition def:lef-simplicial-map (Ánh xạ đơn hình)
Cho $\mathcal{K}$ và $\mathcal{L}$ là các phức đơn hình hữu hạn. Một **ánh xạ đơn hình** $g \colon \mathcal{K} \to \mathcal{L}$ là một ánh xạ giữa các đỉnh sao cho $g(s) = \{ g(v) : v \in s \}$ là một đơn hình của $\mathcal{L}$ với mỗi đơn hình $s$ của $\mathcal{K}$. Nó cảm sinh ánh xạ $|g| \colon |\mathcal{K}| \to |\mathcal{L}|$, $x \mapsto \sum_v x_v \, e_{g(v)}$.
:::

::: lean def:lef-simplicial-map
:::

Ánh xạ $|g|$ là thu hẹp của ánh xạ tuyến tính gửi $e_v$ thành $e_{g(v)}$, nên nó liên tục. Nó afin trên mỗi đơn hình đóng và gửi $|s|$ lên $|g(s)|$, một đơn hình có thể có số chiều nhỏ hơn. Ta viết $g$ thay cho $|g|$. Một ánh xạ đơn hình là ánh xạ tế bào đối với các cấu trúc có các ô là các đơn hình mở, vì nó gửi các đơn hình $k$ chiều vào hợp của các đơn hình có số chiều không vượt quá $k$.

::: definition def:lef-star (Sao mở) {lean="none: định nghĩa dùng không gian của một phức đơn hình, mà Mathlib không có"}
Ta gọi **sao mở** của một đỉnh $v$ của $\mathcal{K}$ là tập $\operatorname{St} v = \{ x \in |\mathcal{K}| : x_v > 0 \}$.
:::

Tọa độ $x_v$ liên tục, nên $\operatorname{St} v$ mở trong $|\mathcal{K}|$. Đó là tập các điểm có giá chứa $v$, tức là hợp của phần trong của các đơn hình có đỉnh $v$ (@fig:lef-star). Các sao mở của mọi đỉnh phủ $|\mathcal{K}|$, vì các tọa độ của một điểm có tổng bằng $1$.

::: figure fig:lef-star {fig=g5-lef-star width=0.9}
(a) Một hình đĩa được tam giác phân và sao mở của đỉnh $v$, được tô bóng. Nó chứa các tam giác mở và các cạnh mở tại $v$ cùng điểm $v$, nhưng không chứa các cạnh ngoài của những tam giác đó. (b) Điều kiện sao: một ánh xạ $f$ gửi sao mở của $v$ vào sao mở của đỉnh $g(v)$.
:::

::: lemma lem:lef-stars (Các sao gặp nhau) {lean="none: phát biểu dùng sao mở, mà thư viện này chưa định nghĩa"}
Cho $w_0, \ldots, w_k$ là các đỉnh của $\mathcal{L}$. Một điểm $y$ nằm trong $\operatorname{St} w_0 \cap \cdots \cap \operatorname{St} w_k$ khi và chỉ khi $w_0, \ldots, w_k$ là các đỉnh của giá của $y$. Vậy giao này khác rỗng khi và chỉ khi $\{ w_0, \ldots, w_k \}$ là một đơn hình của $\mathcal{L}$.
:::

::: proof
Khẳng định thứ nhất chính là định nghĩa: $y_{w_i} > 0$ với mỗi $i$. Nếu $y$ nằm trong giao thì $\{ w_0, \ldots, w_k \}$ là một tập con của giá của $y$, nên nó là một đơn hình. Ngược lại, nếu nó là một đơn hình $t$, trọng tâm của $|t|$ có tọa độ $1/(k+1)$ tại mỗi $w_i$.
:::

## Xấp xỉ đơn hình

::: definition def:lef-simplicial-approximation (Xấp xỉ đơn hình) {lean="none: định nghĩa dùng sao mở, mà Mathlib không có"}
Cho $f \colon |\mathcal{K}| \to |\mathcal{L}|$ là một ánh xạ. Một **xấp xỉ đơn hình** của $f$ là một ánh xạ $g$ từ các đỉnh của $\mathcal{K}$ vào các đỉnh của $\mathcal{L}$ sao cho
$$ f(\operatorname{St} v) \subseteq \operatorname{St} g(v) \qquad \text{for each vertex } v \text{ of } \mathcal{K} . $$ {#eq:lef-star-condition}
:::

::: lemma lem:lef-approximation-close (Một xấp xỉ đơn hình thì ở gần) {lean="none: phát biểu dùng xấp xỉ đơn hình, mà thư viện này chưa định nghĩa"}
Cho $g$ là một xấp xỉ đơn hình của $f \colon |\mathcal{K}| \to |\mathcal{L}|$. Khi đó $g$ là một ánh xạ đơn hình. Với mỗi $x \in |\mathcal{K}|$, các điểm $f(x)$ và $g(x)$ nằm trong đơn hình đóng $|t|$ của giá $t$ của $f(x)$. Các ánh xạ $f$ và $g$ đồng luân qua $h_s(x) = (1 - s) f(x) + s \, g(x)$.
:::

::: proof
Giả sử $x \in |\mathcal{K}|$ có giá $s = \{ v_0, \ldots, v_k \}$. Khi đó $x \in \operatorname{St} v_i$ với mỗi $i$, nên $f(x) \in \operatorname{St} g(v_i)$ theo @eq:lef-star-condition. Theo @lem:lef-stars, mỗi $g(v_i)$ là một đỉnh của giá $t$ của $f(x)$. Vậy $g(s) \subseteq t$ là một đơn hình, và $g(x) = \sum_i x_{v_i} e_{g(v_i)}$ nằm trong $|t|$. Mỗi đơn hình của $\mathcal{K}$ là giá của trọng tâm của nó, nên $g$ là ánh xạ đơn hình. Đoạn thẳng từ $f(x)$ đến $g(x)$ nằm trong tập lồi $|t| \subseteq |\mathcal{L}|$. Công thức của $h_s$ liên tục theo $(x, s)$, như một ánh xạ vào $\mathbb{R}^{m'+1}$ nhận giá trị trong $|\mathcal{L}|$.
:::

Một xấp xỉ đơn hình không nhất thiết tồn tại. Cho $\mathcal{S}$ là biên của một tam giác, với các đỉnh $0$, $1$, $2$. Đồng nhất $|\mathcal{S}|$ với $S^1$ qua phép đồng phôi gửi mỗi cạnh, với tốc độ không đổi, lên một cung dài một phần ba vòng. Các đỉnh nằm tại các góc $0$, $\frac{1}{3}$ và $\frac{2}{3}$, đo bằng vòng. Đặt $f(z) = z^2$. Sao của đỉnh $0$ là cung mở gồm các góc nằm giữa $-\frac{1}{3}$ và $\frac{1}{3}$. Cung này dài $\frac{2}{3}$ vòng, và $f$ nhân đôi độ dài, nên ảnh của nó quấn $\frac{4}{3}$ vòng và là toàn bộ $S^1$. Mỗi sao mở thiếu một đỉnh, nên không sao nào chứa được ảnh này. Cách khắc phục là làm cho các đơn hình của miền xác định nhỏ đi, và đó là lý do ta chia nhỏ.

## Phép chia nhỏ

Phép chia trọng tâm $\operatorname{Sd} \mathcal{K}$ là phức đơn hình có các đỉnh là các đơn hình của $\mathcal{K}$, và có các đơn hình là các xích $s_0 \subsetneq s_1 \subsetneq \cdots \subsetneq s_k$. Gửi một đỉnh $s$ tới trọng tâm $b(s)$ của $|s|$ và mở rộng afin trên mỗi đơn hình. Ánh xạ $|\operatorname{Sd} \mathcal{K}| \to |\mathcal{K}|$ này liên tục. Nó là một song ánh, vì các đơn hình của phép chia nhỏ của mỗi đơn hình phủ đơn hình đó và hai đơn hình bất kỳ trong số chúng gặp nhau theo một mặt chung, như đã nhận xét sau @def:exc-subdivision. Miền xác định của nó compact và đích của nó Hausdorff, nên nó là một phép đồng phôi. Ta dùng nó để xem $\operatorname{Sd} \mathcal{K}$ như một phép tam giác phân mịn hơn của cùng không gian. Lặp lại, ta được $\operatorname{Sd}^r \mathcal{K}$. Cỡ lưới của $\mathcal{K}$ là đường kính lớn nhất của các đơn hình đóng của nó. Nếu $\mathcal{K}$ có số chiều $n$, @lem:exc-diameter cho
$$ \operatorname{mesh} \operatorname{Sd}^r \mathcal{K} \le \Big( \frac{n}{n+1} \Big)^r \operatorname{mesh} \mathcal{K} , $$
và vế phải dần tới $0$ khi $r \to \infty$.

::: theorem thm:lef-simplicial-approximation (Xấp xỉ đơn hình) {lean="none: phát biểu dùng xấp xỉ đơn hình, mà thư viện này chưa định nghĩa"}
Cho $\mathcal{K}$ và $\mathcal{L}$ là các phức đơn hình hữu hạn, và cho $f \colon |\mathcal{K}| \to |\mathcal{L}|$ là một ánh xạ. Khi đó tồn tại một số $r \ge 0$ và một xấp xỉ đơn hình $g \colon \operatorname{Sd}^r \mathcal{K} \to \mathcal{L}$ của $f$, và $g \simeq f$. Hơn nữa, $r$ có thể là bất kỳ số nguyên nào sao cho $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K}$ nhỏ hơn một số Lebesgue của phủ của $|\mathcal{K}|$ bởi các tập $f^{-1}(\operatorname{St} w)$.
:::

Ta gọi đây là **định lý xấp xỉ đơn hình**. Chứng minh gồm bốn bước.

1. Các tập $f^{-1}(\operatorname{St} w)$ tạo thành một phủ mở có một số Lebesgue $\delta$.
2. Chia nhỏ cho đến khi cỡ lưới nhỏ hơn $\delta$.
3. Khi đó mỗi sao mở của phép chia nhỏ nằm trong một hình cầu bán kính $\delta$, nên nằm trong một tập của phủ; điều này chọn ra $g$.
4. @lem:lef-approximation-close làm nốt phần còn lại.

::: proof
Bước 1. Các sao mở của $\mathcal{L}$ phủ $|\mathcal{L}|$, và $f$ liên tục, nên các tập $f^{-1}(\operatorname{St} w)$ tạo thành một phủ mở của $|\mathcal{K}|$. Không gian $|\mathcal{K}|$ là một hợp hữu hạn các đơn hình đóng, nên nó compact. Một không gian mêtric compact thì compact dãy, và @thm:cpt-lebesgue-number cho một số Lebesgue $\delta > 0$: mỗi hình cầu $B(x, \delta)$ nằm trong một tập $f^{-1}(\operatorname{St} w)$ nào đó (@def:cpt-lebesgue-number).

Bước 2. Chọn $r$ với $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K} < \delta$, và viết $\mathcal{K}' = \operatorname{Sd}^r \mathcal{K}$.

Bước 3. Cho $v$ là một đỉnh của $\mathcal{K}'$, và cho $x \in \operatorname{St} v$, sao mở trong $\mathcal{K}'$. Giá của $x$ chứa $v$, nên $x$ và $v$ nằm trong một đơn hình đóng của $\mathcal{K}'$, có đường kính nhỏ hơn $\delta$. Do đó $\operatorname{St} v \subseteq B(v, \delta)$, và hình cầu này nằm trong một tập $f^{-1}(\operatorname{St} w)$ nào đó. Chọn một $w$ như vậy và đặt $g(v) = w$. Khi đó $f(\operatorname{St} v) \subseteq \operatorname{St} g(v)$.

Bước 4. Vậy $g$ là một xấp xỉ đơn hình của $f$, và @lem:lef-approximation-close chứng tỏ rằng $g$ là ánh xạ đơn hình và đồng luân với $f$.
:::

Chứng minh cho ta nhiều hơn thế. Mỗi điểm $g(x)$ nằm trong cùng một đơn hình đóng của $\mathcal{L}$ với $f(x)$. Vậy nếu $\operatorname{mesh} \mathcal{L} < \varepsilon$ thì $|f(x) - g(x)| < \varepsilon$ với mọi $x$.

## Bậc từ các ánh xạ đơn hình

Cho $\mathcal{S}$ là biên của đơn hình trên $\{ 0, \ldots, n+1 \}$, gồm mọi tập con thực sự khác rỗng của nó, nên $|\mathcal{S}| \cong S^n$. Giả sử $f \colon |\mathcal{S}| \to |\mathcal{S}|$ có một xấp xỉ đơn hình $g \colon \operatorname{Sd}^r \mathcal{S} \to \mathcal{S}$. Cố định một đơn hình $n$ chiều $\sigma$ của $\mathcal{S}$ và trọng tâm $y$ của nó. Một đơn hình $n$ chiều $\tau$ của $\operatorname{Sd}^r \mathcal{S}$ chứa một điểm của $g^{-1}(y)$ chỉ khi $g$ ánh xạ các đỉnh của nó một cách song ánh lên các đỉnh của $\sigma$. Khi đó $g$ là một phép đồng phôi afin $|\tau| \to |\sigma|$, và có đúng một điểm như vậy, nằm bên trong $\tau$. Các đơn hình có số chiều thấp hơn được ánh xạ vào các mặt, vốn không chứa $y$. Theo @lem:cell-local-sum,
$$ \deg f = \deg g = p - q , $$ {#eq:lef-degree-count}
trong đó $p$ và $q$ đếm các đơn hình $n$ chiều $\tau$ mà $g$ ánh xạ lên $\sigma$ thuận và ngược định hướng. Ở đây mỗi bậc địa phương bằng $\pm 1$, như với một phép đồng phôi (@def:cell-local-degree).

Với $f(z) = z^2$ trên tam giác $\mathcal{S}$ ở trên, một lần chia nhỏ là đủ (@fig:lef-simplicial-approximation). Sáu đỉnh của $\operatorname{Sd} \mathcal{S}$ nằm tại các góc $\frac{k}{6}$, và sao của đỉnh thứ $k$ là cung gồm các góc nằm giữa $\frac{k-1}{6}$ và $\frac{k+1}{6}$. Ánh xạ $f$ gửi nó lên cung nằm giữa $\frac{k-1}{3}$ và $\frac{k+1}{3}$, tức là sao mở của đỉnh tại góc $\frac{k}{3}$. Vậy $g$ gửi đỉnh $k$ của $\operatorname{Sd} \mathcal{S}$ tới đỉnh $k$ modulo $3$ của $\mathcal{S}$. Mỗi cạnh của $\mathcal{S}$ được phủ bởi hai cạnh của $\operatorname{Sd} \mathcal{S}$, cả hai đều thuận định hướng, nên $\deg f = 2$.

::: figure fig:lef-simplicial-approximation {fig=g5-lef-simplicial-approximation width=0.9}
(a) Phép chia nhỏ $\operatorname{Sd} \mathcal{S}$ của biên một tam giác, với các đỉnh $0, \ldots, 5$ tại các góc $\frac{k}{6}$. Mỗi cạnh được tô màu theo ảnh của nó qua $g$. (b) Tam giác $\mathcal{S}$ với các đỉnh $0$, $1$, $2$. Ánh xạ $g$ gửi đỉnh $k$ tới $k$ modulo $3$, và nó phủ mỗi cạnh của $\mathcal{S}$ hai lần theo cùng một chiều, nên $\deg g = 2$.
:::

## Ánh xạ vào các mặt cầu chiều cao hơn

Mục 8.6 đã phát biểu rằng mỗi ánh xạ $S^k \to S^n$ với $k < n$ đồng luân với một ánh xạ hằng (@cor:cell-spheres-homotopy), và suy ra điều đó từ @thm:cell-approximation, định lý chưa được chứng minh ở đó. Sau đây là một chứng minh đầy đủ. Cho $\mathcal{S}^k$ và $\mathcal{S}^n$ là biên của các đơn hình có số chiều $k+1$ và $n+1$, và cho $f \colon |\mathcal{S}^k| \to |\mathcal{S}^n|$ là một ánh xạ. Theo @thm:lef-simplicial-approximation, $f$ đồng luân với một ánh xạ đơn hình $g \colon \operatorname{Sd}^r \mathcal{S}^k \to \mathcal{S}^n$. Ảnh của nó nằm trong hợp của các đơn hình có số chiều không vượt quá $k < n$, nên nó không chứa trọng tâm $y$ của một đơn hình $n$ chiều. Không gian $|\mathcal{S}^n| \setminus \{ y \}$ đồng phôi với $S^n$ bỏ đi một điểm, qua phép chiếu xuyên tâm từ tâm của đơn hình lớn. Vậy nó đồng phôi với $\mathbb{R}^n$ và co rút được. Do đó $g$ đồng luân với một ánh xạ hằng bên trong nó, và $f$ cũng vậy.

::: check chk:lef-simplicial-approximation
1. Hãy mô tả sao mở của một đỉnh của biên một tứ diện, và của phép chia trọng tâm của nó.
2. Cho $\mathcal{K}$ là phức gồm một cạnh $\{ 0, 1 \}$ và các đỉnh của nó. Ánh xạ hằng $|\mathcal{K}| \to |\mathcal{K}|$ nhận giá trị $\frac{1}{2}(e_0 + e_1)$ có phải là một ánh xạ đơn hình không? Hãy tìm một xấp xỉ đơn hình của nó.
3. Vì sao ảnh của một ánh xạ đơn hình $g \colon \operatorname{Sd}^r \mathcal{S}^k \to \mathcal{S}^n$ không phải là toàn bộ $|\mathcal{S}^n|$ khi $k < n$?
:::

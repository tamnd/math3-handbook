---
title: 'Liên kết: phép dịch trên không gian Hardy'
source: content/N7-functional-analysis/08-spectrum/07-sptr-link-n5.md
source_hash: "87291ace"
translator: agent
reviewed_by: ""
---

Mục này dùng N5 hai lần. Định lý Liouville cho một chứng minh ngắn rằng phổ khác rỗng, và các tích Blaschke của N5 mô tả các không gian con bất biến của phép dịch. Các chương sau không phụ thuộc vào mục này.

## Định lý Liouville và giải thức {#sec:sptr-liouville link=N5}

Mục 8.4 đã chỉ ra rằng giải thức có đạo hàm phức $- R(w)^2$ tại mỗi điểm $w$ của tập giải. Vậy với $x \in X$ và $f \in X^*$, hàm $g(z) = f(R(z) x)$ chỉnh hình trên tập giải, với đạo hàm $- f(R(z)^2 x)$.

Sau đây là chứng minh thứ hai của @thm:sptr-nonempty. Giả sử $\sigma(T)$ rỗng. Khi đó $g$ là một hàm nguyên. Với $|z| \ge 2 \lVert T \rVert$, @eq:sptr-neumann cho $|g(z)| \le 2 \lVert f \rVert \lVert x \rVert / |z|$, đại lượng này dần tới $0$. Trên đĩa compact $|z| \le 2 \lVert T \rVert$, hàm liên tục $g$ bị chặn. Theo định lý Liouville (@thm:cif-liouville), $g$ là hằng, và giới hạn của nó tại vô cùng cho thấy $g = 0$. Vậy $f(T^{-1} x) = - g(0) = 0$ với mọi $f$ và $x$, và phần cuối của chứng minh thứ nhất dẫn tới mâu thuẫn.

N5 chứng minh định lý Liouville bằng các tích phân chu tuyến, còn Mục 8.4 thay chúng bằng định lý Green. Mathlib đi theo con đường của mục này, với định lý Liouville cho các hàm nhận giá trị trong một không gian Banach.

## Không gian Hardy {#sec:sptr-hardy link=N5}

Với $x \in \ell^2$, đặt
$$ F_x(z) = \sum_{k=1}^{\infty} x_k z^{k-1} , \qquad z \in \mathbb{D} . $$
Theo bất đẳng thức Cauchy-Schwarz, $|F_x(z)| \le \lVert x \rVert (1 - |z|^2)^{-1/2}$, nên chuỗi lũy thừa hội tụ trên $\mathbb{D}$. Tổng của một chuỗi lũy thừa xác định các hệ số của nó. Vậy các hàm $F_x$ tạo thành một không gian Hilbert $H^2$, gọi là không gian Hardy của đĩa, với tích trong $\langle F_x, F_y \rangle = \langle x, y \rangle$. Ánh xạ $x \mapsto F_x$ là một ánh xạ unita từ $\ell^2$ lên $H^2$.

Trên $H^2$, hai phép dịch là các phép toán trên hàm. Vì $S x = (0, x_1, x_2, \ldots)$, $S$ là phép nhân với $z$:
$$ (S F)(z) = z F(z) , \qquad (S^* F)(z) = \frac{F(z) - F(0)}{z} . $$
Phép dịch trái bỏ đi hạng tử tự do rồi chia cho $z$. Với $w \in \mathbb{D}$, vectơ $(1, w, w^2, \ldots)$ của @prop:sptr-left-shift trở thành hàm $1/(1 - w z)$, và quả thật
$$ S^* \frac{1}{1 - w z} = \frac{1}{z} \Big( \frac{1}{1 - w z} - 1 \Big) = \frac{w}{1 - w z} . $$
@fig:sptr-hardy minh họa môđun của vectơ riêng này với $w = \frac12$. Nó có một cực điểm tại $1/w$, nằm ngoài đĩa đóng.

::: figure fig:sptr-hardy {fig=n7-sptr-hardy width=0.6}
Môđun của vectơ riêng $1/(1 - w z)$ của phép dịch trái với $w = \frac12$, trên đĩa đơn vị đóng, cùng các đường mức của nó ứng với các giá trị $0.8$, $1$, $1.25$, $1.5$ và $1.75$. Dấu chữ thập đánh dấu cực điểm $1/w = 2$.
:::

Cùng vectơ đó cho các giá trị của hàm. Đặt $k_w = (1, \overline{w}, \overline{w}^2, \ldots)$. Khi đó $\langle k_w, x \rangle = \sum_k w^{k-1} x_k = F_x(w)$. Vậy ánh xạ $F \mapsto F(w)$ là một phiếm hàm bị chặn trên $H^2$, và hạt nhân $E_w = \{ F \in H^2 : F(w) = 0 \}$ của nó là một không gian con đóng. Vì $(z F)(w) = w F(w)$, phép dịch $S$ ánh xạ $E_w$ vào chính nó.

Một không gian con đóng $E$ với $S(E) \subseteq E$ được gọi là bất biến đối với $S$. Beurling đã mô tả tất cả các không gian con đó [@beurling1949]. Ta phát biểu định lý của ông mà không chứng minh. Một hàm chỉnh hình bị chặn $u$ trên $\mathbb{D}$ được gọi là hàm trong nếu $|u| \le 1$ và các giới hạn theo bán kính của $u$ có môđun $1$ tại hầu hết mọi điểm của đường tròn.

::: theorem thm:sptr-beurling (Định lý Beurling) {lean="none: Mathlib has no Hardy space and no inner functions, and the book states the theorem without a proof"}
Cho $E \ne \{0\}$ là một không gian con đóng của $H^2$ với $S(E) \subseteq E$. Khi đó $E = u H^2 = \{ u F : F \in H^2 \}$ với một hàm trong $u$, duy nhất sai khác một nhân tử có môđun $1$.
:::

Với $E = E_w$, hàm $u$ là nhân tử $\frac{z - w}{1 - \overline{w} z}$ của @def:ent-blaschke. Trong trường hợp tổng quát, $u = u \cdot 1$ nằm trong $E$, và mỗi $u F$ triệt tiêu tại nơi $u$ triệt tiêu. Vậy các không điểm của $u$ là các không điểm chung của các hàm trong $E$. Kết quả tiếp theo tách $u$ thành một tích Blaschke với các không điểm này và một nhân tử không có không điểm.

## Hàm bị chặn và tích Blaschke

N5 đã phác thảo chứng minh rằng các không điểm $a_n$ của một hàm chỉnh hình bị chặn $h$ trên $\mathbb{D}$ thỏa $\sum_n (1 - |a_n|) < \infty$, và rằng tích Blaschke với các không điểm này hội tụ (@thm:ent-blaschke-condition). Chia cho tích đó, $h$ vẫn bị chặn.

::: proposition prop:sptr-blaschke-factorization (Phân tích Blaschke) {lean="none: Mathlib has no infinite Blaschke products and no Hardy space"}
Cho $h$ chỉnh hình và bị chặn trên $\mathbb{D}$, không đồng nhất bằng $0$, và đặt $c = \sup_{\mathbb{D}} |h|$. Gọi $B$ là tích Blaschke @eq:ent-blaschke-infinite với các không điểm của $h$, mỗi không điểm được lặp lại theo cấp của nó. Khi đó $h = B u$, trong đó $u$ chỉnh hình trên $\mathbb{D}$, không có không điểm, và $\sup_{\mathbb{D}} |u| = c$.
:::

::: proof
Gọi $m$ là cấp của $h$ tại $0$, và gọi $a_1, a_2, \dots$ là các không điểm khác. Theo @thm:ent-blaschke-condition, $B$ hội tụ đều địa phương trên $\mathbb{D}$, và các không điểm của nó là các không điểm của $h$, với cùng cấp. Gọi $B_N$ là tích của $z^m$ và $N$ nhân tử đầu tiên.

Thương $h/B_N$ có các điểm kỳ dị bỏ được tại các không điểm của $B_N$, theo @prop:cif-factor. Tích hữu hạn $B_N$ liên tục trên $\overline{\mathbb{D}}$ và có môđun $1$ trên đường tròn. Vậy $\delta_r = \min_{|z| = r} |B_N(z)| \to 1$ khi $r \to 1$. Với $r$ gần $1$, trên đường tròn $|z| = r$ ta có $|h/B_N| \le c/\delta_r$, và theo nguyên lý môđun cực đại (@cor:cif-maximum-boundary), cùng cận đó đúng trên đĩa $|z| \le r$. Cho $r \to 1$. Khi đó $|h/B_N| \le c$ trên $\mathbb{D}$.

Cho $N \to \infty$. Ngoài các không điểm của $B$, $h/B_N \to h/B$, nên $|h/B| \le c$ tại đó. Gần một không điểm $a$ cấp $k$, @prop:cif-factor viết $h = (z - a)^k h_1$ và $B = (z - a)^k B_1$ với $h_1(a) \ne 0$ và $B_1(a) \ne 0$. Vậy $u = h/B$ thác triển thành một hàm chỉnh hình trên $\mathbb{D}$ không có không điểm, và $|u| \le c$ theo tính liên tục. Cuối cùng, $|h| = |B| |u| \le |u|$, vì $|B| \le 1$ trên $\mathbb{D}$, với $B = 1$ khi $h$ không có không điểm. Vậy $\sup |u| \ge c$.
:::

Như vậy điều N5, Mục 11.8 đã hứa được thực hiện: tích Blaschke mang các không điểm của $h$, còn nhân tử $u$ không có không điểm và có cùng cận. Với một hàm trong $u$ của @thm:sptr-beurling, nhân tử $u/B$ bị chặn và không có không điểm.

::: check chk:sptr-link-n5
1. Tìm hàm $F_x$ với $x = (0, 1, \frac12, \frac14, \ldots)$, và tính $S^* F_x$ theo hai cách.
2. Cho $E$ là tập các $F \in H^2$ với $F(0) = F'(0) = 0$. Chứng tỏ rằng $S(E) \subseteq E$, và tìm một hàm trong $u$ với $E = u H^2$.
3. Áp dụng @prop:sptr-blaschke-factorization cho $h(z) = z (z - \frac12)$, và tìm $B$, $u$ và $c$.
:::

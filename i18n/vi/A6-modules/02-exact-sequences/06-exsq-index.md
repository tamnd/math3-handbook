---
title: Chỉ số của một ánh xạ
source: content/A6-modules/02-exact-sequences/06-exsq-index.md
source_hash: "002b6c44"
translator: agent
reviewed_by: ""
---

## Đếm hạt nhân và đối hạt nhân

Với một ánh xạ tuyến tính $f: V \to W$ giữa các không gian hữu hạn chiều, $\dim \ker f - \dim \operatorname{coker} f = \dim V - \dim W$ (A2, @cor:quo-alternating-sum). Với một đồng cấu giữa các nhóm abel, số chiều không có nghĩa. Nhưng cấp của hạt nhân và của đối hạt nhân thì có nghĩa khi chúng hữu hạn, và thương của chúng đóng vai trò của vế trái.

::: definition def:exsq-index (Chỉ số của ánh xạ)
Cho $f: M \to N$ là một đồng cấu môđun có hạt nhân và đối hạt nhân hữu hạn. **Chỉ số của ánh xạ** $f$ là số hữu tỉ
$$ i(f) = \frac{|\operatorname{coker} f|}{|\ker f|}. $$ {#eq:exsq-index}
:::

::: lean def:exsq-index
:::

::: example ex:exsq-index-n (Phép nhân với n)
Cho $n \neq 0$ và cho $f: \mathbb{Z} \to \mathbb{Z}$ là $f(x) = nx$. Khi đó $\ker f = 0$ và $\operatorname{coker} f = \mathbb{Z}/n$, nên $i(f) = |n|$. Trên $\mathbb{Z}/6$, phép nhân với $2$ có hạt nhân $\{0, 3\}$ và ảnh $\{0, 2, 4\}$, nên đối hạt nhân của nó là $\mathbb{Z}/2$ và chỉ số của nó là $2/2 = 1$. @fig:exsq-index vẽ hai ánh xạ này.
:::

::: figure fig:exsq-index {fig=a6-exsq-index width=0.9}
Bên trái: phép nhân với $3$ trên $\mathbb{Z}$, với hạt nhân $0$ và đối hạt nhân $\mathbb{Z}/3$, nên chỉ số là $3$. Bên phải: phép nhân với $2$ trên $\mathbb{Z}/6$, với hạt nhân $\{0, 3\}$ và ảnh $\{0, 2, 4\}$, nên đối hạt nhân là $\mathbb{Z}/2$ và chỉ số là $1$.
:::

## Cấp dọc theo một dãy khớp

::: lemma lem:exsq-alternating-product (Tích đan dấu của các cấp) {lean="none: thư viện này chỉ có trường hợp của một dãy khớp ngắn"}
Cho $0 \to A_1 \to A_2 \to \cdots \to A_k \to 0$ là một dãy khớp của các môđun hữu hạn. Khi đó
$$ |A_1| \, |A_2|^{-1} \, |A_3| \cdots |A_k|^{(-1)^{k+1}} = 1. $$ {#eq:exsq-alternating-product}
:::

::: proof
Với một dãy khớp ngắn $0 \to A \to B \to C \to 0$, môđun $C$ đẳng cấu với $B / A$, nên $|B| = |A| \, |C|$ theo định lý Lagrange, và khẳng định đúng. Với một dãy dài hơn, gọi $K_j$ là ảnh của $A_{j-1} \to A_j$, cũng là hạt nhân của $A_j \to A_{j+1}$, với $K_1 = 0$ và $K_{k+1} = 0$. Các dãy $0 \to K_j \to A_j \to K_{j+1} \to 0$ là khớp, nên $|A_j| = |K_j| \, |K_{j+1}|$. Trong tích đan dấu, mỗi $|K_j|$ với $2 \le j \le k$ xuất hiện một lần với số mũ $1$ và một lần với số mũ $-1$, nên tích bằng $|K_1|^{\pm 1} |K_{k+1}|^{\pm 1} = 1$.
:::

Cũng chứng minh đó, với tổng các số chiều thay cho tích các cấp, cho ta @cor:quo-alternating-sum của A2.

## Chỉ số của một ánh xạ hợp

::: theorem thm:exsq-index-product (Chỉ số có tính nhân) {lean="none: chứng minh cần dãy sáu số hạng gồm các hạt nhân và đối hạt nhân của một hợp thành, một lập luận dài mà Lean chưa có"}
Cho $f: L \to M$ và $g: M \to N$ là các đồng cấu môđun có hạt nhân và đối hạt nhân hữu hạn. Khi đó $gf$ có hạt nhân và đối hạt nhân hữu hạn, và $i(gf) = i(g) \, i(f)$.
:::

::: proof
Ta dựng một dãy khớp
$$ 0 \to \ker f \to \ker gf \to \ker g \to \operatorname{coker} f \to \operatorname{coker} gf \to \operatorname{coker} g \to 0 $$ {#eq:exsq-six-term}
bằng bổ đề con rắn. Lấy các hàng $0 \to L \to L \oplus M \to M \to 0$ và $0 \to M \to M \oplus N \to N \to 0$, trong đó ánh xạ thứ nhất của mỗi hàng là $x \mapsto (x, 0)$ và ánh xạ thứ hai là $(x, y) \mapsto y$. Các ánh xạ dọc là $f$ ở bên trái, $g$ ở bên phải, và ở giữa là
$$ \beta: L \oplus M \to M \oplus N, \qquad \beta(x, y) = (f(x) + y, \; g(y)). $$
Cả hai hình vuông đều giao hoán: $\beta(x, 0) = (f(x), 0)$, và tọa độ thứ hai của $\beta(x, y)$ là $g(y)$. Các hàng là khớp, nên @thm:exsq-snake cho dãy khớp
$$ 0 \to \ker f \to \ker \beta \to \ker g \to \operatorname{coker} f \to \operatorname{coker} \beta \to \operatorname{coker} g \to 0. $$
Số $0$ ở bên trái có mặt vì $L \to L \oplus M$ là đơn ánh, và số $0$ ở bên phải có mặt vì $M \oplus N \to N$ là toàn ánh.

Bây giờ ta nhận diện các số hạng ở giữa. Nếu $\beta(x, y) = 0$ thì $y = -f(x)$ và $g(f(x)) = 0$. Vậy $x \mapsto (x, -f(x))$ là một đẳng cấu $\ker gf \to \ker \beta$. Với đối hạt nhân, cho $\psi: M \oplus N \to N$ là $\psi(y, z) = z - g(y)$. Ánh xạ này là toàn ánh, và $\psi(\beta(x, y)) = g(y) - gf(x) - g(y) = -gf(x)$, nên $\psi$ biến $\operatorname{im} \beta$ vào $\operatorname{im} gf$ và cảm sinh một toàn ánh $\operatorname{coker} \beta \to \operatorname{coker} gf$. Toàn ánh này cũng là đơn ánh: nếu $z - g(y) = gf(x)$ thì $(y, z) = \beta(-x, y + f(x))$. Vậy $\operatorname{coker} \beta \cong \operatorname{coker} gf$, và @eq:exsq-six-term là khớp.

Trong @eq:exsq-six-term, môđun $\ker gf$ nằm giữa hai môđun hữu hạn $\ker f$ và $\ker g$, nên nó hữu hạn, và $\operatorname{coker} gf$ cũng vậy. Theo @lem:exsq-alternating-product,
$$ |\ker f| \, |\ker g| \, |\operatorname{coker} gf| = |\ker gf| \, |\operatorname{coker} f| \, |\operatorname{coker} g|. $$
Chia cả hai vế cho $|\ker f| \, |\ker g| \, |\ker gf|$, ta được $i(gf) = i(f) \, i(g)$.
:::

Phép thử `TestIndex` của `examples/A6/exact` kiểm tra định lý trên một ánh xạ hợp. Lấy $h: \mathbb{Z}/2 \to \mathbb{Z}/4$, $h(x) = 2x$, có chỉ số $2$, và phép rút gọn $g: \mathbb{Z}/4 \to \mathbb{Z}/2$, có chỉ số $1/2$. Khi đó $gh = 0$ trên $\mathbb{Z}/2$, với hạt nhân và đối hạt nhân cấp $2$, và $i(gh) = 1 = 2 \cdot \tfrac12$.

## Ánh xạ giữa các môđun hữu hạn

::: proposition prop:exsq-index-endomorphism (Chỉ số trên các môđun hữu hạn)
Cho $f: M \to N$ là một đồng cấu giữa các môđun hữu hạn. Khi đó $i(f) = |N| / |M|$. Nói riêng, mọi tự đồng cấu của một môđun hữu hạn đều có chỉ số $1$.
:::

::: proof
Dãy $0 \to \ker f \to M \xrightarrow{f} N \to \operatorname{coker} f \to 0$ là khớp. Theo @lem:exsq-alternating-product, $|\ker f| \, |N| = |M| \, |\operatorname{coker} f|$.
:::

::: lean prop:exsq-index-endomorphism
:::

Đây là bản tương tự của $\dim \ker f - \dim \operatorname{coker} f = \dim V - \dim W$. Chỉ số không nhìn thấy ánh xạ, mà chỉ thấy nguồn và đích của nó. Ánh xạ giữa các môđun vô hạn có thể có chỉ số bất kỳ: chỉ số của phép nhân với $n$ trên $\mathbb{Z}$ là $|n|$. Với một ma trận nguyên vuông $A$ có $\det A \neq 0$, @exr:exsq-index-det chứng tỏ rằng $i(A) = |\det A|$ trên $\mathbb{Z}^n$, và khi đó @thm:exsq-index-product cho lại đẳng thức $|\det AB| = |\det A| \, |\det B|$.

::: check chk:exsq-index
1. Tìm chỉ số của phép nhân với $4$ trên $\mathbb{Z}/6$, và chỉ số của ánh xạ $\mathbb{Z}/3 \to \mathbb{Z}/6$, $x \mapsto 2x$.
2. Tìm chỉ số của $f: \mathbb{Z}^2 \to \mathbb{Z}$, $f(x, y) = 2x + 4y$. Chỉ số này có xác định không?
3. Cho $f: \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}/2$ là $f(x) = (3x, x \bmod 2)$. Tìm $\ker f$, $\operatorname{coker} f$ và $i(f)$.
:::

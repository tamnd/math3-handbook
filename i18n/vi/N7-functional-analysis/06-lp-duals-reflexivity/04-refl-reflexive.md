---
title: Không gian phản xạ
source: content/N7-functional-analysis/06-lp-duals-reflexivity/04-refl-reflexive.md
source_hash: "f0413777"
translator: agent
reviewed_by: ""
---

Chương 4 đã nhúng mỗi không gian định chuẩn $X$ vào song đối ngẫu của nó bằng $(J x)(f) = f(x)$, và chứng minh rằng $J$ bảo toàn chuẩn (@prop:hahn-bidual-isometry). Với $\ell^p$, $1 < p < \infty$, ánh xạ $J$ là toàn ánh, còn với $c_0$ thì không. Mục này đặt tên cho trường hợp thứ nhất và phân loại các không gian cổ điển.

::: definition def:refl-reflexive (Không gian phản xạ)
Cho $X$ là một không gian định chuẩn, và cho $J \colon X \to X^{**}$ là phép nhúng chính tắc của nó. Nếu $J$ là toàn ánh lên $X^{**}$ thì $X$ là một **không gian Banach phản xạ**. Ta cũng nói rằng $X$ phản xạ.
:::

::: lean def:refl-reflexive
:::

Một không gian phản xạ thì đầy đủ: $J$ là một đẳng cấu đẳng cự từ $X$ lên $X^{**}$, và $X^{**}$ đầy đủ theo @prop:bop-dual-complete. Định nghĩa đòi hỏi chính ánh xạ chính tắc $J$ là toàn ánh. Một phép đẳng cự khác từ $X$ lên $X^{**}$ là không đủ, như không gian James ở cuối mục này cho thấy.

## Các không gian phản xạ

Mỗi không gian định chuẩn hữu hạn chiều đều phản xạ (@exr:refl-finite-dim).

Một không gian Hilbert $H$ là phản xạ. Theo định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), mỗi $f \in H^*$ có dạng $\langle y_f, \cdot \rangle$ với một $y_f \in H$ duy nhất, và $\lVert f \rVert = \lVert y_f \rVert$. Với vô hướng thực, ánh xạ $f \mapsto y_f$ tuyến tính, nên $H^*$ là một không gian Hilbert với $\langle f, g \rangle = \langle y_f, y_g \rangle$. Cho $\Phi \in H^{**}$. Định lý đó, áp dụng cho $H^*$, cho một $g \in H^*$ với $\Phi(f) = \langle y_f, y_g \rangle = f(y_g)$ với mỗi $f$. Vậy $\Phi = J y_g$.

::: proposition prop:refl-ellp (Các không gian $L^p$ là phản xạ)
Cho $1 < p < \infty$, và cho $\mu$ là một độ đo. Khi đó $L^p(\mu)$ phản xạ. Nói riêng, $\ell^p$ phản xạ.
:::

::: proof
Cho $\Phi \in L^p(\mu)^{**}$. Ánh xạ $g \mapsto \Phi(\varphi_g)$ là một phiếm hàm bị chặn trên $L^q(\mu)$, vì $\lVert \varphi_g \rVert = \lVert g \rVert_q$. Theo @thm:refl-lp-dual với $p$ và $q$ đổi chỗ cho nhau, có một $f \in L^p$ với
$$ \Phi(\varphi_g) = \int g f \, d\mu = \varphi_g(f) = (J f)(\varphi_g) \qquad \text{với mỗi } g \in L^q . $$
Theo @thm:refl-lp-dual, mỗi phiếm hàm trên $L^p$ đều là một $\varphi_g$ nào đó. Vậy $\Phi = J f$.
:::

::: lean prop:refl-ellp
:::

Chứng minh dùng tính đối ngẫu theo cả hai chiều: $(L^p)^* = L^q$ và $(L^q)^* = L^p$. Chương 4 đã làm như vậy cho $\ell^p$.

## Các không gian không phản xạ

::: proposition prop:refl-c0-bidual (Song đối ngẫu của $c_0$)
Ánh xạ gửi $b \in \ell^\infty$ đến phiếm hàm $\varphi_a \mapsto \sum_k a_k b_k$ là một đẳng cấu đẳng cự từ $\ell^\infty$ lên $c_0^{**}$. Nó gửi mỗi $x \in c_0$ đến $J x$. Vậy $J(c_0)$ là không gian con $c_0$ của $\ell^\infty$, và $c_0$ không phản xạ.
:::

::: proof
Đối ngẫu của $c_0$ là $\ell^1$ qua $a \mapsto \varphi_a$, và đối ngẫu của $\ell^1$ là $\ell^\infty$ (@thm:bop-dual-ell1). @ex:hahn-bidual-c0 hợp thành hai ánh xạ này và chỉ ra rằng $J x$ được cho bởi $b = x$.
:::

::: lean prop:refl-c0-bidual
:::

@fig:refl-bidual cho thấy một vectơ của $c_0^{**}$ nằm ngoài $J(c_0)$, tức dãy $\mathbf{1} = (1, 1, \ldots)$, dưới dạng giới hạn của các vectơ $s_n = e_1 + \dots + e_n$ của $c_0$. Mỗi $s_n$ có chuẩn $1$. Với mỗi $a \in \ell^1$, các số $\varphi_a(s_n) = \sum_{k \le n} a_k$ hội tụ về $\sum_k a_k$, tức giá trị của $\mathbf{1}$ tại $\varphi_a$. Nhưng $(s_n)$ không có giới hạn trong $c_0$.

::: figure fig:refl-bidual {fig=n7-refl-bidual width=0.95}
Bên trái: các vectơ $s_3$, $s_6$ và $s_{10}$ của $c_0$, và dãy $\mathbf{1}$, vẽ nét đứt, nằm trong $\ell^\infty = c_0^{**}$ nhưng không nằm trong $c_0$. Bên phải: với $a_k = 1/(k(k + 1))$, các giá trị $\varphi_a(s_n) = 1 - 1/(n + 1)$, dần tới $\sum_k a_k = 1$.
:::

Với các không gian khác, ta dùng tính khả li.

::: lemma lem:refl-separable (Không gian phản xạ khả li)
Cho $X$ là một không gian phản xạ khả li. Khi đó $X^*$ khả li.
:::

::: proof
Song đối ngẫu $X^{**} = J(X)$ đẳng cự với $X$, nên nó khả li. Theo @prop:hahn-dual-separable, áp dụng cho không gian định chuẩn $X^*$, không gian $X^*$ khả li.
:::

::: lean lem:refl-separable
:::

::: theorem thm:refl-not-reflexive (Bốn không gian không phản xạ)
Các không gian $c_0$, $\ell^1$, $L^1[0, 1]$ và $C[0, 1]$, với các chuẩn thông thường của chúng, không phản xạ.
:::

::: proof
Với $c_0$, đây là @prop:refl-c0-bidual. Ba không gian còn lại khả li. Trong $\ell^1$, các dãy hữu hạn có số hạng hữu tỉ là trù mật. Trong $L^1[0, 1]$, các hàm bậc thang có giá trị hữu tỉ và đầu mút hữu tỉ là trù mật, theo @thm:lsp-dense. Trong $C[0, 1]$, các đa thức có hệ số hữu tỉ là trù mật, theo định lý Weierstrass (@thm:sw-weierstrass). Theo @lem:refl-separable, chỉ cần chứng minh rằng các đối ngẫu của chúng không khả li.

Đối ngẫu của $\ell^1$ là $\ell^\infty$, và đối ngẫu của $L^1[0, 1]$ là $L^\infty[0, 1]$, theo @thm:refl-l1-dual. Cả hai đều không khả li, theo @prop:bsp-ellinfty-nonseparable.

Trên $C[0, 1]$, đặt $\operatorname{ev}_t(u) = u(t)$. Với $s \ne t$, có một hàm liên tục $u$ với $\lVert u \rVert_\infty = 1$, $u(s) = 1$ và $u(t) = -1$, nên $\lVert \operatorname{ev}_s - \operatorname{ev}_t \rVert = 2$. Các hình cầu mở bán kính $1$ tâm tại các $\operatorname{ev}_t$ rời nhau, và có không đếm được các hình cầu như vậy. Một tập trù mật giao với mỗi hình cầu đó, nên nó không đếm được.
:::

::: lean thm:refl-not-reflexive
:::

Không gian $\ell^\infty$ cũng không phản xạ. Mục 6.6 chứng minh điều này, cùng với $L^\infty[0, 1]$, từ định lý nói rằng một không gian phản xạ khi và chỉ khi đối ngẫu của nó phản xạ.

## Không gian James

James đã dựng một không gian Banach đẳng cự với song đối ngẫu của nó mà vẫn không phản xạ [@james1951]. Theo cách trình bày của [@albiackalton2016], không gian này gồm các dãy $x$ dần về 0 có chuẩn hữu hạn
$$ \lVert x \rVert = \sup \Big( \sum_{i=1}^{n-1} (x_{k_i} - x_{k_{i+1}})^2 \Big)^{1/2} , $$
trong đó cận trên đúng lấy trên mọi $n \ge 2$ và mọi $k_1 < k_2 < \dots < k_n$. James khép kín chuỗi bằng một bình phương nữa, $(x_{k_n} - x_{k_1})^2$, và điều này cho một chuẩn tương đương. Với mỗi chuẩn trong hai chuẩn này, $J$ ánh xạ không gian lên một không gian con có đối chiều $1$ trong song đối ngẫu, nên không gian này không phản xạ. Với chuẩn của James, một ánh xạ khác, không phải $J$, là một phép đẳng cự lên song đối ngẫu. @exr:refl-james1951 nghiên cứu không gian này.

::: check chk:refl-reflexive
1. Cho $c_{00}$ là không gian các dãy hữu hạn với chuẩn sup. Phép nhúng chính tắc của nó có là toàn ánh không?
2. Trong @prop:refl-c0-bidual, $b \in \ell^\infty$ nào cho phiếm hàm $\varphi_a \mapsto a_1 + a_2$? Nó có bằng $J x$ với một $x \in c_0$ nào đó không?
3. Không gian $c$ các dãy hội tụ là khả li. @lem:refl-separable có cho biết $c$ có phản xạ hay không?
:::

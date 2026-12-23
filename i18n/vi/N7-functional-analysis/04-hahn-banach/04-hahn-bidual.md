---
title: Song đối ngẫu
source: content/N7-functional-analysis/04-hahn-banach/04-hahn-bidual.md
source_hash: "4a402d8a"
translator: agent
reviewed_by: ""
---

Đối ngẫu $X^*$ là một không gian Banach (@prop:bop-dual-complete), nên nó có đối ngẫu của riêng nó. Mỗi vectơ của $X$ cho một phiếm hàm trên $X^*$ bằng cách lấy giá trị. A2 đã làm điều này cho không gian đối ngẫu của mọi phiếm hàm tuyến tính, với ánh xạ lấy giá trị vào không gian song đối ngẫu (@def:dual-evaluation-map). Với một không gian định chuẩn, ta dùng các phiếm hàm bị chặn.

::: definition def:hahn-bidual (Song đối ngẫu và phép nhúng chính tắc)
Cho $X$ là một không gian định chuẩn. **Song đối ngẫu** của $X$ là đối ngẫu $X^{**} = (X^*)^*$ của đối ngẫu của nó. **Phép nhúng chính tắc** của $X$ vào $X^{**}$ là ánh xạ $J \colon X \to X^{**}$ với
$$ (J x)(f) = f(x) \qquad \text{với } f \in X^* . $$
:::

::: lean def:hahn-bidual
:::

## Phép nhúng bảo toàn chuẩn

::: proposition prop:hahn-bidual-isometry (Phép nhúng chính tắc là một phép đẳng cự)
Cho $X$ là một không gian định chuẩn. Ánh xạ $J$ tuyến tính, và $\lVert J x \rVert = \lVert x \rVert$ với mỗi $x \in X$. Vậy $J$ là đơn ánh, và nó là một đẳng cấu đẳng cự từ $X$ lên không gian con $J(X)$ của $X^{**}$. Nếu $X$ là một không gian Banach, thì $J(X)$ đóng trong $X^{**}$.
:::

::: proof
Với một $x$ cố định, ánh xạ $f \mapsto f(x)$ tuyến tính trên $X^*$, và $|f(x)| \le \lVert f \rVert \lVert x \rVert$. Vậy $J x \in X^{**}$ với $\lVert J x \rVert \le \lVert x \rVert$. Ánh xạ $J$ tuyến tính, vì mỗi $f$ tuyến tính. Theo @cor:hahn-separates-points,
$$ \lVert x \rVert = \max \{ |f(x)| : \lVert f \rVert \le 1 \} = \lVert J x \rVert . $$
Nếu $X$ đầy đủ, thì $J(X)$ đầy đủ, vì $J$ bảo toàn khoảng cách. Một không gian con đầy đủ của một không gian mêtric thì đóng.
:::

::: lean prop:hahn-bidual-isometry
:::

## Phép nhúng có là toàn ánh không?

Trong đại số tuyến tính, ánh xạ lấy giá trị $V \to V^{**}$ là toàn ánh khi và chỉ khi $V$ hữu hạn chiều (@prop:dual-double-dual-infinite). Phép nhúng chính tắc của một không gian định chuẩn hành xử khác, vì $X^*$ chỉ chứa các phiếm hàm bị chặn. Nó là toàn ánh với mọi không gian hữu hạn chiều, và cũng với một số không gian vô hạn chiều.

Cho $1 < p < \infty$, với $1/p + 1/q = 1$. Theo @thm:bop-dual-ellp, mỗi phiếm hàm trên $\ell^p$ có dạng $\varphi_b(x) = \sum_k b_k x_k$ với đúng một $b \in \ell^q$, và $\lVert \varphi_b \rVert = \lVert b \rVert_q$. Cho $\Phi \in (\ell^p)^{**}$. Khi đó $b \mapsto \Phi(\varphi_b)$ là một phiếm hàm bị chặn trên $\ell^q$. Theo cùng định lý đó với $p$ và $q$ đổi chỗ cho nhau, có một $a \in \ell^p$ thỏa $\Phi(\varphi_b) = \sum_k a_k b_k$ với mọi $b \in \ell^q$. Vế phải là $\varphi_b(a) = (J a)(\varphi_b)$. Vậy $\Phi = J a$, và $J$ là toàn ánh với $\ell^p$.

::: example ex:hahn-bidual-c0 (Song đối ngẫu của $c_0$)
Theo Chương 3, $c_0^* = \ell^1$ qua $a \mapsto \varphi_a$, và $(\ell^1)^* = \ell^\infty$ (@thm:bop-dual-ell1). Vậy mỗi $\Phi \in c_0^{**}$ được cho bởi một $b \in \ell^\infty$ duy nhất, với $\Phi(\varphi_a) = \sum_k a_k b_k$ và $b_k = \Phi(\varphi_{e_k})$. Với $x \in c_0$, phiếm hàm $J x$ thỏa $(J x)(\varphi_{e_k}) = x_k$, nên nó được cho bởi $b = x$. Do đó $J(c_0)$ là không gian con $c_0$ của $\ell^\infty = c_0^{**}$, một không gian con đóng thực sự. Chẳng hạn, $\Phi(\varphi_a) = \sum_k a_k$ được cho bởi $b = \mathbf{1}$, và nó không phải là $J x$ với bất kỳ $x \in c_0$ nào.
:::

Một không gian định chuẩn mà $J$ là toàn ánh được gọi là phản xạ. Chương 6 nghiên cứu các không gian phản xạ. Các không gian $\ell^p$ với $1 < p < \infty$ là phản xạ, và @ex:hahn-bidual-c0 cho thấy $c_0$ không phản xạ.

## Bổ sung đầy đủ

Chương 1 đã phát biểu rằng mọi không gian định chuẩn đều có một bổ sung đầy đủ (@thm:bsp-completion), và để lại cách dựng bằng dãy Cauchy cho @exr:bsp-completion-proof. Song đối ngẫu cho một cách dựng bổ sung đầy đủ ngắn hơn.

Cho $X$ là một không gian định chuẩn. Song đối ngẫu $X^{**}$ là đối ngẫu của $X^*$, nên nó là một không gian Banach theo @prop:bop-dual-complete. Gọi $\widehat{X}$ là bao đóng của $J(X)$ trong $X^{**}$. Khi đó $\widehat{X}$ là một không gian con đóng của một không gian Banach, nên nó là một không gian Banach. Ánh xạ $J \colon X \to \widehat{X}$ bảo toàn chuẩn theo @prop:hahn-bidual-isometry, và $J(X)$ trù mật trong $\widehat{X}$ theo định nghĩa của nó. Vậy $(\widehat{X}, J)$ là một bổ sung đầy đủ của $X$ theo nghĩa của @thm:bsp-completion. Phần duy nhất của định lý đó cho thấy nó trùng, sai khác một đẳng cấu đẳng cự, với bổ sung đầy đủ bằng dãy Cauchy.

Chẳng hạn, cho $X = c_{00}$ với chuẩn sup. Đối ngẫu của nó là $\ell^1$, theo @sec:bop-dual, nên $X^{**} = \ell^\infty$. Như trong @ex:hahn-bidual-c0, $J(c_{00})$ là $c_{00}$ nằm trong $\ell^\infty$. Bao đóng của nó trong $\ell^\infty$ là $c_0$, bổ sung đầy đủ của $c_{00}$.

::: check chk:hahn-bidual
1. Cho $X = \mathbb{R}^2$ với $\lVert \cdot \rVert_1$. Đồng nhất $X^*$ với $\mathbb{R}^2$ và $\lVert \cdot \rVert_\infty$, và $X^{**}$ với $\mathbb{R}^2$ và $\lVert \cdot \rVert_1$, qua phép ghép cặp $\langle a, x \rangle$. Trong các tọa độ này, $J$ là gì?
2. Trong @ex:hahn-bidual-c0, phiếm hàm $\Phi \in c_0^{**}$ nào được cho bởi $b_k = k/(k + 1)$? Chứng minh rằng nó không phải là $J x$ với bất kỳ $x \in c_0$ nào.
3. Chứng minh rằng $J(X)$ đóng trong $X^{**}$ khi và chỉ khi $X$ đầy đủ.
:::

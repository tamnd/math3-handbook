---
title: Phép biến đổi tự nhiên
source: content/F6-category-theory/02-functors/05-fnt-natural.md
source_hash: "0acad644"
translator: agent
reviewed_by: ""
---

Hai hàm tử có cùng nguồn và cùng đích có thể được so sánh theo từng vật. Một phép biến đổi tự nhiên là một phép so sánh như vậy giao hoán với mọi cấu xạ. Nó làm chính xác chữ “tự nhiên” mà A2 đã dùng cho ánh xạ từ một không gian vào song đối ngẫu của nó.

## Định nghĩa

::: definition def:fnt-natural (Phép biến đổi tự nhiên)
Cho $F, G \colon \mathcal{C} \to \mathcal{D}$ là các hàm tử. Một **phép biến đổi tự nhiên** $\alpha \colon F \Rightarrow G$ gán cho mỗi vật $X$ của $\mathcal{C}$ một cấu xạ $\alpha_X \colon F(X) \to G(X)$ của $\mathcal{D}$, sao cho với mỗi cấu xạ $f \colon X \to Y$ của $\mathcal{C}$
$$ G(f) \circ \alpha_X = \alpha_Y \circ F(f) . $$
Cấu xạ $\alpha_X$ là thành phần của $\alpha$ tại $X$. Đẳng thức trên là hình vuông tự nhiên của $f$.
:::

::: lean def:fnt-natural
:::

Nửa bên trái của @fig:fnt-naturality vẽ hình vuông này. Đi sang phải rồi đi xuống, hay đi xuống rồi sang phải, đều cho cùng một cấu xạ $F(X) \to G(Y)$. Các thành phần được chọn từng vật một, và các hình vuông buộc các lựa chọn đó lại với nhau.

::: figure fig:fnt-naturality {fig=f6-fnt-naturality width=0.9}
Bên trái: hình vuông tự nhiên của một cấu xạ $f \colon X \to Y$ đối với $\alpha \colon F \Rightarrow G$. Bên phải: hình vuông cho ánh xạ tập một phần tử $\eta_X \colon X \to \mathcal{P}(X)$, $x \mapsto \{x\}$, từ hàm tử đồng nhất của $\mathsf{Set}$ đến hàm tử tập lũy thừa. Cả hai đường đều gửi $x$ đến $\{f(x)\}$. Chương trình kiểm tra hình vuông cho mọi ánh xạ giữa các tập có nhiều nhất ba phần tử.
:::

Nửa bên phải của hình là ví dụ thứ nhất. Các ánh xạ tập một phần tử $\eta_X \colon X \to \mathcal{P}(X)$ tạo thành một phép biến đổi tự nhiên $\eta \colon 1_{\mathsf{Set}} \Rightarrow \mathcal{P}$, vì $\mathcal{P}(f)(\{x\}) = \{f(x)\} = \eta_Y(f(x))$. Ví dụ thứ hai đến từ lý thuyết nhóm.

::: proposition prop:fnt-abelianization-natural (Ánh xạ thương là tự nhiên)
Các ánh xạ thương $q_G \colon G \to G/G'$ tạo thành một phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{Grp}$ đến hàm tử $G \mapsto G/G'$ của @ex:fnt-functors, xem như một hàm tử vào $\mathsf{Grp}$.
:::

::: proof
Cho $f \colon G \to H$ là một đồng cấu, và $\bar f$ là ánh xạ cảm sinh $gG' \mapsto f(g)H'$. Khi đó $\bar f(q_G(g)) = f(g) H' = q_H(f(g))$ với mỗi $g \in G$.
:::

::: lean prop:fnt-abelianization-natural
:::

Tính tự nhiên là một điều kiện mạnh. Các phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{B}G$ đến chính nó là các phần tử $a \in G$ có $g a = a g$ với mọi $g$, nên chúng tạo thành tâm của $G$. Với $S_3$ chỉ có một phép như vậy, đó là phần tử đơn vị. Phần lớn các họ ánh xạ không tự nhiên.

## Song đối ngẫu

A2 đã định nghĩa ánh xạ lấy giá trị $E_V \colon V \to V^{**}$, $E_V(v)(\varphi) = \varphi(v)$, và chứng minh rằng nó là một đẳng cấu khi $V$ hữu hạn chiều (A2, @thm:dual-double-dual). Song đối ngẫu là một hàm tử hiệp biến $\mathsf{Vect}_K \to \mathsf{Vect}_K$: nó là hàm tử không gian đối ngẫu áp dụng hai lần, và nó gửi $T$ đến $T'' = (T')'$.

::: theorem thm:fnt-double-dual (Song đối ngẫu là tự nhiên)
Các ánh xạ $E_V$ tạo thành một phép biến đổi tự nhiên $E$ từ hàm tử đồng nhất của $\mathsf{Vect}_K$ đến hàm tử song đối ngẫu. Trên các không gian hữu hạn chiều, mỗi $E_V$ là một đẳng cấu.
:::

::: proof
Cho $T \colon V \to W$ là ánh xạ tuyến tính, $v \in V$ và $\varphi \in W^{*}$. Khi đó
$$ T''(E_V(v))(\varphi) = E_V(v)(T'(\varphi)) = (\varphi \circ T)(v) = \varphi(T v) = E_W(T v)(\varphi) . $$
Vậy $T'' \circ E_V = E_W \circ T$. Khẳng định thứ hai là định lý của A2.
:::

::: lean thm:fnt-double-dual
:::

@fig:fnt-double-dual vẽ hình vuông cho một ánh xạ $\mathbb{Q}^2 \to \mathbb{Q}^3$, và chương trình kiểm tra nó trên các vectơ và các phiếm hàm.

::: figure fig:fnt-double-dual {fig=f6-fnt-double-dual width=0.6}
Hình vuông $A'' \circ E_V = E_W \circ A$ cho một ánh xạ tuyến tính $A \colon \mathbb{Q}^2 \to \mathbb{Q}^3$. Với các vectơ thử $v$ và một lưới các phiếm hàm $\varphi$ trên $\mathbb{Q}^3$, chương trình kiểm tra rằng cả hai đường đều cho cùng một số $\varphi(Av)$.
:::

Một không gian hữu hạn chiều cũng đẳng cấu với đối ngẫu của nó, nhưng không có cách chọn các đẳng cấu nào là tự nhiên. Để so sánh $V$ với $V^{*}$, ta cần một hàm tử cho mỗi vế, và $V \mapsto V^{*}$ là phản biến. Trên các đẳng cấu có một dạng hiệp biến: gửi $T \colon V \to W$ đến $(T')^{-1} \colon V^{*} \to W^{*}$. Khi đó một họ tự nhiên $\theta_V \colon V \to V^{*}$ phải thỏa mãn $\theta_W \circ T = (T')^{-1} \circ \theta_V$, tức là $T' \circ \theta_W \circ T = \theta_V$, với mỗi đẳng cấu $T \colon V \to W$.

::: theorem thm:fnt-no-natural-dual (Không có đẳng cấu tự nhiên với không gian đối ngẫu)
Cho $\mathcal{V}$ là phạm trù có các vật là các không gian vectơ hữu hạn chiều trên $\mathbb{Q}$ và có các cấu xạ là các đẳng cấu giữa chúng. Không có họ đẳng cấu $\theta_V \colon V \to V^{*}$ nào thỏa mãn $T' \circ \theta_W \circ T = \theta_V$ với mọi đẳng cấu $T \colon V \to W$ của $\mathcal{V}$.
:::

::: proof
Giả sử có một họ như vậy. Lấy $V = W = \mathbb{Q}$ và $T(x) = 2x$. Với $\psi \in V^{*}$, $T'(\psi) = \psi \circ T = 2\psi$. Vậy với $v \in V$,
$$ T'(\theta_V(T v)) = 2\, \theta_V(2v) = 4\, \theta_V(v) . $$
Tính tự nhiên cho $4\, \theta_V(v) = \theta_V(v)$, nên $\theta_V(v) = 0$ với mọi $v$. Khi đó $\theta_V$ không phải là một đẳng cấu, mâu thuẫn.
:::

::: lean thm:fnt-no-natural-dual
:::

Chứng minh chỉ dùng một không gian và một vô hướng. Theo ngôn ngữ của dạng song tuyến tính $B(v, w) = \theta_V(v)(w)$, tính tự nhiên nói rằng $B(Tv, Tw) = B(v, w)$ với mọi đẳng cấu $T$, còn vô hướng $2$ nhân $B$ với $4$. Đây là dạng chính xác của nhận xét trong A2 rằng ánh xạ $V \to V^{*}$ “phụ thuộc vào cơ sở”.

## Định thức

Cho $n \ge 1$. Nhóm tuyến tính tổng quát cho một hàm tử $\mathrm{GL}_n \colon \mathsf{CRing} \to \mathsf{Grp}$. Hàm tử này gửi $R$ đến nhóm $\mathrm{GL}_n(R)$ các ma trận $n \times n$ khả nghịch trên $R$, và gửi một đồng cấu vành $f$ đến ánh xạ áp dụng $f$ vào từng phần tử của ma trận. Nhóm các phần tử khả nghịch cho một hàm tử $\mathsf{CRing} \to \mathsf{Grp}$, $R \mapsto R^{\times}$, gửi $f$ đến thu hẹp của nó trên các phần tử khả nghịch.

::: proposition prop:fnt-determinant (Định thức là tự nhiên)
Các ánh xạ $\det_R \colon \mathrm{GL}_n(R) \to R^{\times}$ tạo thành một phép biến đổi tự nhiên từ $\mathrm{GL}_n$ đến hàm tử các phần tử khả nghịch.
:::

::: proof
Mỗi $\det_R$ là một đồng cấu nhóm, nhờ $\det(AB) = \det A \det B$, và nó lấy giá trị trong $R^{\times}$, vì $\det A \det A^{-1} = 1$. Định thức là một đa thức với hệ số nguyên theo các phần tử của ma trận, chính là tổng theo các hoán vị của A1. Một đồng cấu vành $f$ bảo toàn tổng, tích và các số nguyên. Vậy $f(\det A) = \det f(A)$, trong đó $f(A)$ áp dụng $f$ vào các phần tử của ma trận.
:::

::: lean prop:fnt-determinant
:::

@fig:fnt-determinant vẽ hình vuông cho $f \colon \mathbb{Z} \to \mathbb{Z}/5$.

::: figure fig:fnt-determinant {fig=f6-fnt-determinant width=0.6}
Hình vuông định thức $\det \circ \mathrm{GL}_2(f) = f^{\times} \circ \det$ cho phép rút gọn $f \colon \mathbb{Z} \to \mathbb{Z}/5$. Rút gọn các phần tử rồi lấy định thức cho cùng một phần tử khả nghịch của $\mathbb{Z}/5$ như lấy định thức rồi rút gọn nó. Chương trình kiểm tra điều này cho mọi ma trận của $\mathrm{GL}_2(\mathbb{Z})$ có các phần tử nằm giữa $-3$ và $3$.
:::

## Đẳng cấu tự nhiên

::: definition def:fnt-natural-iso (Đẳng cấu tự nhiên)
Một phép biến đổi tự nhiên $\alpha \colon F \Rightarrow G$ là một **đẳng cấu tự nhiên** khi mỗi thành phần $\alpha_X$ là một đẳng cấu. Khi đó ta viết $F \cong G$.
:::

::: lean def:fnt-natural-iso
:::

Ánh xạ song đối ngẫu là một đẳng cấu tự nhiên trên các không gian hữu hạn chiều. Phép thử đẳng cấu được làm từng vật một, và các nghịch đảo tự động là tự nhiên, không cần thêm công sức nào.

::: theorem thm:fnt-componentwise-iso (Nghịch đảo của đẳng cấu tự nhiên)
Cho $\alpha \colon F \Rightarrow G$ là một phép biến đổi tự nhiên. Khi đó $\alpha$ là một đẳng cấu tự nhiên khi và chỉ khi có một phép biến đổi tự nhiên $\beta \colon G \Rightarrow F$ với $\beta_X \circ \alpha_X = 1_{F(X)}$ và $\alpha_X \circ \beta_X = 1_{G(X)}$ với mỗi $X$.
:::

::: proof
Nếu có một $\beta$ như vậy thì mỗi $\alpha_X$ có nghịch đảo $\beta_X$. Ngược lại, giả sử mỗi $\alpha_X$ là một đẳng cấu, và đặt $\beta_X = \alpha_X^{-1}$. Với $f \colon X \to Y$, hợp thành hình vuông $G(f) \circ \alpha_X = \alpha_Y \circ F(f)$ với $\alpha_Y^{-1}$ ở bên trái và với $\alpha_X^{-1}$ ở bên phải. Ta được $\alpha_Y^{-1} \circ G(f) = F(f) \circ \alpha_X^{-1}$, chính là hình vuông tự nhiên của $\beta$.
:::

::: lean thm:fnt-componentwise-iso
:::

## Liệt kê các phép biến đổi tự nhiên

Giữa các hàm tử của các phạm trù hữu hạn, ta có thể liệt kê các phép biến đổi tự nhiên. Chọn một thành phần cho mỗi vật, từ tập hom hữu hạn $\mathcal{D}(F(x), G(x))$, và giữ lại các lựa chọn mà với chúng mọi hình vuông đều giao hoán.

::: algorithm alg:fnt-natural (Liệt kê các phép biến đổi tự nhiên từ F đến G)
1. với mỗi cách chọn $a_x \in \mathcal{D}(F(x), G(x))$, một phần tử cho mỗi vật $x$
2. | nếu $G(f) \circ a_x = a_y \circ F(f)$ với mỗi $f \colon x \to y$, xuất ra $(a_x)$
:::

::: lean alg:fnt-natural
:::

```go file=examples/F6/functors/functors.go region=natural
var out [][]int
a := make([]int, C.Objects)
var choose func(x int)
choose = func(x int) {
    if x == C.Objects {
        for f := range C.Src {
            s, t := C.Src[f], C.Tgt[f]
            if D.Comp[G.Mor[f]][a[s]] != D.Comp[a[t]][F.Mor[f]] {
                return // the naturality square of f does not commute
            }
        }
        out = append(out, append([]int{}, a...))
        return
    }
    for _, m := range D.Hom(F.Ob[x], G.Ob[x]) {
        a[x] = m
        choose(x + 1)
    }
}
choose(0)
```

Phép tìm kiếm thử mọi lựa chọn, nên thời gian của nó là tích các cỡ của các tập hom. Phép thử `TestCenterAsNaturalTransformations` liệt kê các phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{B}G$ đến chính nó: có $1$ phép với $S_3$ và có $4$ phép với $\mathbb{Z}/4$, đúng bằng cấp của các tâm. Hàm `SetNats` đếm các phép biến đổi tự nhiên giữa hai hàm tử vào các tập hữu hạn, trong đó mỗi thành phần là một ánh xạ giữa các tập hữu hạn.

::: check chk:fnt-natural
1. Viết hình vuông tự nhiên của $\eta \colon 1_{\mathsf{Set}} \Rightarrow \mathcal{P}$ cho ánh xạ $f \colon \{1, 2\} \to \{a\}$ và phần tử $1$.
2. Họ các ánh xạ đồng nhất $X \to X$ có phải là một phép biến đổi tự nhiên từ $1_{\mathsf{Set}}$ đến chính nó không? Họ các ánh xạ $X \to \{\ast\}$ có phải là một phép biến đổi tự nhiên từ $1_{\mathsf{Set}}$ đến hàm tử hằng có giá trị $\{\ast\}$ không?
3. Tính cả hai đường của hình vuông định thức cho ma trận có các hàng $(2, 1)$ và $(1, 1)$ và $f \colon \mathbb{Z} \to \mathbb{Z}/5$.
:::

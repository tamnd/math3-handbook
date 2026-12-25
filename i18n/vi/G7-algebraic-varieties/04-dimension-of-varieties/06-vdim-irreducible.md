---
title: "Một phép thử cho tính bất khả quy"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/06-vdim-irreducible.md
source_hash: "bb6d0391"
translator: agent
reviewed_by: ""
---

## Các điểm trên các siêu phẳng

Có thể khó thấy từ các phương trình của nó rằng một đa tạp là bất khả quy. Thường có một cách dễ hơn: ánh xạ đa tạp đến một đa tạp bất khả quy, và nhìn vào các thớ.

::: example ex:vdim-incidence (Một điểm trên một siêu phẳng)
Một siêu phẳng $a_0x_0 + \dots + a_nx_n = 0$ trong $\mathbb{P}^n$ được cho bởi một điểm $a = [a_0 : \dots : a_n]$ của một $\mathbb{P}^n$ khác. Các cặp gồm một điểm và một siêu phẳng đi qua nó lập thành tập đóng
$$ I = \{ (x, a) \in \mathbb{P}^n \times \mathbb{P}^n : a_0x_0 + \dots + a_nx_n = 0 \} . $$
Thớ của phép chiếu thứ hai trên $a$ là chính siêu phẳng đó, một $\mathbb{P}^{n - 1}$. Vậy ta chờ đợi rằng $I$ bất khả quy có số chiều $n + (n - 1) = 2n - 1$. Với $n = 1$ điều này đúng: $I$ là đồ thị của $[a_0 : a_1] \mapsto [-a_1 : a_0]$, một đường cong đẳng cấu với $\mathbb{P}^1$.
:::

::: theorem thm:vdim-irreducible (Bất khả quy nhờ các thớ) {lean="none: Mathlib has no theorem on the dimension of fibres of morphisms of varieties, so this criterion for irreducibility has no statement there"}
Cho $\varphi : X \to Y$ là một cấu xạ toàn ánh của các đa tạp tựa xạ ảnh chuyển các tập đóng thành các tập đóng, chẳng hạn với $X$ xạ ảnh (@cor:mrat-image). Giả sử rằng $Y$ bất khả quy và mọi thớ của $\varphi$ bất khả quy và có cùng số chiều $e$. Khi đó $X$ bất khả quy, và $\dim X = \dim Y + e$.
:::

::: proof
Cho $X_1, \dots, X_l$ là các thành phần của $X$. Các tập $\varphi(X_i)$ là đóng, và hợp của chúng là tập bất khả quy $Y$. Vậy một số tập trong số chúng bằng $Y$, chẳng hạn các tập với $i \le t$. Với $i \le t$ cho $e_i = \dim X_i - \dim Y$, và cho $\varphi_i : X_i \to Y$ là hạn chế của $\varphi$.

Theo @thm:vdim-fibres có một tập con mở khác rỗng của $Y$ mà trên đó mỗi thớ $\varphi_i^{-1}(q)$ với $i \le t$ có số chiều $e_i$. Ta thu nhỏ nó sao cho nó không gặp các tập đóng $\varphi(X_i)$ với $i > t$. Chọn một điểm $q$ trong đó. Thớ $\varphi^{-1}(q)$ bất khả quy, và nó là hợp của các tập đóng $\varphi_1^{-1}(q), \dots, \varphi_t^{-1}(q)$. Vậy nó bằng một trong số chúng, chẳng hạn tập thứ nhất. Do đó $e_1 = e$.

Bây giờ cho $q$ là một điểm bất kỳ của $Y$. Tập $\varphi_1^{-1}(q)$ khác rỗng, vì $\varphi(X_1) = Y$. Theo phần 1 của @thm:vdim-fibres số chiều của nó ít nhất là $e_1 = e$. Nó là một tập con đóng của tập bất khả quy $\varphi^{-1}(q)$ có số chiều $e$, nên hai tập bằng nhau. Điều này đúng với mọi $q$, nên $X_1 = X$.
:::

Trong @ex:vdim-incidence đa tạp $I$ là xạ ảnh, và mọi thớ trên $\mathbb{P}^n$ bất khả quy có số chiều $n - 1$. Vậy $I$ bất khả quy có số chiều $2n - 1$, với mọi $n \ge 1$.

::: pitfall pit:vdim-closed-map (Ánh xạ phải đóng)
Cho $X = V(xy - 1) \cup \{ (0, 0) \}$ và cho $\varphi : X \to \mathbb{A}^1$ là phép chiếu đến $x$. Mọi thớ là các điểm đơn lẻ, nên chúng bất khả quy có số chiều $0$, và $\mathbb{A}^1$ bất khả quy. Nhưng $X$ có hai thành phần. Ảnh của tập đóng $V(xy - 1)$ không đóng.
:::

## Các ma trận có hạng nhỏ

Đồng nhất các ma trận $m \times n$ trên $k$ với các điểm của $\mathbb{A}^{mn}$. Các ma trận có hạng nhiều nhất là $r$ lập thành một tập con đóng $M_r$, vì chúng là các không điểm chung của mọi [[minor|định thức con]] cỡ $r + 1$.

::: definition def:vdim-determinantal (Đa tạp định thức)
Với $0 \le r \le \min(m, n)$ **đa tạp định thức** $M_r = M_r(m, n) \subseteq \mathbb{A}^{mn}$ là tập các ma trận $m \times n$ có hạng nhiều nhất là $r$.
:::

::: lean def:vdim-determinantal
:::

Một ma trận có hạng $1$ và cỡ $2 \times 3$ có bao nhiêu tham số? Nó là một tích $BC$ của một cột $B \in k^2$ và một hàng $C \in k^3$. Đó là $5$ tham số. Nhưng $(gB)(g^{-1}C)$ là cùng một ma trận với mọi $g \ne 0$. Vậy mất đi một tham số, và ta chờ đợi số chiều $4$ (@fig:vdim-ranks). Chứng minh tổng quát cũng như vậy.

::: figure fig:vdim-ranks {fig=g7-vdim-ranks width=0.72}
Các ma trận $2 \times 3$ theo hạng, vẽ phác. Ma trận không là một điểm, các ma trận có hạng nhiều nhất là $1$ lập thành một đa tạp có số chiều $4$, và tất cả các ma trận lập thành $\mathbb{A}^6$.
:::

::: proposition prop:vdim-determinantal (Số chiều của các đa tạp định thức) {lean="none: Mathlib has the variety of matrices of rank at most r only as a set, without its irreducibility and the dimension r(m + n - r)"}
Cho $0 \le r \le \min(m, n)$. Đa tạp $M_r \subseteq \mathbb{A}^{mn}$ bất khả quy, và
$$ \dim M_r = r(m + n - r) , \qquad mn - \dim M_r = (m - r)(n - r) . $$ {#eq:vdim-determinantal}
:::

::: proof
Với $r = 0$ tập đó là một điểm. Cho $r \ge 1$. Một ma trận có hạng nhiều nhất là $r$ khi và chỉ khi nó là tích của một ma trận $m \times r$ và một ma trận $r \times n$. Vậy cấu xạ
$$ \mu : \mathbb{A}^{m \times r} \times \mathbb{A}^{r \times n} \to M_r , \qquad (B, C) \mapsto BC $$
là toàn ánh. Nguồn của nó là một không gian afin có số chiều $mr + rn$. Ảnh của một tập bất khả quy là bất khả quy, nên $M_r$ bất khả quy.

Cho $A = B_0C_0$ có hạng đúng bằng $r$. Khi đó $B_0$ và $C_0$ có hạng $r$. Ta chứng tỏ rằng
$$ \mathrm{GL}_r(k) \to \mu^{-1}(A) , \qquad g \mapsto (B_0g, \, g^{-1}C_0) $$ {#eq:vdim-rank-fibre}
là một đẳng cấu của các đa tạp. Cho $BC = A$. Các cột của $B$ sinh ra không gian cột của $A$, và các cột của $B_0$ cũng vậy. Vậy $B = B_0g$ với đúng một $g \in \mathrm{GL}_r(k)$. Khi đó $B_0(gC) = B_0C_0$. Vì $B_0$ là đơn ánh với tư cách một ánh xạ tuyến tính, $C = g^{-1}C_0$. Vậy ánh xạ là song ánh. Với ánh xạ ngược của nó hãy chọn $r$ hàng của $B_0$ lập thành một ma trận khả nghịch $B_0'$, và cho $B'$ là các hàng tương ứng của $B$. Khi đó $g = (B_0')^{-1}B'$ được cho bởi các đa thức theo các phần tử của $B$.

Các ma trận có hạng đúng bằng $r$ lập thành một tập con mở khác rỗng của $M_r$. Trên các điểm của nó các thớ của $\mu$ có số chiều $\dim \mathrm{GL}_r(k) = r^2$. Theo phần 2 của @thm:vdim-fibres số này là $mr + rn - \dim M_r$. Vậy $\dim M_r = r(m + n - r)$, và $mn - r(m + n - r) = (m - r)(n - r)$.
:::

Số các định thức con cỡ $(r + 1) \times (r + 1)$ thường lớn hơn đối chiều rất nhiều. Với các ma trận $2 \times 3$ có hạng nhiều nhất là $1$ có ba định thức con, và đối chiều là $2$. Đa tạp xạ ảnh có nón là $M_1(2, 3)$ là đa tạp Segre $\mathbb{P}^1 \times \mathbb{P}^2 \subseteq \mathbb{P}^5$ (@prop:mrat-segre). Số chiều của nó là $3 = 4 - 1$, phù hợp với @lem:vdim-cone.

::: check chk:vdim-irreducible
1. Tìm số chiều của đa tạp mọi ma trận $n \times n$ có định thức $0$, trước hết bằng một phương trình, sau đó bằng @eq:vdim-determinantal.
2. Đa tạp mọi cặp $(p, q) \in \mathbb{P}^n \times \mathbb{P}^n$ với $p = q$ có bất khả quy không? Các thớ của phép chiếu thứ nhất của nó là gì?
3. Cho $\varphi : X \to Y$ như trong @thm:vdim-irreducible, nhưng chỉ giả sử rằng các thớ bất khả quy, không giả sử rằng các số chiều của chúng bằng nhau. Tìm một $X$ khả quy. *Gợi ý:* lấy $X \subseteq \mathbb{P}^1 \times \mathbb{P}^1$.
:::

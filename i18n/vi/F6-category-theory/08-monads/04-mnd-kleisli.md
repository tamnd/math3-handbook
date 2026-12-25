---
title: Phạm trù Kleisli và phạm trù Eilenberg-Moore
source: content/F6-category-theory/08-monads/04-mnd-kleisli.md
source_hash: "aed92bcf"
translator: agent
reviewed_by: ""
---

Mỗi phép liên hợp cho một đơn tử. Mục này đi theo chiều ngược lại: mỗi đơn tử đến từ một phép liên hợp, và thực ra từ hai phép liên hợp. Phạm trù Kleisli chỉ dùng các đại số tự do, còn phạm trù Eilenberg-Moore dùng mọi đại số. Trong các phép liên hợp có một đơn tử cho trước, hai phép liên hợp này là nhỏ nhất và lớn nhất.

## Phạm trù Kleisli

::: definition def:mnd-kleisli (Phạm trù Kleisli)
Cho $(T, \eta, \mu)$ là một đơn tử trên $\mathcal{C}$. **Phạm trù Kleisli** $\mathcal{C}_T$ có các vật là các vật của $\mathcal{C}$. Một cấu xạ $X \to Y$ trong $\mathcal{C}_T$ là một cấu xạ $f \colon X \to T(Y)$ trong $\mathcal{C}$. Hợp thành của $f \colon X \to T(Y)$ và $g \colon Y \to T(Z)$ là
$$ g \circ_T f = \mu_Z \circ T(g) \circ f , $$
và cấu xạ đồng nhất của $X$ là $\eta_X$.
:::

::: lean def:mnd-kleisli
:::

Các luật của một phạm trù suy ra từ các luật của đơn tử. Với $f \colon X \to T(Y)$, tính tự nhiên của $\eta$ và luật đơn vị trái cho $f \circ_T \eta_X = \mu_Y \circ T(f) \circ \eta_X = \mu_Y \circ \eta_{T(Y)} \circ f = f$. Luật đơn vị phải cho $\eta_Y \circ_T f = \mu_Y \circ T(\eta_Y) \circ f = f$. Với $h \colon Z \to T(W)$, tính tự nhiên của $\mu$ và luật kết hợp cho
$$ h \circ_T (g \circ_T f) = \mu_W \circ \mu_{T(W)} \circ T(T(h)) \circ T(g) \circ f = \mu_W \circ T(\mu_W \circ T(h) \circ g) \circ f = (h \circ_T g) \circ_T f . $$

Sau đây là ba ví dụ. Trong mỗi ví dụ, một cấu xạ Kleisli là một ánh xạ có hiệu ứng: nó có thể thất bại, có thể có nhiều giá trị, hoặc có thể có một danh sách các giá trị.

::: proposition prop:mnd-maybe-partial (Hàm bộ phận như các cấu xạ Kleisli)
Phạm trù Kleisli của đơn tử maybe đẳng cấu với phạm trù $\mathsf{Par}$ gồm các tập và các hàm bộ phận. Hàm tử là đồng nhất trên các vật, và nó đọc $f \colon X \to Y + 1$ như hàm bộ phận xác định tại các $x$ có $f(x) \ne \ast$.
:::

::: proof
Mỗi hàm bộ phận từ $X$ đến $Y$ đến từ đúng một ánh xạ $X \to Y + 1$, nên hàm tử là một song ánh trên mỗi tập hom. Cấu xạ đồng nhất $\eta_X$ là phép bao hàm $X \to X + 1$, xác định ở mọi nơi. Cho $f \colon X \to Y + 1$ và $g \colon Y \to Z + 1$. Ánh xạ $T(g)$ bằng $g$ trên $Y$ và gửi $\ast$ tới điểm mới bên ngoài, còn $\mu_Z$ gộp hai điểm mới làm một. Vậy $(g \circ_T f)(x)$ là $g(f(x))$ khi $f(x) \in Y$, và là $\ast$ khi $f(x) = \ast$. Đây là hợp thành của các hàm bộ phận: nó xác định tại $x$ khi $f$ xác định tại $x$ và $g$ xác định tại $f(x)$.
:::

::: lean prop:mnd-maybe-partial
:::

@fig:mnd-kleisli tính một hợp thành của các hàm bộ phận theo cách này.

::: figure fig:mnd-kleisli {fig=f6-mnd-kleisli width=0.95}
Hợp thành Kleisli của hai ánh xạ bộ phận, với đơn tử maybe trên $X = \{0, 1, 2, 3\}$. Bên trái: $f \colon X \to X + 1$ gửi $0, 1, 3$ tới $1, 3, 0$ và gửi $2$ tới điểm mới $\star$, còn $g \colon X \to X + 1$ gửi $0, 2, 3$ tới $2, 3, 1$ và gửi $1$ tới $\star$. Ánh xạ $T(g)$ mở rộng $g$ bằng $\star \mapsto \star$, và $\mu$ gộp hai điểm mới làm một. Bên phải: hợp thành $\mu \circ T(g) \circ f$ là hợp thành của các ánh xạ bộ phận. Nó xác định tại $2$ trong $4$ điểm, với $1 \mapsto 1$ và $3 \mapsto 2$. Chương trình tính hợp thành theo cả hai cách và kiểm tra rằng chúng trùng nhau. Nó kiểm tra các luật đồng nhất của phạm trù Kleisli trên cả $625$ ánh xạ từ $X$ đến $X + 1$, và luật kết hợp cho $f$ nằm giữa hai ánh xạ bất kỳ trong số đó.
:::

Hai ví dụ còn lại như sau.

1. *Quan hệ.* Một ánh xạ $f \colon X \to \mathcal{P}(Y)$ là một [[relation|quan hệ]] $R_f = \{(x, y) : y \in f(x)\}$ từ $X$ đến $Y$. Hợp thành Kleisli gửi $x$ tới $\bigcup_{y \in f(x)} g(y)$. Vậy $z \in (g \circ_T f)(x)$ khi có một $y$ với $(x, y) \in R_f$ và $(y, z) \in R_g$. Đây là hợp thành của các quan hệ, nên phạm trù Kleisli của đơn tử tập lũy thừa là phạm trù $\mathsf{Rel}$ gồm các tập và các quan hệ.
2. *Danh sách.* Một ánh xạ $f \colon X \to Y^\ast$ cho một danh sách các giá trị với mỗi đầu vào. Hợp thành áp dụng $g$ cho từng phần tử của $f(x)$ rồi nối các danh sách lại. Với $f(1) = [2, 3]$, $g(2) = [5]$ và $g(3) = [6, 7]$, hợp thành gửi $1$ tới $[5, 6, 7]$.

Gói `monad` hợp thành các cấu xạ Kleisli bằng @alg:mnd-kleisli.

::: algorithm alg:mnd-kleisli (Hợp thành Kleisli trên các tập hữu hạn)
1. tính bảng của $T(g) \colon T(Y) \to T(T(Z))$ và bảng của $\mu_Z$
2. với mỗi $x \in X$
3. | đặt $h(x) = \mu_Z(T(g)(f(x)))$
4. trả về $h$
:::

::: lean alg:mnd-kleisli
:::

Chi phí là $O(|X|)$ bước sau các bảng của bước 1, vốn tốn $O(|T(Y)| + |T(T(Z))|)$. Đây là vòng lặp.

```go file=examples/F6/monad/monad.go region=kleisli
Tg := T.Map(g, T.Size(k)) // T(g): T(Y) → T(T(Z))
mu := T.Mult(k)           // μ: T(T(Z)) → T(Z)
h := make([]int, len(f))
for x, y := range f {
    h[x] = mu[Tg[y]]
}
```

## Phạm trù Eilenberg-Moore

::: definition def:mnd-eilenberg-moore (Phạm trù Eilenberg-Moore)
Cho $T$ là một đơn tử trên $\mathcal{C}$. **Phạm trù Eilenberg-Moore** $\mathcal{C}^T$ có các vật là các đại số trên $T$ và các cấu xạ là các cấu xạ đại số. Hàm tử quên $U^T \colon \mathcal{C}^T \to \mathcal{C}$ gửi $(X, a)$ tới $X$.
:::

::: lean def:mnd-eilenberg-moore
:::

Theo @sec:mnd-algebras, phạm trù Eilenberg-Moore của đơn tử danh sách là $\mathsf{Mon}$, và của đơn tử maybe là phạm trù các tập có điểm gốc. Phạm trù Eilenberg-Moore của đơn tử tập lũy thừa là phạm trù các dàn đầy đủ và các ánh xạ bảo toàn cận trên nhỏ nhất.

::: theorem thm:mnd-eilenberg-moore (Mọi đơn tử đều đến từ một phép liên hợp)
Cho $T$ là một đơn tử trên $\mathcal{C}$.

1. Hàm tử $F^T \colon \mathcal{C} \to \mathcal{C}^T$ với $F^T(X) = (T(X), \mu_X)$ và $F^T(f) = T(f)$ là liên hợp trái của $U^T$. Đơn vị là $\eta$, đối đơn vị tại $(Y, b)$ là $b$, và đơn tử của $F^T \dashv U^T$ là $T$.
2. Hàm tử $F_T \colon \mathcal{C} \to \mathcal{C}_T$ với $F_T(X) = X$ và $F_T(f) = \eta_Y \circ f$ là liên hợp trái của $G_T \colon \mathcal{C}_T \to \mathcal{C}$, với $G_T(Y) = T(Y)$ và $G_T(g) = \mu_Z \circ T(g)$. Đơn tử của $F_T \dashv G_T$ là $T$.
:::

::: proof
1. Cặp $(T(X), \mu_X)$ là đại số tự do của @sec:mnd-algebras, và $T(f)$ là một cấu xạ đại số. Luật kết hợp $b \circ \mu_Y = b \circ T(b)$ nói rằng $b \colon (T(Y), \mu_Y) \to (Y, b)$ là một cấu xạ đại số. Với một cấu xạ đại số $h \colon (Y, b) \to (Y', b')$, tính tự nhiên của đối đơn vị là $h \circ b = b' \circ T(h)$, chính là định nghĩa. Các đẳng thức tam giác là $\mu_X \circ T(\eta_X) = 1$ và $b \circ \eta_Y = 1$, tức là luật đơn vị phải và luật đơn vị của đại số. Theo @thm:adj-unit-counit, đây là một phép liên hợp. Đơn tử của nó là $U^T F^T = T$, với đơn vị $\eta$ và phép nhân $U^T(\mu_X) = \mu_X$.
2. Hàm tử $F_T$ bảo toàn hợp thành, vì $F_T(g) \circ_T F_T(f) = \mu \circ T(\eta) \circ T(g) \circ \eta \circ f = \eta \circ g \circ f$ theo luật đơn vị và tính tự nhiên của $\eta$. Hàm tử $G_T$ bảo toàn hợp thành, vì $G_T(g \circ_T f) = \mu \circ T(\mu) \circ T(T(g)) \circ T(f) = \mu \circ T(g) \circ \mu \circ T(f)$ theo luật kết hợp và tính tự nhiên của $\mu$. Cả hai bảo toàn cấu xạ đồng nhất, vì $F_T(1_X) = \eta_X$ và $G_T(\eta_X) = \mu_X \circ T(\eta_X) = 1$. Các tập hom $\mathcal{C}_T(F_T(X), Y)$ và $\mathcal{C}(X, G_T(Y))$ đều là tập các cấu xạ $X \to T(Y)$. Theo ngôn ngữ đơn vị và đối đơn vị, đơn vị là $\eta_X$ và đối đơn vị tại $Y$ là $1_{T(Y)}$, đọc như một cấu xạ Kleisli $T(Y) \to Y$. Các đẳng thức tam giác là $1_{T(X)} \circ_T (\eta_{T(X)} \circ \eta_X) = \eta_X$ và $\mu_Y \circ \eta_{T(Y)} = 1$. Với $g \colon Y \to T(Y')$, tính tự nhiên của đối đơn vị nói rằng $\mu_{Y'} \circ T(g) = \mu_{Y'} \circ \eta_{T(Y')} \circ \mu_{Y'} \circ T(g)$, chính là luật đơn vị trái. Cuối cùng, $G_T F_T(f) = \mu_Y \circ T(\eta_Y) \circ T(f) = T(f)$ và $G_T(1_{T(X)}) = \mu_X$.
:::

::: lean thm:mnd-eilenberg-moore
:::

## Kleisli là đầu, Eilenberg-Moore là cuối

Cố định một đơn tử $T$ trên $\mathcal{C}$. Xét mọi phép liên hợp $F \dashv G$, với $F \colon \mathcal{C} \to \mathcal{D}$, có đơn tử là $T$. @thm:mnd-eilenberg-moore cho hai phép liên hợp như vậy, và @fig:mnd-adjunctions cho thấy chúng so sánh với một phép liên hợp bất kỳ khác ra sao.

::: figure fig:mnd-adjunctions {fig=f6-mnd-adjunctions width=0.85}
Phép liên hợp Kleisli, phép liên hợp Eilenberg-Moore và một phép liên hợp $F \dashv G$ có cùng đơn tử $T$, được nối với nhau bởi hai hàm tử so sánh. Ba phép liên hợp $F_T \dashv G_T$, $F \dashv G$ và $F^T \dashv U^T$ đều có đơn tử $T$ trên $\mathcal{C}$. Hàm tử so sánh $L$ đi từ phạm trù Kleisli $\mathcal{C}_T$ đến $\mathcal{D}$, và hàm tử so sánh $K$ đi từ $\mathcal{D}$ đến phạm trù Eilenberg-Moore $\mathcal{C}^T$. Chúng thỏa $L \circ F_T = F$, $G \circ L = G_T$, $K \circ F = F^T$ và $U^T \circ K = G$. Chương trình kiểm tra bốn đẳng thức này cho đơn tử maybe, với $\mathcal{D}$ là phạm trù các tập có điểm gốc, trên mọi vật và mọi cấu xạ giữa các tập có nhiều nhất $3$ điểm.
:::

::: theorem thm:mnd-initial-terminal (Kleisli là đầu và Eilenberg-Moore là cuối) {lean="none: thư viện này có hàm tử so sánh, nhưng chưa có tính duy nhất và chưa có hàm tử từ phạm trù Kleisli"}
Cho $F \dashv G$ là một phép liên hợp với đơn vị $\eta$, đối đơn vị $\varepsilon$ và đơn tử $T$, trong đó $F \colon \mathcal{C} \to \mathcal{D}$.

1. Có đúng một hàm tử $K \colon \mathcal{D} \to \mathcal{C}^T$ với $U^T \circ K = G$ và $K \circ F = F^T$. Đó là $K(Y) = (G(Y), G(\varepsilon_Y))$ và $K(h) = G(h)$.
2. Có đúng một hàm tử $L \colon \mathcal{C}_T \to \mathcal{D}$ với $G \circ L = G_T$ và $L \circ F_T = F$. Đó là $L(X) = F(X)$ và $L(f) = \varepsilon_{F(Y)} \circ F(f)$ với $f \colon X \to T(Y)$.
:::

Hàm tử $K$ là **hàm tử so sánh** của phép liên hợp.

::: proof
Ta chứng minh phần 1, còn phần 2 là @exr:mnd-initial-terminal. Trước hết, $K(Y)$ là một đại số. Luật đơn vị $G(\varepsilon_Y) \circ \eta_{G(Y)} = 1$ là một đẳng thức tam giác. Tính tự nhiên của $\varepsilon$ tại cấu xạ $\varepsilon_Y$ cho $\varepsilon_Y \circ \varepsilon_{F G(Y)} = \varepsilon_Y \circ F G(\varepsilon_Y)$. Áp dụng $G$ ta được luật kết hợp
$$ G(\varepsilon_Y) \circ \mu_{G(Y)} = G(\varepsilon_Y) \circ T(G(\varepsilon_Y)) . $$
Với $h \colon Y \to Y'$, tính tự nhiên của $\varepsilon$ tại $h$ cho $G(h) \circ G(\varepsilon_Y) = G(\varepsilon_{Y'}) \circ T(G(h))$, nên $G(h)$ là một cấu xạ đại số. Vậy $K$ là một hàm tử, và $U^T \circ K = G$. Ngoài ra $K(F(X)) = (T(X), G(\varepsilon_{F(X)})) = (T(X), \mu_X) = F^T(X)$, và $K(F(f)) = T(f)$.

Về tính duy nhất, cho $K'$ là một hàm tử có hai tính chất trên. Khi đó $K'(h) = G(h)$, và $K'(Y) = (G(Y), b)$ với một ánh xạ cấu trúc $b$ nào đó. Hàm tử $K'$ gửi $\varepsilon_Y \colon F(G(Y)) \to Y$ tới một cấu xạ đại số $G(\varepsilon_Y) \colon (T(G(Y)), \mu_{G(Y)}) \to (G(Y), b)$, vì $K' F = F^T$. Vậy $G(\varepsilon_Y) \circ \mu_{G(Y)} = b \circ T(G(\varepsilon_Y))$. Hợp thành hai vế với $T(\eta_{G(Y)})$ ở bên phải. Vế trái trở thành $G(\varepsilon_Y)$ theo luật đơn vị phải. Vế phải trở thành $b \circ T(G(\varepsilon_Y) \circ \eta_{G(Y)}) = b$ theo một đẳng thức tam giác. Vậy $b = G(\varepsilon_Y)$ và $K' = K$.
:::

Sau đây là ba ví dụ.

1. Với phép liên hợp vị nhóm tự do, $K(M)$ là tập nền của $M$ cùng với ánh xạ nhân hết các phần tử của một danh sách. Theo @thm:mnd-list-monoids, $K \colon \mathsf{Mon} \to \mathsf{Set}^T$ là một đẳng cấu phạm trù.
2. Với các tập có điểm gốc của @sec:mnd-definition, $K(Y, y_0)$ là đại số maybe với $a(\ast) = y_0$. Một lần nữa $K$ là một đẳng cấu. Ở đây $L$ gửi một hàm bộ phận $X \to Y$ tới ánh xạ $X + 1 \to Y + 1$ gửi $\ast$ và các điểm mà hàm không xác định tới $\ast$.
3. Với $D \dashv U$ trên $\mathsf{Top}$, đơn tử là đơn tử đồng nhất. Đại số duy nhất của nó trên một tập $X$ là $(X, 1_X)$, nên $\mathsf{Set}^T = \mathsf{Set}$ và $K = U$. Hàm tử $K$ này không đầy: ánh xạ đồng nhất từ không gian thô trên $\{0, 1\}$ đến không gian rời rạc trên cùng tập đó không liên tục. Vậy $K$ không là một tương đương (@thm:eqv-criterion).

::: check chk:mnd-kleisli
1. Trong phạm trù Kleisli của đơn tử tập lũy thừa, cấu xạ đồng nhất của $X$ là quan hệ nào?
2. Với đơn tử danh sách, đặt $f(x) = [x, x]$ và $g(x) = [x, x + 1]$ trên $\mathbb{N}$. Tính $(g \circ_T f)(0)$ và $(f \circ_T g)(0)$.
3. Với phép liên hợp nhóm tự do, đại số $K(G)$ của một nhóm $G$ là gì?
:::

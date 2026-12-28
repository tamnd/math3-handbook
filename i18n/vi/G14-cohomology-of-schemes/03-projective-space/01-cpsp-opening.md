---
title: "Một bảng đối xứng"
source: content/G14-cohomology-of-schemes/03-projective-space/01-cpsp-opening.md
source_hash: "a733c40a"
translator: agent
reviewed_by: ""
---

## Đường thẳng

Cho $k$ là một trường. Chương 2 đã tìm một cơ sở gồm các đơn thức cho mỗi nhóm $H^i(\mathbb{P}^1_k, \mathcal{O}(m))$ (@ex:cech-line). Sau đây là các số chiều, trong đó $h^i(\mathcal{F}) = \dim_k H^i(X, \mathcal{F})$ với một bó $\mathcal{F}$ trên một lược đồ $X$ trên $k$:

| $m$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}(m))$ | $0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| $h^1(\mathcal{O}(m))$ | $4$ | $3$ | $2$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Hãy đọc hàng thứ nhất từ trái sang phải và hàng thứ hai từ phải sang trái: hai danh sách này giống nhau. Tâm đối xứng là $m = -1$, ở đó cả hai số đều bằng $0$ (@fig:cpsp-line). Vậy
$$ h^1(\mathcal{O}(m)) = h^0(\mathcal{O}(-2 - m)) \qquad \text{với mọi } m \in \mathbb{Z} . $$ {#eq:cpsp-line-symmetry}

::: figure fig:cpsp-line {fig=g14-cpsp-line width=0.9}
Bảng của $\mathbb{P}^1$. Các chấm là $h^0(\mathcal{O}(m))$ và các vòng tròn là $h^1(\mathcal{O}(m))$. Ánh xạ $m \mapsto -2 - m$ là phép đối xứng qua đường nét đứt tại $m = -1$. Ánh xạ này đổi chỗ các chấm và các vòng tròn.
:::

Các đơn thức cho ta thấy lý do. Không gian $H^0(\mathcal{O}(m))$ có cơ sở $x_0^ax_1^b$ với $a, b \geq 0$ và $a + b = m$. Không gian $H^1(\mathcal{O}(m'))$ có cơ sở $x_0^{a'}x_1^{b'}$ với $a', b' \leq -1$ và $a' + b' = m'$. Ánh xạ
$$ x_0^ax_1^b \mapsto x_0^{-1-a}x_1^{-1-b} $$ {#eq:cpsp-flip}
đi từ cơ sở thứ nhất đến cơ sở thứ hai ứng với $m' = -2 - m$, và khi làm hai lần thì ta trở lại đơn thức ban đầu. Với $m = 2$, ánh xạ này gửi $x_0^2, x_0x_1, x_1^2$ đến
$$ \frac{1}{x_0^3x_1} , \qquad \frac{1}{x_0^2x_1^2} , \qquad \frac{1}{x_0x_1^3} , $$
tức là cơ sở của $H^1(\mathcal{O}(-4))$. Tích của một đơn thức với ảnh của nó luôn là $\frac{1}{x_0x_1}$, phần tử cơ sở duy nhất của $H^1(\mathcal{O}(-2))$. Đây là tích của @ex:cech-pairing.

## Mặt phẳng

Bảng của $\mathbb{P}^2$ là gì? Ba tập $U_i = \{x_i \neq 0\}$ phủ mặt phẳng. Vậy có các đối xích ứng với một, hai và ba tập, và có thể có các nhóm $H^0$, $H^1$ và $H^2$, nhưng không có nhóm nào bậc cao hơn (@cor:cech-bound).

Một đối xích bậc $2$ là một lát cắt trên $U_0 \cap U_1 \cap U_2$, tức là một tổng các đơn thức $x_0^ax_1^bx_2^c$ với các số mũ bất kỳ và $a + b + c = m$. Một đối bờ là một tổng của ba lát cắt, mỗi lát cắt trên một tập $U_i \cap U_j$. Trên tập đó, một đơn thức chỉ có thể có số mũ âm ở $x_i$ và $x_j$. Vậy các đơn thức có ba số mũ âm là các đơn thức mà không đối bờ nào chứa, và $H^2(\mathcal{O}(m))$ có cơ sở
$$ x_0^ax_1^bx_2^c , \qquad a, b, c \leq -1 , \quad a + b + c = m . $$
Có $1$ đơn thức như vậy với $m = -3$. Có $3$ đơn thức với $m = -4$ và $6$ đơn thức với $m = -5$. Ánh xạ $x^a \mapsto x^{-1-a}$ theo mỗi biến gửi các dạng bậc $m$ đến cơ sở này ứng với $-3 - m$. Vậy phép đối xứng $m \mapsto -3 - m$ đổi chỗ $h^0$ và $h^2$.

Còn lại là $H^1$. Hãy xét một đơn thức có số mũ thuộc cả hai dấu, $\frac{x_0x_1}{x_2^3}$, ở bậc $m = -1$. Nó chỉ có số mũ âm ở $x_2$. Vậy nó là một lát cắt trên $U_2$, trên $U_0 \cap U_2$, trên $U_1 \cap U_2$ và trên $U_0 \cap U_1 \cap U_2$, và không là lát cắt trên tập nào khác. Một $1$-đối xích gồm các bội của nó là $(c_{01}, c_{02}, c_{12}) = (0, c_{02}, c_{12})$. Đối xích này là một đối chu trình nếu $c_{12} - c_{02} + c_{01} = 0$, tức là nếu $c_{12} = c_{02}$. Khi đó nó là đối bờ của $0$-đối xích $(0, 0, c_{02})$. Vậy đơn thức này không cho ta gì trong $H^1$.

Ta còn phải làm điều này cho mọi đơn thức, với mọi $n$ và với mọi vành. Khi đó ta biết phần nào của bảng chỉ ngẫu nhiên đúng với đường thẳng, và phần nào là một quy luật: mỗi dạng có một phần tử đối ngẫu ứng với nó.

::: check chk:cpsp-opening

1. Đơn thức nào của $H^1(\mathbb{P}^1, \mathcal{O}(-5))$ ứng với $x_0^3$ qua @eq:cpsp-flip? Đơn thức nào ứng với $x_0x_1^2$?
2. Với những $m$ nào thì mọi nhóm $H^i(\mathbb{P}^2, \mathcal{O}(m))$ đều bằng $0$, nếu ta tin rằng $H^1 = 0$ luôn đúng?
3. Trên những tập nào trong bảy tập $U_i$, $U_i \cap U_j$ và $U_0 \cap U_1 \cap U_2$ của $\mathbb{P}^2$ thì $\frac{x_1^2}{x_0x_2}$ là một lát cắt của $\mathcal{O}$? Bạn có thể lập những $1$-đối xích nào và những $2$-đối xích nào bằng các bội của nó? Mỗi $2$-đối xích này có là một đối bờ không?
:::

---
title: Các phép kết hợp không tầm thường
source: content/F14-monoidal-categories/01-monoidal-categories/07-mnct-cocycle.md
source_hash: "7d8f0811"
translator: agent
reviewed_by: ""
---

Trong mọi ví dụ của ta, phép kết hợp chỉ dời các dấu ngoặc. Với các không gian vectơ, ngũ giác không đúng với $-\alpha$. Khi có phân bậc, vô hướng có thể phụ thuộc vào các bậc. Cho $G$ là một nhóm với phần tử trung hòa $1$, và cho $\omega \colon G^3 \to K^\times$ là một ánh xạ tới các phần tử khác không của $K$. Trên các không gian $G$-phân bậc ta đặt
$$ \alpha^\omega \colon (U \otimes V) \otimes W \to U \otimes (V \otimes W) , \qquad (u \otimes v) \otimes w \mapsto \omega(a, b, c) \, u \otimes (v \otimes w) $$ {#eq:mnct-alpha-omega}
với $u \in U_a$, $v \in V_b$ và $w \in W_c$. Với $\omega$ nào thì đây là một phạm trù monoidal?

## Phương trình cho $\omega$

::: definition def:mnct-cocycle (Đối chu trình, đối bờ)
Cho $G$ là một nhóm và $K$ là một trường. Một ánh xạ $\omega \colon G^3 \to K^\times$ là một **3-đối chu trình của nhóm** $G$ với giá trị trong $K^\times$ nếu
$$ \omega(b, c, d) \, \omega(a, bc, d) \, \omega(a, b, c) = \omega(a, b, cd) \, \omega(ab, c, d) $$ {#eq:mnct-cocycle}
với mọi $a, b, c, d \in G$. Nó được gọi là chuẩn hóa nếu $\omega(a, 1, b) = 1$ với mọi $a, b \in G$. Đối bờ của một ánh xạ $\beta \colon G^2 \to K^\times$ là ánh xạ
$$ \partial \beta (a, b, c) = \frac{\beta(b, c) \, \beta(a, bc)}{\beta(ab, c) \, \beta(a, b)} . $$ {#eq:mnct-coboundary}
:::

Tích và nghịch đảo của các đối chu trình là các đối chu trình. Với một đối chu trình chuẩn hóa, giá trị bằng $1$ ngay khi một trong ba đối số bằng $1$. Để thấy điều này, đặt $b = 1$ trong @eq:mnct-cocycle, ta được $\omega(1, c, d) = 1$, rồi đặt $c = 1$, ta được $\omega(a, b, 1) = 1$.

::: theorem thm:mnct-vec-omega (Không gian phân bậc với một đối chu trình)
Cho $\omega \colon G^3 \to K^\times$ là một ánh xạ. Khi đó $\alpha^\omega$ là một đẳng cấu tự nhiên của các không gian $G$-phân bậc.

1. Ngũ giác đúng với $\alpha^\omega$ khi và chỉ khi $\omega$ là một 3-đối chu trình.
2. Tam giác đúng với $\alpha^\omega$ và các phép đơn vị thông thường $\lambda$ và $\rho$ khi và chỉ khi $\omega(a, 1, b) = 1$ với mọi $a, b \in G$.

Vậy với mỗi 3-đối chu trình chuẩn hóa $\omega$, các không gian phân bậc với $\alpha^\omega$, $\lambda$ và $\rho$ lập thành một phạm trù monoidal tuyến tính. Ta gọi nó là $\mathsf{Vect}_K(G, \omega)$.
:::

::: proof
Không gian $(U \otimes V) \otimes W$ là tổng trực tiếp của các không gian $(U_a \otimes V_b) \otimes W_c$, và trên mỗi không gian đó $\alpha^\omega$ là $\alpha$ nhân với một vô hướng khác không. Vậy nó là một đẳng cấu, và nó giữ các bậc. Các cấu xạ của các không gian phân bậc cũng giữ các bậc, nên chúng giao hoán với các vô hướng này, và $\alpha^\omega$ là tự nhiên.

1. Cho $u$, $v$, $w$ và $x$ có các bậc $a$, $b$, $c$ và $d$. Cả hai đường đi gửi $((u \otimes v) \otimes w) \otimes x$ tới một bội của $u \otimes (v \otimes (w \otimes x))$. Trên đường dài, ba cạnh cho các vô hướng $\omega(a, b, c)$, rồi $\omega(a, bc, d)$, vì $v \otimes w$ có bậc $bc$, rồi $\omega(b, c, d)$. Trên đường ngắn, chúng là $\omega(ab, c, d)$, vì $u \otimes v$ có bậc $ab$, rồi $\omega(a, b, cd)$. Nếu @eq:mnct-cocycle đúng, hai đường đi cho cùng một kết quả trên các vectơ này, và các vectơ này sinh ra không gian. Ngược lại, lấy $K_a$, $K_b$, $K_c$ và $K_d$ với các vectơ $1$. Nếu hai đường đi cho cùng một ánh xạ, thì các vô hướng bằng nhau.
2. Cho $u$ có bậc $a$ và $v$ có bậc $b$. Phần tử $z \in K$ có bậc $1$. Khi đó $(1 \otimes \lambda) \circ \alpha^\omega$ gửi $(u \otimes z) \otimes v$ tới $\omega(a, 1, b) \, u \otimes z v$, còn $\rho \otimes 1$ gửi nó tới $zu \otimes v$. Hai kết quả này trùng nhau với mọi $u$, $z$ và $v$ khi và chỉ khi $\omega(a, 1, b) = 1$.

Các ánh xạ $\alpha^\omega$, $\lambda$ và $\rho$ là các đẳng cấu, và $\otimes$ song tuyến tính trên các cấu xạ như với các không gian vectơ.
:::

Ta không mất gì khi chỉ xét các đối chu trình chuẩn hóa, vì mỗi đối chu trình trở thành chuẩn hóa sau khi ta nhân nó với một đối bờ (@exr:mnct-normalize).

## Khi nào đối chu trình có ảnh hưởng?

Một lựa chọn khéo của các ánh xạ tích có thể làm mất $\omega$ không? Ta tìm một hàm tử monoidal là phép đồng nhất trên các không gian và các ánh xạ.

::: proposition prop:mnct-coboundary (Có thể bỏ các đối bờ)
Cho $\omega$ và $\omega'$ là các 3-đối chu trình chuẩn hóa của $G$ với giá trị trong $K^\times$. Hàm tử đồng nhất của các không gian phân bậc mở rộng được thành một hàm tử monoidal mạnh $\mathsf{Vect}_K(G, \omega) \to \mathsf{Vect}_K(G, \omega')$ khi và chỉ khi $\omega'/\omega$ là một đối bờ.
:::

::: proof
Cho $\varphi_{V, W} \colon V \otimes W \to V \otimes W$ là một đẳng cấu tự nhiên. Trên $K_a \otimes K_b$, có số chiều $1$, nó là một vô hướng $\beta(a, b) \in K^\times$. Với $v \in V_a$ và $w \in W_b$, ta có các cấu xạ $K_a \to V$, $1 \mapsto v$, và $K_b \to W$, $1 \mapsto w$. Tính tự nhiên của $\varphi$ đối với chúng cho $\varphi(v \otimes w) = \beta(a, b) \, v \otimes w$. Ngược lại, mỗi ánh xạ $\beta \colon G^2 \to K^\times$ cho một đẳng cấu tự nhiên theo công thức này. Ánh xạ $\varphi_0 \colon K \to K$ là một vô hướng $c \neq 0$.

Trên các vectơ có bậc $a$, $b$ và $c'$, đẳng thức @eq:mnct-lax-assoc nói rằng
$$ \omega(a, b, c') \, \beta(ab, c') \, \beta(a, b) = \beta(a, bc') \, \beta(b, c') \, \omega'(a, b, c') . $$ {#eq:mnct-omega-beta}
Ở đây $F(\alpha)$ ở vế trái là $\alpha^\omega$, còn $\alpha^{\omega'}$ ở vế phải thuộc về phạm trù đích. Vậy đẳng thức đúng khi và chỉ khi $\omega'/\omega = \partial(\beta^{-1})$. Nếu có một hàm tử như thế, thì $\omega'/\omega$ là một đối bờ.

Ngược lại, cho $\omega'/\omega$ là một đối bờ, và viết nó thành $\partial(\beta^{-1})$. Ta còn cần các đẳng thức đơn vị @eq:mnct-lax-unit, chúng nói rằng $\beta(1, a) c = 1 = \beta(a, 1) c$ với mọi $a$. Đặt $b = 1$ trong @eq:mnct-omega-beta. Cả hai đối chu trình đều chuẩn hóa, nên $\beta(a, c') \beta(a, 1) = \beta(a, c') \beta(1, c')$. Vậy $\beta(a, 1) = \beta(1, c')$ với mọi $a$ và $c'$. Tất cả các giá trị này là một số $b_0$, và $c = b_0^{-1}$ thỏa mãn các đẳng thức đơn vị.
:::

Thương của các 3-đối chu trình theo các đối bờ là đối đồng điều nhóm $H^3(G, K^\times)$. Ta không dùng sự kiện này, nhưng nó là lý do của các tên gọi.

## Dấu của nhóm có hai phần tử

Ta viết $\mathbb{Z}/2 = \{0, 1\}$ với phép cộng. Phần tử trung hòa bây giờ là $0$.

::: proposition prop:mnct-z2 (Một dấu không thể bỏ)
Cho $\omega \colon (\mathbb{Z}/2)^3 \to K^\times$ là ánh xạ với $\omega(1, 1, 1) = -1$ và với giá trị $1$ tại bảy bộ ba còn lại. Nó là một 3-đối chu trình chuẩn hóa. Nếu đặc số của $K$ khác $2$, thì $\omega$ không phải là một đối bờ.
:::

::: proof
Ta có $\omega(a, b, c) = (-1)^{abc}$. Với @eq:mnct-cocycle, ta so sánh các số mũ modulo $2$. Modulo $2$, ta có thể tính với $b + c$ như với một tổng các số nguyên. Vế trái có số mũ
$$ bcd + a(b + c)d + abc = bcd + abd + acd + abc , $$
và vế phải có số mũ $ab(c + d) + (a + b)cd = abc + abd + acd + bcd$. Chúng bằng nhau. Giá trị tại $(a, 0, c)$ là $1$, nên $\omega$ là chuẩn hóa.

Cho $\beta \colon (\mathbb{Z}/2)^2 \to K^\times$ là một ánh xạ bất kỳ. Theo @eq:mnct-coboundary,
$$ \partial \beta(1, 1, 1) = \frac{\beta(1, 1) \, \beta(1, 0)}{\beta(0, 1) \, \beta(1, 1)} = \frac{\beta(1, 0)}{\beta(0, 1)} , \qquad \partial \beta(1, 0, 1) = \frac{\beta(0, 1) \, \beta(1, 1)}{\beta(1, 1) \, \beta(1, 0)} = \frac{\beta(0, 1)}{\beta(1, 0)} . $$
Vậy $\partial \beta(1, 1, 1) \cdot \partial \beta(1, 0, 1) = 1$ với mỗi đối bờ. Nhưng $\omega(1, 1, 1) \, \omega(1, 0, 1) = -1$, và $-1 \neq 1$ trong $K$.
:::

@fig:mnct-pentagon-z2 cho thấy vì sao dấu này thỏa mãn ngũ giác còn $-\alpha$ thì không. Trên đường dài, cạnh ở giữa có thừa số $\omega(1, 1 + 1, 1) = \omega(1, 0, 1) = 1$, nên chỉ còn hai dấu, và chúng triệt tiêu nhau.

::: figure fig:mnct-pentagon-z2 {fig=f14-mnct-pentagon-z2 width=0.95}
Ngũ giác cho bốn vectơ bậc $1$ trong $\mathbb{Z}/2$, với đối chu trình của @prop:mnct-z2. Mỗi đỉnh ghi các bậc của các nhân tử, và mỗi cạnh ghi giá trị $\omega$ của nó. Tích của các giá trị là $1$ trên cả hai đường đi.
:::

::: example ex:mnct-sixteen (Mười sáu phương trình)
Với $\mathbb{Z}/2$, điều kiện @eq:mnct-cocycle là một danh sách $2^4 = 16$ phương trình. Với $\omega$ của @prop:mnct-z2, mười một phương trình trong đó nói rằng $1 = 1$ mà không có dấu, và năm phương trình có dấu. Với $(a, b, c, d) = (0, 1, 1, 1)$, $(1, 0, 1, 1)$, $(1, 1, 0, 1)$ và $(1, 1, 1, 0)$, mỗi vế có một thừa số $-1$. Chẳng hạn, phương trình của $(1, 1, 0, 1)$ là
$$ \omega(1, 0, 1) \, \omega(1, 1, 1) \, \omega(1, 1, 0) = \omega(1, 1, 1) \, \omega(0, 0, 1) , \qquad 1 \cdot (-1) \cdot 1 = (-1) \cdot 1 . $$
Phương trình của $(1, 1, 1, 1)$ là phương trình trong hình, và nó nói rằng $(-1) \cdot 1 \cdot (-1) = 1 \cdot 1$.

Có $2^8 = 256$ hàm $(\mathbb{Z}/2)^3 \to \{1, -1\}$. Một chương trình thử tất cả. Có đúng $8$ hàm là đối chu trình, và $2$ trong số đó là chuẩn hóa: hằng số $1$ và $\omega$.
:::

## Một chương trình cho ngũ giác

Với một nhóm hữu hạn có $n$ phần tử, máy tính có thể kiểm tra $n^4$ phương trình @eq:mnct-cocycle. Cho các giá trị của $\omega$ là các lũy thừa của một căn của đơn vị $\zeta$ cấp $m$. Ta lưu số mũ $w(a, b, c)$ của $\omega(a, b, c) = \zeta^{w(a, b, c)}$ modulo $m$, nên các tích trở thành các tổng. Với bảng nhân `g` của nhóm, gói `cocycle` tính cho mỗi bộ bốn

```go file=examples/F14/cocycle/cocycle.go region=pentagon
ab, bc, cd := g[a][b], g[b][c], g[c][d]
long = w(a, b, c) + w(a, bc, d) + w(b, c, d)
short = w(ab, c, d) + w(a, b, cd)
```

và nó so sánh `long` với `short` modulo $m$. Với $\mathbb{Z}/n$, số nhớ của phép cộng cho các đối chu trình tổng quát hóa dấu ở trên (@exr:mnct-z3).

Các phạm trù $\mathsf{Vect}_K(G, \omega)$ có cùng các vật, các cấu xạ và các tích như các không gian phân bậc, và chỉ các phép kết hợp là khác nhau. Chương 2 dùng dấu này để chỉ ra rằng không phải lúc nào cũng có thể làm cho một phạm trù monoidal trở thành ngặt trên một khung. Trong Chương 5, ta trở lại với câu hỏi: phạm trù nào trong số đó có một cách tự nhiên để đổi chỗ các nhân tử của $V \otimes W$?

::: check chk:mnct-cocycle
1. Viết @eq:mnct-cocycle cho $\mathbb{Z}/2$ và $(a, b, c, d) = (0, 1, 1, 1)$ với $\omega$ của @prop:mnct-z2.
2. Vì sao $\omega$ là một đối bờ nếu $K$ có đặc số $2$?
3. Ánh xạ hằng $\omega = -1$ trên $G^3$ có là một đối chu trình không? So sánh với @sec:mnct-opening.
:::

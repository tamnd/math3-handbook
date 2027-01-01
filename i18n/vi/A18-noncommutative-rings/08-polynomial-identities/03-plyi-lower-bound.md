---
title: "Các cận dưới"
source: content/A18-noncommutative-rings/08-polynomial-identities/03-plyi-lower-bound.md
source_hash: "d3161416"
translator: agent
reviewed_by: ""
---

Một tích các ma trận đơn vị cơ sở thường bằng $0$. Ta chọn $2n - 1$ ma trận đơn vị cơ sở trong $M_n$ sao cho tích của chúng khác $0$ chỉ theo một thứ tự. Khi đó $M_n(k)$ không thỏa đồng nhất thức nào có bậc nhỏ hơn $2n$.

## Bốn ma trận đơn vị cơ sở của $M_2$

::: example ex:plyi-four-orders (Bốn ma trận đơn vị cơ sở của $M_2$)
Cho $x_1 = E_{11}$, $x_2 = E_{12}$, $x_3 = E_{21}$ và $x_4 = E_{22}$ trong $M_2(C)$, với một vành giao hoán $C$. Một tích $E_{ij} E_{lm}$ bằng $0$ trừ khi $j = l$. Xét một tích của bốn ma trận này theo một thứ tự nào đó. Vậy tích này khác $0$ khi và chỉ khi chỉ số thứ hai của mỗi nhân tử là chỉ số thứ nhất của nhân tử tiếp theo. Đúng bốn trong $24$ thứ tự qua được phép thử này:
$$ E_{11} E_{12} E_{22} E_{21} = E_{11} , \qquad E_{12} E_{22} E_{21} E_{11} = E_{11} , $$
$$ E_{21} E_{11} E_{12} E_{22} = E_{22} , \qquad E_{22} E_{21} E_{11} E_{12} = E_{22} . $$
Đó là các thứ tự $(1, 2, 4, 3)$, $(2, 4, 3, 1)$, $(3, 1, 2, 4)$ và $(4, 3, 1, 2)$ của các chỉ số. Dấu của chúng là $-1$, $+1$, $+1$ và $-1$: số cặp sai thứ tự là $1$, $4$, $2$ và $5$. Vậy
$$ s_4(E_{11}, E_{12}, E_{21}, E_{22}) = -E_{11} + E_{11} + E_{22} - E_{22} = 0 . $$
Tổng của cả $24$ tích, không kèm dấu, là $2 E_{11} + 2 E_{22} = 2I$.

Chỉ một phép tính này cho thấy $M_2(C)$ thỏa $s_4$. Tâm $C$ của $M_2(C)$ tác động lên mỗi đối số, và $s_4$ là $C$-tuyến tính theo từng đối số. Vậy chỉ cần tính $s_4$ trên bốn ma trận đơn vị cơ sở. Một danh sách bốn ma trận đơn vị cơ sở có lặp lại cho $0$, theo phần 1 của @prop:plyi-standard. Một danh sách không lặp lại là một thứ tự của $E_{11}, E_{12}, E_{21}, E_{22}$, và giá trị là $\pm s_4(E_{11}, E_{12}, E_{21}, E_{22}) = 0$.
:::

Để tìm bốn thứ tự đó, hãy vẽ các ma trận đơn vị cơ sở thành các mũi tên giữa hai điểm $1$ và $2$: $E_{ij}$ là một mũi tên từ $i$ đến $j$. Một tích khác $0$ là một đường đi dùng mỗi mũi tên một lần. @exr:plyi-trails đếm các đường đi như vậy với mọi $n$.

## Cầu thang

Với $n \geq 1$, cho $y_1, \dots, y_{2n-1}$ là các ma trận đơn vị cơ sở
$$ y_{2i - 1} = E_{ii} \quad (1 \leq i \leq n) , \qquad y_{2i} = E_{i, i+1} \quad (1 \leq i \leq n - 1) . $$ {#eq:plyi-staircase}
Đó là $E_{11}, E_{12}, E_{22}, E_{23}, \dots, E_{n-1, n}, E_{nn}$, một cầu thang từ góc trên bên trái đến góc dưới bên phải (@fig:plyi-staircase).

::: figure fig:plyi-staircase {fig=a18-plyi-staircase width=0.55}
Cầu thang @eq:plyi-staircase trong $M_4$: các ma trận đơn vị cơ sở $y_1 = E_{11}$, $y_2 = E_{12}$, $y_3 = E_{22}$, và cứ thế đến $y_7 = E_{44}$. Tích $y_1 y_2 \cdots y_7$ bằng $E_{14}$, và mọi thứ tự khác của bảy ma trận này cho $0$.
:::

::: proposition prop:plyi-staircase (Cầu thang) {lean="none: Mathlib has no polynomial identities"}
Cho $C$ là một vành giao hoán khác không, $n \geq 1$, và $y_1, \dots, y_{2n-1} \in M_n(C)$ như trong @eq:plyi-staircase.

1. Cho $1 \leq m \leq 2n - 1$ và $\sigma \in S_m$. Tích $y_{\sigma(1)} \cdots y_{\sigma(m)}$ khác $0$ chỉ khi $\sigma = \mathrm{id}$, và $y_1 y_2 \cdots y_m = E_{1, \lfloor m/2 \rfloor + 1}$.
2. Cho $m \leq 2n - 1$ và $h = x_1 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma x_{\sigma(1)} \cdots x_{\sigma(m)}$ với mọi $\alpha_\sigma \in C$. Khi đó $h(y_1, \dots, y_m) = E_{1, \lfloor m/2 \rfloor + 1} \neq 0$.
3. Với mọi trường $k$, đại số $M_n(k)$ không thỏa đồng nhất thức đa thức nào có bậc nhỏ hơn $2n$.
:::

::: proof
1. Viết $y_l = E_{r_l s_l}$. Khi đó $r_l + s_l = l + 1$ và $s_l - r_l \in \{0, 1\}$: với $l = 2i - 1$, ta có $r_l = s_l = i$, và với $l = 2i$, ta có $r_l = i$ và $s_l = i + 1$. Tích $y_{\sigma(1)} \cdots y_{\sigma(m)}$ khác $0$ khi và chỉ khi $s_{\sigma(t)} = r_{\sigma(t+1)}$ với $1 \leq t < m$, và khi đó tích này bằng $E_{r_{\sigma(1)}, s_{\sigma(m)}}$. Giả sử tích này khác $0$. Vì $r_l \leq s_l$ với mọi $l$,
$$ \sigma(t+1) + 1 = r_{\sigma(t+1)} + s_{\sigma(t+1)} \geq 2 r_{\sigma(t+1)} = 2 s_{\sigma(t)} \geq r_{\sigma(t)} + s_{\sigma(t)} = \sigma(t) + 1 . $$
Vậy $\sigma(t + 1) \geq \sigma(t)$, và $\sigma(t+1) > \sigma(t)$, vì các giá trị của $\sigma$ đôi một khác nhau. Một hoán vị tăng là hoán vị đồng nhất. Với $\sigma = \mathrm{id}$, phép thử được thỏa: $s_{2i - 1} = i = r_{2i}$ và $s_{2i} = i + 1 = r_{2i + 1}$. Vậy $y_1 \cdots y_m = E_{1, s_m}$, và $s_m = \lfloor m/2 \rfloor + 1$ cho cả $m$ chẵn lẫn $m$ lẻ.

2. Theo phần 1, chỉ có từ $x_1 \cdots x_m$ đóng góp, với hệ số $1$. Ma trận đơn vị cơ sở $E_{1j}$ khác $0$, vì $1 \neq 0$ trong $C$.

3. Giả sử $M_n(k)$ thỏa một đồng nhất thức bậc $d \leq 2n - 1$. Vì $M_n(k) \neq 0$, @prop:plyi-linearization cho một đồng nhất thức đa tuyến tính $h$ bậc $m \leq d$ có dạng như trong phần 2. Phần 2 nói rằng $h(y_1, \dots, y_m) \neq 0$, mâu thuẫn.
:::

Với $n = 1$, cầu thang là $y_1 = E_{11} = 1$, và phần 3 nói rằng $k$ không thỏa đồng nhất thức nào bậc $0$ hay bậc $1$: không có hằng số khác không nào và không có đa thức tuyến tính khác không $\lambda_1 x_1 + \dots + \lambda_r x_r$ nào.

::: example ex:plyi-s3 (Đa thức $s_3$ trên $M_2$)
Trong $M_2(k)$, cầu thang là $E_{11}, E_{12}, E_{22}$. Trong sáu tích của ba ma trận này, chỉ có $E_{11} E_{12} E_{22} = E_{12}$ khác $0$. Thứ tự của tích này là hoán vị đồng nhất, với dấu $+1$. Vậy
$$ s_3(E_{11}, E_{12}, E_{22}) = E_{12} \neq 0 , $$
và $M_2(k)$ không thỏa $s_3$. Cùng với @ex:plyi-four-orders, bậc nhỏ nhất của một đồng nhất thức của $M_2(k)$ là $4$.
:::

## Các vành ma trận bên trong các PI-đại số

Chứng minh của định lý Kaplansky gặp các vành ma trận dưới dạng thương của các vành con. Hệ quả tiếp theo nói rằng các vành ma trận này không thể lớn.

::: corollary cor:plyi-staircase-bound (Các vành ma trận trong một PI-đại số) {lean="none: Mathlib has no polynomial identities"}
Cho $A$ là một $k$-đại số thỏa một đồng nhất thức bậc $d$. Cho $B \subseteq A$ là một $k$-đại số con, có hoặc không có phần tử đơn vị của $A$, và $I$ là một iđêan của $B$. Giả sử $B/I$ chứa một $k$-đại số con $S$ cùng với một ánh xạ $k$-tuyến tính song ánh $\varphi : M_m(k) \to S$ sao cho $\varphi(ab) = \varphi(a) \varphi(b)$. Khi đó $2m \leq d$.
:::

::: proof
Ở đây $m \geq 1$, nên $S \neq 0$ và $A \neq 0$. Theo @prop:plyi-linearization, $A$ thỏa một đồng nhất thức đa tuyến tính $h$ bậc $r \leq d$ với hệ số $1$ tại $x_1 \cdots x_r$. Các giá trị của $h$ trên $B$ bằng $0$, nên các giá trị của $h$ trên $B/I$ và trên $S$ bằng $0$. Vì $\varphi$ là $k$-tuyến tính và bảo toàn phép nhân, và $h$ có hạng tử tự do bằng $0$, ta được $\varphi(h(a_1, \dots, a_r)) = h(\varphi(a_1), \dots, \varphi(a_r)) = 0$ với mọi $a_i \in M_m(k)$. Vậy $h$ là một đồng nhất thức của $M_m(k)$, vì $\varphi$ là đơn ánh. Theo phần 3 của @prop:plyi-staircase, $r \geq 2m$. Vậy $2m \leq r \leq d$.
:::

Đại số con $S$ có thể có phần tử đơn vị riêng, và phần tử này không nhất thiết là phần tử đơn vị của $B/I$. Chứng minh không dùng phần tử đó, vì $h$ có hạng tử tự do bằng $0$.

::: check chk:plyi-lower-bound

1. Tính tích của cầu thang $y_1, \dots, y_5$ của $M_3(k)$ theo đúng thứ tự của cầu thang. Thứ tự nào khác cho một tích khác không?
2. @prop:plyi-staircase nói gì về bậc nhỏ nhất của một đồng nhất thức của $M_3(k)$?
3. Trong @ex:plyi-four-orders, tích $E_{12} E_{21} E_{11} E_{22}$ không qua được phép thử. Tại nhân tử nào?
:::

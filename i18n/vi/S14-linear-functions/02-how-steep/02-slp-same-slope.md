---
title: Cùng một hệ số góc ở mọi chỗ
source: content/S14-linear-functions/02-how-steep/02-slp-same-slope.md
source_hash: "931f8171"
translator: agent
reviewed_by: ""
---

Vẽ một đường thẳng qua các điểm $(0, -2)$ và $(2, 1)$. Dùng thước kẻ, ta thấy nó cũng đi qua $(4, 4)$ và $(6, 7)$. Hãy tìm hệ số góc giữa một vài cặp điểm trong số này.

| Từ | Đến | Độ dời ngang | Độ dời dọc | Hệ số góc |
|---|---|---|---|---|
| $(0, -2)$ | $(2, 1)$ | 2 | 3 | $\tfrac{3}{2}$ |
| $(2, 1)$ | $(6, 7)$ | 4 | 6 | $\tfrac{6}{4} = \tfrac{3}{2}$ |
| $(0, -2)$ | $(6, 7)$ | 6 | 9 | $\tfrac{9}{6} = \tfrac{3}{2}$ |
| $(6, 7)$ | $(4, 4)$ | $-2$ | $-3$ | $\tfrac{-3}{-2} = \tfrac{3}{2}$ |

Độ dời ngang và độ dời dọc khác nhau, nhưng lần nào hệ số góc cũng là $\tfrac{3}{2}$. Đây có phải là sự tình cờ của bốn điểm này không? Câu trả lời là không. Trong mục này, ta chứng minh rằng mọi cặp điểm trên một đường thẳng cho cùng một hệ số góc. Công cụ là các tam giác đồng dạng của S12.

## Hai sự kiện từ S12

Ta dùng hai sự kiện mà S12 đã chứng minh.

1. Khi một đường thẳng cắt hai đường thẳng song song, các góc đồng vị bằng nhau (S12, Chương 1).
2. Khi hai góc của một tam giác bằng hai góc của một tam giác khác, hai tam giác đồng dạng, và các cạnh của chúng tỉ lệ (S12, Chương 6).

Trong sự kiện thứ hai, “tỉ lệ” có nghĩa như sau. Nếu các cạnh của tam giác thứ nhất là $a$, $b$ và $c$, và các cạnh của tam giác thứ hai đối diện với các góc bằng nhau là $a'$, $b'$ và $c'$, thì $\tfrac{a'}{a} = \tfrac{b'}{b} = \tfrac{c'}{c}$. Từ $\tfrac{a'}{a} = \tfrac{b'}{b}$, ta cũng có $\tfrac{b}{a} = \tfrac{b'}{a'}$: thương của hai cạnh của một tam giác bằng thương của hai cạnh tương ứng của tam giác kia.

Ta cũng dùng một sự kiện về các đường thẳng. Hai đường thẳng khác nhau và không song song cắt nhau tại đúng một điểm. Vậy một đường thẳng không thẳng đứng cắt mỗi đường thẳng đứng tại đúng một điểm. Đặc biệt, hai điểm khác nhau của một đường thẳng không thẳng đứng có tọa độ thứ nhất khác nhau. Khi đó độ dời ngang giữa chúng khác 0, và hệ số góc giữa chúng tồn tại.

## Định lý

::: theorem thm:slp-same (Mọi cặp điểm cho cùng một hệ số góc)
Cho $L$ là một đường thẳng không thẳng đứng. Cho $A$ và $B$ là hai điểm khác nhau của $L$, và cho $C$ và $D$ cũng là hai điểm khác nhau của $L$. Khi đó hệ số góc từ $A$ đến $B$ bằng hệ số góc từ $C$ đến $D$.
:::

::: proof
Trước hết giả sử $L$ nằm ngang. Khi đó mọi điểm của nó có cùng tọa độ thứ hai, nên mọi độ dời dọc đều bằng 0, và cả hai hệ số góc đều bằng 0.

Bây giờ giả sử $L$ không nằm ngang. Các độ dời ngang khác 0, vì $L$ không thẳng đứng. Theo @prop:slp-order, ta có thể đổi tên $A$ và $B$ cho nhau, và đổi tên $C$ và $D$ cho nhau. Vậy ta có thể giả sử $B$ ở bên phải $A$ và $D$ ở bên phải $C$. Khi đó cả hai độ dời ngang đều dương.

Vẽ tam giác hệ số góc của $A$ và $B$, như trong @fig:slp-similar. Đỉnh thứ ba của nó là $E$, điểm ở cùng độ cao với $A$ và nằm thẳng phía trên hoặc phía dưới $B$. Cạnh $AE$ nằm ngang, và độ dài của nó là độ dời ngang từ $A$ đến $B$. Cạnh $EB$ thẳng đứng, và độ dài của nó là độ dời dọc khi bỏ dấu. Góc tại $E$ là góc vuông. Tương tự, vẽ tam giác hệ số góc $C F D$ của $C$ và $D$.

Nếu $A$ và $C$ là cùng một điểm, hai tam giác có cùng một góc tại điểm đó. Nếu $A$ và $C$ là hai điểm khác nhau, các cạnh $AE$ và $CF$ nằm trên hai đường thẳng nằm ngang khác nhau, vì $L$ không nằm ngang. Hai đường thẳng này song song, và $L$ cắt cả hai. Góc tại $A$ giữa tia nằm ngang hướng sang phải và tia dọc theo $L$ hướng sang phải, về phía $B$, là góc đồng vị với góc tại $C$. Theo sự kiện 1, hai góc này bằng nhau. Vậy trong cả hai trường hợp, các tam giác $AEB$ và $CFD$ có hai góc bằng nhau: các góc vuông tại $E$ và $F$, và các góc tại $A$ và $C$. Theo sự kiện 2, hai tam giác đồng dạng, và
$$\frac{EB}{AE} = \frac{FD}{CF}.$$
Vế trái là độ dời dọc từ $A$ đến $B$ chia cho độ dời ngang, khi bỏ dấu của độ dời dọc. Vế phải là thương tương tự cho $C$ và $D$.

Còn phải kiểm tra các dấu. Các điểm $B$ và $D$ nằm trên $L$, ở bên phải $A$ và $C$. Nếu $L$ đi lên về bên phải, cả hai độ dời dọc đều dương. Nếu $L$ đi xuống về bên phải, cả hai độ dời dọc đều âm. Trong cả hai trường hợp, hai hệ số góc có cùng dấu và cùng độ lớn. Vậy chúng bằng nhau.
:::

::: figure fig:slp-similar {fig=s14-slp-similar width=0.6}
Hai tam giác hệ số góc trên cùng một đường thẳng. Tam giác nhỏ, từ $A$ đến $B$, có độ dời ngang 2 và độ dời dọc 1. Tam giác lớn, từ $C$ đến $D$, có độ dời ngang 6 và độ dời dọc 3. Các góc được đánh dấu tại $A$ và $C$ bằng nhau, nên hai tam giác đồng dạng, và $\tfrac{1}{2} = \tfrac{3}{6}$.
:::

Định lý cho phép ta nói về hệ số góc của một đường thẳng, chứ không chỉ về hệ số góc giữa hai điểm. Để tìm nó, ta có thể lấy hai điểm bất kỳ của đường thẳng. Một đường thẳng nằm ngang có hệ số góc 0. Một đường thẳng đứng không có hệ số góc, vì mọi độ dời ngang trên nó đều bằng 0.

Định lý này là chỗ hình học của S12 bước vào cuốn sách này. Không có nó, về nguyên tắc một đường thẳng có thể lên nhanh gần một điểm và lên chậm gần một điểm khác. Các tam giác đồng dạng loại trừ điều đó. Một đường thẳng có cùng một độ dốc ở mọi chỗ.

::: example ex:slp-line (Hai điểm nào cũng được)
Một đường thẳng đi qua các điểm $(-1, 4)$ và $(3, -4)$. Hệ số góc của nó là $\frac{(-4) - 4}{3 - (-1)} = \frac{-8}{4} = -2$. Điểm $(1, 0)$ cũng nằm trên đường thẳng này. Dùng nó, ta được cùng đáp số: từ $(-1, 4)$ đến $(1, 0)$, hệ số góc là $\frac{0 - 4}{1 - (-1)} = \frac{-4}{2} = -2$.
:::

## Một phép thử cho ba điểm

Định lý cũng cho ta một phép thử. Khi nào ba điểm nằm trên một đường thẳng?

::: proposition prop:slp-test (Một điểm trên một đường thẳng)
Cho $L$ là một đường thẳng không thẳng đứng, có hệ số góc $m$, và cho $A$ là một điểm của $L$. Cho $C$ là một điểm có tọa độ thứ nhất khác tọa độ thứ nhất của $A$. Khi đó $C$ nằm trên $L$ khi và chỉ khi hệ số góc từ $A$ đến $C$ là $m$.
:::

::: proof
Nếu $C$ nằm trên $L$, thì hệ số góc từ $A$ đến $C$ là $m$ theo @thm:slp-same.

Bây giờ giả sử hệ số góc từ $A$ đến $C$ là $m$. Cho $C = (x, y)$ và $A = (x_1, y_1)$. Đường thẳng $L$ không thẳng đứng, nên nó cắt đường thẳng đứng qua $C$ tại một điểm $C' = (x, y')$. Điểm $C'$ nằm trên $L$, nên hệ số góc từ $A$ đến $C'$ là $m$. Vậy
$$y - y_1 = m \times (x - x_1) \quad \text{và} \quad y' - y_1 = m \times (x - x_1).$$
Các vế phải bằng nhau, nên $y - y_1 = y' - y_1$, và $y = y'$. Vậy $C = C'$, và $C$ nằm trên $L$.
:::

::: example ex:slp-three (Ba điểm)
1. Các điểm $A = (1, 1)$, $B = (3, 5)$ và $C = (6, 11)$ có nằm trên một đường thẳng không? Hệ số góc từ $A$ đến $B$ là $\tfrac{4}{2} = 2$. Hệ số góc từ $A$ đến $C$ là $\tfrac{10}{5} = 2$. Các hệ số góc bằng nhau, nên $C$ nằm trên đường thẳng $AB$ theo @prop:slp-test.
2. Các điểm $A = (0, 0)$, $B = (2, 2)$ và $C = (5, 6)$ có nằm trên một đường thẳng không? Hệ số góc từ $A$ đến $B$ là 1, và hệ số góc từ $A$ đến $C$ là $\tfrac{6}{5}$. Các hệ số góc khác nhau, nên ba điểm không nằm trên một đường thẳng. Trên giấy kẻ ô, sự khác biệt là nhỏ, và một hình vẽ vội có thể đánh lừa ta. Các hệ số góc quyết định.
:::

Trường hợp thứ hai cho thấy vì sao ta chứng minh, chứ không chỉ tin vào một hình vẽ. Một cây thước và một cây bút chì có bề dày. Tại $x = 5$, đường thẳng $AB$ đi qua $(5, 5)$, nên $C$ chỉ cao hơn đường thẳng một ô. Bên cạnh một đường thẳng dài năm ô, sai lệch đó rất dễ bị bỏ qua khi nhìn bằng mắt.

::: example ex:slp-find-point (Dùng phép thử)
Đường thẳng qua $A = (2, -1)$ với hệ số góc $\tfrac{2}{3}$ đi qua một điểm có tọa độ thứ nhất là 8. Tìm tọa độ thứ hai $y$ của điểm đó.

Bước 1. Độ dời ngang từ $A$ đến điểm mới là $8 - 2 = 6$.

Bước 2. Hệ số góc là $\tfrac{2}{3}$, nên độ dời dọc là $\tfrac{2}{3} \times 6 = 4$.

Bước 3. Tọa độ thứ hai là $(-1) + 4 = 3$. Điểm đó là $(8, 3)$.

Bước 4. Kiểm tra: hệ số góc từ $(2, -1)$ đến $(8, 3)$ là $\tfrac{4}{6} = \tfrac{2}{3}$.
:::

::: pitfall pit:slp-longer (Một đường thẳng dài hơn không dốc hơn)
Leo vẽ đường thẳng qua $(0, 0)$ và $(2, 3)$, và đường thẳng qua $(0, 0)$ và $(8, 12)$. Bạn ấy nói rằng đường thẳng thứ hai dốc hơn, vì nó lên cao 12 còn đường thẳng thứ nhất chỉ lên cao 3. Nhưng các hệ số góc là $\tfrac{3}{2}$ và $\tfrac{12}{8} = \tfrac{3}{2}$. Hai điểm của đường thẳng thứ nhất cũng nằm trên đường thẳng thứ hai, nên đó là cùng một đường thẳng. Riêng độ lớn của độ dời dọc không nói gì về độ dốc. Chỉ thương của độ dời dọc và độ dời ngang mới nói được.
:::

::: check chk:slp-same
1. Một đường thẳng đi qua $(1, 2)$ và $(4, 11)$. Tìm hệ số góc của nó. Sau đó kiểm tra rằng $(2, 5)$ cho cùng hệ số góc đó với $(1, 2)$.
2. Các điểm $(0, 5)$, $(2, 1)$ và $(5, -5)$ có nằm trên một đường thẳng không?
3. Đường thẳng qua $(-2, 3)$ với hệ số góc $-\tfrac{1}{2}$ đi qua một điểm có tọa độ thứ nhất là 4. Tìm điểm đó.
4. Trong phép chứng minh @thm:slp-same, vì sao ta có thể giả sử rằng cả hai độ dời ngang đều dương?
:::

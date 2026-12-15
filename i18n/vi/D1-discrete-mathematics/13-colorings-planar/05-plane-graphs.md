---
title: Đồ thị phẳng đã vẽ và công thức Euler
source: content/D1-discrete-mathematics/13-colorings-planar/05-plane-graphs.md
source_hash: "b7dacea5"
translator: agent
reviewed_by: ""
---

Đồ thị của một bản đồ có một tính chất đặc biệt. Đặt một thủ đô trong mỗi nước và vẽ mỗi cạnh như một con đường từ một thủ đô qua biên giới chung tới thủ đô kia. Các con đường trong các nước khác nhau không bao giờ gặp nhau, nên đồ thị được vẽ trong mặt phẳng mà không có giao điểm. Các đồ thị vẽ được theo cách này là các đồ thị phẳng.

## Hình vẽ

Để giữ cho phần hình học đơn giản, ta vẽ các cạnh như các cung gấp khúc. Một cung gấp khúc là một đường cong gồm hữu hạn đoạn thẳng nối đầu với đầu và không tự cắt.

::: definition def:plane-graph (Đồ thị phẳng đã vẽ)
Một hình vẽ của một đồ thị $G$ trong mặt phẳng đặt mỗi đỉnh tại một điểm, với các điểm khác nhau cho các đỉnh khác nhau. Nó vẽ mỗi cạnh $uv$ như một cung gấp khúc từ điểm của $u$ tới điểm của $v$. Hai cung chỉ có thể gặp nhau tại một đầu mút chung, và một cung không đi qua đỉnh nào khác ngoài hai đầu mút của nó. Một **đồ thị phẳng đã vẽ** là một đồ thị cùng với một hình vẽ như vậy. Một đồ thị là một **đồ thị phẳng** nếu nó có một hình vẽ trong mặt phẳng.
:::

Một đồ thị phẳng có nhiều hình vẽ, và một đồ thị phẳng đã vẽ là một trong số đó. Bản đồ của @fig:map-coloring cho một hình vẽ của đồ thị của nó trong hình (b), nên đồ thị đó là phẳng. Đồ thị đầy đủ $K_4$ là phẳng: vẽ một tam giác và đặt đỉnh thứ tư ở bên trong, nối với ba đỉnh của tam giác. Mục 6 chứng minh rằng $K_5$ không phẳng.

## Mặt

Bỏ các điểm và các cung của một hình vẽ khỏi mặt phẳng. Phần còn lại tách thành các miền: hai điểm nằm trong cùng một miền khi có một cung gấp khúc nối chúng mà không gặp hình vẽ.

::: definition def:face (Mặt)
Các **mặt** của một đồ thị phẳng đã vẽ là các miền mà hình vẽ của nó chia phần còn lại của mặt phẳng thành. Có đúng một mặt không bị chặn; đó là mặt ngoài. Độ dài của một mặt là số cạnh trên biên của nó, trong đó một cạnh được đếm hai lần nếu mặt nằm ở cả hai phía của cạnh đó.
:::

@fig:plane-graph-faces cho thấy một đồ thị phẳng đã vẽ cùng bốn mặt của nó.

::: figure fig:plane-graph-faces {fig=d1-plane-graph-faces width=0.55}
Một đồ thị phẳng đã vẽ có $v = 7$ đỉnh, $e = 9$ cạnh và $f = 4$ mặt $f_1, \dots, f_4$; mặt $f_4$ là mặt ngoài. Các mặt $f_1$ và $f_3$ có độ dài 3. Mặt $f_2$ có độ dài 5, vì cạnh từ 3 tới 6 nằm bên trong nó và được đếm hai lần. Mặt ngoài có độ dài 7, vì cạnh từ 1 tới 5 được đếm hai lần.
:::

Hãy đi dọc theo mỗi cạnh một lần ở mỗi phía trong hai phía của nó. Mỗi phía nằm trong đúng một mặt, nên mỗi cạnh góp 2 vào tổng độ dài của các mặt. Do đó tổng độ dài của các mặt bằng $2e$, một phép đếm bắt tay cho các mặt. Trong hình, $3 + 5 + 3 + 7 = 18 = 2 \cdot 9$.

Ta cần một sự kiện từ hình học của mặt phẳng. Một đa giác khép kín là một đường cong khép kín gồm hữu hạn đoạn thẳng và không tự cắt.

::: theorem thm:col-jordan (Định lý đường cong Jordan cho đa giác)
Một đa giác khép kín chia phần còn lại của mặt phẳng thành đúng hai miền, một miền trong bị chặn và một miền ngoài không bị chặn. Mọi cung gấp khúc từ một điểm bên trong tới một điểm bên ngoài đều gặp đa giác.
:::

C. Jordan phát biểu định lý cho mọi đường cong khép kín năm 1887. Với đa giác, chứng minh là sơ cấp nhưng dài, và ta không đưa ra ở đây; xem [@diestel2017, Section 4.1]. Trong một đồ thị phẳng đã vẽ, một chu trình của đồ thị được vẽ thành một đa giác khép kín. Vậy hai phía của một cạnh trên một chu trình nằm trong hai mặt khác nhau: một phía ở bên trong chu trình và phía kia ở bên ngoài.

## Công thức Euler

Năm 1750 L. Euler nhận thấy rằng số đỉnh, số cạnh và số mặt của một khối đa diện lồi thỏa mãn $v - e + f = 2$. Một hình lập phương có $8 - 12 + 6 = 2$. Điều tương tự đúng với mọi đồ thị phẳng đã vẽ liên thông. Trong hình ở trên, $7 - 9 + 4 = 2$.

::: theorem thm:euler-formula (Công thức Euler)
Cho $G$ là một đồ thị phẳng đã vẽ liên thông có $v$ đỉnh, $e$ cạnh và $f$ mặt. Khi đó
$$ v - e + f = 2 . $$ {#eq:col-euler}
:::

::: proof
Ta dùng quy nạp theo $e$. Nếu $e = 0$ thì $G$ là một đỉnh duy nhất, vì nó liên thông. Hình vẽ của nó là một điểm, phần còn lại của mặt phẳng là một mặt, và $1 - 0 + 1 = 2$.

Cho $e \ge 1$, và giả sử công thức đúng với các đồ thị phẳng đã vẽ liên thông có ít cạnh hơn. Có hai trường hợp, được minh họa trong @fig:euler-formula-steps.

Trước hết giả sử $G$ có một chu trình, và cho $xy$ là một cạnh trên chu trình đó. Theo @thm:col-jordan các mặt ở hai phía của $xy$ là khác nhau, một mặt ở bên trong chu trình và một mặt ở bên ngoài. Bỏ cung của $xy$. Đồ thị $G - xy$ vẫn liên thông, vì $x$ và $y$ vẫn được nối bởi phần còn lại của chu trình. Hai mặt bên cạnh cung trở thành một miền, vì các điểm gần cung ở hai phía của nó bây giờ có thể nối được với nhau. Các mặt khác không thay đổi. Vậy $G - xy$ có $v$ đỉnh, $e - 1$ cạnh và $f - 1$ mặt, và theo giả thiết quy nạp $v - (e - 1) + (f - 1) = 2$. Đây là @eq:col-euler cho $G$.

Tiếp theo giả sử $G$ không có chu trình. Khi đó $G$ là một cây, và vì $e \ge 1$ nên nó có một lá $x$ theo @prop:tree-two-leaves. Cho $xy$ là cạnh tại $x$. Cùng một mặt nằm ở cả hai phía của cung $xy$, vì một đường đi ngắn vòng quanh đầu mút tự do $x$ nối hai phía của nó. Bỏ $x$ và cung của nó. Đồ thị $G - x$ liên thông, và các mặt không thay đổi. Vậy $G - x$ có $v - 1$ đỉnh, $e - 1$ cạnh và $f$ mặt, và theo giả thiết quy nạp $(v - 1) - (e - 1) + f = 2$, đây lại là @eq:col-euler.
:::

::: figure fig:euler-formula-steps {fig=d1-euler-formula-steps width=1.0}
Hai bước của chứng minh công thức Euler. (a) Cạnh nét đứt nằm trên một chu trình, nên các mặt ở hai phía của nó khác nhau. (b) Không có cạnh đó, hai mặt trở thành một: số cạnh và số mặt đều giảm 1. (c) Trong một cây có một mặt; bỏ một lá và cạnh nét đứt của nó làm $v$ và $e$ mỗi số giảm 1.
:::

Chứng minh cho thấy nhiều hơn công thức. Số mặt không phụ thuộc vào hình vẽ: mọi hình vẽ của một đồ thị phẳng liên thông đều có $f = 2 - v + e$ mặt.

::: example ex:col-euler-examples (Công thức Euler trên các ví dụ)
1. Một cây có $v$ đỉnh có $e = v - 1$ cạnh và một mặt: $v - (v - 1) + 1 = 2$.
2. Chu trình $C_n$ được vẽ như một đa giác có hai mặt, bên trong và bên ngoài: $n - n + 2 = 2$.
3. Hình vẽ của $K_4$ như một tam giác với một đỉnh bên trong có 4 mặt, mỗi mặt có độ dài 3: $4 - 6 + 4 = 2$.
:::

::: pitfall pit:col-euler-connected (Công thức Euler cần một đồ thị liên thông)
Vẽ hai tam giác cạnh nhau. Hình vẽ có $v = 6$, $e = 6$ và $f = 3$ mặt: hai miền trong và một miền ngoài. Khi đó $v - e + f = 3$, không phải 2. Chứng minh đã dùng tính liên thông trong bước cơ sở và khi bỏ một cạnh trên một chu trình. Với một đồ thị phẳng đã vẽ có $k$ thành phần liên thông, công thức đúng là $v - e + f = 1 + k$, và đó là @exr:col-euler-components.
:::

::: check chk:col-plane
1. Một đồ thị phẳng đã vẽ liên thông có 10 đỉnh và 15 cạnh. Nó có bao nhiêu mặt?
2. Một đồ thị phẳng đã vẽ có các mặt độ dài 3, 4, 4 và 5. Nó có bao nhiêu cạnh?
3. Một đồ thị phẳng đã vẽ liên thông có thể có 5 đỉnh, 4 cạnh và 2 mặt không?
:::

---
title: Các đồ thị không phẳng
source: content/D1-discrete-mathematics/13-colorings-planar/06-nonplanar-graphs.md
source_hash: "825eef78"
translator: agent
reviewed_by: ""
---

Mỗi ngôi nhà trong ba ngôi nhà cần một đường dây tới mỗi dịch vụ trong ba dịch vụ: nước, khí đốt và điện. Có thể đặt chín đường dây trong mặt phẳng mà không có giao điểm không? Đồ thị của câu đố này là đồ thị hai phía đầy đủ $K_{3,3}$, và người ta đã thử câu đố này hơn một thế kỷ. Mọi lần thử đều để lại ít nhất một giao điểm, như trong @fig:k5-k33. Để chứng minh rằng không lần thử nào có thể thành công, ta cần một tính chất của mọi đồ thị phẳng, và công thức Euler cung cấp một tính chất như vậy.

::: figure fig:k5-k33 {fig=d1-k5-k33 width=0.9}
Các hình vẽ của $K_5$ và $K_{3,3}$, mỗi hình có một giao điểm, được khoanh tròn. (a) $K_5$: một tam giác với một đỉnh bên trong và một đỉnh bên dưới; một cạnh đi vòng bên ngoài, và vẫn có một cạnh phải cắt một cạnh của tam giác. (b) $K_{3,3}$: một lục giác có các đỉnh lần lượt thuộc hai phía, với một đường chéo dài bên trong, một đường chéo đi vòng bên ngoài, và đường chéo thứ ba cắt đường chéo bên trong.
:::

## Đồ thị phẳng có ít cạnh

::: proposition prop:planar-edge-bound (Đồ thị phẳng có ít cạnh)
Cho $G$ là một đồ thị phẳng liên thông có $v \ge 3$ đỉnh và $e$ cạnh. Khi đó
$$ e \le 3v - 6 . $$ {#eq:col-planar-edges}
Nếu $G$ không có tam giác thì $e \le 2v - 4$.
:::

::: proof
Vẽ $G$ trong mặt phẳng, và cho nó có $f$ mặt. Mỗi mặt có độ dài ít nhất 3. Một mặt có độ dài 1 hoặc 2 sẽ được bao bởi một khuyên hoặc bởi hai cạnh có cùng đầu mút, và một đồ thị đơn không có cả hai thứ đó. Trường hợp còn lại duy nhất là một đồ thị chỉ gồm một cạnh, chỉ có 2 đỉnh. Tổng độ dài của các mặt bằng $2e$, nên $3f \le 2e$. Theo @thm:euler-formula, $f = 2 - v + e$, nên $3(2 - v + e) \le 2e$, và điều này cho $e \le 3v - 6$.

Nếu $G$ không có tam giác, một mặt có độ dài 3 sẽ được bao bởi một chu trình độ dài 3, tức là một tam giác. Vậy mỗi mặt có độ dài ít nhất 4, và $4f \le 2e$. Với $f = 2 - v + e$ điều này cho $4(2 - v + e) \le 2e$, tức là $e \le 2v - 4$.
:::

Cận này đạt được bởi các đồ thị phẳng trong đó mọi mặt là một tam giác, chẳng hạn $K_4$ với $6 = 3 \cdot 4 - 6$ cạnh, và hình bát diện và hình hai mươi mặt của @fig:platonic-graphs.

::: corollary cor:col-k5-k33 ($K_5$ và $K_{3,3}$ không phẳng)
Đồ thị đầy đủ $K_5$ và đồ thị hai phía đầy đủ $K_{3,3}$ không phẳng.
:::

::: proof
Đồ thị $K_5$ liên thông với $v = 5$ và $e = 10$. Nhưng $3v - 6 = 9 < 10$, nên @eq:col-planar-edges không thỏa mãn, và $K_5$ không phẳng. Đồ thị $K_{3,3}$ liên thông với $v = 6$ và $e = 9$, và nó không có tam giác, vì nó là hai phía và một tam giác là một chu trình lẻ. Nhưng $2v - 4 = 8 < 9$, nên $K_{3,3}$ không phẳng.
:::

Vậy không thể phục vụ cả ba ngôi nhà mà không có giao điểm.

::: pitfall pit:col-edge-bound-one-way (Cận số cạnh không phải là một phép thử tính phẳng)
@prop:planar-edge-bound nói rằng một đồ thị phẳng có ít cạnh. Nó không nói rằng một đồ thị có ít cạnh là phẳng. Đồ thị $K_{3,3}$ có $9 \le 3 \cdot 6 - 6$ cạnh và không phẳng. Cận này có thể chứng minh rằng một đồ thị không phẳng; nó không bao giờ chứng minh được rằng một đồ thị là phẳng. Để làm điều đó bạn cần một hình vẽ.
:::

## Một đỉnh có bậc nhỏ

Cận trên số cạnh cho một cận trên của bậc nhỏ nhất, và đây là điều mà các chứng minh về tô màu cần.

::: corollary cor:col-degree-five (Một đỉnh có bậc nhiều nhất năm)
Mỗi đồ thị phẳng có ít nhất một đỉnh có một đỉnh bậc nhiều nhất 5.
:::

::: proof
Cho $H$ là một thành phần liên thông của đồ thị. Nếu $H$ có nhiều nhất 6 đỉnh, mỗi đỉnh của $H$ có bậc nhiều nhất 5. Ngược lại $H$ là một đồ thị phẳng liên thông có $v \ge 7$ đỉnh và, theo @eq:col-planar-edges, có nhiều nhất $3v - 6$ cạnh. Theo @thm:handshake tổng các bậc trong $H$ bằng $2e \le 6v - 12 < 6v$. Vậy bậc trung bình trong $H$ nhỏ hơn 6, và có một đỉnh có bậc nhiều nhất 5.
:::

## Định lý Kuratowski

Nếu một đồ thị là phẳng thì mỗi đồ thị con của nó cũng phẳng, vì một hình vẽ của đồ thị chứa một hình vẽ của đồ thị con. Vậy một đồ thị chứa $K_5$ hoặc $K_{3,3}$ như một đồ thị con thì không phẳng. Còn có nhiều hơn thế. Một phép chia nhỏ của một đồ thị $H$ thay các cạnh của $H$ bằng các đường đi có các đỉnh bên trong là mới và khác nhau. Một hình vẽ của một phép chia nhỏ cho một hình vẽ của $H$: đọc mỗi đường đi như một cung. Vậy một đồ thị chứa một phép chia nhỏ của $K_5$ hoặc của $K_{3,3}$ thì không phẳng. Năm 1930 K. Kuratowski chứng minh rằng đây là các vật cản duy nhất [@kuratowski1930].

::: theorem thm:col-kuratowski (Định lý Kuratowski)
Một đồ thị là phẳng khi và chỉ khi nó không có đồ thị con nào là một phép chia nhỏ của $K_5$ hoặc của $K_{3,3}$.
:::

Ta không chứng minh định lý này; chứng minh có trong [@diestel2017, Section 4.4]. Đồ thị Petersen không phẳng, vì nó có một đồ thị con là một phép chia nhỏ của $K_{3,3}$. @exr:col-petersen-nonplanar yêu cầu bạn tìm một chứng minh ngắn hơn bằng phép đếm.

## Các khối Platon

Một khối đa diện lồi cho một đồ thị phẳng đã vẽ. Đặt khối lên bàn, và nhìn vào nó từ một điểm ở gần phía trên mặt trên cùng của nó. Bạn thấy các đỉnh và các cạnh của nó như một hình vẽ, và mặt trên cùng trở thành mặt ngoài. @fig:platonic-graphs cho thấy năm khối Platon được vẽ theo cách này.

::: figure fig:platonic-graphs {fig=d1-platonic-graphs width=1.0}
Năm khối Platon như các đồ thị phẳng đã vẽ. Mỗi mặt của khối là một mặt của hình vẽ, và mặt ngoài là mặt gần mắt nhất. Bên dưới mỗi hình vẽ là công thức Euler $v - e + f = 2$ cho nó.
:::

Trong một khối Platon mỗi mặt là một đa giác đều có $p$ cạnh, và $q$ mặt gặp nhau tại mỗi đỉnh. Vậy đồ thị là $q$-chính quy và mọi mặt có độ dài $p$. Khi đó công thức Euler chỉ cho phép năm cặp $(p, q)$, và @exr:col-platonic yêu cầu bạn chứng minh điều này. Đây là lý do có đúng năm khối Platon.

::: check chk:col-nonplanar
1. Dùng @prop:planar-edge-bound để chứng minh rằng $K_6$ không phẳng.
2. Một đồ thị phẳng liên thông không có tam giác có 10 đỉnh. Nó có thể có nhiều nhất bao nhiêu cạnh?
3. Đồ thị $K_{2,4}$ có 6 đỉnh và 8 cạnh. Nó có phẳng không?
:::

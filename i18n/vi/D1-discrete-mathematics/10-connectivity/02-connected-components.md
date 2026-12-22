---
title: Đồ thị liên thông và thành phần liên thông
source: content/D1-discrete-mathematics/10-connectivity/02-connected-components.md
source_hash: "66b471d0"
translator: agent
reviewed_by: ""
---

Một bản đồ đường sá có thể có những hòn đảo: những thị trấn mà không con đường nào nối chúng với phần còn lại. Mục này làm cho ý tưởng đó trở nên chính xác. Hai đỉnh nằm trong cùng một mảnh khi có một hành trình nối chúng, và quan hệ này chia tập đỉnh thành các mảnh của đồ thị.

## Quan hệ đi tới được

::: definition def:connected (Liên thông)
Cho $G$ là một đồ thị. Một đỉnh $v$ là [đi tới được]{.idx} từ một đỉnh $u$ khi $G$ có một hành trình từ $u$ tới $v$. Đồ thị $G$ là **liên thông** khi nó có ít nhất một đỉnh và mỗi đỉnh đều đi tới được từ mọi đỉnh khác.
:::

::: lean def:connected
:::

Theo @prop:walk-contains-path, $v$ đi tới được từ $u$ khi và chỉ khi có một đường đi từ $u$ tới $v$. Các đồ thị $K_n$, $P_n$, $C_n$ và $K_{p,q}$ với $p, q \ge 1$ là liên thông. Đồ thị rỗng trên hai đỉnh trở lên thì không.

::: proposition prop:conn-reachability (Quan hệ đi tới được là một quan hệ tương đương)
Trong mọi đồ thị $G = (V, E)$, quan hệ “$v$ đi tới được từ $u$” là một [[equivalence-relation|quan hệ tương đương]] trên $V$.
:::

::: proof
Quan hệ có tính phản xạ: hành trình $(u)$ độ dài 0 đi từ $u$ tới $u$. Quan hệ có tính đối xứng: nếu $(v_0, \dots, v_k)$ là một hành trình từ $u$ tới $v$, thì $(v_k, \dots, v_0)$ là một hành trình từ $v$ tới $u$, vì mỗi cạnh $v_{i-1} v_i$ cũng là cạnh $v_i v_{i-1}$. Quan hệ có tính bắc cầu: một hành trình $(u, \dots, v)$ và một hành trình $(v, \dots, w)$ ghép lại cho hành trình $(u, \dots, v, \dots, w)$, trong đó $v$ chỉ viết một lần.
:::

::: lean prop:conn-reachability
:::

Chứng minh tính bắc cầu là lý do để làm việc với hành trình. Hai đường đi ghép lại không nhất thiết là một đường đi, vì chúng có thể có đỉnh chung, nhưng hai hành trình ghép lại luôn là một hành trình.

## Thành phần liên thông

::: definition def:connected-component (Thành phần liên thông)
Các [[equivalence-class|lớp tương đương]] của quan hệ đi tới được là các tập đỉnh của các thành phần của $G$. Một **thành phần liên thông**, hay **thành phần**, của $G$ là đồ thị con cảm sinh $G[S]$ ứng với một lớp $S$ như vậy.
:::

::: lean def:connected-component
:::

Mỗi thành phần đều liên thông, và mỗi cạnh của $G$ nằm trong đúng một thành phần, vì hai đầu mút của nó đi tới được nhau. Vì vậy $G$ là hợp của các thành phần của nó, và không có cạnh nào nối hai thành phần với nhau. Một đồ thị là liên thông khi và chỉ khi nó có đúng một thành phần. @fig:components cho thấy một đồ thị có ba thành phần. Một đỉnh bậc 0 là một [đỉnh cô lập]{.idx}, và riêng nó tạo thành một thành phần.

::: figure fig:components {fig=d1-components width=0.8}
Một đồ thị có mười đỉnh và ba thành phần, mỗi thành phần nằm trong một khung nét đứt. Không có cạnh nào đi từ khung này sang khung khác. Đỉnh ở bên phải là đỉnh cô lập.
:::

Một thành phần là một đồ thị con liên thông lớn nhất. Nếu một đồ thị con liên thông $H$ của $G$ chứa một đỉnh của thành phần $G[S]$, thì mọi đỉnh của $H$ đều thuộc $S$, và $H$ là một đồ thị con của $G[S]$. Số thành phần là một bất biến: các đồ thị đẳng cấu có cùng số thành phần, vì một phép đẳng cấu biến hành trình thành hành trình.

## Cạnh và thành phần

Mỗi cạnh mới nối nhiều nhất hai thành phần thành một. Sự kiện này cho một cận dưới cho số cạnh của một đồ thị liên thông.

::: proposition prop:conn-edges-components (Cạnh và thành phần)
Cho $G$ là một đồ thị có $n$ đỉnh, $m$ cạnh và $c$ thành phần. Khi đó $c \ge n - m$. Đặc biệt, một đồ thị liên thông có $n$ đỉnh thì có ít nhất $n - 1$ cạnh.
:::

::: proof
Bắt đầu từ đồ thị trên $V$ không có cạnh nào, đồ thị này có $n$ thành phần, rồi thêm lần lượt từng cạnh của $G$. Giả sử một cạnh $uv$ được thêm vào một đồ thị $H$. Nếu $u$ và $v$ nằm trong cùng một thành phần của $H$, các thành phần giữ nguyên. Nếu không, các thành phần của $u$ và của $v$ trở thành một thành phần của $H + uv$, và các thành phần khác giữ nguyên. Thật vậy, một hành trình trong $H + uv$ dùng cạnh mới thì đi từ thành phần của $u$ sang thành phần của $v$. Các hành trình không dùng cạnh đó là các hành trình của $H$. Vì vậy mỗi cạnh làm giảm số thành phần nhiều nhất 1, và sau $m$ cạnh còn lại ít nhất $n - m$ thành phần. Với một đồ thị liên thông, $1 \ge n - m$.
:::

::: lean prop:conn-edges-components
:::

Một đồ thị có $n - 1$ cạnh có thể liên thông, như $P_n$. Các đồ thị như vậy là các cây của Chương 11. Một đồ thị có nhiều cạnh thì liên thông vì một lý do khác: hai đỉnh có bậc lớn phải có một đỉnh kề chung.

::: example ex:conn-large-degree (Bậc lớn buộc đồ thị liên thông)
Cho $G$ có $n$ đỉnh và $\delta(G) \ge (n - 1)/2$. Lấy hai đỉnh $u$ và $v$ không kề nhau. Tổng số đỉnh kề của chúng ít nhất là $n - 1$, và tất cả các đỉnh kề này nằm trong số $n - 2$ đỉnh còn lại. Theo [[pigeonhole-principle|nguyên lý chuồng bồ câu]], có một đỉnh kề với cả hai, và $(u, w, v)$ là một đường đi. Vì vậy $G$ liên thông. Cận này là tốt nhất theo nghĩa của nó: hai bản sao rời nhau của $K_k$ tạo thành một đồ thị với $n = 2k$ và $\delta = k - 1 = n/2 - 1$ không liên thông.
:::

::: check chk:conn-components
1. Một đồ thị có các đỉnh $1, \dots, 8$ và các cạnh $12$, $23$, $31$, $45$, $67$. Hãy liệt kê các thành phần của nó. Có bao nhiêu thành phần?
2. Một đồ thị có 20 đỉnh và 15 cạnh. Số thành phần nhỏ nhất mà nó có thể có là bao nhiêu?
3. Chứng minh rằng đồ thị bù của một đồ thị không liên thông là một đồ thị liên thông.
:::

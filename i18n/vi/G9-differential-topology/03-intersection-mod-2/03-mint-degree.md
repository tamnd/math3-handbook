---
title: "Bậc"
source: content/G9-differential-topology/03-intersection-mod-2/03-mint-degree.md
source_hash: "cf54463d"
translator: agent
reviewed_by: ""
---

Nếu $Z$ là một điểm, số giao là bậc modulo 2 của G4. Khi đó định lý về biên cho thấy các đa tạp compact không co rút được, và một tích không thể là một mặt cầu.

## Bậc là một trường hợp của số giao

Cho $X$ compact và $N$ liên thông, cả hai đều không có biên, với $\dim X = \dim N$. Với một ánh xạ liên tục $f \colon X \to N$ và một điểm $y \in N$, tập $\{y\}$ là một đa tạp con đóng, và một ánh xạ trơn hoành với tập này khi và chỉ khi $y$ là một giá trị chính quy.

::: proposition prop:mint-degree (Bậc và số giao) {lean="none: Mathlib không có bậc của ánh xạ trơn"}
Với các giả thiết này, $I_2(f, \{y\})$ là như nhau với mọi $y \in N$. Nếu $f$ trơn, số này là bậc modulo 2 trong @def:pou-mod2-degree. Vì vậy ta cũng viết $\deg_2 f = I_2(f, \{y\})$ khi $f$ chỉ liên tục. Nếu $N$ không compact thì $\deg_2 f = 0$.
:::

::: proof
Cho $y, z \in N$. Chọn một ánh xạ trơn $g$ đồng luân với $f$ và hoành với $\{y, z\}$. Cả hai điểm là giá trị chính quy của $g$. Theo @thm:pou-mod2-degree, các số $\# g^{-1}(y)$ và $\# g^{-1}(z)$ có cùng tính chẵn lẻ, đó là bậc của $g$. Từ đó ta được khẳng định thứ nhất. Nếu $f$ trơn thì $f$ và $g$ đồng luân trơn với nhau theo @cor:trnv-smooth-homotopy, và chúng có cùng bậc cũng theo định lý đó. Nếu $N$ không compact thì tập compact $f(X)$ không phải là toàn bộ $N$. Với $y \notin f(X)$, ánh xạ $f$ hoành với $\{y\}$, và không có điểm nào trên $y$.
:::

Ví dụ, $z \mapsto z^n$ trên $S^1$ có $|n|$ điểm trên $1$ nếu $n \neq 0$, và mọi điểm này đều chính quy. Vậy $\deg_2 (z^n) \equiv n \pmod 2$. Theo @lem:mint-constant, điều này cũng đúng với $n = 0$.

::: proposition prop:mint-contractible (Các đa tạp compact không co rút được) {lean="none: Mathlib không có bậc của ánh xạ trơn"}
Cho $M$ là một đa tạp compact liên thông không có biên, với $\dim M \geq 1$. Khi đó $M$ không co rút được. Nếu $M = \partial W$ với một đa tạp compact $W$ thì không có ánh xạ liên tục $W \to M$ nào là ánh xạ đồng nhất trên $M$.
:::

::: proof
Ánh xạ đồng nhất của $M$ có một điểm trên mỗi điểm, và mỗi điểm là một giá trị chính quy. Vậy $\deg_2 \operatorname{id} = 1$. Nếu $M$ co rút được thì ánh xạ đồng nhất sẽ đồng luân với một ánh xạ hằng, mà ánh xạ hằng có bậc $0$ theo @lem:mint-constant. Nếu ánh xạ đồng nhất mở rộng được lên $W$ thì bậc của nó sẽ là $0$ theo @thm:mint-boundary.
:::

Điều kiện $\dim M \geq 1$ là cần thiết, vì một điểm thì co rút được. Với $n \geq 2$, khẳng định thứ hai nói rằng không có phép co rút nào từ $D^{n}$ lên $S^{n-1}$. Với $n = 1$, điều này suy ra từ định lý giá trị trung gian. Định lý điểm bất động của Brouwer [@brouwer1911] là một hệ quả. G4 cũng chứng minh cả hai bằng phép đếm, với các phép co rút trơn (@prop:pou-no-retraction, @thm:pou-brouwer), và G5 chứng minh chúng bằng đồng điều.

## Số giao trong một mặt cầu

::: proposition prop:mint-sphere (Giao trong một mặt cầu) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $f \colon X \to S^n$ và $Z \subset S^n$ như trong @def:mint-intersection-number, với $\dim X \geq 1$ và $\dim Z \geq 1$. Khi đó $I_2(f, Z) = 0$.
:::

::: proof
Vì $f$ đồng luân với một ánh xạ trơn, ta có thể giả sử $f$ trơn. Ta có $\dim X = n - \dim Z < n$, nên $f(X)$ có độ đo không theo @prop:pou-mini-sard và không chứa một điểm $p$ nào đó. Không gian $S^n \setminus \{p\}$ vi phôi với $\mathbb{R}^n$, và ở đó mọi ánh xạ đều đồng luân với một ánh xạ hằng. Vậy $I_2(f, Z) = 0$ theo @lem:mint-constant.
:::

Cả hai điều kiện về số chiều đều cần thiết. Khi $\dim Z = 0$, số giao có thể là bậc của $f$, và ánh xạ đồng nhất có bậc $1$. Khi $\dim X = 0$, lấy một điểm và $Z = S^n$.

::: example ex:mint-product (Một tích không phải là một mặt cầu)
Cho $M$ và $N$ là các đa tạp compact liên thông không có biên, có số chiều $m \geq 1$ và $n \geq 1$. Trong $M \times N$, các đa tạp con $M \times \{q\}$ và $\{p\} \times N$ chỉ gặp nhau tại điểm $(p, q)$, và chúng hoành với nhau ở đó. Vậy
$$ (M \times \{q\}) \cdot (\{p\} \times N) = 1 . $$ {#eq:mint-product}
Theo @prop:mint-sphere, $M \times N$ không đồng phôi với $S^{m + n}$. Một phép đồng phôi $h$ không nhất thiết trơn, nên ta dùng nó như sau. Phép bao hàm của $M \times \{q\}$ sẽ đồng luân với một ánh xạ hằng, vì điều này đúng sau khi hợp thành với $h$, và ta có thể quay lại bằng $h^{-1}$. Nhưng khi đó số giao là $0$ theo @lem:mint-constant.

Với $m = n = 1$, điều này một lần nữa cho thấy mặt xuyến không phải là một mặt cầu. Lập luận này cũng dùng được cho $S^2 \times S^2$ và $S^4$. Cả hai không gian này đều đơn liên, nên nhóm cơ bản không phân biệt được chúng.
:::

::: check chk:mint-degree
1. Cho $f \colon S^2 \to S^2$ là ánh xạ nhân đôi góc quay của mặt cầu, $(\theta, \varphi) \mapsto (2\theta, \varphi)$, với kinh độ $\theta$. Hãy tìm $\deg_2 f$.
2. Cho $M$ là một đa tạp compact không có biên và không liên thông, với $\dim M \geq 1$. Đa tạp $M$ có co rút được không?
3. Cho $N$ là một điểm trong @ex:mint-product. Khi đó $M \times N$ có thể là một mặt cầu. Bước nào không còn đúng?
:::

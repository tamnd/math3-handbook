---
title: "Bài tập"
source: content/F13-proof-theory/09-bounded-arithmetic/exercises.md
source_hash: "7c46b6d9"
translator: agent
reviewed_by: ""
---

::: exercise exr:barm-five-lengths {level=1}
Tìm $|x|$ với $x = 0, 1, 17, 31, 1000$. Những số nào trong đó có cùng giá trị của $x \mathbin{\#} 1$?
:::

::: exercise exr:barm-seven {level=1}
Tính $7 \mathbin{\#} 7$ và độ dài của số này. Với những $y$ nào thì $7 \mathbin{\#} y$ là cùng số ấy?
:::

::: exercise exr:barm-four-growths {level=1}
Với những hàm $f$ nào trong các hàm sau có một hạng thức $t(x)$ với các ký hiệu $0, S, +, \cdot, \#$ sao cho $f(x) \le t(x)$ với mọi $x$? Cho hạng thức ấy, hoặc nói vì sao không có hạng thức nào.

1. Hàm $(x + 1)^5$
2. Hàm $2^{|x|^3}$
3. Hàm $x^{|x|}$
4. Hàm $2^y$, trong đó $y$ là căn bậc hai nguyên của $x$
:::

::: exercise exr:barm-thousand {level=1}
Viết ra các số mà quy nạp đa thức đi qua trên đường từ 0 đến 1000. Có bao nhiêu bước? Những bước nào cộng thêm một sau khi nhân đôi?
:::

::: exercise exr:barm-smash-digit {level=2}
Chỉ ra rằng $x \mathbin{\#} (2y + 1) = (x \mathbin{\#} y) \cdot (x \mathbin{\#} 1)$ với mọi $x$ và $y$. Với những $x$ và $y$ nào thì điều tương tự đúng khi $2y$ đứng ở chỗ của $2y + 1$?
:::

::: exercise exr:barm-multiplication {level=2}
Định nghĩa $x \cdot z$ bằng đệ quy bị chặn theo ký hiệu từ phép cộng và các hàm cơ sở. Cho một cận với $\#$ và chỉ ra rằng phép cắt giá trị không bao giờ tác động. Tính $6 \cdot 5$ bằng định nghĩa của bạn.
:::

::: exercise exr:barm-no-smash {level=2}
Cho $t(x)$ là một hạng thức chỉ có các ký hiệu $0, S, +, \cdot$.

1. Chỉ ra rằng có một số $c$ sao cho $|t(x)| \le c \cdot |x| + c$ với mọi $x$.
2. Chỉ ra rằng $t(x) < x \mathbin{\#} x$ với mọi $x$ đủ lớn.
3. Có một công thức bị chặn của $\mathsf{I}\Delta_0$ nói rằng $y = x \mathbin{\#} x$ (bạn không cần chứng minh điều này). Lý thuyết $\mathsf{I}\Delta_0$ có chứng minh rằng với mỗi $x$ có một $y$ như vậy không?
:::

::: exercise exr:barm-mod-three {level=2}
Chỉ ra trong $\mathsf{I}\Delta_0$ rằng với mỗi $x$ có $q$ và $r \le 2$ sao cho $x = 3q + r$. Viết ra một công thức bị chặn cho phép quy nạp. Sau đó chỉ ra rằng $q$ và $r$ là duy nhất.
:::

::: exercise exr:barm-two-variables {level=2}
Cho $\theta(x_1, x_2, y)$ là một công thức bị chặn, và giả sử $\mathsf{I}\Delta_0$ chứng minh $\forall x_1 \, \forall x_2 \, \exists y \, \theta$. Chỉ ra rằng có một số $k$ sao cho với mọi số tự nhiên $a$ và $b$, một $y \le (a + b + 2)^k$ nào đó thỏa mãn $\theta(a, b, y)$. Cận có thể chỉ phụ thuộc vào $a$ không?
:::

::: exercise exr:barm-prime {level=2}

1. Viết “$x$ là một số nguyên tố” thành một công thức $\Pi^b_1$, với $\mathrm{rem}$. Kiểm tra công thức ấy với $x = 0$, $1$ và $2$.
2. Viết “$x$ là tích của hai số nguyên tố” thành một công thức bị chặn, với công thức của phần 1. Theo dạng của nó, công thức này thuộc lớp nào? Nó thuộc lớp nào nếu có một ký hiệu hàm cho phép thử số nguyên tố?
:::

::: exercise exr:barm-one-quantifier {level=2}
Viết mỗi điều kiện thành một công thức $\Sigma^b_1$ với một lượng từ, theo phương pháp của @lem:barm-closure. Cho cận, và cho một nhân chứng đối với các số trong ngoặc.

1. Số $x$ là một số chính phương và $y$ là một số lập phương ($x = 36$, $y = 27$).
2. Số $x$ là một số chính phương hoặc $y$ là một số lập phương ($x = 35$, $y = 27$).
3. Có $u \le x$ và $v \le u$ sao cho $u^3 + v^3 = x$ ($x = 35$).
:::

::: exercise exr:barm-other-proofs {level=2}
Cho $A$ thuộc $\Sigma^b_i$ với $i \ge 1$.

1. Ta muốn chứng minh quy nạp đa thức cho $A$ bằng quy nạp thông thường theo $y$ cho công thức $\forall x \le y \, A(x)$. Hãy viết chứng minh ấy ra. Công thức này thuộc lớp nào, và chứng minh cần lý thuyết $\mathsf{T}^j_2$ nào?
2. Chỉ ra rằng $\mathsf{T}^i_2$ cũng chứng minh quy nạp đa thức cho mỗi công thức $C$ thuộc $\Pi^b_i$. *Gợi ý.* Giả sử $C(a)$ sai và đi xuống.
:::

::: exercise exr:barm-needs-smash {level=3}
Gọi $\mathcal{C}_0$ là tập các hàm mà ta được như trong @def:barm-bounded-recursion khi thay hàm cơ sở $\#$ bằng $+$ và $\cdot$.

1. Chỉ ra rằng với mỗi $f$ thuộc $\mathcal{C}_0$ có một $c$ sao cho $|f(\vec{x})| \le c \cdot (|x_1| + \dots + |x_k|) + c$.
2. Kết luận rằng $\mathcal{C}_0 \ne \mathsf{FP}$. Chứng minh của bạn dùng cận trong phép đệ quy ở chỗ nào?
3. Vì sao phần 1 không cho ta biết mỗi hàm thuộc $\mathsf{FP}$ chỉ có các giá trị 0 và 1 có thuộc $\mathcal{C}_0$ hay không?
:::

::: exercise exr:barm-parikh-cuts {level=3}
Đây là một chứng minh thứ hai của @thm:barm-parikh. Lấy phép tính của @sec:frag-free-cut với các ký hiệu $0, S, +, \cdot$ và quy tắc quy nạp cho các công thức bị chặn. Giả sử mọi lượng từ trong các tiên đề cơ bản đều có cận, và gọi $\Phi$ là tập các công thức bị chặn. Ta được phép viết $\exists u \le s \, B$ thành $\exists u \, (u \le s \wedge B)$.

1. Dùng @thm:frag-free-cut để được một phép suy dẫn của $\exists y \, \theta(\vec{x}, y)$ trong đó mỗi công thức là $\exists y \, \theta(\vec{x}, y)$ hoặc là một công thức bị chặn.
2. Với mỗi dãy suy diễn $\Delta, \exists y \, \theta(\vec{x}, y)$ của phép suy dẫn này, chỉ ra rằng có một hạng thức $t$ theo các biến tự do của dãy sao cho $\mathsf{I}\Delta_0$ chứng minh $\Delta, \exists y \le t \, \theta(\vec{x}, y)$. Hãy đi qua các quy tắc. Bạn làm gì với một biến bị mất đi trong một quy tắc cho $\forall$ hay trong một phép quy nạp?
:::

::: exercise exr:barm-shortest-witness {level=3}
Cho $B(y)$ là một công thức không có lượng từ, có thể có tham số, và $t$ là một hạng thức. Chỉ ra trong $\mathsf{S}^1_2$: nếu có một $y \le t$ với $B(y)$ thì có một số như vậy với độ dài nhỏ nhất, nghĩa là $|y| \le |z|$ với mọi $z \le t$ mà $B(z)$ đúng. *Gợi ý.* Dùng quy nạp đa thức theo $w$ cho một công thức nói rằng có một nhân chứng $y$ với $|y| \le |t| \mathbin{\dot{-}} |w|$. Vì sao chứng minh của bạn không cho chính nhân chứng nhỏ nhất?
:::

::: exercise exr:barm-linear-memory {level=4}
Cho $\varphi(x)$ là một công thức bị chặn của $\mathsf{I}\Delta_0$. Ta chỉ ra rằng một máy quyết định được $\varphi(x)$ có đúng hay không với $O(n)$ ô nhớ, trong đó $n = |x| + 1$.

1. Chỉ ra rằng có một $k$, chỉ phụ thuộc vào $\varphi$, sao cho mọi giá trị của biến và của hạng thức mà ta gặp khi tính giá trị của $\varphi(x)$ đều nhiều nhất là $(x + 2)^k$. Chúng có bao nhiêu chữ số?
2. Chỉ ra rằng tổng, tích và phép so sánh của các số có $m$ chữ số chỉ cần $O(m)$ ô.
3. Mô tả, bằng quy nạp theo công thức, một máy tìm giá trị chân lý. Máy phải nhớ cùng lúc bao nhiêu số?
4. Chỉ ra rằng máy thực hiện nhiều nhất $2^{d n}$ bước với một $d$ nào đó.
5. Điều gì thay đổi trong các phần 1 và 3 nếu $\varphi$ có thể chứa ký hiệu $\#$?
:::

::: exercise exr:barm-gcd-steps {level=2 compute=true}

1. Tính bằng tay các cặp $(r, s)$ của @ex:barm-gcd với $a = 99$ và $b = 37$, và đẳng thức cuối cùng $q' a = q b + g$ hoặc $q b = q' a + g$.
2. Dùng gói `bounded` để tính số vòng, số phép chia và số bước cho $99, 37$ và cho $4181, 2584$. Số phép chia cách cận $|a \cdot b|$ bao xa?
:::

::: exercise exr:barm-lean-binary {level=2 lean=true}
Cho `A` là một vị từ trên `ℕ` với `A 0`, và giả sử `A (x / 2)` kéo theo `A x` với mỗi `x`. Chứng minh `∀ a, A a` trong Lean bằng một phép quy nạp thông thường, như trong chứng minh của @prop:barm-s-in-t. Không dùng quy nạp mạnh hay `Nat.binaryRec`. *Gợi ý.* Dùng các số `a / 2 ^ (a - u)`.
:::

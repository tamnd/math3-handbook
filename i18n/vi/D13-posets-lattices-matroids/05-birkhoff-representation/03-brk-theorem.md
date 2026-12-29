---
title: "Định lý Birkhoff"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/03-brk-theorem.md
source_hash: "7e387dff"
translator: agent
reviewed_by: ""
---

@sec:brk-down-sets đi từ một tập sắp thứ tự $P$ tới dàn phân phối $J(P)$, và đi ngược từ $J(P)$ về $P$ qua các tập dưới chính. Mục này bắt đầu từ một dàn phân phối hữu hạn $L$, tìm tập sắp thứ tự, và chứng minh rằng $L$ là dàn các tập dưới của tập sắp thứ tự đó.

Với một dàn hữu hạn $L$, tập $\operatorname{Irr}(L)$ các phần tử bất khả quy đối với hội của $L$ mang thứ tự của $L$. Vậy nó là một tập sắp thứ tự, và nó rỗng khi $L$ có một phần tử. Với tên gọi này, @prop:brk-principal nói rằng $\operatorname{Irr}(J(P)) \cong P$.

## Định lý

Trong một dàn phân phối, mỗi phần tử bất khả quy đối với hội $j$ là *nguyên tố đối với hội*: nếu $j \le y \vee z$, thì $j \le y$ hoặc $j \le z$. Đây là Bước 5 của chứng minh của @thm:dml-kurosh-ore. Lý do rất ngắn. Từ $j \le y \vee z$ và luật phân phối, ta được $j = j \wedge (y \vee z) = (j \wedge y) \vee (j \wedge z)$. Vì $j$ bất khả quy đối với hội, nên $j = j \wedge y$ hoặc $j = j \wedge z$, tức là $j \le y$ hoặc $j \le z$. Bằng quy nạp theo số các hạng tử, từ $j \le y_1 \vee \dots \vee y_k$ với $k \ge 1$ suy ra $j \le y_i$ với một $i$ nào đó.

::: theorem thm:brk-birkhoff (Birkhoff) {lean="none: Mathlib has the isomorphism as `OrderIso.lowerSetSupIrred` and the copy of a poset in its down-sets as `OrderIso.supIrredLowerSet`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $L$ là một dàn phân phối hữu hạn. Ánh xạ
$$ \varphi : L \to J(\operatorname{Irr}(L)) , \qquad \varphi(x) = \{ j \in \operatorname{Irr}(L) : j \le x \} $$
là một phép đẳng cấu dàn. Nếu $Q$ là một tập sắp thứ tự hữu hạn với $J(Q) \cong L$, thì $Q \cong \operatorname{Irr}(L)$. Vậy, sai khác một phép đẳng cấu, $L$ là dàn các tập dưới của đúng một tập sắp thứ tự hữu hạn.
:::

::: proof
Tập $\varphi(x)$ là một tập dưới của $\operatorname{Irr}(L)$: nếu $j' \le j$ và $j \le x$, thì $j' \le x$.

Ánh xạ $\varphi$ bảo toàn thứ tự theo cả hai chiều. Nếu $x \le y$, thì mỗi $j \le x$ thỏa mãn $j \le y$, nên $\varphi(x) \subseteq \varphi(y)$. Ngược lại, theo Phần 2 của @prop:dml-irreducible-join, $x$ là hội của $\varphi(x)$, trong đó hội của tập rỗng là $\hat{0}$. Vậy từ $\varphi(x) \subseteq \varphi(y)$ suy ra $x = \bigvee \varphi(x) \le \bigvee \varphi(y) = y$. Nói riêng, $\varphi$ là đơn ánh.

Ánh xạ $\varphi$ là toàn ánh. Cho $D$ là một tập dưới của $\operatorname{Irr}(L)$. Nếu $D = \varnothing$, thì $\varphi(\hat{0}) = \varnothing = D$, vì một phần tử bất khả quy đối với hội không phải là $\hat{0}$. Cho $D \ne \varnothing$, và đặt $x = \bigvee D$. Mỗi phần tử của $D$ nằm dưới $x$, nên $D \subseteq \varphi(x)$. Cho $j \in \varphi(x)$. Khi đó $j \le \bigvee D$, và $j$ là nguyên tố đối với hội, nên $j \le d$ với một $d \in D$ nào đó. Vì $D$ là một tập dưới, nên $j \in D$. Vậy $\varphi(x) = D$.

Một song ánh giữa hai dàn bảo toàn thứ tự theo cả hai chiều là một phép đẳng cấu dàn (@sec:dml-operations). Điều này chứng minh khẳng định thứ nhất.

Với khẳng định thứ hai, cho $\psi : J(Q) \to L$ là một phép đẳng cấu. Định nghĩa phần tử bất khả quy đối với hội chỉ dùng thứ tự và các hội, và $\psi$ bảo toàn cả hai. Vậy $\psi$ biến $\operatorname{Irr}(J(Q))$ lên $\operatorname{Irr}(L)$, và trên tập này nó bảo toàn thứ tự theo cả hai chiều. Theo @prop:brk-principal, $Q \cong \operatorname{Irr}(J(Q))$. Vậy $Q \cong \operatorname{Irr}(L)$. Khẳng định thứ nhất cho một tập sắp thứ tự, là $\operatorname{Irr}(L)$, và khẳng định thứ hai chỉ ra rằng mọi tập sắp thứ tự hữu hạn $Q$ với $J(Q) \cong L$ đều đẳng cấu với nó.
:::

Định lý cũng đúng trong các trường hợp nhỏ nhất. Nếu $L$ có một phần tử, thì $\operatorname{Irr}(L) = \varnothing$, và $J(\varnothing) = \{\varnothing\}$ có một phần tử. Nếu $L$ là một xích có hai phần tử, thì $\operatorname{Irr}(L)$ có một phần tử. Trong chương này một dàn có ít nhất một phần tử, nên đó là tất cả các trường hợp nhỏ.

Ta gọi @thm:brk-birkhoff là **định lý biểu diễn Birkhoff**. Stanley gọi nó là định lý cơ bản cho các dàn phân phối hữu hạn. Ông ghi công định lý cho Birkhoff [@stanley2012, Theorem 3.4.1 and the notes to Chapter 3], với tài liệu dẫn [@birkhoff1933, Theorem 17.3].

Cùng với @prop:brk-principal, định lý cho hai ánh xạ là ngược của nhau, sai khác một phép đẳng cấu:
$$ P \mapsto J(P) , \qquad L \mapsto \operatorname{Irr}(L) . $$
Vậy có một song ánh giữa các tập sắp thứ tự hữu hạn, sai khác một phép đẳng cấu, và các dàn phân phối hữu hạn, sai khác một phép đẳng cấu. Tập sắp thứ tự $\operatorname{Irr}(L)$ thường nhỏ hơn $L$ nhiều: $24$ ước của $360$ chỉ cần $6$ lũy thừa nguyên tố.

::: example ex:brk-zigzag-back (Tập sắp thứ tự zigzag, nhìn từ dàn)
Lấy dàn $L$ ở @fig:brk-irreducible, có tám phần tử, và quên rằng các phần tử của nó là các tập. Nó là dàn phân phối, vì nó là $J(Z)$. Các phần tử bất khả quy đối với hội của nó là bốn phần tử phủ đúng một phần tử. Trong hình, đó là các điểm được đánh dấu $\{a\}$, $\{c\}$, $\{c, d\}$ và $\{a, b, c\}$. Giữa chúng có các quan hệ $\{a\} < \{a, b, c\}$, $\{c\} < \{a, b, c\}$ và $\{c\} < \{c, d\}$, và không có quan hệ nào khác. Vậy $\operatorname{Irr}(L)$ lại là tập sắp thứ tự zigzag, đúng như định lý nói. Ánh xạ $\varphi$ gửi phần tử lớn nhất tới tập gồm cả bốn phần tử, và gửi phần tử $\{a, c\}$ tới $\{\{a\}, \{c\}\}$.
:::

::: pitfall pit:brk-not-distributive (Ánh xạ tồn tại với mọi dàn)
Công thức của $\varphi$ có nghĩa trong mọi dàn hữu hạn, nhưng định lý cần luật phân phối. Trong hình thoi $M_3$, với $\hat{0} < a, b, c < \hat{1}$, các phần tử bất khả quy đối với hội là $a$, $b$ và $c$, và chúng lập thành một phản xích. Vậy $J(\operatorname{Irr}(M_3))$ có $8$ phần tử, và $\varphi$ không phải là toàn ánh. Nó không bảo toàn hội: $\varphi(a \vee b) = \varphi(\hat{1}) = \{a, b, c\}$, nhưng $\varphi(a) \cup \varphi(b) = \{a, b\}$. Bước không đúng nữa là bước dùng tính nguyên tố đối với hội, vì $a \le b \vee c$, nhưng $a \not\le b$ và $a \not\le c$.
:::

Hàm `Birkhoff` của `examples/D13/downsets` tính $\varphi$. Danh sách `irr` chứa các phần tử bất khả quy đối với hội, và `phi[x]` có bit $i$ được bật khi phần tử `irr[i]` nằm dưới $x$:

```go file=examples/D13/downsets/lattice.go region=birkhoff
_, irr := l.Irr()
phi := make([]uint64, l.N)
for x := range l.N {
    for i, j := range irr {
        if l.Leq[j][x] {
            phi[x] |= 1 << uint(i)
        }
    }
}
```

Các phép thử dựng $J(P)$ cho mỗi tập sắp thứ tự $P$ có nhiều nhất $6$ phần tử, lấy $\operatorname{Irr}(J(P))$, và kiểm tra rằng nó đẳng cấu với $P$. Chúng cũng kiểm tra rằng $\varphi$ là một phép đẳng cấu lên $J(\operatorname{Irr}(J(P)))$.

## Độ dài và các xích tối đại

Một dàn phân phối hữu hạn $L$ thừa hưởng hạng và các xích tối đại của $J(\operatorname{Irr}(L))$. Ta đặt tên các phần tử bất khả quy đối với hội của $L$ bằng các số $1, \dots, n$, để $J(\operatorname{Irr}(L))$ trở thành một họ gồm các tập con của $\{1, \dots, n\}$.

::: corollary cor:brk-length (Độ dài và các xích tối đại) {lean="none: Mathlib has the embedding into finite sets as `LatticeHom.birkhoffFinset` and the existence of such an embedding as `exists_birkhoff_representation`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Cho $L$ là một dàn phân phối hữu hạn, và cho $n = \lvert \operatorname{Irr}(L) \rvert$.

1. Dàn $L$ đẳng cấu với một dàn con của $B_n$ chứa $\varnothing$ và $\{1, \dots, n\}$.
2. Dàn $L$ phân bậc với hạng $n$. Hạng của $x$ là số phần tử bất khả quy đối với hội nhỏ hơn hoặc bằng $x$.
3. Số xích tối đại của $L$ là $e(\operatorname{Irr}(L))$.
:::

::: proof
Theo @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$. Theo đoạn văn sau @def:brk-down-sets, $J(\operatorname{Irr}(L))$ là một dàn con của dàn gồm mọi tập con của $\operatorname{Irr}(L)$, và nó chứa $\varnothing$ và $\operatorname{Irr}(L)$. Nó phân bậc với hạng $n$, và hạng của một tập dưới là kích thước của nó. Qua $\varphi$, hạng của $x$ là $\lvert \varphi(x) \rvert$. Phần 3 là @prop:brk-maximal-chains cho tập sắp thứ tự $\operatorname{Irr}(L)$. Một phép đẳng cấu biến các xích tối đại thành các xích tối đại, nên số đếm trong $L$ cũng như vậy.
:::

Với một dàn có một phần tử, $n = 0$: dàn con là $\{\varnothing\}$, hạng là $0$, và có một xích tối đại, vì $e(\varnothing) = 1$.

Với $B_n$, độ dài và số phần tử bất khả quy đối với hội đều bằng $n$. Với một xích có $k + 1$ phần tử, cả hai số đều bằng $k$.

::: example ex:brk-360 (Lại các ước của $360$)
Trong @fig:brk-divisors, $\operatorname{Irr}(D_{360})$ là hợp của ba xích có $3$, $2$ và $1$ phần tử, không có quan hệ nào giữa chúng. Theo @cor:brk-length, $D_{360}$ phân bậc với hạng $6$, và hạng của một ước là số lũy thừa nguyên tố chia hết nó. Với $60 = 2^2 \cdot 3 \cdot 5$, hạng là $4$. Một mở rộng tuyến tính của $\operatorname{Irr}(D_{360})$ là một từ có ba chữ $2$, hai chữ $3$ và một chữ $5$: chữ $2$ thứ $k$ thay cho $2^k$. Vậy $D_{360}$ có
$$ e(\operatorname{Irr}(D_{360})) = \frac{6!}{3! \, 2! \, 1!} = 60 $$
xích tối đại. Một xích tối đại nhân thêm một số nguyên tố ở mỗi bước, từ $1$ tới $360$, và từ tương ứng liệt kê các số nguyên tố này. Các phép thử của `examples/D13/downsets` đếm các xích từ $1$ tới $360$ trong dàn các ước, và tìm được $60$ xích có độ dài $6$ và không có xích nào dài hơn.
:::

::: check chk:brk-theorem

1. Tìm $\operatorname{Irr}(D_{12})$ cho dàn ước $D_{12}$, và liệt kê các tập dưới của tập sắp thứ tự này. Cho chúng tương ứng với sáu ước của $12$.
2. Dùng @cor:brk-length để tìm hạng và số xích tối đại của hình vuông có thêm một phần tử mới ở trên cùng từ @sec:brk-opening.
3. Tính $\varphi$ cho ngũ giác $N_5$ với $\hat{0} < a < c < \hat{1}$ và $\hat{0} < b < \hat{1}$. Ánh xạ $\varphi$ có là đơn ánh không? Nó có là toàn ánh lên $J(\operatorname{Irr}(N_5))$ không?
:::

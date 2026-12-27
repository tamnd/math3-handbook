---
title: "Tính tham số"
source: content/F7-type-theory/05-system-f/06-sysf-parametricity.md
source_hash: "764a8521"
translator: agent
reviewed_by: ""
---

Một hạng thức có kiểu $\forall X.X \to X$ nhận một kiểu $B$ và một phần tử của $B$, và nó phải trả về một phần tử của $B$. Nó không biết gì về $B$: Hệ F không có phép thử nào dạng “nếu $X$ là $\mathrm{Bool}$”. Vậy thứ duy nhất nó có thể trả về là đối số của nó. Reynolds đã biến ý tưởng này thành một định lý. Một hạng thức có kiểu đa hình, được dùng ở hai kiểu, ánh xạ các đối số có quan hệ với nhau thành các kết quả có quan hệ với nhau, với mọi quan hệ giữa hai kiểu đó.

## Quan hệ giữa các kiểu

Trong mục này, một kiểu đóng không có biến kiểu tự do nào, và mọi hạng thức đều đóng và có kiểu. Với các kiểu đóng $B$ và $C$, một quan hệ $R : B \leftrightarrow C$ là một tập các cặp $(b, c)$ với $\vdash b : B$ và $\vdash c : C$, đóng dưới phép chuyển đổi: nếu $(b, c) \in R$, $b =_\beta b'$ và $c =_\beta c'$, với $\vdash b' : B$ và $\vdash c' : C$, thì $(b', c') \in R$.

::: definition def:sysf-relation (Diễn giải quan hệ)
Một môi trường $\rho$ gán cho mỗi biến kiểu $X$ của một tập hữu hạn $\operatorname{dom}(\rho)$ hai kiểu đóng $\rho_1 X$ và $\rho_2 X$ và một quan hệ $\rho X : \rho_1 X \leftrightarrow \rho_2 X$. Với một kiểu $A$ có $\operatorname{FTV}(A) \subseteq \operatorname{dom}(\rho)$, gọi $\rho_1 A$ và $\rho_2 A$ là $A$ với mỗi $X$ tự do được thay bằng $\rho_1 X$ và bằng $\rho_2 X$. Quan hệ $[\![A]\!]\rho : \rho_1 A \leftrightarrow \rho_2 A$ được định nghĩa bằng đệ quy theo $A$:

1. $[\![X]\!]\rho = \rho X$;
2. $(f, g) \in [\![A \to B]\!]\rho$ nếu $(f\,a, g\,b) \in [\![B]\!]\rho$ với mọi $(a, b) \in [\![A]\!]\rho$;
3. $(f, g) \in [\![\forall X.A]\!]\rho$ nếu $(f\,[B], g\,[C]) \in [\![A]\!]\rho[X \mapsto R]$ với mọi kiểu đóng $B$, $C$ và mọi quan hệ $R : B \leftrightarrow C$.

Ở đây $\rho[X \mapsto R]$ là $\rho$ với $X$ được gửi tới $B$, $C$ và $R$. Với một kiểu đóng $A$, ta viết $[\![A]\!]$ cho $[\![A]\!]\rho$ với $\rho$ bất kỳ.
:::

::: lean def:sysf-relation
:::

Điều 3 nói rằng các hạng thức đa hình có quan hệ với nhau cho các thể hiện có quan hệ với nhau ở hai kiểu bất kỳ, với mọi quan hệ giữa chúng. @fig:sysf-relation vẽ điều 2 cho kiểu $X \to X$.

::: figure fig:sysf-relation {fig=f7-sysf-relation width=1.0}
Quan hệ của $X \to X$. Bên trái, một quan hệ $R : \mathrm{Nat} \leftrightarrow \mathrm{Bool}$, được vẽ thành các đoạn thẳng cho các số Church tới $\overline{4}$: $\overline{n}$ có quan hệ với $\mathrm{true}$ khi $n$ chẵn và với $\mathrm{false}$ khi $n$ lẻ. Bên phải, cặp $(\mathrm{succ}, \mathrm{not})$ nằm trong $[\![X \to X]\!]\rho$ với $\rho X = R$. Hai đường nét đứt là các kết quả cho các cặp có quan hệ $(\overline{1}, \mathrm{false})$ và $(\overline{2}, \mathrm{true})$.
:::

Điều 3 lượng hóa trên mọi quan hệ, trong đó có chính $[\![\forall X.A]\!]\rho$. Điều này là phi vị từ, nhưng không vòng quanh: định nghĩa là bằng đệ quy theo kiểu, và các quan hệ $R$ chỉ được dùng ở kiểu nhỏ hơn $A$.

::: lemma lem:sysf-relation (Các tính chất của phép diễn giải)
1. Mỗi $[\![A]\!]\rho$ là một quan hệ $\rho_1 A \leftrightarrow \rho_2 A$: nó đóng dưới phép chuyển đổi.
2. Nếu $X$ không tự do trong $A$ thì $[\![A]\!]\rho[X \mapsto R] = [\![A]\!]\rho$.
3. $[\![A[X := B]]\!]\rho = [\![A]\!]\rho[X \mapsto [\![B]\!]\rho]$, trong đó $X$ được gửi tới $\rho_1 B$, $\rho_2 B$ và $[\![B]\!]\rho$.
:::

::: proof
Mỗi phần được chứng minh bằng quy nạp theo $A$.

1. Với $X$, điều này đúng vì $\rho X$ là một quan hệ. Nếu $(f, g) \in [\![A \to B]\!]\rho$ và $f =_\beta f'$, $g =_\beta g'$, thì $f'\,a =_\beta f\,a$ và $g'\,b =_\beta g\,b$, nên giả thiết quy nạp cho $B$ cho $(f'\,a, g'\,b) \in [\![B]\!]\rho$. Trường hợp của $\forall$ cũng vậy với $f'\,[B] =_\beta f\,[B]$.
2. Quan hệ của một kiểu chỉ phụ thuộc vào các giá trị của $\rho$ tại các biến tự do của nó.
3. Với $A = X$, cả hai vế đều là $[\![B]\!]\rho$, và với một biến khác, cả hai vế đều là giá trị của nó. Trường hợp của $\to$ suy ra từ giả thiết quy nạp. Với $A = \forall Y.D$, đổi tên $Y$ để $Y \ne X$, $Y \notin \operatorname{dom}(\rho)$ và $Y \notin \operatorname{FTV}(B)$. Khi đó $A[X := B] = \forall Y.D[X := B]$, và với mỗi $R$, giả thiết quy nạp cho $[\![D[X := B]]\!]\rho[Y \mapsto R] = [\![D]\!]\rho[Y \mapsto R][X \mapsto [\![B]\!]\rho[Y \mapsto R]]$. Theo phần 2, $[\![B]\!]\rho[Y \mapsto R] = [\![B]\!]\rho$, và hai phép cập nhật giao hoán vì $X \ne Y$.
:::

::: lean lem:sysf-relation
:::

## Định lý trừu tượng hóa

Với một hạng thức $M$ có $\operatorname{FTV}(M) \subseteq \operatorname{dom}(\rho)$, gọi $\rho_1 M$ và $\rho_2 M$ là $M$ với $\rho_1 X$ và $\rho_2 X$ được đặt vào chỗ mỗi $X$ tự do trong các kiểu của nó.

::: theorem thm:sysf-abstraction (Định lý trừu tượng hóa) {lean="none: chứng minh bằng quy nạp theo phép định kiểu, với các phép thế đóng cho kiểu và hạng thức, là dài"}
Cho $x_1 : C_1, \dots, x_k : C_k \vdash M : A$, cho $\rho$ là một môi trường có miền chứa các biến kiểu tự do của $M$, $A$ và các $C_i$, và cho $(a_i, b_i) \in [\![C_i]\!]\rho$ với mỗi $i$. Viết $\vec{x} := \vec{a}$ cho phép thế mỗi $a_i$ vào $x_i$, và đặt $M_1 = (\rho_1 M)[\vec{x} := \vec{a}]$ và $M_2 = (\rho_2 M)[\vec{x} := \vec{b}]$. Khi đó $(M_1, M_2) \in [\![A]\!]\rho$. Nói riêng, $(M, M) \in [\![A]\!]$ với mọi hạng thức đóng $M$ có một kiểu đóng $A$.
:::

::: proof
Quy nạp theo phép suy dẫn, đồng thời cho mọi $\rho$, $\vec{a}$ và $\vec{b}$. Với một hạng thức con $P$, $P_1$ và $P_2$ được định nghĩa như $M_1$ và $M_2$.

Nếu $M$ là $x_i$ thì $(M_1, M_2) = (a_i, b_i)$, cặp này nằm trong $[\![C_i]\!]\rho$ theo giả thiết. Nếu $M = P\,N$ với $P : B \to A$ và $N : B$, giả thiết quy nạp cho $(P_1, P_2) \in [\![B \to A]\!]\rho$ và $(N_1, N_2) \in [\![B]\!]\rho$, và điều 2 cho $(P_1 N_1, P_2 N_2) \in [\![A]\!]\rho$.

Nếu $M = \lambda y{:}B.P$ với $A = B \to D$, cho $(a, b) \in [\![B]\!]\rho$. Khi đó $M_1\,a \to_\beta (\rho_1 P)[\vec{x} := \vec{a}, y := a]$, và điều tương tự đúng cho $M_2\,b$, với $\vec{b}$ và $b$. Giả thiết quy nạp cho $P$, với cặp $(a, b)$ cho $y$, đặt hai hạng thức này vào $[\![D]\!]\rho$, và phần 1 của @lem:sysf-relation đặt $(M_1\,a, M_2\,b)$ vào đó.

Nếu $M = \Lambda X.P$ với $A = \forall X.D$ và $X$ không tự do trong các $C_i$, đổi tên $X$ để $X \notin \operatorname{dom}(\rho)$. Cho $B$, $C$ là các kiểu đóng, $R : B \leftrightarrow C$, và $\rho' = \rho[X \mapsto R]$. Khi đó $M_1\,[B] \to_\beta (\rho'_1 P)[\vec{x} := \vec{a}]$, vì các $a_i$ đóng, và điều tương tự đúng cho $M_2\,[C]$. Theo phần 2 của @lem:sysf-relation, $(a_i, b_i) \in [\![C_i]\!]\rho'$, vì $X$ không tự do trong $C_i$. Vậy giả thiết quy nạp với $\rho'$ và phần 1 cho $(M_1\,[B], M_2\,[C]) \in [\![D]\!]\rho'$. Điều này đúng với mọi $B$, $C$ và $R$, nên $(M_1, M_2) \in [\![\forall X.D]\!]\rho$.

Nếu $M = P\,[B]$ với $P : \forall X.D$ và $A = D[X := B]$, giả thiết quy nạp cho $(P_1, P_2) \in [\![\forall X.D]\!]\rho$. Điều 3 với các kiểu $\rho_1 B$, $\rho_2 B$ và quan hệ $[\![B]\!]\rho$ cho $(P_1\,[\rho_1 B], P_2\,[\rho_2 B]) \in [\![D]\!]\rho[X \mapsto [\![B]\!]\rho]$, bằng $[\![D[X := B]]\!]\rho$ theo phần 3 của @lem:sysf-relation. Hai hạng thức này là $M_1$ và $M_2$.
:::

Định lý nói rằng mọi hạng thức của Hệ F đều có quan hệ với chính nó: đây là **tính tham số**. Chứng minh không cần đến tính chuẩn hóa.

## Các định lý miễn phí

Định lý trừu tượng hóa cho các sự kiện về một hạng thức đóng từ kiểu của nó, mà không cần nhìn vào hạng thức. Wadler gọi chúng là các **định lý miễn phí** [@wadler1989b].

::: theorem thm:sysf-identity (Hàm đồng nhất) {lean="none: chứng minh cần định lý trừu tượng hóa, mà Lean chưa có"}
Nếu $\vdash M : \forall X.X \to X$ thì $M\,[B]\,b =_\beta b$ với mọi kiểu đóng $B$ và mọi hạng thức đóng $b$ có kiểu $B$.
:::

::: proof
Theo @thm:sysf-abstraction, $(M, M) \in [\![\forall X.X \to X]\!]$. Gọi $R : B \leftrightarrow B$ là tập các cặp $(u, v)$ với $u =_\beta b$ và $v =_\beta b$, một quan hệ. Điều 3 với $B$, $B$ và $R$ cho $(M\,[B], M\,[B]) \in [\![X \to X]\!]\rho$ với $\rho X = R$. Vì $(b, b) \in R$, điều 2 cho $(M\,[B]\,b, M\,[B]\,b) \in R$, nên $M\,[B]\,b =_\beta b$.
:::

Với tính chuẩn hóa của Chương 6, có một chứng minh thứ hai từ các dạng chuẩn, như trong @prop:sysf-booleans.

Một hạng thức $r$ có kiểu $\forall X.\mathrm{List}\,X \to \mathrm{List}\,X$ sắp xếp lại các danh sách mà không nhìn vào các phần tử của chúng: nó có thể bỏ, sao chép hoặc đổi thứ tự chúng, nhưng nó làm điều đó theo cùng một cách ở mọi kiểu. Vậy nó giao hoán với $\mathrm{map}$. Với các hạng thức đóng $b_1, \dots, b_n$ có kiểu $B$, danh sách chuẩn $[b_1, \dots, b_n]_B$ là $\mathrm{cons}\,[B]\,b_1\,(\cdots (\mathrm{cons}\,[B]\,b_n\,(\mathrm{nil}\,[B])) \cdots)$.

::: proposition prop:sysf-map (Định lý miễn phí của danh sách) {lean="none: chứng minh cần định lý trừu tượng hóa, mà Lean chưa có"}
Cho $\vdash r : \forall X.\mathrm{List}\,X \to \mathrm{List}\,X$, cho $f$ là một hạng thức đóng có kiểu $B \to C$, và cho $l = [b_1, \dots, b_n]_B$ và $l' = [f\,b_1, \dots, f\,b_n]_C$. Khi đó
$$ \mathrm{map}\,[B]\,[C]\,f\,(r\,[B]\,l) =_\beta r\,[C]\,l'\,[\mathrm{List}\,C]\,(\mathrm{cons}\,[C])\,(\mathrm{nil}\,[C]). $$
:::

::: proof
Gọi $R : B \leftrightarrow C$ là tập các cặp $(u, v)$ với $f\,u =_\beta v$, một quan hệ, và $\rho X = R$.

Trước hết, $(l, l') \in [\![\mathrm{List}\,X]\!]\rho$. Cho $D$, $E$ là các kiểu đóng, $S : D \leftrightarrow E$, $(c_1, c_2) \in [\![X \to Y \to Y]\!]\rho[Y \mapsto S]$ và $(n_1, n_2) \in S$. Vì $\mathrm{cons}\,[B]\,b\,t\,[D]\,c\,n$ rút gọn về $c\,b\,(t\,[D]\,c\,n)$, hạng thức $l\,[D]\,c_1\,n_1$ β-bằng $c_1\,b_1\,(\cdots (c_1\,b_n\,n_1) \cdots)$, và $l'\,[E]\,c_2\,n_2$ β-bằng $c_2\,(f\,b_1)\,(\cdots (c_2\,(f\,b_n)\,n_2) \cdots)$. Mỗi cặp $(b_i, f\,b_i)$ nằm trong $R$, nên theo điều 2, từ trong ra ngoài, hai hạng thức này có quan hệ $S$ với nhau, dùng phần 1 của @lem:sysf-relation.

Theo @thm:sysf-abstraction và các điều 3 và 2, $(r\,[B]\,l, r\,[C]\,l') \in [\![\mathrm{List}\,X]\!]\rho$. Dùng điều 3 với $D = E = \mathrm{List}\,C$ và quan hệ $S$ của tính β-bằng nhau, rồi điều 2 với
$$ c_1 = \lambda a{:}B.\lambda t{:}\mathrm{List}\,C.\mathrm{cons}\,[C]\,(f\,a)\,t, \qquad c_2 = \mathrm{cons}\,[C], \qquad n_1 = n_2 = \mathrm{nil}\,[C]. $$
Cặp $(c_1, c_2)$ nằm trong $[\![X \to Y \to Y]\!]\rho[Y \mapsto S]$: nếu $f\,a =_\beta a'$ và $t =_\beta t'$ thì $c_1\,a\,t =_\beta \mathrm{cons}\,[C]\,a'\,t'$. Vậy $r\,[B]\,l\,[\mathrm{List}\,C]\,c_1\,n_1 =_\beta r\,[C]\,l'\,[\mathrm{List}\,C]\,c_2\,n_2$. Vế trái β-bằng $\mathrm{map}\,[B]\,[C]\,f\,(r\,[B]\,l)$ theo định nghĩa của $\mathrm{map}$.
:::

Vế phải dựng lại danh sách $r\,[C]\,l'$ bằng $\mathrm{cons}$ và $\mathrm{nil}$. Nếu $r\,[C]\,l'$ β-bằng một danh sách chuẩn thì việc dựng lại cho cùng danh sách đó, và định lý đọc thành $\mathrm{map}\,f \circ r_B = r_C \circ \mathrm{map}\,f$ trên các danh sách chuẩn (@fig:sysf-free-theorem). Hàm `FreeTheorem` kiểm thử đẳng thức này trên các hạng thức đã xóa kiểu:

```go file=examples/F7/sysf/reduce.go region=sysf-free
// FreeTheorem gives the erased normal forms of map f (r l) and
// r l' [List] cons nil, for l = [u, v, w] and l' = [f u, f v, f w],
// and whether they are equal.
func FreeTheorem(r *Term) (lhs, rhs *ulc.Term, equal bool) {
    f, u, v, w := ulc.NVar("f"), ulc.NVar("u"), ulc.NVar("v"), ulc.NVar("w")
    l := list(u, v, w)
    l2 := list(app(f, u), app(f, v), app(f, w))
    left := app(Erase(defs["map"]), f, app(Erase(r), l))
    right := app(Erase(r), l2, Erase(defs["cons"]), Erase(defs["nil"]))
    lhs, rhs = nf(left), nf(right)
    return lhs, rhs, ulc.Equal(lhs, rhs)
}
```

Lệnh `sysf -free` kiểm thử ba hạng thức. Với $r = \mathrm{rev}$, nó in ra hai dạng chuẩn, và chúng như nhau:

```text
r = rev : ∀A.List A → List A
  map f (r l)    λc.λn.c(fw)(c(fv)(c(fu)n))
  r l′ cons nil  λc.λn.c(fw)(c(fv)(c(fu)n))
  equal true
```

::: figure fig:sysf-free-theorem {fig=f7-sysf-free-theorem width=1.0}
Định lý miễn phí của danh sách với $r = \mathrm{rev}$. Hàng trên là $\mathrm{rev}\,[B]$ trên danh sách $[u, v, w]$, hàng dưới là $\mathrm{rev}\,[C]$ trên $[f\,u, f\,v, f\,w]$, và các mũi tên dọc là $\mathrm{map}\,f$. Cả hai đường đi từ góc trên bên trái đều cho $[f\,w, f\,v, f\,u]$, các dạng chuẩn mà `sysf -free` in ra.
:::

::: check chk:sysf-parametricity
1. Hãy viết rõ $(f, g) \in [\![\forall X.X \to X \to X]\!]$ bằng các điều 3 và 2.
2. Trong chứng minh của @thm:sysf-identity, vì sao $R$ đóng dưới phép chuyển đổi?
3. @prop:sysf-map nói gì với $r = \Lambda X.\lambda l{:}\mathrm{List}\,X.\mathrm{nil}\,[X]$?
:::

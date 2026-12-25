---
title: "Các biểu thức cấp"
source: content/F7-type-theory/10-universes/03-univ-levels.md
source_hash: "b694d8d7"
translator: agent
reviewed_by: ""
---

Một khai báo như `List` nên dùng được trong mọi vũ trụ cùng một lúc. Lean cho nó một biến cấp, `List.{u} : Type u → Type u`, và tính vũ trụ của các kiểu bằng những biểu thức theo các biến như vậy. Mục này định nghĩa các biểu thức đó, nêu quy tắc đặt một kiểu Π vào vũ trụ của nó, và quyết định khi nào một biểu thức không lớn hơn một biểu thức khác với mọi giá trị của các biến.

## Các cấp và imax

::: definition def:univ-level (Biểu thức cấp)
Một **biểu thức cấp** là một hạng thức của văn phạm
$$ l ::= 0 \mid u \mid l + 1 \mid \max\,l\,l \mid \mathrm{imax}\,l\,l, $$
trong đó $u$ chạy trên các biến cấp. Một chữ số $n$ thay cho $0 + 1 + \cdots + 1$. Một phép gán $\rho$ gửi mỗi biến tới một số tự nhiên, và $[\![l]\!]_\rho$ là giá trị của $l$, trong đó $\max$ và $\mathrm{imax}$ được hiểu như trong @def:univ-imax. Ta viết $l \le m$ khi $[\![l]\!]_\rho \le [\![m]\!]_\rho$ với mọi phép gán $\rho$, và $l \equiv m$ khi $l \le m$ và $m \le l$.
:::

::: lean def:univ-level
:::

Lean viết vũ trụ cấp $l$ là `Sort l`, nên `Prop` là `Sort 0` và `Type u` là `Sort (u + 1)`. Trong lý thuyết kiểu của Lean, hai loại `Sort l` và `Sort m` bằng nhau theo định nghĩa đúng khi $l \equiv m$ [@carneiro2019], và nhân kiểm tra điều này, bằng một dạng chuẩn tắc của các cấp, mỗi khi nó so sánh hai kiểu. Phép toán mới là `imax`.

::: definition def:univ-imax (imax)
Với các số tự nhiên $a$ và $b$, đặt $\mathrm{imax}\,a\,b = 0$ nếu $b = 0$, và $\mathrm{imax}\,a\,b = \max\,a\,b$ nếu $b \ge 1$. Lean định kiểu một kiểu Π bằng quy tắc
$$ \dfrac{\Gamma \vdash A : \mathrm{Sort}\,u \qquad \Gamma, x : A \vdash B : \mathrm{Sort}\,v}{\Gamma \vdash \Pi x{:}A.\,B : \mathrm{Sort}\,(\mathrm{imax}\,u\,v)}. $$
:::

::: lean def:univ-imax
:::

Trên các cấp đóng, quy tắc này là một hệ kiểu thuần với các loại $\mathrm{Sort}\,n$, các tiên đề $\mathrm{Sort}\,n : \mathrm{Sort}\,(n + 1)$ và các quy tắc $(\mathrm{Sort}\,m, \mathrm{Sort}\,n, \mathrm{Sort}\,(\mathrm{imax}\,m\,n))$, theo nghĩa của @def:dept-pts. @fig:univ-imax cho bảng của phép toán này.

::: figure fig:univ-imax {fig=f7-univ-imax width=1.0}
Bảng của $\mathrm{imax}\,a\,b$ với $a, b \in \{0, 1, 2, 3\}$. Cột $b = 0$ toàn số không, được vẽ màu xanh lam: một kiểu Π vào `Prop` là một mệnh đề. Các cột khác trùng với $\max\,a\,b$. Bên phải là ba kiểu của Lean cùng cấp của chúng: `ℕ → Prop` ở $\mathrm{imax}\,1\,1 = 1$, `∀ n : ℕ, n = n` ở $\mathrm{imax}\,1\,0 = 0$, và `∀ α : Type, α → α` ở $\mathrm{imax}\,2\,1 = 2$.
:::

::: proposition prop:univ-imax-prop (imax và các mệnh đề)
Với mọi số tự nhiên $a$ và $b$:

1. $\mathrm{imax}\,a\,b = 0$ khi và chỉ khi $b = 0$;
2. $\mathrm{imax}\,a\,b = \max\,a\,b$ nếu $b \ge 1$, và $\mathrm{imax}\,a\,b \le \max\,a\,b$ trong mọi trường hợp.

Vậy một kiểu Π là một mệnh đề đúng khi đối miền của nó là một mệnh đề. Khi đối miền là một kiểu, kiểu Π nằm trong vũ trụ lớn hơn trong hai vũ trụ của miền và của đối miền.
:::

::: proof
Nếu $b = 0$ thì $\mathrm{imax}\,a\,b = 0 \le \max\,a\,b$. Nếu $b \ge 1$ thì $\mathrm{imax}\,a\,b = \max\,a\,b \ge b \ge 1$. Điều này cho cả hai phần. Với một kiểu Π có $A : \mathrm{Sort}\,u$ và $B : \mathrm{Sort}\,v$, phần 1 nói rằng $\mathrm{imax}\,u\,v = 0$ đúng khi $v = 0$, và phần 2 cho cấp $\max\,u\,v$ khi $v \ge 1$.
:::

::: lean prop:univ-imax-prop
:::

## Quyết định các ràng buộc

Khi Lean kiểm tra một khai báo, nó gặp các ràng buộc giữa các cấp. Một định nghĩa đòi hỏi vũ trụ của thân nó đúng là vũ trụ đã khai báo, và một hàm tạo của một kiểu quy nạp trong `Sort l` với $l \ge 1$ đòi hỏi vũ trụ của mỗi đối số không lớn hơn $l$. Các ràng buộc như vậy phải đúng với mọi giá trị của các biến. Các biến chạy trên vô hạn giá trị, nhưng kết quả sau đây quy việc kiểm tra về hữu hạn trường hợp.

::: algorithm alg:univ-levels (So sánh các biểu thức cấp)
Đầu vào: các biểu thức cấp $l$ và $m$ theo các biến $u_1, \dots, u_n$. Đầu ra: liệu $l \le m$ hay không, với một dòng vết cho mỗi trường hợp.

1. Với mỗi tập $Z$ các biến, xét trường hợp các biến thuộc $Z$ bằng 0 và các biến còn lại ít nhất là 1.
2. Trong trường hợp này, viết $l$ và $m$ dưới dạng $\max(c, u_{i_1} + k_1, \dots, u_{i_r} + k_r)$ với các $u_{i_j}$ phân biệt nằm ngoài $Z$. Một biến thuộc $Z$ cho hằng 0, $l + 1$ cộng 1 vào mỗi phần và vào hằng, và $\max$ giữ phần lớn hơn cho mỗi biến. Biểu thức $\mathrm{imax}\,l\,m$ là $0$ nếu dạng của $m$ là $0$, và là $\max\,l\,m$ trong trường hợp ngược lại. Bỏ $c$ khi có một phần $u + k$ nào đó với $k + 1 \ge c$.
3. So sánh dạng $\max(c, \dots)$ của $l$ với dạng $\max(d, \dots)$ của $m$. Mỗi phần $u + k$ của dạng thứ nhất cần một phần $u + k'$ của dạng thứ hai với $k' \ge k$, và $c$ cần $d \ge c$ hoặc một phần $u + k'$ của dạng thứ hai với $k' + 1 \ge c$.
4. Trả về có nếu bước 3 thành công trong mọi trường hợp.
:::

::: lean alg:univ-levels
:::

::: theorem thm:univ-level-decidable (Các ràng buộc cấp quyết định được)
@alg:univ-levels quyết định $l \le m$. Vậy các quan hệ $l \le m$ và $l \equiv m$ giữa các biểu thức cấp là quyết định được.
:::

::: proof
Trong một trường hợp $Z$, mỗi phép gán $\rho$ của trường hợp đó cho một dạng ở bước 2 cùng giá trị với biểu thức, bằng quy nạp trên biểu thức. Với $\mathrm{imax}\,l\,m$, dạng của $m$ là $0$, hoặc nó có một phần $u + k$ hay một hằng $c \ge 1$. Trong trường hợp đầu, giá trị của $m$ là 0, và trong các trường hợp còn lại, nó ít nhất là 1, vì $u \ge 1$ trong trường hợp đó. Vậy quy tắc ở bước 2 khớp với @def:univ-imax. Việc bỏ $c$ giữ nguyên giá trị, vì $u + k \ge k + 1 \ge c$.

Nếu bước 3 thành công thì mỗi phần của dạng thứ nhất không lớn hơn một phần của dạng thứ hai với mỗi $\rho$ của trường hợp, nên $l \le m$ ở đó. Giả sử bước 3 thất bại. Nếu một phần $u + k$ không có phần $u + k'$ nào với $k' \ge k$, đặt $u = N$ và các biến khác ngoài $Z$ bằng 1. Dạng thứ nhất ít nhất là $N + k$, còn dạng thứ hai nhiều nhất là số lớn hơn giữa một hằng và $N + k - 1$, hoặc là một hằng nếu thiếu $u$. Với $N$ đủ lớn, điều này cho $[\![l]\!]_\rho > [\![m]\!]_\rho$. Nếu $c$ thất bại, đặt mọi biến ngoài $Z$ bằng 1: dạng thứ nhất ít nhất là $c$, còn dạng thứ hai là $\max(d, 1 + k'_1, \dots) < c$. Vậy $l \le m$ đúng khi và chỉ khi bước 3 thành công trong mỗi trường hợp của $2^n$ trường hợp.
:::

::: lean thm:univ-level-decidable
:::

Phép kiểm tra ở bước 3 là `leq` trong `examples/F7/univ`:

```go file=examples/F7/univ/levels.go region=univ-levels
func leq(a, b Norm) bool {
    for u, k := range a.Off {
        if k2, ok := b.Off[u]; !ok || k2 < k {
            return false
        }
    }
    if a.C == 0 || b.C >= a.C {
        return true
    }
    for _, k := range b.Off {
        if k+1 >= a.C {
            return true
        }
    }
    return false
}
```

`univ -leq "max u v" -than "imax u v"` in ra bốn trường hợp và kết luận. Trường hợp $u \ge 1$, $v = 0$ thất bại, vì $\max\,u\,0 = u$ và $\mathrm{imax}\,u\,0 = 0$:

```text
u≥1 v≥1: max(u, v) ≤ max(u, v) yes
u=0 v≥1: v ≤ v yes
u≥1 v=0: u ≤ 0 no
u=0 v=0: 0 ≤ 0 yes
max u v ≤ imax u v: false
```

Chiều ngược lại thành công trong mọi trường hợp, và đây là phần 2 của @prop:univ-imax-prop với các biến. @fig:univ-constraints cho thấy chương trình trên một tập ràng buộc. Nhân của Lean so sánh các cấp bằng một dạng chuẩn tắc riêng của nó, không chia thành các trường hợp. Ta dùng cách chia trường hợp vì chứng minh của nó ngắn.

::: figure fig:univ-constraints {fig=f7-univ-constraints width=1.0}
Một đồ thị các ràng buộc cấp và các kết luận của @alg:univ-levels. Mỗi mũi tên từ $l$ tới $m$ đòi hỏi $l \le m$. Các mũi tên xanh lam đúng với mọi giá trị: $u \le u + 1$, $\mathrm{imax}\,u\,v \le \max\,u\,v$ và $1 \le \max\,1\,(u + 1)$. Các mũi tên cam thất bại, mỗi mũi tên được gắn nhãn bằng một trường hợp mà nó thất bại: $\max\,u\,v \le \mathrm{imax}\,u\,v$ thất bại tại $u = 1$, $v = 0$, và $2 \le \max\,1\,(u + 1)$ thất bại tại $u = 0$.
:::

## Tính đa hình vũ trụ

Một khai báo có các biến cấp là một họ các khai báo, mỗi khai báo cho một cách chọn các cấp. Đây là **tính đa hình vũ trụ**. Lean liệt kê các biến của một khai báo sau tên của nó: `List.{u}`, `ULift.{r, s}`. Mỗi lần dùng hằng sẽ chọn các cấp, và Lean tìm chúng bằng phép hợp nhất khi người dùng không viết ra.

::: proposition prop:univ-polymorphism (Các thể hiện của một khai báo đa hình) {lean="none: Lean không định nghĩa nhân nào có tham số cấp"}
Giả sử nhân chấp nhận một khai báo `c : A := t` với các biến cấp $u_1, \dots, u_n$. Với mọi biểu thức cấp $l_1, \dots, l_n$, thể hiện với $u_i := l_i$ trong $A$ và trong $t$ cũng được chấp nhận.
:::

::: proof
Gọi $\theta$ là phép thế $u_i := l_i$. Với một phép gán $\rho$, gọi $\rho'$ là phép gán gửi $u_i$ tới $[\![l_i]\!]_\rho$ và mỗi biến khác tới giá trị của nó dưới $\rho$. Bằng quy nạp trên các biểu thức cấp, $[\![k\theta]\!]_\rho = [\![k]\!]_{\rho'}$. Các quy tắc định kiểu nhắc đến các cấp ở bốn chỗ: `Sort k : Sort (k + 1)`, quy tắc Π của @def:univ-imax, một thể hiện $d.\{\vec{k}\}$ của một hằng, và các phép kiểm tra $k \equiv k'$ và $k \le k'$. Hai chỗ đầu giao hoán với $\theta$. Kiểu của $d.\{\vec{k}\}$ là kiểu của $d$ với các biến của nó được thay bằng $\vec{k}$, và $\theta$ gửi nó tới kiểu của $d.\{\vec{k}\theta\}$, vì hai phép thế hợp thành với nhau. Một phép kiểm tra đúng với mọi phép gán thì đúng tại $\rho'$, nên thể hiện của nó đúng tại $\rho$, với mọi $\rho$. Vậy $\theta$ ánh xạ mỗi bước của dẫn xuất cho $t$ tới một bước của cùng quy tắc.
:::

Các biến của một khai báo là tham số của nó, không phải hạng thức. Không kiểu nào của Lean lượng hóa trên các cấp, và `∀ u, Sort u` không phải là một kiểu. Harper và Pollack đã chỉ ra cách một bộ kiểm tra có thể suy ra các tham số như vậy và giải các ràng buộc giữa chúng [@harper1991].

::: check chk:univ-levels
1. Hãy tính $\mathrm{imax}\,3\,0$, $\mathrm{imax}\,0\,3$ và $\mathrm{imax}\,u\,(v + 1)$.
2. $\max\,u\,u \equiv u$ có đúng không? Còn $\mathrm{imax}\,u\,u \equiv u$ thì sao?
:::

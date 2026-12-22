---
title: "Tính các bó trên một không gian hữu hạn bằng máy tính"
source: content/G13-schemes/01-locally-ringed-spaces/09-lrs-computing.md
source_hash: "61d8407a"
translator: agent
reviewed_by: ""
---

## Một bó như một danh sách ma trận

Cho $X$ là một không gian tôpô hữu hạn. Mỗi điểm $x$ có một lân cận mở nhỏ nhất $U_x$, là giao của các tập mở chứa $x$. Nếu $y \in U_x$ thì $U_y \subseteq U_x$. Ta vẽ một mũi tên từ $x$ đến $y$ khi $y \in U_x$, như trong @fig:lrs-finite. Một tập là mở khi không có mũi tên nào đi ra khỏi nó.

Một bó trên $X$ được cho bởi các giá trị của nó trên các tập $U_x$ (@prop:shv-finite). Cố định một số nguyên tố $p$. Với một bó không gian vectơ $\mathcal{F}$ trên $\mathbb{F}_p$ có các giá trị hữu hạn chiều, dữ liệu gồm

- một số chiều $d_x$ với mỗi điểm $x$, trong đó $V_x = \mathbb{F}_p^{d_x}$ là không gian $\mathcal{F}(U_x)$,
- một ma trận $r_{xy} : V_x \to V_y$ có $d_y$ hàng và $d_x$ cột với mỗi $y \in U_x$ có $y \ne x$,

sao cho $r_{xz} = r_{yz} \, r_{xy}$ với mọi $y \in U_x$ và $z \in U_y$, trong đó $r_{xx}$ là ánh xạ đồng nhất. Mỗi tập mở quanh $x$ chứa $U_x$, nên $V_x$ cũng là thớ tại $x$.

::: figure fig:lrs-finite {fig=g13-lrs-finite width=0.95}
Hai không gian hữu hạn. Bên cạnh mỗi điểm $x$ là giá trị của bó trên $U_x$. Trái: không gian thu được khi dán trong @ex:lrs-two-gluings với các vành $R_1$, $R_2$ và $K$ của nó. Phải: một đường tròn có bốn điểm và bó xoắn. Mỗi ma trận có một phần tử, và chỉ có ma trận từ $b$ đến $d$ là $-1$. Chấm rỗng là một điểm mở.
:::

Theo @prop:shv-finite, một lát cắt trên một tập mở $W$ là một họ $(s_x)_{x \in W}$ với $s_x \in V_x$ và $r_{xy} s_x = s_y$ với mọi $x \in W$ và $y \in U_x$. Vậy
$$ \mathcal{F}(W) = \ker \Bigl( \prod_{x \in W} V_x \longrightarrow \prod_{x \in W} \ \prod_{y \in U_x, \, y \ne x} V_y \Bigr) , \qquad (s_x) \longmapsto (r_{xy} s_x - s_y) . $$ {#eq:lrs-kernel}

## Thuật toán

::: algorithm alg:lrs-sections (Các lát cắt trên một tập mở)
1. dành cho mỗi điểm $x \in W$ một khối gồm $d_x$ cột, mỗi cột cho một thành phần của $s_x$
2. với mỗi $x \in W$ và mỗi $y \in U_x$ có $y \ne x$:
3. | với $i = 1, \dots, d_y$: thêm một hàng có hàng $i$ của $r_{xy}$ trong khối của $x$ và $-1$ ở cột $i$ của khối của $y$
4. trả về một cơ sở của hạt nhân của ma trận này trên $\mathbb{F}_p$, tìm bằng phép rút gọn hàng
:::

```go file=examples/G13/sheaves/sheaves.go region=sections
at, n := s.offsets(w)
var rows [][]int
for _, x := range w {
    for _, y := range s.Opens[x] {
        if y == x {
            continue
        }
        for i, r := range s.Res[[2]int{x, y}] {
            row := make([]int, n) // the entry i of r s_x - s_y
            copy(row[at[x]:], r)
            row[at[y]+i] = s.P - 1
            rows = append(rows, row)
        }
    }
}
return kernel(rows, n, s.P)
```

Hàm `kernel` là [[row-reduction|phép rút gọn hàng]] theo môđun $p$. Thuật toán đúng, vì các hàng chính là các phương trình trong @eq:lrs-kernel. Nếu $X$ có $n$ điểm và mọi $d_x \le d$ thì ma trận có nhiều nhất $nd$ cột và $n^2 d$ hàng. Khi đó phép rút gọn hàng cần nhiều nhất $n^2 d \cdot (nd)^2 = n^4 d^3$ phép nhân, sai khác một nhân tử hằng số.

::: algorithm alg:lrs-support (Giá của một lát cắt)
1. bắt đầu với danh sách rỗng
2. với mỗi $x \in W$: nếu khối của $x$ trong vectơ của $s$ có một phần tử khác $0$ trong $\mathbb{F}_p$ thì thêm $x$ vào danh sách
3. trả về danh sách
:::

```go file=examples/G13/sheaves/sheaves.go region=support
at, _ := s.offsets(w)
var out []int
for _, x := range w {
    germ := v[at[x] : at[x]+s.Dim[x]]
    if slices.ContainsFunc(germ, func(a int) bool { return a%s.P != 0 }) {
        out = append(out, x)
    }
}
return out
```

Khối của $x$ là mầm $s_x$, nên danh sách này là giá (@def:lrs-support).

## Đếm các thành phần

::: example ex:lrs-finite-constant (Bó hằng trên một không gian hữu hạn)
Cho $\mathcal{F} = \underline{\mathbb{F}_p}$. Mọi $V_x$ là $\mathbb{F}_p$, và mọi ma trận là $(1)$. Vậy một lát cắt trên $W$ có $s_x = s_y$ khi có một mũi tên từ $x$ đến $y$. Cho $C_1, \dots, C_c$ là các lớp gồm những điểm của $W$ được nối với nhau bằng các dãy mũi tên theo chiều bất kỳ. Một lát cắt được cho bởi một số với mỗi lớp, nên $\mathcal{F}(W)$ có số chiều $c$.

Các lớp này là các thành phần liên thông của $W$. Thật vậy, không có mũi tên nào đi ra khỏi một lớp, nên mỗi lớp là mở, và là phần bù của hợp các lớp khác nên nó cũng đóng. Nếu một lớp là hợp của hai tập mở rời nhau $A$ và $B$ thì không có mũi tên nào nối $A$ và $B$, và do đó một trong hai tập là rỗng.

Còn chương trình thì tìm số chiều của hạt nhân. Các phép kiểm thử của nó so sánh số này với $c$ cho mọi tập mở của $60$ không gian ngẫu nhiên, và hai cách đếm cho kết quả trùng nhau.
:::

## Một đường tròn có bốn điểm

Cho $X = \{a, b, c, d\}$ với $U_a = \{a, c, d\}$, $U_b = \{b, c, d\}$, $U_c = \{c\}$ và $U_d = \{d\}$, như ở bên phải trong @fig:lrs-finite. Không gian này bắt chước đường tròn của @fig:lrs-twisted. Gửi hai điểm của đường tròn đến $a$ và $b$, và gửi hai cung mở giữa chúng đến $c$ và $d$. Ánh xạ này liên tục. Thật vậy, nghịch ảnh của $U_a$ và của $U_b$ là đường tròn bỏ đi một điểm, còn nghịch ảnh của $\{c, d\}$ là hợp của hai cung, giống như $P$ và $Q$ trong @ex:lrs-twisted.

::: example ex:lrs-finite-circle (Hai bó, bằng tay và bằng máy tính)
Mọi thớ là $\mathbb{F}_p$. Ma trận từ $b$ đến $d$ là $(q)$, và ba ma trận kia là $(1)$. Không có hai mũi tên nào nối tiếp nhau, nên không có điều kiện nào cho các ma trận. Với $q = 1$ ta có bó hằng, và với $q = -1$ ta có bó xoắn.

*Bằng tay.* Một lát cắt toàn cục là một họ với $s_c = s_a$, $s_d = s_a$, $s_c = s_b$ và $s_d = q s_b$. Vậy $s_a = s_b$ và $(q - 1) s_b = 0$. Nếu $q \ne 1$ trong $\mathbb{F}_p$ thì lát cắt duy nhất là $0$.

*Bằng máy tính.* Theo thứ tự $a, b, c, d$, các hàng của ma trận cho $W = X$ là
$$ \begin{pmatrix} 1 & 0 & -1 & 0 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \\ 0 & q & 0 & -1 \end{pmatrix} . $$
Định thức của nó là $1 - q$, sai khác một dấu. Với bảy tập mở, chương trình tìm được các số chiều

| $W$ | $\varnothing$ | $\{c\}$ | $\{d\}$ | $\{c, d\}$ | $U_a$ | $U_b$ | $X$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $q = 1$, mọi $p$ | $0$ | $1$ | $1$ | $2$ | $1$ | $1$ | $1$ |
| $q = -1$, $p = 3$ | $0$ | $1$ | $1$ | $2$ | $1$ | $1$ | $0$ |
| $q = -1$, $p = 2$ | $0$ | $1$ | $1$ | $2$ | $1$ | $1$ | $1$ |

Trong $\mathbb{F}_2$ ta có $-1 = 1$, nên với $p = 2$ bó xoắn chính là bó hằng. Với $p$ lẻ, các số chiều chỉ khác nhau trên $X$.
:::

::: check chk:lrs-computing
1. Các ma trận cho $W = U_a$ và cho $W = \{c, d\}$ trong @ex:lrs-finite-circle có cỡ bao nhiêu?
2. Thuật toán không bao giờ dùng điều kiện $r_{xz} = r_{yz} \, r_{xy}$. Hãy cho các ma trận trên một không gian có ba điểm vi phạm điều kiện này, và cho biết khi đó điều gì sai.
3. Cho $X = \{s, \eta\}$ là không gian của @ex:lrs-two-point. Hãy cho một bó không gian vectơ trên $\mathbb{F}_3$ và một lát cắt toàn cục có giá là $\{s\}$. Có lát cắt toàn cục nào của một bó có giá là $\{\eta\}$ không?
:::

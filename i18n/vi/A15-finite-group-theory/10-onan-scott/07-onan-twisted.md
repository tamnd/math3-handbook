---
title: "Tích vòng hoa xoắn"
source: content/A15-finite-group-theory/10-onan-scott/07-onan-twisted.md
source_hash: "a4dbd7f9"
translator: agent
reviewed_by: ""
---

Còn một hình dạng của nhóm con ổn định: $N_x = 1$. Đế $T^k$ của một nhóm nguyên thủy có thể chính quy không? Theo @lem:onan-maximal-invariant, ta cần một nhóm $K = G_x$ tác động lên $T^k$ và không giữ nguyên nhóm con nào ngoài $1$ và $T^k$. Đây là một đòi hỏi lớn, và các danh sách kiểu được công bố đầu tiên đã bỏ sót rằng điều đó có thể xảy ra. Phép dựng này là của B. H. Neumann [@neumann1963].

## Phép dựng

Trong tích vòng hoa thông thường, một nhóm $K$ chỉ hoán vị các nhân tử của $T^k$. Bây giờ, khi một phần tử của $K$ biến một nhân tử thành chính nó, nó còn có thể tác động lên nhân tử này bằng một tự đẳng cấu. Ta quy định các tự đẳng cấu này cho một nhân tử.

::: definition def:onan-twisted (Tích vòng hoa xoắn) {lean="none: không có trong Mathlib"}
Cho $T$ và $K$ là các nhóm, $L \le K$ và $\varphi \colon L \to \operatorname{Aut}(T)$ là một đồng cấu. Cho $N$ là tập mọi hàm $f \colon K \to T$ với
$$
f(ab) = \varphi(b)^{-1}(f(a)) \qquad \text{với mọi } a \in K, \ b \in L .
$$ {#eq:onan-twisted-functions}
Đó là một nhóm với phép nhân các giá trị. Nhóm $K$ tác động lên $N$ bởi $(a \cdot f)(c) = f(a^{-1}c)$. Tích nửa trực tiếp $N \rtimes K$ là **tích vòng hoa xoắn** (twisted wreath product) của $T$ và $K$ đối với $\varphi$. Ta viết $T \wr_\varphi K$ cho nó. Nhóm $N$ là *nhóm cơ sở* của nó.
:::

Điều kiện @eq:onan-twisted-functions nhất quán, vì $\varphi(bb')^{-1} = \varphi(b')^{-1}\varphi(b)^{-1}$. Nếu $f \in N$ và $a \in K$, thì $a \cdot f$ nằm trong $N$, vì $f(a^{-1}cb) = \varphi(b)^{-1}(f(a^{-1}c))$.

Cho $r_1 = 1, r_2, \dots, r_k$ là các phần tử đại diện của các lớp kề $aL$ của $L$ trong $K$. Một hàm $f \in N$ được xác định bởi các giá trị $f(r_1), \dots, f(r_k)$, và các giá trị này có thể được chọn tự do. Vậy $N \cong T^k$ với $k = |K : L|$. Cho $T_i$ là nhóm gồm các $f \in N$ bằng $1$ bên ngoài lớp kề $r_iL$. Khi đó $N = T_1 \times \dots \times T_k$, và $a \in K$ biến $T_i$ thành $T_j$ nếu $ar_iL = r_jL$. Vậy $K$ hoán vị các nhân tử giống như nó hoán vị các lớp kề của $L$. Ánh xạ $f \mapsto f(1)$ là một đẳng cấu từ $T_1$ đến $T$. Với $b \in L$, ta có
$$
(b \cdot f)(1) = f(b^{-1}) = \varphi(b)(f(1)) ,
$$ {#eq:onan-twisted-value}
nên $L$ tác động lên $T_1$ bởi $\varphi$. @fig:onan-twisted cho thấy điều này.

::: figure fig:onan-twisted {fig=a15-onan-twisted width=0.85}
Một hàm $f$ trong nhóm cơ sở. Mỗi cột là một lớp kề $r_iL$, và điểm thấp nhất của nó là $r_i$. Giá trị tại $r_i$ là tự do, và nó xác định các giá trị khác trong cột nhờ $\varphi$. Một phần tử $a \in K$ hoán vị các cột. Một phần tử của $L$ biến cột thứ nhất thành chính nó và thay đổi giá trị tại $1$ bằng một tự đẳng cấu của $T$.
:::

Nếu $\varphi$ tầm thường, các hàm trong $N$ là hằng trên các lớp kề, và ta được tích vòng hoa thông thường. Trường hợp này không dẫn tới các nhóm nguyên thủy, xem @exr:onan-trivial-twist.

Nhóm $G = T \wr_\varphi K$ tác động lên các lớp kề của $K$. Vì $N$ là một phần bù của $K$, ta có thể đặt tên cho các điểm bằng các phần tử của $N$: phần tử $fa$ với $f \in N$ và $a \in K$ gửi $g \in N$ tới $f \, (a \cdot g)$. Vậy bậc là $|T|^k$, và $N$ tác động bằng các phép tịnh tiến trái.

## Khi nào nó nguyên thủy

::: theorem thm:onan-twisted (Tích vòng hoa xoắn nguyên thủy) {lean="none: không có trong Mathlib"}
Cho $T$ là một nhóm đơn hữu hạn không abel.

1. Cho $G = T \wr_\varphi K$ với $k = |K : L|$. Trong tác động của $G$ lên các lớp kề của $K$, nhóm cơ sở $N \cong T^k$ là chính quy. Tác động là trung thành khi và chỉ khi $\ker \varphi$ không chứa nhóm con chuẩn tắc nào của $K$ khác $1$.
2. Trong phần 1, giả sử $L$ là một nhóm con tối đại của $K$ và $\operatorname{Inn}(T) \le \varphi(L)$. Khi đó tác động là nguyên thủy khi và chỉ khi $\varphi$ không phải là thu hẹp của một đồng cấu $K \to \operatorname{Aut}(T)$.
3. Ngược lại, cho $G$ tác động bắc cầu lên $X$ với một nhóm con chuẩn tắc chính quy $N = T_1 \times \dots \times T_k$, trong đó mọi $T_i$ đẳng cấu với $T$ và $G$ hoán vị chúng một cách bắc cầu. Cho $x \in X$, $K = G_x$ và $L = N_K(T_1)$. Cho $\varphi \colon L \to \operatorname{Aut}(T_1)$ là tác động bằng phép liên hợp. Khi đó có một đẳng cấu từ $G$ đến $T_1 \wr_\varphi K$ biến $N$ thành nhóm cơ sở và là phép đồng nhất trên $K$. Với đẳng cấu này, tác động lên $X$ và tác động lên các lớp kề của $K$ tương đương với nhau.
:::

::: proof
1. Ta đã thấy rằng $N$ tác động bằng các phép tịnh tiến trái, nên nó chính quy. Hạt nhân $R$ của tác động nằm trong $K$, và nó giữ cố định mỗi $g \in N$. Vậy $R = C_K(N)$. Một phần tử $a \in R$ biến $T_1$ thành chính nó, nên $a \in L$, và theo @eq:onan-twisted-value, $a \in \ker \varphi$. Vậy $R$ là một nhóm con chuẩn tắc của $K$ nằm trong $\ker \varphi$. Ngược lại, cho $R_0 \trianglelefteq K$ với $R_0 \le \ker \varphi$. Với $a \in R_0$ và $c \in K$, ta có $a^{-1}c = c \cdot c^{-1}a^{-1}c$, và $c^{-1}a^{-1}c \in \ker \varphi$. Vậy $f(a^{-1}c) = f(c)$ với mọi $f \in N$, và $a$ tác động như phép đồng nhất.

2. Theo @lem:onan-maximal-invariant, ta tìm các nhóm con $K$-bất biến $J$ của $N$. Cho $J \ne 1$ là một nhóm con như thế, và cho $J(1) = \{f(1) : f \in J\}$. Theo @eq:onan-twisted-value, $\varphi(L)$ biến nhóm con $J(1)$ của $T$ thành chính nó. Vì $\varphi(L)$ chứa $\operatorname{Inn}(T)$, nhóm con này chuẩn tắc trong $T$. Nếu $J(1) = 1$, thì $f(a) = (a^{-1} \cdot f)(1) = 1$ với mọi $f \in J$ và $a \in K$, nên $J = 1$. Do đó $J(1) = T$. Vì $K$ hoán vị bắc cầu các nhân tử, $J$ là một tích trực tiếp con của $T_1, \dots, T_k$. Theo @lem:onan-scott, nó là một tích của các nhóm con chéo đầy đủ ứng với một phân hoạch của các nhân tử. Phân hoạch này là duy nhất, nên $K$ giữ nguyên nó. Vì $L$ tối đại, $K$ nguyên thủy trên $k$ nhân tử, trong đó $k \ge 2$. Vậy có hai trường hợp. Nếu mỗi khối là một nhân tử duy nhất, thì $J = N$. Nếu chỉ có một khối, thì $J$ là một nhóm con chéo đầy đủ. Ta chứng minh rằng trường hợp thứ hai này xảy ra khi và chỉ khi $\varphi$ mở rộng được lên $K$.

Cho $J$ là một nhóm con chéo đầy đủ $K$-bất biến. Khi đó $f \mapsto f(1)$ là một đẳng cấu $J \to T$. Vậy với $a \in K$, có một tự đẳng cấu $\psi(a)$ của $T$ với $\psi(a)(f(1)) = (a \cdot f)(1)$ cho mọi $f \in J$. Ánh xạ $\psi \colon K \to \operatorname{Aut}(T)$ là một đồng cấu, và $\psi(b) = \varphi(b)$ với $b \in L$ theo @eq:onan-twisted-value. Ngược lại, cho $\psi \colon K \to \operatorname{Aut}(T)$ là một đồng cấu mở rộng $\varphi$. Với $t \in T$, cho $f_t(a) = \psi(a)^{-1}(t)$. Khi đó $f_t(ab) = \varphi(b)^{-1}(f_t(a))$ với $b \in L$, nên $f_t \in N$. Hơn nữa,
$$
(c \cdot f_t)(a) = \psi(c^{-1}a)^{-1}(t) = \psi(a)^{-1}(\psi(c)(t)) = f_{\psi(c)(t)}(a) .
$$ {#eq:onan-invariant-diagonal}
Vậy nhóm gồm mọi $f_t$ là $K$-bất biến. Nó đẳng cấu với $T$, nên nó khác $1$, và nó khác $N$ vì $k \ge 2$.

3. Vì $N$ chính quy, $G = NK$ và $N \cap K = 1$. Cho $p_1 \colon N \to T_1$ là phép chiếu. Với $n \in N$, ta định nghĩa $f_n \colon K \to T_1$ bởi $f_n(a) = p_1(a^{-1}na)$. Một phần tử $b \in L$ biến $T_1$ thành chính nó và hoán vị các nhân tử khác, nên $p_1(b^{-1}mb) = b^{-1}p_1(m)b$ với $m \in N$. Với $m = a^{-1}na$, điều này cho $f_n(ab) = \varphi(b)^{-1}(f_n(a))$. Vậy $f_n$ nằm trong nhóm cơ sở $N'$ của $T_1 \wr_\varphi K$. Ánh xạ $n \mapsto f_n$ là một đồng cấu. Nếu $f_n = 1$, thì với mỗi $a \in K$, tọa độ của $n$ trong $aT_1a^{-1}$ là $1$. Vì $G = NK$ và $N$ chuẩn hóa mỗi nhân tử, $K$ hoán vị bắc cầu các nhân tử. Vậy $n = 1$. Theo định lý quỹ đạo-nhóm con ổn định, $|K : L| = k$, nên $|N'| = |T|^k = |N|$, và $n \mapsto f_n$ là một đẳng cấu $N \to N'$. Với $c \in K$, ta có
$$
f_{cnc^{-1}}(a) = p_1(a^{-1}cnc^{-1}a) = f_n(c^{-1}a) = (c \cdot f_n)(a) .
$$
Vậy ánh xạ $na \mapsto f_na$ từ $G = N \rtimes K$ đến $N' \rtimes K$ là một đẳng cấu. Nó biến nhóm con ổn định $K$ của $x$ thành $K$, và theo @prop:prim-cosets, các tác động tương đương với nhau.
:::

Trong phần 2, các điều kiện về $L$ và $\varphi(L)$ là giả thiết. Ta không khẳng định rằng mỗi tích vòng hoa xoắn nguyên thủy đều thỏa mãn điều kiện thứ nhất. Nếu $L$ không tối đại trong $K$, các phân hoạch với những khối lớn hơn có thể xuất hiện, và ta phải kiểm tra thêm nhiều nhóm con bất biến.

Phần 2 cũng không nói rằng $N$ là cả đế. Cho $K = T \wr S_k$ với $k \ge 2$, và cho $T_1$ là nhân tử thứ nhất của nhóm cơ sở của $K$. Cho $L = N_K(T_1)$, và cho $\varphi$ là tác động của $L$ lên $T_1$. Khi đó $T \wr_\varphi K$ nguyên thủy theo phần 2, nhưng người ta có thể chứng minh rằng đế của nó là $T^{2k}$.

::: definition def:onan-twisted-type (Kiểu tích vòng hoa xoắn) {lean="none: không có trong Mathlib"}
Một nhóm nguyên thủy thuộc *kiểu tích vòng hoa xoắn* nếu đế của nó là một nhóm chính quy $N \cong T^k$ với một nhóm đơn không abel $T$ và $k \ge 2$.
:::

Một nhóm như thế chỉ có một nhóm con chuẩn tắc tối tiểu. Nếu có hai nhóm, thì tích $N$ của chúng sẽ có cấp $|X|^2$ và sẽ không chính quy. Vậy $G$ hoán vị bắc cầu các nhân tử, và phần 3 cho thấy $G$ là một tích vòng hoa xoắn.

::: example ex:onan-twisted-a6 (Nhóm với $A_6$ và $A_5$)
Cho $T = A_5$, cho $K = A_6$, và cho $L \cong A_5$ là nhóm con ổn định của điểm $6$. Cho $\varphi(b) = c_b$ là phép liên hợp bởi $b \in L$ trên $T = L$. Ta kiểm tra các giả thiết. Nhóm $L$ tối đại trong $K$, vì $A_6$ nguyên thủy trên 6 điểm. Ta có $\varphi(L) = \operatorname{Inn}(T)$ và $\ker \varphi = 1$. Một đồng cấu $\psi \colon A_6 \to \operatorname{Aut}(A_5)$ có hạt nhân là $1$ hoặc $A_6$. Hạt nhân không phải là $1$, vì $\operatorname{Aut}(A_5)$ chỉ có 120 phần tử. Vậy $\psi$ tầm thường, và nó không mở rộng $\varphi$. Do đó $G = A_5 \wr_\varphi A_6$ là nguyên thủy. Tác động là trung thành theo phần 1.

Nhóm cơ sở $N$ có phải là cả đế không? Vì $K$ hoán vị bắc cầu các nhân tử, $N$ là một nhóm con chuẩn tắc tối tiểu. Nếu có một nhóm thứ hai như thế, thì $|G| \ge |N|^2 = 60^{12}$ theo @thm:prim-two-minimal. Nhưng $|G| = 60^6 \cdot 360$. Vậy $N$ là đế, và $G$ thuộc kiểu tích vòng hoa xoắn. Bậc và cấp của nó là
$$
60^6 = 46656000000 \qquad \text{và} \qquad 60^6 \cdot 360 = 16796160000000 .
$$ {#eq:onan-smallest-twisted}
Chương trình nhân trong nhóm này mà không dùng các điểm của nó. Phép kiểm thử `TestTwisted` kiểm tra các quy tắc của định nghĩa với các phần tử ngẫu nhiên.
:::

```go file=examples/A15/onan/twisted.go region=twisted
// Value returns f(c) for any c in K. It writes c = rb with b in L.
func (w *TwistedWreath) Value(f []int, c int) int {
    i := w.at[c]
    b := w.K.Mul(w.K.Inv(w.reps[i]), c)
    return w.phi[b].Inv()[f[i]]
}

// Act returns the function c -> f(a^{-1}c).
func (w *TwistedWreath) Act(a int, f []int) []int {
    out := make([]int, len(f))
    for i, r := range w.reps {
        out[i] = w.Value(f, w.K.Mul(w.K.Inv(a), r))
    }
    return out
}

// Mul returns the product (f, a)(g, b) = (f * a(g), ab).
func (w *TwistedWreath) Mul(x, y Elem) Elem {
    g := w.Act(x.A, y.F)
    for i := range g {
        g[i] = w.T.Mul(x.F[i], g[i])
    }
    return Elem{g, w.K.Mul(x.A, y.A)}
}
```

## Một đế chính quy cần sáu nhân tử

Ví dụ này có $k = 6$. Bây giờ ta chứng minh rằng không thể có ít nhân tử hơn, nếu ta được dùng [[schreier-conjecture|giả thuyết Schreier]]. Cùng lập luận đó trả lời câu hỏi của Mục 10.4 cho một nhân tử.

::: proposition prop:onan-inner (Đế chính quy) {lean="none: không có trong Mathlib"}
Giả sử giả thuyết Schreier đúng, tức là $\operatorname{Out}(T)$ giải được với mỗi nhóm đơn hữu hạn $T$. Cho $G \le \operatorname{Sym}(X)$ là nguyên thủy, và giả sử $N = \operatorname{Soc}(G) = T_1 \times \dots \times T_k$ không abel và chính quy. Cho $K = G_x$, $L = N_K(T_1)$, và cho $\varphi \colon L \to \operatorname{Aut}(T_1)$ là tác động bằng phép liên hợp. Khi đó $\operatorname{Inn}(T_1) \le \varphi(L)$ và $k \ge 6$.
:::

Nếu $\varphi(L)$ không chứa tự đẳng cấu trong nào ngoài $1$, thì giả thuyết làm cho $\varphi(L)$ giải được. Khi đó tác động nguyên tố cùng nhau tạo ra một nhóm con Sylow bất biến, điều mà một nhóm nguyên thủy không cho phép. Sau đó ta đếm xem một nhóm hoán vị phải lớn đến đâu để chứa $T$ trong nhóm con ổn định của một điểm.

::: proof
Như ta đã thấy sau @def:onan-twisted-type, một đế chính quy là một nhóm con chuẩn tắc tối tiểu của $G$, cả khi $k = 1$. Vậy $K$ hoán vị bắc cầu các nhân tử.

*Bước 1: $1$ và $T_1$ là các nhóm con $\varphi(L)$-bất biến duy nhất của $T_1$.* Cho $R$ là một nhóm con khác như thế. Với $a \in K$, nhóm $aRa^{-1}$ chỉ phụ thuộc vào lớp kề $aL$. Tích của $k$ nhóm này là một nhóm con $K$-bất biến của $N$, và nó khác $1$ và khác $N$. Điều này mâu thuẫn với phần 3 của @lem:onan-maximal-invariant.

*Bước 2: $\operatorname{Inn}(T_1) \le \varphi(L)$.* Cho $A = \varphi(L)$. Tập mọi $t \in T_1$ với $c_t \in A$ là một nhóm con $A$-bất biến, theo @eq:gfit-inner-conjugate. Vậy nó là $T_1$ hoặc $1$. Trong trường hợp thứ nhất, ta đã xong. Giả sử nó là $1$. Khi đó $A \cap \operatorname{Inn}(T_1) = 1$, nên $A$ đẳng cấu với một nhóm con của $\operatorname{Out}(T_1)$. Theo giả thuyết Schreier, $A$ giải được. Ta có $A \ne 1$, vì với $A = 1$, mỗi nhóm con của $T_1$ đều bất biến.

Cho $M$ là một nhóm con chuẩn tắc tối tiểu của $A$. Nó giải được, nên nó là một $r$-nhóm với một số nguyên tố $r$ (@thm:prim-minimal-normal, @lem:solv-simple). Nhóm $C = C_{T_1}(M)$ là $A$-bất biến, vì $M$ chuẩn tắc trong $A$. Nó không phải là $T_1$, vì $M \ne 1$. Vậy $C = 1$. Nhóm $M$ là một $r$-nhóm tác động lên tập $T_1$, và số điểm bất động của nó là $|C| = 1$. Theo @prop:act-fixed-points-mod-p, $|T_1| \equiv 1 \pmod r$. Vậy $r$ không chia hết $|T_1|$, và $M$ tác động nguyên tố cùng nhau lên $T_1$.

Cho $s$ là một ước nguyên tố của $|T_1|$. Theo phần 1 của @thm:schz-coprime-action, có một $s$-nhóm con Sylow $M$-bất biến $S$ của $T_1$, và $C$ hoán vị bắc cầu mọi nhóm con như thế. Vì $C = 1$, chỉ có một nhóm con như thế. Với $a \in A$, nhóm $a(S)$ là một $s$-nhóm con Sylow, và nó bất biến dưới $aMa^{-1} = M$. Vậy $a(S) = S$. Do đó $S$ là $A$-bất biến. Nó khác $1$, và nó khác $T_1$, vì một nhóm đơn không abel không phải là một $s$-nhóm. Điều này mâu thuẫn với Bước 1.

*Bước 3: nhóm $B$ gồm các phần tử của $K$ chuẩn hóa mọi $T_i$ là giải được.* Một phần tử $b \in B$ tác động lên mỗi $T_i$ bằng một tự đẳng cấu. Điều này cho một đồng cấu $B \to \operatorname{Out}(T_1) \times \dots \times \operatorname{Out}(T_k)$. Cho $b$ nằm trong hạt nhân của nó. Khi đó $b$ tác động lên $T_i$ như phép liên hợp bởi một $t_i \in T_i$ nào đó. Với $n = t_1 \cdots t_k$, phần tử $n^{-1}b$ giao hoán với mọi phần tử của $N$, và $C_G(N) = 1$ theo @prop:onan-embedding. Vậy $b = n \in N \cap K = 1$. Do đó $B$ đẳng cấu với một nhóm con của một tích các nhóm $\operatorname{Out}(T_i)$, và theo giả thuyết nó giải được.

*Bước 4: $k \ge 6$.* Theo Bước 2, một nhóm thương của $L$ có một nhóm con đẳng cấu với $T_1$, nên $L$ không giải được. Hơn nữa $B \le L$, và $L/B$ không giải được theo Bước 3 (@thm:solv-closure). Nhóm $L/B$ tác động trung thành lên các nhân tử $T_1, \dots, T_k$ và giữ cố định $T_1$. Vậy nó là một nhóm con của $S_{k-1}$. Theo @thm:solv-sn, các nhóm $S_m$ với $m \le 4$ giải được. Do đó $k - 1 \ge 5$.
:::

Vậy, nếu giả sử giả thuyết Schreier đúng, bậc của một nhóm nguyên thủy kiểu tích vòng hoa xoắn ít nhất là $60^6$, vì $60$ là cấp nhỏ nhất của một nhóm đơn không abel (@prop:syl-not-simple). Theo @ex:onan-twisted-a6, cận này đạt được. Trường hợp $k = 1$ cũng bị loại trừ: đế của một nhóm nguyên thủy kiểu hầu đơn không chính quy.

Giả thiết rằng $N$ là cả đế là cần thiết. Trong $A_5 \times A_5$ trên 60 điểm, mỗi nhân tử trong hai nhân tử là một nhóm con chuẩn tắc tối tiểu chính quy, và mỗi nhân tử chỉ là một nhóm đơn.

::: check chk:onan-twisted
1. Lấy $T = A_5$, $K = S_5$ và $L = A_5$ trong @def:onan-twisted, với $\varphi(b) = c_b$. Vì sao tác động lên $60^2$ điểm không nguyên thủy?
2. Cho $T$ và $L$ như trong @ex:onan-twisted-a6, nhưng $K = A_7$ và $L$ là nhóm con ổn định của hai điểm. $L$ có tối đại trong $K$ không?
3. Chứng minh của @prop:onan-inner dùng giả thiết $G$ nguyên thủy ở đâu?
:::

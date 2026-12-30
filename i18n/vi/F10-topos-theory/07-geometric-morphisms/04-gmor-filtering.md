---
title: "Các điều kiện lọc"
source: content/F10-topos-theory/07-geometric-morphisms/04-gmor-filtering.md
source_hash: "e56c3004"
translator: agent
reviewed_by: ""
---

Hàm tử phẳng đã được định nghĩa bằng một tính chất của tích tensor của nó. Mục này thay tính chất đó bằng ba điều kiện trên chính hàm tử. Với một hàm tử vào $\mathsf{Set}$, ba điều kiện nói rằng phạm trù các phần tử của nó là đối lọc. Trong một topos các bó, mỗi điều kiện chỉ đúng địa phương, sau một phủ. Như trong Mục 7.3, $\mathcal{C}$ là nhỏ và $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$.

## Họ toàn cấu đồng thời

Một họ ánh xạ $g_i \colon X_i \to Y$ là *toàn cấu đồng thời* nếu hai ánh xạ $Y \to Z$ trùng nhau sau mỗi $g_i$ thì bằng nhau. Điều này đúng khi và chỉ khi ánh xạ cảm sinh $\coprod_i X_i \to Y$ là một toàn cấu.

::: lemma lem:gmor-jointly-epic (Họ toàn cấu đồng thời của các bó) {lean="none: chương này không có liên kết với Lean"}
Một họ ánh xạ bó $g_i \colon X_i \to Y$, có chỉ số trong một tập, là toàn cấu đồng thời khi và chỉ khi điều sau đúng. Với mỗi $d$ và mỗi $y \in Y(d)$, có một sàng phủ $S$ trên $d$ sao cho với mỗi $k \colon d' \to d$ trong $S$, có một chỉ số $i$ và một $x \in X_i(d')$ với $g_i(x) = y \cdot k$.
:::

::: proof
Cho $Q(d) = \coprod_i X_i(d)$ là tổng của các tiền bó, và cho $g' \colon Q \to Y$ là ánh xạ cảm sinh. Tổng của các bó là $\mathbf{a} Q$ (@prop:shfs-limits-colimits), và ánh xạ cảm sinh là ánh xạ $g$ với $g \eta = g'$. Điều kiện của bổ đề nói rằng $g'$ là toàn ánh địa phương, vì khi một sàng nhỏ hơn phủ thì một sàng lớn hơn cũng phủ (@prop:gtop-saturation). Theo @thm:shfs-epi, $g$ là một toàn cấu khi và chỉ khi nó là toàn ánh địa phương. Nếu $g'$ là toàn ánh địa phương thì $g$ cũng vậy, vì $g'(q) = g(\eta q)$. Nếu $g$ là toàn ánh địa phương thì $g' = g \eta$ cũng vậy theo @lem:shfs-unit-local, vì $\eta$ là toàn ánh địa phương.
:::

## Ba điều kiện

::: definition def:gmor-filtering (Hàm tử lọc) {lean="none: chương này không có liên kết với Lean"}
Một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$ là một **hàm tử lọc** nếu ba họ sau là toàn cấu đồng thời.

1. (F1) Các ánh xạ $A(c) \to 1$, với mọi vật $c$.
2. (F2) Với các vật $c$ và $c'$, các ánh xạ $(A(u), A(u')) \colon A(e) \to A(c) \times A(c')$, với mọi cặp mũi tên $u \colon e \to c$ và $u' \colon e \to c'$.
3. (F3) Với các mũi tên song song $f, g \colon c \to c'$, các ánh xạ $A(h) \colon A(e) \to \operatorname{Eq}(A f, A g)$, với mọi mũi tên $h \colon e \to c$ có $f h = g h$. Ở đây $\operatorname{Eq}(A f, A g)$ là bộ cân bằng của $A(f)$ và $A(g)$.
:::

Trong (F3), $A(h)$ đi vào bộ cân bằng vì $A(f) A(h) = A(f h) = A(g h) = A(g) A(h)$. Các giới hạn của bó được tính tại từng giai đoạn, nên @lem:gmor-jointly-epic biến mỗi điều kiện thành một phát biểu về các phần tử.

1. (F1) Mỗi giai đoạn $d$ có một sàng phủ $S$ sao cho với mỗi $k \colon d' \to d$ trong $S$, có một tập $A(c)(d')$ khác rỗng.
2. (F2) Với $a \in A(c)(d)$ và $a' \in A(c')(d)$, có một sàng phủ $S$ trên $d$ sao cho với mỗi $k \colon d' \to d$ trong $S$, có $u \colon e \to c$, $u' \colon e \to c'$ và $b \in A(e)(d')$ với $A(u) b = a \cdot k$ và $A(u') b = a' \cdot k$.
3. (F3) Với $f, g \colon c \to c'$ và $a \in A(c)(d)$ có $A(f) a = A(g) a$, có một sàng phủ $S$ trên $d$ sao cho với mỗi $k \colon d' \to d$ trong $S$, có $h \colon e \to c$ với $f h = g h$ và có $b \in A(e)(d')$ với $A(h) b = a \cdot k$.

Với $\mathcal{E} = \mathsf{Set} = \mathsf{Sh}(1, J)$, chỉ có sàng cực đại là sàng phủ, và $k$ là mũi tên đồng nhất. Khi đó (F1) nói rằng $\operatorname{el}(A)$ khác rỗng, (F2) cho một cặp mũi tên chung nguồn trong $\operatorname{el}(A)$ đi từ $(e, b)$ đến hai vật cho trước, và (F3) cân bằng hai mũi tên song song của $\operatorname{el}(A)$. Vậy $A \colon \mathcal{C} \to \mathsf{Set}$ là hàm tử lọc khi và chỉ khi $\operatorname{el}(A)$ là đối lọc. @fig:gmor-filtering vẽ ba điều kiện và một phép thử trên $\mathbb{G}$. Hàm `Filtering` của `examples/F10/points` thử ba điều kiện cho một hàm tử vào các tập hữu hạn.

```go file=examples/F10/points/points.go region=filtering
// Filtering returns nil when the category of elements of A is cofiltered:
// (F1) some A(c) is not empty; (F2) two elements a of A(c) and a2 of A(c2)
// come from one element b of A(e) along arrows u: e -> c and u2: e -> c2;
// (F3) when f, g: c -> d are parallel and A(f)a = A(g)a, there are h: e -> c
// with fh = gh and b in A(e) with A(h)b = a. These are the conditions of
// Section 7.4 for the topos of sets.
func (C *Cat) Filtering(A Functor) error {
    nonempty := false
    for _, s := range A.Size {
        nonempty = nonempty || s > 0
    }
    if !nonempty {
        return errors.New("points: (F1) fails, all values are empty")
    }
    m := C.Arrows()
    for c := 0; c < C.Objects; c++ {
        for c2 := 0; c2 < C.Objects; c2++ {
            for a := 0; a < A.Size[c]; a++ {
                for a2 := 0; a2 < A.Size[c2]; a2++ {
                    if !C.cone(A, c, a, c2, a2) {
                        return fmt.Errorf("points: (F2) fails at %d in A(%d) and %d in A(%d)", a, c, a2, c2)
                    }
                }
            }
        }
    }
    for f := 0; f < m; f++ {
        for g := 0; g < m; g++ {
            if f == g || C.Dom[f] != C.Dom[g] || C.Cod[f] != C.Cod[g] {
                continue
            }
            for a := 0; a < A.Size[C.Dom[f]]; a++ {
                if A.Map[f][a] == A.Map[g][a] && !C.fork(A, f, g, a) {
                    return fmt.Errorf("points: (F3) fails at arrows %d, %d and element %d", f, g, a)
                }
            }
        }
    }
    return nil
}
```

::: figure fig:gmor-filtering {fig=f10-gmor-filtering width=0.9}
Ba điều kiện lọc, vẽ thành hình trong phạm trù các phần tử. (F1): có một phần tử. (F2): hai phần tử đến từ một phần tử $b$. (F3): hai mũi tên song song trùng nhau trên $a$ trở thành bằng nhau sau một mũi tên $h$ đi đến $a$. Bên dưới là phép thử trên $\mathbb{G}$: hàm tử $\mathbb{G}(V, -)$ thỏa mãn cả ba điều kiện, và hàm tử hằng $1$ không thỏa mãn (F3) tại cặp $s, t$. Chương trình chạy ba phép thử trên cả hai hàm tử.
:::

## Quan hệ trong tích tensor

Để chứng minh chiều ngược lại, ta cần biết khi nào hai phần tử của $P \otimes_{\mathcal{C}} A = \mathbf{a} T(P)$ bằng nhau, với $T$ như trong @eq:gmor-tensor-stage. Viết $\eta \colon T(P) \to \mathbf{a} T(P)$, và viết $[x, a]$ cho phần tử của $T(P)(d)$ cho bởi $x \in P(c)$ và $a \in A(c)(d)$. Phép hạn chế theo $k \colon d' \to d$ cho $[x, a] \cdot k = [x, a \cdot k]$.

::: lemma lem:gmor-local-relation (Đẳng thức trong tích tensor) {lean="none: chương này không có liên kết với Lean"}
Cho $A$ là hàm tử lọc, và cho $x \in P(c)$, $a \in A(c)(d)$, $x' \in P(c')$ và $a' \in A(c')(d)$. Viết $(x, a) \approx (x', a')$ nếu có một sàng phủ $S$ trên $d$ sao cho mỗi $k \colon d' \to d$ trong $S$ có một *nhân chứng*: các mũi tên $u \colon e \to c$, $u' \colon e \to c'$ và một phần tử $b \in A(e)(d')$ với
$$ x \cdot u = x' \cdot u' , \qquad A(u) b = a \cdot k , \qquad A(u') b = a' \cdot k . $$
Khi đó $\eta [x, a] = \eta [x', a']$ khi và chỉ khi $(x, a) \approx (x', a')$.
:::

::: proof
Một nhân chứng $(u, u', b)$ cho $k$ cho nhân chứng $(u, u', b \cdot n)$ cho $k n$. Vậy ta có thể thay $S$ bằng một sàng phủ bất kỳ sinh bởi các mũi tên có nhân chứng (@prop:gtop-saturation).

*Quan hệ có tính địa phương.* Giả sử $(x, a \cdot k) \approx (x', a' \cdot k)$ nhờ một sàng $S_k$, với mỗi $k$ trong một sàng phủ $S$. Một nhân chứng cho $l \in S_k$ là một nhân chứng cho $k l$. Các mũi tên $k l$ sinh ra một sàng phủ. Vậy $(x, a) \approx (x', a')$.

*Nó là một quan hệ tương đương chứa @eq:gmor-tensor-relation.* Để có tính phản xạ, lấy $u = u' = 1_c$ và $b = a \cdot k$. Với cặp $(x, A(f) a)$ và $(x \cdot f, a)$, với $f \colon c'' \to c$ và $a \in A(c'')(d)$, lấy $u = f$, $u' = 1$ và $b = a \cdot k$; khi đó $A(f)(a \cdot k) = (A(f) a) \cdot k$ vì $A(f)$ là một ánh xạ bó. Tính đối xứng có được bằng cách đổi chỗ $u$ và $u'$. Để có tính bắc cầu, giả sử $(x, a) \approx (x', a')$ với các nhân chứng $(u, u', b)$ và $(x', a') \approx (x'', a'')$ với các nhân chứng $(v, v', b')$, với $k$ trong một sàng phủ chung. Áp dụng (F2) cho $b$ và $b'$: sau một phủ của $d'$ bằng các mũi tên $l$, có $w \colon e'' \to e$, $w' \colon e'' \to e'$ và $\beta$ với $A(w) \beta = b \cdot l$ và $A(w') \beta = b' \cdot l$. Khi đó
$$ A(u' w) \beta = a' \cdot k l = A(v w') \beta . $$
Áp dụng (F3) cho cặp $u' w, v w'$ và cho $\beta$: sau một phủ bằng các mũi tên $m$, có $h$ với $u' w h = v w' h$ và có $\gamma$ với $A(h) \gamma = \beta \cdot m$. Đặt $U = u w h$ và $U'' = v' w' h$. Khi đó
$$ x \cdot U = x' \cdot u' w h = x' \cdot v w' h = x'' \cdot U'' , $$
và $A(U) \gamma = a \cdot k l m$, $A(U'') \gamma = a'' \cdot k l m$. Các mũi tên $k l m$ sinh ra một sàng phủ, nên $(x, a) \approx (x'', a'')$.

*Hai chiều.* Theo @lem:shfs-unit-local, $\eta$ là đơn ánh địa phương. Vì $\mathbf{a} T(P)$ là một bó, $\eta z = \eta z'$ khi và chỉ khi $z \cdot k = z' \cdot k$ với mọi $k$ trong một sàng phủ. Nếu $(x, a) \approx (x', a')$ thì với mỗi $k \in S$,
$$ [x, a \cdot k] = [x, A(u) b] = [x \cdot u, b] = [x' \cdot u', b] = [x', a' \cdot k] . $$
Ngược lại, giả sử $[x, a \cdot k] = [x', a' \cdot k]$ trong $T(P)(d')$ với mỗi $k$ trong một sàng phủ. Đẳng thức này đến từ một xích hữu hạn các trường hợp của @eq:gmor-tensor-relation tại giai đoạn $d'$. Quan hệ $\approx$ tại $d'$ chứa các trường hợp đó và có tính bắc cầu, nên $(x, a \cdot k) \approx (x', a' \cdot k)$. Vì $\approx$ có tính địa phương, $(x, a) \approx (x', a')$.
:::

Mỗi phần tử của $\mathbf{a} T(P)(d)$ có dạng $\eta [x, a]$ một cách địa phương, vì $\eta$ là toàn ánh địa phương. Vậy một ánh xạ bó $\varphi \colon \mathbf{a} T(P) \to Y$ là một đơn cấu ngay khi từ $\varphi \eta [x, a] = \varphi \eta [x', a']$ suy ra $(x, a) \approx (x', a')$. Thật vậy, hai phần tử có cùng ảnh, sau một phủ chung, có dạng $\eta [x, a]$ và $\eta [x', a']$, và các phần tử này bằng nhau; một bó là tách. Khi đó, theo @thm:shfs-epi, $\varphi$ là một đơn cấu.

## Định lý

::: theorem thm:gmor-filtering (Phẳng nghĩa là lọc) {lean="none: chương này không có liên kết với Lean"}
Một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$ là phẳng khi và chỉ khi nó là hàm tử lọc. Nói riêng, $A \colon \mathcal{C} \to \mathsf{Set}$ là phẳng khi và chỉ khi $\operatorname{el}(A)$ là đối lọc.
:::

::: proof
*Từ phẳng suy ra lọc.* Hàm tử $L = - \otimes_{\mathcal{C}} A$ bảo toàn các giới hạn hữu hạn, và vì là một liên hợp trái, nó bảo toàn các tổng và các toàn cấu. Vậy nó bảo toàn các họ toàn cấu đồng thời. Ta dùng ba họ toàn cấu đồng thời của các tiền bó và đẳng cấu $L \mathsf{y} \cong A$ của @thm:kan-yoneda-extension. Qua đẳng cấu này, $L(\hat{h})$ là $A(h)$ với mỗi mũi tên $h$, vì $\hat{h} = \mathsf{y}(h)$.

1. Các ánh xạ $\mathsf{y}(c) \to 1$: phần tử của $1(c)$ đến từ $1_c$. Áp dụng $L$, với $L 1 = 1$, ta được (F1).
2. Các ánh xạ $(\hat{u}, \hat{u}') \colon \mathsf{y}(e) \to \mathsf{y}(c) \times \mathsf{y}(c')$ với mọi cặp mũi tên chung nguồn $(u, u')$: phần tử $(u, u')$ đến từ $1_e$. Vì $L$ bảo toàn tích, ta được (F2).
3. Với $f, g \colon c \to c'$, bộ cân bằng $Q$ của $\mathsf{y}(f)$ và $\mathsf{y}(g)$ có $Q(e) = \{ h \colon f h = g h \}$. Các ánh xạ $\hat{h} \colon \mathsf{y}(e) \to Q$ là toàn cấu đồng thời, vì $h = \hat{h}(1_e)$. Vì $L$ bảo toàn bộ cân bằng, ta được (F3).

*Từ lọc suy ra phẳng.* Theo @thm:lim-products-equalizers, chỉ cần $L$ bảo toàn vật cuối, các tích hai thừa số và các bộ cân bằng. Trong mỗi trường hợp, ta chỉ ra rằng ánh xạ so sánh là một đơn cấu và là một toàn cấu; khi đó nó là một đẳng cấu (@cor:shfs-balanced). Để có đơn cấu, ta dùng tiêu chuẩn sau @lem:gmor-local-relation. Để có toàn cấu, ta chỉ ra rằng ánh xạ là toàn ánh địa phương (@thm:shfs-epi).

*Vật cuối.* Cho $\ast$ là phần tử của $1(c)$. Theo (F1), sau một phủ, phần tử của $1(d)$ là ảnh của một $\eta [\ast, a]$ nào đó. Vậy $L 1 \to 1$ là một toàn cấu. Với $a \in A(c)(d)$ và $a' \in A(c')(d)$, sau một phủ, (F2) cho các nhân chứng $(u, u', b)$, và $\ast \cdot u = \ast \cdot u'$. Vậy $(\ast, a) \approx (\ast, a')$, và $L 1 \to 1$ là một đơn cấu.

*Tích hai thừa số.* Ánh xạ $\varphi \colon L(P \times Q) \to L P \times L Q$ gửi $\eta [(x, y), a]$ đến $(\eta [x, a], \eta [y, a])$. Để có toàn cấu, lấy một phần tử của $L P \times L Q$ tại $d$. Sau một phủ, nó là $(\eta [x, a], \eta [y, a'])$ với $a \in A(c)(d)$ và $a' \in A(c')(d)$. Theo (F2), sau một phủ nữa, $a = A(u) b$ và $a' = A(u') b$. Khi đó phần tử ấy là $(\eta [x \cdot u, b], \eta [y \cdot u', b]) = \varphi \eta [(x \cdot u, y \cdot u'), b]$.

Để có đơn cấu, cho $\varphi \eta [(x, y), a] = \varphi \eta [(x', y'), a']$. Theo @lem:gmor-local-relation, sau một phủ chung, $(x, a) \approx (x', a')$ với các nhân chứng $(u, u', b)$ và $(y, a) \approx (y', a')$ với các nhân chứng $(v, v', b')$. Theo (F2), sau một phủ, có $w$, $w'$ và $\beta$ với $A(w) \beta = b$ và $A(w') \beta = b'$. Khi đó $A(u w) \beta = a = A(v w') \beta$, và (F3) cho $h$ và $\gamma$ với $u w h = v w' h$ và $A(h) \gamma = \beta$. Cũng vậy, $A(u' w h) \gamma = a' = A(v' w' h) \gamma$, và (F3) cho $h'$ và $\delta$ với $u' w h h' = v' w' h h'$ và $A(h') \delta = \gamma$. Ở đây mỗi phương trình có chứa một phần tử đều đúng sau khi hạn chế theo các mũi tên của các phủ. Đặt $g = w h h'$ và $g' = w' h h'$. Khi đó $u g = v g'$ và $u' g = v' g'$, nên
$$ x \cdot u g = x' \cdot u' g , \qquad y \cdot u g = y \cdot v g' = y' \cdot v' g' = y' \cdot u' g . $$
Vậy $(u g, u' g, \delta)$ là một nhân chứng cho $((x, y), a) \approx ((x', y'), a')$.

*Bộ cân bằng.* Cho $\alpha, \beta \colon P \to Q$ có bộ cân bằng $E \subseteq P$, và cho $\operatorname{Eq} \subseteq L P$ là bộ cân bằng của $L \alpha$ và $L \beta$. Ánh xạ $L E \to L P$ là một đơn cấu: nếu $x, x' \in E$ và $(x, a) \approx (x', a')$ trong $P$, thì các nhân chứng thỏa mãn $x \cdot u = x' \cdot u'$ với cả hai vế nằm trong tiền bó con $E$, nên chúng là các nhân chứng trong $E$. Do đó $\psi \colon L E \to \operatorname{Eq}$ là một đơn cấu. Để có toàn cấu, cho $z \in \operatorname{Eq}(d)$. Sau một phủ, $z = \eta [x, a]$, và $\eta [\alpha x, a] = \eta [\beta x, a]$. Theo @lem:gmor-local-relation, sau một phủ, có các nhân chứng $(u, u', b)$ với $(\alpha x) \cdot u = (\beta x) \cdot u'$ và $A(u) b = A(u') b = a$. Theo (F3) cho cặp $u, u'$, sau một phủ nữa, có $h$ với $u h = u' h$ và có $\gamma$ với $A(h) \gamma = b$. Khi đó $\alpha(x \cdot u h) = (\alpha x) \cdot u h = (\beta x) \cdot u' h = \beta(x \cdot u' h) = \beta(x \cdot u h)$, nên $x \cdot u h \in E$. Và $z$ hạn chế thành $\eta [x, A(u h) \gamma] = \eta [x \cdot u h, \gamma] = \psi \eta [x \cdot u h, \gamma]$.

Trường hợp $\mathsf{Set}$ suy ra từ nhận xét sau @def:gmor-filtering.
:::

::: check chk:gmor-filtering
Trên $\mathbb{G}$, @fig:gmor-filtering chỉ ra rằng hàm tử hằng $1$ không thỏa mãn (F3) tại cặp $s, t$. Giải thích vì sao $1$ thỏa mãn (F1) và (F2), và vì sao (F3) không được thỏa mãn tại đó. Sau đó kiểm tra cả ba điều kiện cho $\mathbb{G}(E, -)$, hàm tử rỗng tại $V$.
:::

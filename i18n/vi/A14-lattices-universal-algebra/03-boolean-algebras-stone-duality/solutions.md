---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/solutions.md
source_hash: "bcb985bd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stn-opening

1. Không. Tập các số nguyên tố là vô hạn, và phần bù của nó chứa mọi số chẵn lớn hơn $2$, nên phần bù cũng vô hạn.
2. Có. Một cận trên của $Z$ chứa mỗi $\{n\}$, nên nó là $\mathbb{N}$. Vậy $\mathbb{N}$ là cận trên duy nhất, và nó là cận trên nhỏ nhất.
:::

::: answer chk:stn-recall

1. Mỗi siêu lọc $U$ chứa $\{1\} \cup \{2\} \cup \{3\}$. Theo @prop:stn-prime-ultrafilter, nó là lọc nguyên tố, nên nó chứa ít nhất một tập $\{i\}$. Khi đó $\mathord{\uparrow} \{i\} \subseteq U$, và $\mathord{\uparrow} \{i\}$ là một siêu lọc, nên $U = \mathord{\uparrow} \{i\}$. Vậy các siêu lọc là $\mathord{\uparrow} \{1\}$, $\mathord{\uparrow} \{2\}$ và $\mathord{\uparrow} \{3\}$.
2. Đó là $U = f^{-1}(1)$. Trong vành đó $a \wedge b = ab$ và $a' = 1 + a$. Vậy $U$ chứa $1$, vì $f(1) = 1$, và không chứa $0$. Nó đóng đối với phép giao, vì $f(ab) = f(a) f(b)$. Cho $a \in U$ và $a \le b$. Khi đó $ab = a$, nên $f(a) f(b) = f(ab) = f(a) = 1$. Trong $\mathbb{Z}/2$ một tích bằng $1$ chỉ khi cả hai thừa số bằng $1$, nên $f(b) = 1$. Vì $f(a') = 1 + f(a)$, chỉ có đúng một trong hai phần tử $a$ và $a'$ nằm trong $U$. Vậy $U$ là một siêu lọc theo @prop:stn-prime-ultrafilter.
:::

::: answer chk:stn-boolean-spaces

1. Có. Không gian $X$ đóng và bị chặn trong $\mathbb{R}$, nên nó compact, và nó là không gian Hausdorff. Mỗi điểm $1/n$ là cô lập, và $\{1/n\}$ đóng, nên nó vừa mở vừa đóng. Các tập $\{0\} \cup \{1/k : k \ge m\}$ là đóng, và phần bù của chúng là các tập hữu hạn gồm các điểm cô lập. Vậy chúng vừa mở vừa đóng, và chúng lập thành một cơ sở tại $0$.
2. Cho $X$ hữu hạn và Hausdorff, và cho $x \in X$. Với mỗi $y \ne x$, chọn một tập mở $U_y$ chứa $x$ và không chứa $y$. Giao của hữu hạn tập này là mở, và nó là $\{x\}$. Vậy mỗi điểm là một tập mở.
:::

::: answer chk:stn-stone-space

1. Đó là các siêu lọc không chính. Điểm $\mathord{\uparrow} \{n\}$ không chứa tập đối hữu hạn $\mathbb{N} \setminus \{n\}$. Bây giờ cho $U$ không chính. Nếu một tập hữu hạn $F$ nằm trong $U$, thì $U$ chứa $\{n\}$ với ít nhất một $n \in F$, vì $U$ là lọc nguyên tố. Khi đó $U = \mathord{\uparrow} \{n\}$, điều này sai. Vậy với $a$ đối hữu hạn, $a' \notin U$ và $a \in U$.
2. Mỗi $\widehat{a}$ với $a \in U$ là mở và chứa $U$. Cho $W$ là một lân cận của $U$. Nó chứa một tập mở chứa $U$, và tập này là một hợp của các tập cơ sở. Vậy $U \in \widehat{a} \subseteq W$ với ít nhất một $a$, và khi đó $a \in U$.
:::

::: answer chk:stn-recover

1. $\operatorname{Clop} X = \{\varnothing, \{p\}, \{q\}, X\}$, $\varepsilon(p) = \{\{p\}, X\}$ và $\varepsilon(q) = \{\{q\}, X\}$.
2. Đó là tập các tập vừa mở vừa đóng chứa $\infty$. Đó là các tập $\mathbb{N}^* \setminus K$ với $K \subseteq \mathbb{N}$ hữu hạn. Thật vậy, phần bù $K$ của một tập như thế là vừa mở vừa đóng và nằm trong $\mathbb{N}$. Nó compact (@thm:tcpt-closed-subset), và các tập mở $\{n\}$ phủ nó, nên nó hữu hạn.
:::

::: answer chk:stn-maps

1. Đại số $\{0, 1\}$ chỉ có đúng một siêu lọc, đó là $\{1\}$. Vậy $h^*$ biến mỗi điểm của $S(B)$ thành điểm duy nhất này. Nếu $B$ có một phần tử, thì $S(B)$ rỗng và $h^*$ là ánh xạ rỗng.
2. Lọc $\{1\}$ cho $\widehat{1} = S(A)$. Lọc $A$ cho một tập nằm trong $\widehat{0} = \varnothing$, nên nó cho $\varnothing$.
:::

::: answer chk:stn-examples

1. Nó có $2^{2^3} = 256$ phần tử. Nó là $\operatorname{Clop} 2^3 = \mathcal{P}(2^3)$, nên các nguyên tử của nó là $8$ tập một điểm.
2. Không. Mỗi $\{n\}$ là một nguyên tử của $\operatorname{FC}(\mathbb{N})$.
:::

::: answer chk:stn-complete

1. Tất cả. Trong một không gian rời rạc, mỗi tập $O$ vừa mở vừa đóng, nên phần trong của bao đóng của nó là $O$.
2. $(0, 1)^\perp = (-\infty, 0) \cup (1, \infty)$. Tiếp theo, $((0, 1) \cup (1, 2))^\perp = (-\infty, 0) \cup (2, \infty)$, nên $((0, 1) \cup (1, 2))^{\perp\perp} = (0, 2)$.
:::

::: answer chk:stn-next

1. @thm:stn-recover: mỗi không gian Boole $X$ đồng phôi với $S(\operatorname{Clop} X)$.
2. Theo @thm:stn-stone-space và @exr:stn-finite, một đại số có $n$ nguyên tử thì có $2^n$ phần tử. Vậy đại số có $3$ nguyên tử, và không gian Stone của nó là không gian rời rạc có $3$ điểm.
:::

## Bài tập

::: solution exr:stn-atoms
Theo @thm:stn-stone-space, $b \ne 0$ cho $\widehat{b} \ne \varnothing$, và $\widehat{b} = \widehat{p}$ cho $b = p$. Cho $p$ là một nguyên tử. Khi đó $\mathord{\uparrow} p$ là một siêu lọc (@sec:stn-recall). Nếu $p \in U$, thì $\mathord{\uparrow} p \subseteq U$, nên $U = \mathord{\uparrow} p$. Vậy $\widehat{p} = \{\mathord{\uparrow} p\}$.

Ngược lại, cho $\widehat{p}$ có đúng một điểm. Khi đó $p \ne 0$. Nếu $0 < b \le p$, thì $\varnothing \ne \widehat{b} \subseteq \widehat{p}$, nên $\widehat{b} = \widehat{p}$ và $b = p$. Vậy $p$ là một nguyên tử.

Một điểm $U$ là cô lập khi $\{U\}$ là mở. Khi đó $\{U\}$ là một hợp của các tập cơ sở, nên $\{U\} = \widehat{p}$ với ít nhất một $p$. Phần tử $p$ này là một nguyên tử, và $U = \mathord{\uparrow} p$. Ngược lại, $\{\mathord{\uparrow} p\} = \widehat{p}$ là mở với mỗi nguyên tử $p$.
:::

::: solution exr:stn-finite
Cho $U$ là một siêu lọc, và cho $m$ là giao của tất cả các phần tử của nó (chúng chỉ có hữu hạn). Khi đó $m \in U$, nên $m \ne 0$. Vì $A$ hữu hạn, có một nguyên tử $p$ thỏa mãn $p \le m$. Nếu $p' \in U$, thì $p \le m \le p'$, nên $p = 0$, điều này sai. Vậy $p \in U$, và $U = \mathord{\uparrow} p$.

Vậy mỗi điểm của $S(A)$ là $\mathord{\uparrow} p$ với một nguyên tử $p$, và nó là cô lập theo @exr:stn-atoms. Nếu $p \in \mathord{\uparrow} q$ với các nguyên tử $p$ và $q$, thì $q \le p$ và $q = p$. Vậy các nguyên tử khác nhau cho các điểm khác nhau, và $S(A)$ là không gian rời rạc có $n$ điểm.
:::

::: solution exr:stn-empty
Trong đại số một phần tử, $0 = 1$, nên mỗi lọc chứa $0$. Vậy không có lọc thực sự và không có siêu lọc, và không gian Stone là rỗng. Tập con duy nhất của $\varnothing$ là $\varnothing$, và nó vừa mở vừa đóng, nên $\operatorname{Clop} \varnothing = \{\varnothing\}$ có một phần tử. Với $X = \varnothing$, ánh xạ $\varepsilon$ là ánh xạ rỗng từ $\varnothing$ lên $S(\operatorname{Clop} \varnothing) = \varnothing$, và đó là một phép đồng phôi. Tập vừa mở vừa đóng duy nhất $K = \varnothing$ thỏa mãn $\varepsilon(K) = \varnothing = \widehat{K}$.
:::

::: solution exr:stn-cofinite-map
Hợp của hai tập của $\operatorname{FC}(\mathbb{N})$ là đối hữu hạn khi và chỉ khi một trong hai tập là đối hữu hạn. Giao của chúng là đối hữu hạn khi và chỉ khi cả hai tập đều đối hữu hạn, và $a$ là đối hữu hạn khi và chỉ khi $\mathbb{N} \setminus a$ không đối hữu hạn. Ngoài ra $h(\varnothing) = 0$ và $h(\mathbb{N}) = 1$. Vậy $h$ là một đồng cấu.

Đại số $\{0, 1\}$ có siêu lọc duy nhất $\{1\}$, và $h^*(\{1\}) = h^{-1}(1)$ là tập các tập đối hữu hạn. Đây là điểm $U_\infty$ của @ex:stn-finite-cofinite. Tập đóng ứng với lọc $U_\infty$ là tập các siêu lọc chứa $U_\infty$, tức là $\{U_\infty\}$. Đúng như phần (4) nói, nó là ảnh của $h^*$. Ánh xạ $h$ là toàn ánh và không đơn ánh, còn $h^*$ là đơn ánh và không toàn ánh.
:::

::: solution exr:stn-metrizable
Các tập vừa mở vừa đóng lập thành một cơ sở của $X$, nên $X$ thỏa tiên đề đếm được thứ hai. Nó compact và Hausdorff, nên nó chuẩn tắc theo @thm:sax-compact-normal. Các điểm là tập đóng, nên $X$ chính quy. Theo @thm:metz-urysohn, nó khả mêtric.

Ngược lại, cho $X$ là một không gian Boole khả mêtric. Nó compact, nên nó là một không gian Lindelöf, và nó thỏa tiên đề đếm được thứ hai theo @prop:metz-necessary. Cho $\mathcal{B}$ là một cơ sở đếm được. Một tập vừa mở vừa đóng là một hợp của các thành viên của $\mathcal{B}$, và nó compact, nên nó là một hợp hữu hạn của các thành viên đó. Tập các tập con hữu hạn của $\mathcal{B}$ là đếm được, nên $\operatorname{Clop} X$ đếm được.
:::

::: solution exr:stn-cylinders
Một tập vừa mở vừa đóng $K \subseteq 2^{\mathbb{N}}$ là mở và compact, nên nó là một hợp hữu hạn của các trụ $[s_1], \dots, [s_m]$. Miền xác định của mỗi $s_i$ là một tập hữu hạn $H_i$. Chọn $n$ với $H_i \subseteq \{0, \dots, n - 1\}$ với mọi $i$. Khi đó $[s_i]$ là hợp của các trụ $[t]$ với các từ $t$ có độ dài $n$ trùng với $s_i$ trên $H_i$. Vậy $K$ là một hợp của các trụ của các từ có độ dài $n$.

Với một từ $t = t_0 \dots t_{n-1}$, đặt $c_t = \sum_{k < n} 2 t_k 3^{-(k+1)}$ và $I_t = [c_t, c_t + 3^{-n}]$. Bằng quy nạp theo $n$, các đoạn $I_t$ là $2^n$ đoạn của $C_n$. Thật vậy, $I_{t0}$ và $I_{t1}$ là một phần ba bên trái và một phần ba bên phải của $I_t$. Cho $x \in 2^{\mathbb{N}}$, và cho $u$ là từ gồm $n$ giá trị đầu tiên của nó. Khi đó
$$ h(x) = c_u + \sum_{k \ge n} 2 x_k 3^{-(k+1)} , $$
và tổng cuối nằm trong $[0, 3^{-n}]$. Vậy $h(x) \in I_u$. Các đoạn của $C_n$ rời nhau, nên $h(x) \in I_t$ khi và chỉ khi $u = t$, tức là khi $x \in [t]$. Vì $h$ biến $2^{\mathbb{N}}$ lên $C$, ta được $h([t]) = C \cap I_t$, một mảnh mức $n$.
:::

::: solution exr:stn-subalgebras
(1) Cho $\iota \colon D \to A$ là ánh xạ bao hàm. Khi đó $\iota^*(U) = U \cap D$, nên $U \sim V$ khi và chỉ khi $\iota^*(U) = \iota^*(V)$. Theo @thm:stn-maps, $\iota^*$ liên tục, và nó là toàn ánh vì $\iota$ là đơn ánh. Quan hệ $\sim$ là nghịch ảnh của đường chéo của $S(D) \times S(D)$ qua $\iota^* \times \iota^*$. Đường chéo là đóng, vì $S(D)$ là không gian Hausdorff. Vậy $\sim$ là đóng. Ánh xạ $\iota^*$ cho một song ánh từ $S(A) / {\sim}$ lên $S(D)$, và song ánh này liên tục theo định nghĩa của tôpô thương. Miền xác định của nó compact, vì miền này là ảnh của $S(A)$ qua ánh xạ thương. Theo @thm:tcpt-homeomorphism, nó là một phép đồng phôi.

(2) Cho $q \colon X \to X / E$ là ánh xạ thương, và cho $D$ là tập các tập vừa mở vừa đóng mà mỗi tập là một hợp của các lớp. Hợp, giao và phần bù của các tập như thế lại là hợp của các lớp, nên $D$ là một đại số con của $\operatorname{Clop} X$. Với $L$ vừa mở vừa đóng trong $X / E$, tập $q^{-1}(L)$ nằm trong $D$. Ngược lại, cho $K \in D$. Khi đó $q^{-1}(q(K)) = K$ là mở, và $q^{-1}(q(X \setminus K)) = X \setminus K$ là mở. Vậy $q(K)$ vừa mở vừa đóng. Do đó $D$ gồm các tập $q^{-1}(L)$ với $L \in \operatorname{Clop}(X / E)$.

Theo @thm:stn-recover, ta có thể thay $S(\operatorname{Clop} X)$ bằng $X$ và $U$ bằng $\varepsilon(x)$. Khi đó $\varepsilon(x) \sim \varepsilon(y)$ nghĩa là $x$ và $y$ nằm trong cùng các thành viên của $D$. Điều này nghĩa là $q(x)$ và $q(y)$ nằm trong cùng các tập vừa mở vừa đóng của $X / E$. Hai điểm khác nhau bất kỳ của một không gian Boole được tách bởi một tập vừa mở vừa đóng. Vậy điều này nghĩa là $q(x) = q(y)$, tức là $x \mathrel{E} y$.

(3) Theo @ex:stn-inclusion-dual, $\iota^*$ là đơn ánh trên $\mathbb{N}$ và biến toàn bộ $\beta \mathbb{N} \setminus \mathbb{N}$ thành $\infty$. Vậy các lớp của $\sim$ là các tập một điểm $\{\mathord{\uparrow} \{n\}\}$ và tập các siêu lọc không chính trên $\mathbb{N}$.
:::

::: solution exr:stn-generated
Với $\epsilon \ne \delta$, chọn $i$ với $\epsilon_i \ne \delta_i$. Khi đó $m_\epsilon \wedge m_\delta \le g_i \wedge g_i' = 0$. Theo các luật phân phối,
$$ 1 = (g_1 \vee g_1') \wedge \dots \wedge (g_n \vee g_n') = \bigvee_\epsilon m_\epsilon . $$
Với một tập $E \subseteq \{0, 1\}^n$, đặt $m_E = \bigvee_{\epsilon \in E} m_\epsilon$, với $m_\varnothing = 0$. Theo hai điều trên và tính phân phối, $m_E \wedge m_{D} = m_{E \cap D}$, và phần bù của $m_E$ là $m_{E^c}$, trong đó $E^c$ là phần bù của $E$. Ngoài ra $m_E \vee m_{D} = m_{E \cup D}$. Vậy các phần tử $m_E$ lập thành một đại số con. Nó chứa mỗi $g_i = \bigvee_\epsilon (g_i \wedge m_\epsilon)$, vì $g_i \wedge m_\epsilon$ là $m_\epsilon$ nếu $\epsilon_i = 1$ và là $0$ nếu $\epsilon_i = 0$. Vậy nó là $B$.

Cho $m_\epsilon \ne 0$ và $0 < b \le m_\epsilon$. Ta có thể viết $b = m_E$. Với $\delta \in E$ và $\delta \ne \epsilon$, ta được $m_\delta = m_\delta \wedge m_\epsilon = 0$. Vì $b \ne 0$, $\epsilon \in E$ và $b = m_\epsilon$. Vậy $m_\epsilon$ là một nguyên tử. Ngược lại, cho $p = m_E$ là một nguyên tử. Có một $m_\delta \ne 0$ với $\delta \in E$ thỏa mãn $m_\delta \le p$, nên $p = m_\delta$.

Có $2^{2^n}$ tập $E$, nên $B$ có nhiều nhất $2^{2^n}$ phần tử. Nếu mọi $m_\epsilon$ đều khác không và $\epsilon \in E \setminus D$, thì $m_\epsilon \wedge m_E = m_\epsilon \ne 0 = m_\epsilon \wedge m_{D}$. Vậy $E \mapsto m_E$ là đơn ánh, và $B$ có $2^{2^n}$ phần tử. Nếu có một $m_\epsilon = 0$, thì $m_{\{\epsilon\}} = m_\varnothing$, và $B$ có ít phần tử hơn.

Cho $F = \operatorname{Clop} 2^G$ với $G = \{x_1, \dots, x_n\}$ là đại số tự do của @prop:stn-free. Nó có $2^{2^n}$ phần tử. Cho $f \colon F \to B$ là đồng cấu với $f(e(x_i)) = g_i$. Ảnh của nó là một đại số con chứa các $g_i$, nên $f$ là toàn ánh. Nếu $B$ có $2^{2^n}$ phần tử, thì $f$ là một song ánh. Vậy $f$ là một đẳng cấu, và $B$ tự do trên $g_1, \dots, g_n$. Ngược lại, nếu $B$ tự do trên các $g_i$, cho $k \colon B \to F$ là đồng cấu với $k(g_i) = e(x_i)$. Khi đó $k \circ f$ giữ nguyên mỗi $e(x_i)$, nên $k \circ f$ là ánh xạ đồng nhất, theo tính duy nhất trong @def:stn-free. Vậy $f$ là đơn ánh, và $B$ có $2^{2^n}$ phần tử.
:::

::: solution exr:stn-intervals
Cho $A$ là tập các hợp hữu hạn này. Ta có thể lấy $0 \le a < b \le 1$. Khi đó $\varnothing \in A$ và $Q = Q \cap [0, 1) \in A$, và $A$ đóng đối với các hợp hữu hạn. Vì $[a, b) \cap [c, d) = [\max(a, c), \min(b, d))$, tính phân phối cho thấy $A$ đóng đối với các giao hữu hạn. Phần bù của $Q \cap [a, b)$ trong $Q$ là $(Q \cap [0, a)) \cup (Q \cap [b, 1))$. Phần bù của một hợp hữu hạn là giao của các phần bù, nên nó nằm trong $A$. Vậy $A$ là một đại số con của $\mathcal{P}(Q)$, với $0 \ne 1$.

Tập các danh sách hữu hạn các số hữu tỉ là đếm được, nên $A$ đếm được. Cho $x \in A$ khác rỗng. Nó chứa một tập $Q \cap [a, b)$ với $a < b$. Đặt $c = (a + b) / 2$. Khi đó $Q \cap [a, c)$ là một phần tử khác rỗng nằm dưới $x$, và nó không chứa $c \in x$. Vậy $x$ không phải là nguyên tử, và $A$ không có nguyên tử. Theo @thm:stn-cantor, $A$ đẳng cấu với $\operatorname{Clop} C$. Vậy không gian Stone của nó đồng phôi với $S(\operatorname{Clop} C)$, và không gian này đồng phôi với tập Cantor $C$ theo @thm:stn-recover.
:::

::: solution exr:stn-compute
Gói này biểu diễn $\mathcal{P}(\{0, \dots, n - 1\})$, một bản sao của $\mathcal{P}(\{1, \dots, n\})$. Một phần tử là một mặt nạ bit, và một họ phần tử là một mặt nạ bit có độ dài $2^n$. Hàm `Ultrafilters` duyệt qua từng họ trong $2^{2^n}$ họ, tức là $65536$ họ với $n = 4$. Phép kiểm tra dưới đây đòi một lọc thực sự chỉ chứa đúng một trong hai phần tử $a$ và $a'$ với mỗi $a$. Theo @prop:stn-prime-ultrafilter, các họ này là các siêu lọc.

```go file=examples/A14/stone/stone.go region=ultrafilter
in := func(a int) bool { return f>>a&1 == 1 }
if !in(b.Top()) || in(0) {
    return false
}
for a := range b.Size() {
    if in(a) == in(b.Complement(a)) {
        return false
    }
    for c := range b.Size() {
        if in(a) && in(c) && !in(a&c) {
            return false
        }
        if in(a) && a&c == a && !in(c) {
            return false
        }
    }
}
return true
```

Phép tìm kiếm tìm được $1, 2, 3, 4$ siêu lọc với $n = 1, 2, 3, 4$. Phép thử `TestUltrafiltersArePrincipal` kiểm tra rằng mỗi siêu lọc đó là một siêu lọc chính $\mathord{\uparrow} \{i\}$, như @exr:stn-finite dự đoán.
:::

::: solution exr:stn-nonprincipal
Cho $\mathord{\uparrow} q$ là một siêu lọc chính. Khi đó $q \ne 0$. Nếu $0 < b < q$, thì $q \le b$ hoặc $q \le b'$. Điều thứ nhất sai. Điều thứ hai cho $b = b \wedge q \le b \wedge b' = 0$, điều này cũng sai. Vậy $q$ là một nguyên tử.

Giả sử mỗi siêu lọc của $A$ là siêu lọc chính. Khi đó mỗi điểm của $S(A)$ là cô lập theo @exr:stn-atoms, nên $S(A)$ là rời rạc. Nó compact theo @thm:stn-stone-space, và chứng minh của định lý này dùng @thm:bool-ultrafilter-lemma. Các tập một điểm phủ nó, nên nó hữu hạn. Khi đó $A \cong \operatorname{Clop} S(A)$ là hữu hạn.
:::

::: solution exr:stn-ro-reals
Đại số này đầy đủ theo @prop:stn-regular-open. Một khoảng mở $(a, c)$ là mở chính quy, vì bao đóng của nó là $[a, c]$ và phần trong của $[a, c]$ là $(a, c)$. Cho $O$ là một tập mở chính quy khác rỗng. Nó chứa một khoảng $(a, c)$ với $a < c$. Đặt $b = (a + c) / 2$. Khi đó $(a, b)$ là một phần tử khác không nằm dưới $O$, và $b \in O \setminus (a, b)$. Vậy $O$ không phải là nguyên tử, và đại số không có nguyên tử.

Mỗi tập mở là hợp của các khoảng có đầu mút hữu tỉ mà nó chứa. Vậy ánh xạ $O \mapsto \{(r, s) \in \mathbb{Q}^2 : (r, s) \subseteq O\}$ là đơn ánh, và có nhiều nhất $|\mathcal{P}(\mathbb{Q}^2)| = \mathfrak{c}$ tập mở. Các tập $(0, t)$ với $t > 0$ là $\mathfrak{c}$ tập mở chính quy khác nhau. Vậy $\operatorname{RO}(\mathbb{R})$ có lực lượng $\mathfrak{c}$ của $\mathbb{R}$.

Một phép đẳng cấu biến nguyên tử thành nguyên tử. Một tập lũy thừa $\mathcal{P}(S)$ với $0 \ne 1$ có các nguyên tử $\{s\}$, nên nó không đẳng cấu với $\operatorname{RO}(\mathbb{R})$. Không gian Stone là cực không liên thông theo @prop:stn-complete. Theo @exr:stn-atoms, một điểm cô lập sẽ là $\mathord{\uparrow} p$ với một nguyên tử $p$, nhưng không có nguyên tử nào.
:::

::: solution exr:stn-ed-zero-dim
(1) Cho $x \in O$ với $O$ mở. Không gian $X$ chuẩn tắc theo @thm:sax-compact-normal, và $\{x\}$ đóng. Vậy có các tập mở rời nhau $V \ni x$ và $W \supseteq X \setminus O$. Khi đó $\overline{V} \subseteq X \setminus W \subseteq O$. Tập $\overline{V}$ là mở, vì $X$ cực không liên thông. Vậy $\overline{V}$ là một tập vừa mở vừa đóng với $x \in \overline{V} \subseteq O$, và $X$ là không chiều. Vậy $X$ là một không gian Boole. Theo @thm:stn-recover, $S(\operatorname{Clop} X)$ đồng phôi với $X$, nên nó cực không liên thông. Theo @prop:stn-complete, $\operatorname{Clop} X$ đầy đủ.

(2) Cho $A$ đầy đủ. Theo @prop:stn-complete, $S(A)$ là một không gian Hausdorff compact cực không liên thông, và $A \cong \operatorname{Clop} S(A)$ theo @thm:stn-stone-space. Phần (1) cho chiều ngược lại.

(3) Không gian $\beta \mathbb{N}$ là cực không liên thông (@sec:stn-complete), nên $\overline{O}$ vừa mở vừa đóng. Vậy $\overline{O} = \widehat{s}$ với ít nhất một $s \subseteq \mathbb{N}$ (@thm:stn-stone-space). Đặt $u_n = \mathord{\uparrow} \{n\}$. Khi đó $u_n \in \widehat{s}$ khi và chỉ khi $n \in s$. Tập $\{u_n\} = \widehat{\{n\}}$ là mở. Vậy nếu $u_n \in \overline{O}$, thì $\{u_n\}$ có giao khác rỗng với $O$, và $u_n \in O$. Vậy $s = \{n : u_n \in \overline{O}\} = \{n : u_n \in O\} = a$.
:::

::: solution exr:stn-completion
Đặt $S = S(A)$. Mỗi $\widehat{a}$ vừa mở vừa đóng, nên nó là bao đóng của chính nó và phần trong của chính nó, và nó là mở chính quy. Trong $\operatorname{RO}(S)$, giao của $\widehat{a}$ và $\widehat{b}$ là $\widehat{a} \cap \widehat{b} = \widehat{a \wedge b}$. Phần bù của $\widehat{a}$ là $\widehat{a}^\perp = S \setminus \widehat{a} = \widehat{a'}$. Hội của chúng là
$$ (\widehat{a} \cup \widehat{b})^{\perp\perp} = \widehat{a \vee b}^{\perp\perp} = \widehat{a \vee b} . $$
Ngoài ra $\widehat{0} = \varnothing$ và $\widehat{1} = S$. Vậy $a \mapsto \widehat{a}$ là một đồng cấu, và nó là đơn ánh theo @thm:stn-stone-space.

Một phần tử khác không $O$ của $\operatorname{RO}(S)$ là một tập mở khác rỗng. Vậy nó chứa một tập cơ sở khác rỗng $\widehat{a}$, và $a \ne 0$.

Cho $A$ đầy đủ. Khi đó $S$ cực không liên thông theo @prop:stn-complete. Với $O \in \operatorname{RO}(S)$, bao đóng $\overline{O}$ là mở, nên nó là phần trong của chính nó. Vậy $O = \overline{O}$, và $O$ vừa mở vừa đóng. Theo @thm:stn-stone-space, $O = \widehat{a}$ với ít nhất một $a \in A$.
:::

::: solution exr:stn-chains
Ký hiệu các tia mở là $(a, \to)$ và $(\leftarrow, b)$. Một tập mở cơ sở là một giao hữu hạn của các tia: một tia, một tập $\{c : a < c < b\}$, hoặc $C$.

(1) Cho $x < y$. Nếu có $z$ thỏa mãn $x < z < y$, thì các tia $(\leftarrow, z)$ và $(z, \to)$ tách $x$ và $y$. Nếu không, các tia $(\leftarrow, y)$ và $(x, \to)$ rời nhau, và chúng tách $x$ và $y$. Vậy $C$ là một không gian Hausdorff.

Cho $C$ compact. Nếu $C$ không có phần tử nhỏ nhất, thì các tia $(a, \to)$ với $a \in C$ sẽ phủ $C$. Hữu hạn tia trong số đó sẽ phủ $C$, nhưng đầu mút nhỏ nhất của chúng không nằm trong tia nào trong số đó. Vậy $C$ có một phần tử nhỏ nhất $0$, và tương tự có một phần tử lớn nhất $1$. Tập rỗng có hội là $0$. Bây giờ cho $M \subseteq C$ khác rỗng, và cho $T$ là tập các cận trên của nó, nên $1 \in T$. Giả sử $T$ không có phần tử nhỏ nhất. Khi đó các tia $(\leftarrow, m)$ với $m \in M$ và $(t, \to)$ với $t \in T$ phủ $C$. Thật vậy, một điểm không phải là cận trên thì nằm dưới một $m$ nào đó, và một điểm của $T$ nằm trên một điểm khác của $T$. Hữu hạn tia trong số này phủ $C$; cho $m_1, \dots, m_r$ và $t_1, \dots, t_s$ là các đầu mút của chúng. Cho $m$ là phần tử lớn nhất trong $m_1, \dots, m_r$ và một phần tử nữa của $M$. Khi đó $m \ge m_i$ với mọi $i$ và $m \le t_j$ với mọi $j$, nên $m$ không nằm trong tia nào, điều này sai. Vậy $\bigvee M$ tồn tại, và $C$ đầy đủ.

Ngược lại, cho $C$ đầy đủ, và cho $\mathcal{O}$ là một phủ mở. Cho $L$ là tập các $x$ sao cho hữu hạn thành viên của $\mathcal{O}$ phủ $\{c : c \le x\}$. Khi đó $0 \in L$. Cho $s = \bigvee L$, cho $O \in \mathcal{O}$ chứa $s$, và cho $N$ là một tập cơ sở với $s \in N \subseteq O$. Hoặc $N$ chứa mọi $c \le s$, hoặc với ít nhất một $a < s$ nó chứa mọi $c$ với $a < c \le s$. Trong trường hợp thứ hai, có một $d \in L$ thỏa mãn $d > a$, vì $a < \bigvee L$. Trong cả hai trường hợp, $O$ và hữu hạn thành viên khác của $\mathcal{O}$ phủ $\{c : c \le s\}$, nên $s \in L$. Giả sử $s < 1$. Nếu $N$ chứa mọi $c \ge s$, thì $1 \in L$, điều này sai. Nếu không, với ít nhất một $b > s$, tập $N$ chứa mọi $c$ với $s \le c < b$. Nếu có $c$ thỏa mãn $s < c < b$, thì $c \in L$. Nếu không, thì $\{c : c \le b\} = \{c : c \le s\} \cup \{b\}$, và $b \in L$. Cả hai đều mâu thuẫn với $s = \bigvee L$. Vậy $s = 1 \in L$, và $C$ compact.

(2) Trong một xích, hội của một tập hữu hạn khác rỗng là phần tử lớn nhất của nó, và $\bigvee \varnothing = 0$. Vậy $0$ là compact. Cho $p \prec k$ và $k \le \bigvee M$. Nếu mỗi $m \in M$ thỏa mãn $m < k$, thì $m \le p$ với mọi $m$, và $\bigvee M \le p < k$. Vậy $k \le m$ với ít nhất một $m \in M$, và $k$ là compact. Bây giờ cho $k > 0$ mà không có $p \prec k$, và cho $M = \{c : c < k\}$. Nếu $\bigvee M = q < k$, thì có $c$ thỏa mãn $q < c < k$, và $c \in M$, điều này sai. Vậy $\bigvee M = k$. Hội của một tập hữu hạn $T \subseteq M$ là $0$ hoặc phần tử lớn nhất của $T$, nên nó nằm dưới $k$. Vậy $k$ không compact.

(3) Cho $C$ là dàn đại số và $a < b$. Nếu mỗi phần tử compact nằm dưới $b$ đều nằm dưới $a$, thì hội $b$ của chúng sẽ nằm dưới $a$. Vậy có một phần tử compact $q \le b$ thỏa mãn $q > a$. Khi đó $q \ne 0$, nên $p \prec q$ với ít nhất một $p$ theo (2), và $a \le p$. Ngược lại, giả sử điều kiện đúng, cho $x \in C$, và cho $s$ là hội của các phần tử compact nằm dưới $x$. Nếu $s < x$, chọn $p \prec q$ với $s \le p < q \le x$. Theo (2), $q$ là compact, và $q \le x$, nên $q \le s$, điều này sai. Vậy $s = x$, và $C$ là dàn đại số.

Giả sử điều kiện đúng, và cho $x < y$. Chọn $p \prec q$ với $x \le p < q \le y$. Khi đó $(\leftarrow, q) = \{c : c \le p\}$ là mở, và phần bù $(p, \to)$ của nó là mở. Vậy nó là một tập vừa mở vừa đóng chứa $x$ và không chứa $y$. Một tập liên thông chứa $x$ và $y$ sẽ có giao khác rỗng với cả hai phần, nên $C$ hoàn toàn không liên thông. Theo (1) và @prop:stn-boolean-space, nó là không chiều.

Ngược lại, cho $C$ không chiều, và cho $a < b$. Có một tập vừa mở vừa đóng $K$ chứa $a$ và không chứa $b$. Tập $L = \{c \in K : c \le b\}$ là đóng và chứa $a$. Cho $p = \bigvee L$. Mỗi tập cơ sở $N$ chứa $p$ có giao khác rỗng với $L$. Thật vậy, hoặc $a \in N$, hoặc $N$ chứa mọi $c$ với $e < c \le p$ với ít nhất một $e < p$. Trong trường hợp thứ hai, có một phần tử của $L$ nằm trên $e$, vì $e < \bigvee L$, và nó nằm trong $N$. Vậy $p \in L$, và $a \le p < b$. Tương tự, giao $q$ của tập đóng $\{c \notin K : p \le c \le b\}$ nằm trong tập này, nên $p < q \le b$. Một phần tử $c$ với $p < c < q$ sẽ không nằm trong $K$, theo cách chọn $p$, và cũng không nằm ngoài $K$, theo cách chọn $q$. Vậy $p \prec q$.

Bây giờ khẳng định được suy ra. Một không gian Boole là compact, nên $C$ đầy đủ theo (1), và là dàn đại số theo (3). Một dàn đại số là đầy đủ, nên $C$ là compact và Hausdorff theo (1), và không chiều theo (3).
:::

::: solution exr:stn-lean
Mathlib có kết quả này dưới tên `Set.isAtom_iff`. Chiều từ phải sang trái là `Set.isAtom_singleton`. Lời giải đã được kiểm tra với Lean 4.36.0 và Mathlib tại commit fc4f59e577f.

```lean
import Mathlib.Order.Atoms

example {α : Type*} (s : Set α) : IsAtom s ↔ ∃ x, s = {x} :=
  Set.isAtom_iff
```
:::

---
title: "Tôpô lớn nhất với các bó cho trước"
source: content/F10-topos-theory/02-topologies-sites/07-gtop-canonical.md
source_hash: "2b3a16c0"
translator: agent
reviewed_by: ""
---

Một tôpô lớn hơn có nhiều sàng phủ hơn, nên nó có ít bó hơn. Cho trước một số tiền bó, ta có thể hỏi tôpô lớn nhất mà mọi tiền bó ấy đều là bó đối với nó. Mục này chỉ ra rằng tôpô ấy tồn tại. Với các tiền bó biểu diễn được, đó là tôpô chính tắc.

## Tôpô mịn nhất

::: theorem thm:gtop-finest (Tôpô lớn nhất với các bó cho trước) {lean="none: Mathlib có tôpô này dưới tên CategoryTheory.Sheaf.finestTopology, và chương này không có liên kết với Lean"}
Cho $\mathcal{P}$ là một tập các tiền bó trên một phạm trù nhỏ $\mathcal{C}$. Cho $J_{\mathcal{P}}(c)$ là tập các sàng $S$ trên $c$ sao cho mỗi $P \in \mathcal{P}$ là một bó đối với mỗi kéo lùi $f^* S$. Khi đó $J_{\mathcal{P}}$ là một tôpô Grothendieck. Mỗi $P \in \mathcal{P}$ là một bó đối với nó, và nó chứa mỗi tôpô mà mỗi $P \in \mathcal{P}$ là một bó đối với tôpô ấy.
:::

::: proof
*Hai khẳng định cuối.* Lấy $f = 1_c$: mỗi $P \in \mathcal{P}$ là một bó đối với mỗi $S \in J_{\mathcal{P}}(c)$. Nếu mỗi $P$ là một bó đối với $J$, và $S \in J(c)$, thì $f^* S \in J(d)$ với mỗi $f \colon d \to c$, nên $S \in J_{\mathcal{P}}(c)$.

*Tính cực đại và tính ổn định.* Theo @prop:gtop-sieve-pullback, $f^* \top_c = \top_d$ và $f^*(g^* S) = (g f)^* S$ với $f \colon d \to e$ và $g \colon e \to c$. Mỗi tiền bó là một bó đối với một sàng cực đại, nên $\top_c \in J_{\mathcal{P}}(c)$. Nếu $S \in J_{\mathcal{P}}(c)$ và $g \colon e \to c$, thì mỗi $f^*(g^* S)$ là một kéo lùi của $S$, nên $g^* S \in J_{\mathcal{P}}(e)$.

*Tính bắc cầu.* Trước hết ta chứng minh một khẳng định.

(\*) Cho $S \in J_{\mathcal{P}}(c)$, và cho $R$ là một sàng trên $c$ với $h^* R \in J_{\mathcal{P}}$ cho mỗi $h \in S$. Khi đó mỗi $P \in \mathcal{P}$ là một bó đối với $R$.

Cho $(x_g)_{g \in R}$ là một họ tương thích cho $P$ trên $R$. Với $h \in S$, các phần tử $x_{hk}$ với $k \in h^* R$ tạo thành một họ tương thích trên $h^* R$, và $P$ là một bó đối với $h^* R$. Cho $y_h$ là phần tử dán của họ ấy.

*Tính duy nhất.* Nếu $x$ là một phần tử dán của $(x_g)$, thì $(x \cdot h) \cdot k = x_{hk}$, nên $x \cdot h = y_h$ với mỗi $h \in S$. Vì $P$ là một bó đối với $S$, có nhiều nhất một $x$ như thế.

*Họ $(y_h)$ là tương thích.* Cho $h \in S$ và $m$ là một mũi tên đi vào nguồn của $h$, khi đó $h m \in S$. Nếu $k \in (h m)^* R$, thì $m k \in h^* R$, và $(y_h \cdot m) \cdot k = x_{h m k}$. Vậy $y_h \cdot m$ và $y_{hm}$ là hai phần tử dán của cùng một họ trên $(hm)^* R$, và chúng bằng nhau.

*Sự tồn tại.* Cho $y$ là một phần tử dán của $(y_h)_{h \in S}$, và cho $g \colon d \to c$ nằm trong $R$. Với $k \in g^* S$ ta có $g k \in S$, và $g k \in R$ vì $R$ là một sàng. Vậy $(g k)^* R = \top$ và $y_{gk} = x_{gk}$. Do đó $(y \cdot g) \cdot k = y_{gk} = x_{gk} = x_g \cdot k$. Vậy $y \cdot g$ và $x_g$ là hai phần tử dán của cùng một họ trên $g^* S$. Theo định nghĩa của $J_{\mathcal{P}}$, tiền bó $P$ là một bó đối với $g^* S$, nên $y \cdot g = x_g$. Điều này chứng minh (\*).

Bây giờ cho $S \in J_{\mathcal{P}}(c)$, và cho $R$ thỏa mãn giả thiết của tính bắc cầu. Cho $f \colon d \to c$. Khi đó $f^* S \in J_{\mathcal{P}}(d)$, và với $h \in f^* S$ ta có $h^*(f^* R) = (f h)^* R \in J_{\mathcal{P}}$, vì $f h \in S$. Theo (\*), mỗi $P$ là một bó đối với $f^* R$. Vậy $R \in J_{\mathcal{P}}(c)$.
:::

Định nghĩa đòi hỏi điều kiện cho mỗi kéo lùi $f^* S$, không chỉ cho $S$. Bước tồn tại dùng điều này cho $g^* S$. Không có nó, các sàng mà mỗi $P$ là một bó đối với chúng không nhất thiết tạo thành một tôpô. Hàm `Finest` tính $J_{\mathcal{P}}$ trên một phạm trù hữu hạn đúng như định lý định nghĩa nó.

```go file=examples/F10/sites/sheaf.go region=finest
// Finest returns the largest topology for which each presheaf in Ps is a
// sheaf: S covers c when each P in Ps is a sheaf for f*S, for each arrow f
// into c.
func (C *Cat) Finest(Ps []Presheaf) Topology {
    J := make(Topology, C.Objects)
    for c := range J {
        J[c] = map[Sieve]bool{}
        for _, S := range C.Sieves(c) {
            good := true
            for _, f := range C.Into(c) {
                for _, P := range Ps {
                    if _, ok := C.Glue(P, C.Dom[f], C.Pullback(S, f)); !ok {
                        good = false
                    }
                }
            }
            if good {
                J[c][S] = true
            }
        }
    }
    return J
}
```

## Tôpô chính tắc

Một sàng $T$ trên $d$ là một *sàng đối giới hạn* nếu nó có tính chất sau. Với mỗi họ các mũi tên $(u_g \colon \operatorname{dom} g \to e)_{g \in T}$ với $u_{gk} = u_g k$, có đúng một $u \colon d \to e$ với $u g = u_g$ cho mỗi $g \in T$. Vậy các mũi tên của $T$ tạo thành một đối nón đối giới hạn trong $\mathcal{C}$.

::: theorem thm:gtop-canonical (Tôpô chính tắc) {lean="none: Mathlib có tôpô này dưới tên CategoryTheory.Sheaf.canonicalTopology, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Có một tôpô lớn nhất $J_{\mathrm{can}}$ trên $\mathcal{C}$ mà mỗi tiền bó biểu diễn được là một bó đối với nó. Một sàng $S$ trên $c$ nằm trong $J_{\mathrm{can}}(c)$ khi và chỉ khi $f^* S$ là một sàng đối giới hạn với mỗi mũi tên $f$ đi vào $c$.
:::

::: proof
Các tiền bó biểu diễn được tạo thành một tập hợp, vì $\mathcal{C}$ là phạm trù nhỏ. Cho $J_{\mathrm{can}}$ là tôpô của @thm:gtop-finest cho tập này. Cho $T$ là một sàng trên $d$. Một họ tương thích cho $\mathsf{y}(e)$ trên $T$ là một họ các mũi tên $u_g \colon \operatorname{dom} g \to e$ với $u_g \cdot k = u_g k = u_{gk}$, và một phần tử dán là một mũi tên $u \colon d \to e$ với $u g = u_g$. Vậy $\mathsf{y}(e)$ là một bó đối với $T$ với mỗi $e$ khi và chỉ khi $T$ là một sàng đối giới hạn.
:::

Tôpô $J_{\mathrm{can}}$ là **tôpô chính tắc**. Một tôpô $J$ là **dưới chính tắc** nếu $J \le J_{\mathrm{can}}$, tức là nếu mỗi tiền bó biểu diễn được là một bó đối với $J$. Với một site dưới chính tắc, phép nhúng Yoneda (@thm:yon-embedding) có ảnh nằm trong $\mathsf{Sh}(\mathcal{C}, J)$.

::: example ex:gtop-canonical (Các tôpô chính tắc)
1. *Tập sắp thứ tự bộ phận.* Trong một tập sắp thứ tự bộ phận, $\mathsf{y}(q)$ có một phần tử tại mỗi $r \le q$ và không có phần tử nào ở chỗ khác. Vậy một họ cho $\mathsf{y}(q)$ trên $T$ chỉ tồn tại nếu mỗi thành viên của $T$ nằm dưới $q$, và một phần tử dán tồn tại nếu $d \le q$. Do đó $T$ là một sàng đối giới hạn khi và chỉ khi $d$ là cận trên nhỏ nhất của $T$. Một sàng $S$ phủ $p$ trong tôpô chính tắc khi và chỉ khi $r = \sup (S \cap {\downarrow} r)$ với mỗi $r \le p$.
2. *Khung.* Trong một khung, $\sup(S \cap {\downarrow} r) = r \wedge \bigvee S$, như trong chứng minh của @prop:gtop-join-topology. Vậy tôpô chính tắc là tôpô hợp. Trên $\mathsf{Open}(X)$, tôpô phủ mở là tôpô chính tắc, và mỗi $\mathsf{y}(U)$ là một bó: nó có một phần tử trên mỗi tập con mở của $U$.
3. *Đồ thị.* Trong $\mathbb{G}$, tiền bó $\mathsf{y}(E)$ là một cạnh giữa hai đỉnh. Với tôpô 2 của Mục 2.6, nó không phải là một bó, vì một bó cần bốn cạnh. Với các tôpô 3 và 4, nó không phải là một bó, vì nó có hai đỉnh. Vậy tôpô chính tắc trên $\mathbb{G}$ là tôpô tầm thường.
4. *Đơn ánh.* Theo @ex:gtop-fininj-sheaves, tôpô nguyên tử trên $\mathsf{FinInj}$ không phải là dưới chính tắc.
:::

Trên mọi ví dụ nhỏ, các phép thử kiểm tra rằng hàm `Canonical` của gói cho một tôpô. Chúng cũng kiểm tra rằng một tôpô nằm dưới tôpô ấy khi và chỉ khi mỗi tiền bó biểu diễn được là một bó đối với nó.

::: check chk:gtop-canonical
1. Trên xích $[2]$, những tôpô nào trong bốn tôpô là dưới chính tắc?
2. Trên một tập sắp thứ tự bộ phận có phần tử nhỏ nhất $0$, sàng rỗng trên $0$ có phủ trong tôpô chính tắc không?
3. Vì sao mỗi tôpô nằm dưới tôpô lớn nhất của @ex:gtop-extremes, và khi nào tôpô lớn nhất là dưới chính tắc?
:::

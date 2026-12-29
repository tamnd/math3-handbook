---
title: "Mọi tôpô trên một phạm trù"
source: content/F10-topos-theory/02-topologies-sites/09-gtop-lattice.md
source_hash: "6461cf03"
translator: agent
reviewed_by: ""
---

Một phạm trù nhỏ có một tập các tôpô, sắp thứ tự theo bao hàm. Mục này chỉ ra rằng chúng tạo thành một dàn đầy đủ, và tìm mọi tôpô trên một tập sắp thứ tự bộ phận hữu hạn.

## Dàn các tôpô

Với hai tôpô $J$ và $J'$ trên $\mathcal{C}$, viết $J \le J'$ nếu $J(c) \subseteq J'(c)$ với mỗi $c$. Khi đó $J'$ có nhiều sàng phủ hơn, và vì vậy nó có ít bó hơn.

::: proposition prop:gtop-lattice (Các tôpô tạo thành một dàn đầy đủ) {lean="none: Mathlib có dàn đầy đủ các tôpô dưới dạng một thể hiện trên CategoryTheory.GrothendieckTopology, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ, và cho $(J_k)_{k \in K}$ là một họ các tôpô trên $\mathcal{C}$. Khi đó $J(c) = \bigcap_k J_k(c)$ là một tôpô, trong đó giao rỗng là tập mọi sàng trên $c$. Vậy các tôpô trên $\mathcal{C}$ tạo thành một dàn đầy đủ, trong đó giao $\bigwedge$ là giao của các tập như trên. Với mỗi cách chọn một tập $G(c)$ các sàng trên mỗi $c$, có một tôpô nhỏ nhất chứa mỗi $G(c)$.
:::

::: proof
Mỗi tiên đề của @def:gtop-topology nói rằng một sàng nào đó phủ khi một số sàng khác phủ. Nếu các sàng khác này nằm trong $J(c)$, thì chúng nằm trong mỗi $J_k(c)$. Vậy sàng ấy nằm trong mỗi $J_k(c)$, và nằm trong $J(c)$. Với $K = \varnothing$, ta được tôpô lớn nhất của @ex:gtop-extremes. Mỗi tập các tôpô có một cận dưới lớn nhất, nên theo @prop:lim-complete-lattice, các tôpô tạo thành một dàn đầy đủ. Tôpô nhỏ nhất chứa $G$ là giao $\bigwedge$ của mọi tôpô chứa $G$. Tôpô lớn nhất là một trong các tôpô ấy.
:::

Hợp $\bigvee$ của hai tôpô là tôpô sinh bởi hợp của hai tập sàng của chúng. Bản thân hợp của hai tập ấy không nhất thiết thỏa mãn tính bắc cầu. Trong @exr:gtop-frame-of-topologies, bạn chỉ ra rằng các giao hữu hạn của các tôpô phân phối đối với mọi hợp, nên các tôpô tạo thành một khung.

## Tập sắp thứ tự bộ phận hữu hạn

Trên xích $[2]$, ta đã tìm được bốn tôpô. Định lý tiếp theo giải thích con số này. Với một tập sắp thứ tự bộ phận $P$ và một tập con $X \subseteq P$, cho $J_X(p)$ là tập các sàng trên $p$ chứa $X \cap {\downarrow} p$.

::: theorem thm:gtop-finite-poset (Các tôpô trên một tập sắp thứ tự bộ phận hữu hạn) {lean="none: kế hoạch của tập sách ghi một chứng minh Lean của định lý này là việc mới, và chương này không có liên kết với Lean"}
Cho $P$ là một tập sắp thứ tự bộ phận. Với mỗi $X \subseteq P$, $J_X$ là một tôpô trên $P$, và $X \subseteq Y$ khi và chỉ khi $J_Y \le J_X$. Nếu $P$ hữu hạn, thì mỗi tôpô trên $P$ là $J_X$ với đúng một $X$. Vậy một tập sắp thứ tự bộ phận có $n$ phần tử có đúng $2^n$ tôpô.
:::

::: proof
Một sàng trên $p$ là một tập dưới nằm trong ${\downarrow} p$, và kéo lùi của nó theo $q \le p$ là giao của nó với ${\downarrow} q$.

*$J_X$ là một tôpô.* Sàng ${\downarrow} p$ chứa $X \cap {\downarrow} p$. Nếu $S \supseteq X \cap {\downarrow} p$ và $q \le p$, thì $S \cap {\downarrow} q \supseteq X \cap {\downarrow} q$. Với tính bắc cầu, cho $S \in J_X(p)$ và cho $R$ là một sàng trên $p$ với $R \cap {\downarrow} s \in J_X(s)$ cho mỗi $s \in S$. Cho $x \in X \cap {\downarrow} p$. Khi đó $x \in S$, nên $R \cap {\downarrow} x$ chứa $x$, và $x \in R$.

*Thứ tự.* Nếu $X \subseteq Y$, thì $J_Y \le J_X$. Sàng ${\downarrow} x \setminus \{x\}$ trên $x$ nằm trong $J_X(x)$ khi và chỉ khi $x \notin X$. Vậy $J_X$ xác định $X$, và nếu $J_Y \le J_X$ thì $X \subseteq Y$.

*Mỗi tôpô là một $J_X$.* Cho $P$ hữu hạn và $J$ là một tôpô. Mỗi $J(p)$ là hữu hạn và, theo @prop:gtop-saturation, đóng với phép giao của hai sàng, nên nó có một phần tử nhỏ nhất $S_p$. Theo cùng mệnh đề ấy, $J(p)$ là tập các sàng chứa $S_p$. Cho $X$ là tập các $p$ với $S_p = {\downarrow} p$, tức là với $p \in S_p$. Tập $X \cap {\downarrow} p$ không nhất thiết là một sàng, nên ta viết $T_p$ cho sàng trên $p$ mà nó sinh ra. Ta chứng minh $S_p = T_p$ bằng quy nạp theo thứ tự, và thứ tự này bị chặn dưới tốt vì $P$ hữu hạn.

Cho $x \in X$ với $x \le p$. Khi đó $S_p \cap {\downarrow} x$ phủ $x$, nên nó là ${\downarrow} x$, và $x \in S_p$. Vì $S_p$ là một sàng, $T_p \subseteq S_p$. Nếu $p \in X$, thì cả hai vế đều là ${\downarrow} p$. Nếu $p \notin X$, thì mỗi $s \in S_p$ thỏa mãn $s < p$, và theo giả thiết quy nạp $S_s = T_s$. Kéo lùi $T_p \cap {\downarrow} s$ là một sàng chứa $X \cap {\downarrow} s$, nên nó chứa $T_s = S_s$, và nó phủ $s$. Theo tính bắc cầu, $T_p$ phủ $p$, nên $S_p \subseteq T_p$. Một sàng trên $p$ chứa $T_p$ khi và chỉ khi nó chứa $X \cap {\downarrow} p$. Do đó $J(p)$ là tập các sàng chứa $X \cap {\downarrow} p$, tức là $J_X(p)$.
:::

@fig:gtop-lattice cho thấy tám tôpô trên tập sắp thứ tự bộ phận với $0 < 2$ và $1 < 2$. Trên $[2]$, tập con $\{0\}$ cho tôpô có $J(1) = \{\{i\}, \top_1\}$, và tôpô này vừa là tôpô trù mật vừa là tôpô nguyên tử. Trên mỗi tập sắp thứ tự bộ phận hữu hạn, tôpô trù mật là $J_X$ với $X$ là tập các phần tử tối tiểu.

::: figure fig:gtop-lattice {fig=f10-gtop-lattice width=0.8}
Tám tôpô trên tập sắp thứ tự bộ phận với $0 < 2$ và $1 < 2$, sắp thứ tự theo $\le$. Mỗi nút là một bản sao của tập sắp thứ tự bộ phận, và các chấm tô đặc của nó tạo thành tập con $X$ của tôpô $J_X$. Nút trên cùng không có chấm tô đặc nào, và trong đó mọi sàng đều phủ. Nút dưới cùng có ba chấm tô đặc, và đó là tôpô tầm thường. Chương trình tìm mọi tôpô bằng một phép tìm kiếm và kiểm tra rằng chúng là các $J_X$, theo thứ tự ngược lại.
:::

::: example ex:gtop-empty-pullback (Một phủ có kéo lùi rỗng)
Trong tập sắp thứ tự bộ phận của hình, lấy $X = \{0\}$. Sàng $\{0\}$ trên $2$ phủ $2$, vì nó chứa $X \cap {\downarrow} 2$. Kéo lùi của nó theo $1 \le 2$ là $\varnothing$, và $\varnothing$ phủ $1$, vì $X \cap {\downarrow} 1 = \varnothing$. Vậy một bó đối với $J_{\{0\}}$ có một phần tử tại $1$.
:::

Tính hữu hạn là cần thiết cho phần cuối của định lý. Trong @exr:gtop-omega, tôpô nguyên tử trên xích các số tự nhiên với thứ tự ngược lại không phải là một $J_X$. Trong một bản tiền ấn phẩm năm 2014, sửa lần cuối ngày 3 tháng 12 năm 2014, Lindenhovius khẳng định rằng mỗi tôpô trên một tập sắp thứ tự bộ phận đến từ một tập con khi và chỉ khi mỗi xích giảm ngặt là hữu hạn [@lindenhovius2014].

Hàm `IsTopology` kiểm tra ba tiên đề trên một phạm trù hữu hạn. Hàm `Topologies` dùng nó trong một phép tìm kiếm qua các tập sàng. Với mỗi tập sắp thứ tự bộ phận có nhiều nhất bốn phần tử, các phép thử kiểm tra rằng phép tìm kiếm tìm thấy $2^n$ tôpô và rằng chúng là các $J_X$.

```go file=examples/F10/sites/sites.go region=axioms
// IsTopology tests the three axioms: the maximal sieve covers, the pullback
// of a covering sieve covers, and a sieve covers when its pullback along each
// arrow of some covering sieve covers.
func (C *Cat) IsTopology(J Topology) bool {
    for c := 0; c < C.Objects; c++ {
        if !J[c][C.Max(c)] {
            return false // maximality
        }
        for S := range J[c] {
            for _, f := range C.Into(c) {
                if !J[C.Dom[f]][C.Pullback(S, f)] {
                    return false // stability
                }
            }
        }
        for _, R := range C.Sieves(c) {
            if J[c][R] {
                continue
            }
            for S := range J[c] {
                local := true
                for _, f := range S.Members() {
                    if !J[C.Dom[f]][C.Pullback(R, f)] {
                        local = false
                        break
                    }
                }
                if local {
                    return false // transitivity
                }
            }
        }
    }
    return true
}
```

::: check chk:gtop-lattice
1. Tập con $X$ nào cho tôpô lớn nhất, và tập con nào cho tôpô tầm thường?
2. Trên xích $[3]$, tập $X$ nào cho tôpô trù mật? Những sàng nào phủ $2$ trong tôpô ấy?
3. Hãy tìm hai tôpô trên tập sắp thứ tự bộ phận của @fig:gtop-lattice mà hợp của chúng không phải là một tôpô.
:::

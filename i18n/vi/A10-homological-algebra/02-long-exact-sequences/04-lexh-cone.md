---
title: "Nón"
source: content/A10-homological-algebra/02-long-exact-sequences/04-lexh-cone.md
source_hash: "00f78a37"
translator: agent
reviewed_by: ""
---

## Một phức nằm giữa hai phức

Một phức quyết định một cấu xạ $f\colon A \to B$ có phải là một tựa đẳng cấu hay không. Đó là phức $E$ của @lem:chcx-row-cone.

::: definition def:lexh-cone (Nón của một cấu xạ)
Cho $f\colon A \to B$ là một cấu xạ phức trong một phạm trù cộng tính. **Nón của một cấu xạ** $f$ là phức $\operatorname{cone}(f)$ với
$$ \operatorname{cone}(f)^i = A^{i+1} \oplus B^i, \qquad d(a, b) = (-da,\ fa + db) . $$ {#eq:lexh-cone}
Nó đi kèm với hai cấu xạ phức
$$ B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1], \qquad \iota(b) = (0, b), \qquad \pi(a, b) = a . $$ {#eq:lexh-iota-pi}
:::

::: lean def:lexh-cone
:::

Như trong Chương 1, các chữ $a$ và $b$ là các cấu xạ từ một vật $X$. Ta có $d^2(a, b) = (d^2a,\ -fda + dfa + d^2b) = 0$. Dấu trừ ở thành phần thứ nhất làm cho điều này đúng, và nó cũng là dấu của phép dịch chuyển $A[1]$. Vậy $\iota$ và $\pi$ giao hoán với các vi phân, và $A[1]$ xuất hiện với vi phân của chính nó, như đã hứa trong @sec:chcx-shift. @fig:lexh-cone cho thấy ba mũi tên.

::: figure fig:lexh-cone {fig=a10-lexh-cone width=0.95}
Nón của $f$. Hàng trên là $A[1]$, với vi phân $-d$, và hàng dưới là $B$. Mũi tên có màu $f$ nối chúng. Một hình vuông với hai đường đi cho $fda$ và $-fda$, nên $d^2 = 0$.
:::

::: example ex:lexh-cones (Ba nón)
1. *Một cấu xạ giữa các vật.* Cho $u\colon M \to N$ là một cấu xạ của một phạm trù abel, được đọc như một cấu xạ phức ở bậc $0$. Khi đó $\operatorname{cone}(u)$ là $M \xrightarrow{u} N$ ở các bậc $-1$ và $0$. Đối đồng điều của nó là $H^{-1} = \ker u$ và $H^0 = \operatorname{coker} u$.
2. *Phép nhân với $6$ trên $\mathbb{Z}$.* Nón là $\mathbb{Z} \xrightarrow{6} \mathbb{Z}$, với $H^{-1} = 0$ và $H^0 = \mathbb{Z}/6$. Trong trường hợp chung, nếu $C$ là một phức các nhóm không xoắn, nón của $n\colon C \to C$ có đối đồng điều của $C/nC$. @prop:lexh-ses-cone cho lý do.
3. *Cấu xạ đồng nhất.* $\operatorname{cone}(1_A)$ có các số hạng $A^{i+1} \oplus A^i$ và $d(a, a') = (-da,\ a + da')$. Đặt $h(a, a') = (a', 0)$. Khi đó
$$ dh(a, a') + hd(a, a') = (-da',\ a') + (a + da',\ 0) = (a, a') . $$ {#eq:lexh-cone-identity}
Vậy $\operatorname{cone}(1_A)$ co rút được, với mọi phức $A$.
:::

## Dãy của một nón

::: proposition prop:lexh-cone-sequence (Dãy của nón) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f\colon A \to B$ là một cấu xạ phức trong một phạm trù abel. Dãy
$$ 0 \to B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] \to 0 $$ {#eq:lexh-cone-ses}
là khớp, và cấu xạ nối $H^i(A[1]) = H^{i+1}(A) \to H^{i+1}(B)$ của nó là $H^{i+1}(f)$. Vậy có một dãy khớp dài
$$ \cdots \to H^i(A) \xrightarrow{H^i(f)} H^i(B) \xrightarrow{H^i(\iota)} H^i(\operatorname{cone}(f)) \xrightarrow{H^i(\pi)} H^{i+1}(A) \xrightarrow{H^{i+1}(f)} H^{i+1}(B) \to \cdots . $$ {#eq:lexh-cone-long}
:::

::: proof
Dãy này khớp ở từng bậc. Cho $a\colon X \to A^{i+1}$ thỏa $da = 0$. Nó nâng lên $(a, 0)$, và $d(a, 0) = (0, fa) = \iota(fa)$. Theo @prop:lexh-delta-formula, cấu xạ nối gửi $[a]$ đến $[fa]$.
:::

::: corollary cor:lexh-cone-qis (Nón quyết định)
Một cấu xạ phức $f$ trong một phạm trù abel là một tựa đẳng cấu đúng khi $\operatorname{cone}(f)$ là acyclic.
:::

::: proof
Trong @eq:lexh-cone-long, mọi $H^i(\operatorname{cone}(f))$ là $0$ đúng khi mọi $H^i(f)$ là đẳng cấu.
:::

::: lean cor:lexh-cone-qis
:::

Đây lại là @lem:chcx-row-cone, với một chứng minh ngắn hơn.

::: algorithm alg:lexh-cone (Các ma trận của nón)
Đầu vào: hai phức bị chặn các môđun tự do hạng hữu hạn và các ma trận $f^i$ của một cấu xạ $A \to B$. Đầu ra: các ma trận của vi phân của $\operatorname{cone}(f)$.

1. Với mỗi $i$, dùng cơ sở của $A^{i+1}$, rồi đến cơ sở của $B^i$.
2. Đặt $-d_A^{i+1}$ vào khối từ $A^{i+1}$ đến $A^{i+2}$, $f^{i+1}$ vào khối từ $A^{i+1}$ đến $B^{i+1}$, và $d_B^i$ vào khối từ $B^i$ đến $B^{i+1}$.
:::

```go file=examples/A10/lexh/cone.go region=cone
put(d, 0, 0, -1, a.D(i+1))
put(d, a.Dim(i+2), 0, 1, f(i+1))
put(d, a.Dim(i+2), a.Dim(i+1), 1, b.D(i))
```

## Nón co rút được

::: theorem thm:lexh-cone-contractible (Nón co rút được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Một cấu xạ phức $f\colon A \to B$ trong một phạm trù cộng tính là một tương đương đồng luân đúng khi $\operatorname{cone}(f)$ co rút được.
:::

::: proof
Cho $h$ là một đồng luân với $dh + hd = 1$ trên $\operatorname{cone}(f)$. Nó có bốn thành phần:
$$ h(a, b) = (pa + gb,\ ta + qb) $$
với $p\colon A^{i+1} \to A^i$, $g\colon B^i \to A^i$, $t\colon A^{i+1} \to B^{i-1}$ và $q\colon B^i \to B^{i-1}$, với mọi $i$. Ta tính
$$ \begin{aligned} dh(a, b) &= \bigl(-dpa - dgb,\ fpa + fgb + dta + dqb\bigr), \\ hd(a, b) &= \bigl(-pda + gfa + gdb,\ -tda + qfa + qdb\bigr) . \end{aligned} $$ {#eq:lexh-contraction}
Tổng là $(a, b)$. So sánh các số hạng có $b$ ở thành phần thứ nhất: $gd = dg$, nên $g\colon B \to A$ là một cấu xạ phức. Các số hạng có $a$ ở thành phần thứ nhất cho $gf - 1 = dp + pd$. Các số hạng có $b$ ở thành phần thứ hai cho $1 - fg = dq + qd$. Vậy $g$ là một nghịch đảo của $f$ trong $\mathsf{K}(\mathcal{A})$.

Ngược lại, cho $g$ là một cấu xạ phức với $gf - 1 = dp + pd$ và $1 - fg = dq + qd$. Đặt $h_0(a, b) = (pa + gb,\ qb)$. Đây là $h$ với $t = 0$, và @eq:lexh-contraction cho
$$ dh_0 + h_0d = 1 + N, \qquad N(a, b) = \bigl(0,\ (fp + qf)a\bigr) . $$
Ở đây $N^2 = 0$. Hơn nữa, $dh_0 + h_0d$ giao hoán với $d$, vì $d(dh_0 + h_0d) = dh_0d = (dh_0 + h_0d)d$. Vậy $N$ giao hoán với $d$. Đặt $h = h_0(1 - N)$. Khi đó
$$ dh + hd = (dh_0 + h_0d)(1 - N) = (1 + N)(1 - N) = 1 . $$
Vậy $\operatorname{cone}(f)$ co rút được.
:::

Cần hiệu chỉnh bằng $N$ vì hai đồng luân $p$ và $q$ được chọn độc lập với nhau. Vậy các nón co rút được thuộc về các tương đương đồng luân, và các nón acyclic thuộc về các tựa đẳng cấu.

::: check chk:lexh-cone
1. Cho $A$ là một phức trong một phạm trù abel. Nón của $0\colon A \to 0$ là gì, và nón của $0\colon 0 \to A$ là gì?
2. Cho $P$ là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $-1$ và $0$, với tựa đẳng cấu $f\colon P \to \mathbb{Z}/2$. Viết $\operatorname{cone}(f)$. Nó có acyclic không, và nó có co rút được không?
3. Điều gì hỏng với $d(a, b) = (da,\ fa + db)$?
:::

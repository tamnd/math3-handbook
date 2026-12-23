---
title: "Cặp khớp"
source: content/A10-homological-algebra/08-spectral-sequences/03-spsq-couples.md
source_hash: "86d20a30"
translator: agent
reviewed_by: ""
---

## Một tam giác thay cho nhiều dãy

Cho $C$ là một phức các môđun với một chuỗi các phức con $F^pC \supseteq F^{p+1}C$ với $p \in \mathbb{Z}$. Với mỗi $p$ có dãy khớp dài của $0 \to F^{p+1}C \to F^pC \to F^pC/F^{p+1}C \to 0$. Mỗi nhóm của các phức con xuất hiện trong hai dãy như vậy. Đặt
$$ D^{p,q} = H^{p+q}(F^pC) , \qquad E^{p,q} = H^{p+q}(F^pC/F^{p+1}C) . $$ {#eq:spsq-filtered-couple}
Khi đó mọi dãy này ghép lại thành một tam giác các môđun song phân bậc.

::: definition def:spsq-exact-couple (Cặp khớp) {lean="none: Mathlib không có các cặp khớp"}
Một **cặp khớp** gồm hai môđun $D$ và $E$ và ba đồng cấu
$$ D \xrightarrow{\ i\ } D \xrightarrow{\ j\ } E \xrightarrow{\ k\ } D \xrightarrow{\ i\ } D $$ {#eq:spsq-couple}
sao cho $\operatorname{im} i = \ker j$, $\operatorname{im} j = \ker k$ và $\operatorname{im} k = \ker i$. *Vi phân* của nó là $d = jk\colon E \to E$.
:::

Vì $kj = 0$, ta có $dd = j(kj)k = 0$. Với @eq:spsq-filtered-couple, $i$ được cảm sinh bởi các phép nhúng, $j$ bởi các phép chiếu, và $k$ là cấu xạ nối. *Song bậc* của một đồng cấu là cặp số mà nó làm thay đổi $(p, q)$. Ở đây song bậc là $(-1, 1)$ với $i$, $(0, 0)$ với $j$ và $(1, 0)$ với $k$. Vậy $d$ có song bậc $(1, 0)$, đúng như $d_1$ phải có.

::: theorem thm:spsq-derived-couple (Cặp dẫn xuất) {lean="none: phát biểu dùng các cặp khớp, mà Mathlib không có"}
Cho $(D, E, i, j, k)$ là một cặp khớp. Đặt $D' = iD$, và cho $E' = \ker d/\operatorname{im} d$. Khi đó
$$ i'(y) = i(y), \qquad j'(ix) = [jx], \qquad k'[e] = ke $$ {#eq:spsq-derived}
là các đồng cấu được định nghĩa tốt, và $(D', E', i', j', k')$ lại là một cặp khớp.
:::

::: proof
*Ánh xạ $j'$.* Vì $d(jx) = jkjx = 0$, phần tử $jx$ có một lớp. Nếu $ix = ix'$, thì $x - x' \in \ker i = \operatorname{im} k$. Vậy $jx - jx' \in jkE = \operatorname{im} d$, và hai lớp bằng nhau.

*Ánh xạ $k'$.* Nếu $de = 0$, thì $ke \in \ker j = iD = D'$. Nếu $e = de'$, thì $ke = kjke' = 0$.

*Tính khớp tại $D'$ thứ nhất.* Một phần tử của $\ker i'$ là một phần tử của $iD \cap \ker i = \ker j \cap \operatorname{im} k$. Vậy nó là $ke$ với $jke = 0$, và đây chính là các phần tử $k'[e]$.

*Tính khớp tại $D'$ thứ hai.* Ta có $j'(ix) = 0$ đúng khi $jx = jke$ với một $e \in E$ nào đó. Điều này nghĩa là $x \in \operatorname{im} k + \ker j = \ker i + iD$. Đó cũng chính là $ix \in i(iD) = i'D'$.

*Tính khớp tại $E'$.* Ta có $k'j'(ix) = kjx = 0$. Nếu $k'[e] = ke = 0$, thì $e = jx$ với một $x$ nào đó, và $[e] = j'(ix)$.
:::

*Cặp dẫn xuất* có một vi phân $d' = j'k'$ trên $E'$, và ta lại có thể lấy cặp dẫn xuất của nó. Vậy một cặp khớp $(D, E)$ cho một dãy các cặp $(D_r, E_r)$ với $r \geq 1$, với $D_1 = D$ và $E_1 = E$, và đối đồng điều của $(E_r, d_r)$ là $E_{r+1}$. Đây là một dãy phổ bắt đầu ở $a = 1$. @fig:spsq-couple cho thấy bước này.

::: figure fig:spsq-couple {fig=a10-spsq-couple width=0.95}
Một cặp khớp và cặp dẫn xuất của nó. $D$ mới là ảnh của $i$, và $E$ mới là đối đồng điều của $d = jk$. Ánh xạ $j'$ trước hết đi ngược lại theo $i$, rồi đi theo $j$.
:::

Xét song bậc, $j'$ đi từ vị trí của $ix$ trở lại vị trí của $x$. Vậy $j'$ có song bậc của $j$ cộng với $(1, -1)$, còn $i'$ và $k'$ có song bậc của $i$ và $k$. Sau $r - 1$ bước, song bậc của $j_r$ là $(r - 1, 1 - r)$, và $d_r = j_rk_r$ có song bậc $(r, 1 - r)$. Đây là quy tắc @eq:spsq-bidegree. Mọi điều trong mục này đúng trong một phạm trù abel, với các phủ của Chương 1 thay cho các phần tử.

## Các trang trong một bước

::: proposition prop:spsq-explicit (Các trang ở dạng tường minh) {lean="none: phát biểu dùng các cặp khớp, mà Mathlib không có"}
Cho $i^{r-1}$ là hợp thành $(r-1)$ lần của $i$. Cặp thứ $r$ là $D_r = i^{r-1}D$ và
$$ E_r = k^{-1}(i^{r-1}D) \,/\, j(\ker i^{r-1}) . $$ {#eq:spsq-explicit}
Vi phân $d_r[e]$ được tìm như sau: viết $ke = i^{r-1}x$, và lấy $[jx]$.
:::

@exr:spsq-one-step yêu cầu chứng minh. Quy tắc này giải thích phép sửa trong @eq:spsq-corrected. Với một phức có lọc, cho $e$ là lớp của một phần tử $c \in F^pC$ với $dc \in F^{p+1}C$. Khi đó $ke$ là lớp của $dc$ trong $H(F^{p+1}C)$. Lớp này ở trong ảnh của $i^{r-1}$ đúng khi có $b \in F^{p+1}C$ với $d(c - b) \in F^{p+r}C$. Trong trường hợp này $d_r[e]$ là lớp của $d(c - b)$. Vậy một phần tử sống đến trang $r$ khi một phép sửa từ các tầng sau làm cho vi phân của nó rơi xuống $r$ tầng.

::: example ex:spsq-bockstein (Cặp Bockstein của một nhóm cấp bốn)
Cho $C$ là một phức các nhóm abel không xoắn và $\ell$ là một số nguyên tố. Dãy @eq:lexh-n với $n = \ell$ cho một cặp khớp với $D = \bigoplus_n H^n(C)$ và $E = \bigoplus_n H^n(C/\ell C)$. Ở đây $i$ là phép nhân với $\ell$, $j$ là phép rút gọn và $k$ là cấu xạ nối. Chỉ có một phân bậc, và mọi $d_r$ tăng nó thêm $1$. Vi phân $d_1$ là đồng cấu Bockstein của @prop:lexh-bockstein.

Lấy $\ell = 2$ và cho $C$ là $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ ở các bậc $0$ và $1$, như trong @ex:lexh-four. Khi đó $D = \mathbb{Z}/4$ ở bậc $1$, và $E$ có một phần tử sinh $e$ ở bậc $0$ và một phần tử sinh $f$ ở bậc $1$. Ta có $j(1) = f$ và $kf = 0$. Vì $4 = 2 \cdot 2$, ta cũng có $ke = 2$.

*Trang 1.* $d_1e = j(2) = 2f = 0$. Vậy $E_2 = E$, và $D_2 = 2D = \{0, 2\}$.

*Trang 2.* $ke = 2 = i(1)$, nên $d_2e = [j(1)] = f$. Vi phân $d_2$ là một đẳng cấu, và $E_3 = 0$.

Vậy đồng cấu Bockstein không nhìn thấy nhóm $\mathbb{Z}/4$, nhưng trang thứ hai thì có. Nếu mọi $H^n(C)$ là hữu hạn sinh, thì các trang tìm ra toàn bộ phần xoắn có cấp là một lũy thừa của $\ell$ (@exr:spsq-bockstein-torsion).
:::

## Các phức trên một trường

Trên một trường, ta có thể nói nhiều hơn. Cho $C$ là một phức các không gian vectơ có tổng số chiều hữu hạn, với các phức con $C = F^sC \supseteq F^{s+1}C \supseteq \cdots \supseteq F^tC = 0$. *Tầng* của một phần tử $c \neq 0$ là số $p$ lớn nhất với $c \in F^pC$. Một cơ sở của $C$ là *thích hợp* nếu mỗi $F^pC$ được sinh bởi các phần tử cơ sở nằm trong nó, và nếu mỗi phần tử của cơ sở nằm trong một $C^n$ nào đó.

::: proposition prop:spsq-adapted (Một phức có lọc trên một trường) {lean="none: phát biểu dùng dãy phổ của một phức có lọc trong một phạm trù abel, mà Mathlib không có"}
Phức $C$ có một cơ sở thích hợp sao cho $d$ gửi mỗi phần tử của nó đến $0$ hoặc đến một phần tử khác của nó, và gửi các phần tử khác nhau không đi đến $0$ đến các phần tử khác nhau. Với $r \geq 1$, số chiều của $E_r^{p,q}$ là số phần tử cơ sở của tầng $p$ ở bậc $p + q$ không thuộc một cặp $x \mapsto y$ nào có hai tầng chênh nhau ít hơn $r$.
:::

::: proof
Chọn một cơ sở thích hợp $v_1, \dots, v_m$ trong đó các tầng không tăng. *Số hạng cuối* của một phần tử là $v_t$ với $t$ lớn nhất xuất hiện trong nó. Đi qua cơ sở theo thứ tự này. Với $v_i$, bắt đầu bằng $x_i = v_i$. Chừng nào $dx_i \neq 0$ có cùng số hạng cuối với $dx_h$ với một $h < i$ nào đó, hãy trừ đi khỏi $x_i$ một bội của $x_h$ sao cho số hạng này triệt tiêu. Số hạng cuối của $dx_i$ mỗi lần chuyển đến một chỉ số nhỏ hơn, nên việc này kết thúc. Bây giờ $x_i$ là $v_i$ cộng với một tổ hợp của các phần tử trước đó, vốn nằm trong cùng tầng hoặc trong một tầng sau. Vậy $x_1, \dots, x_m$ là thích hợp.

Cho $S$ là tập các $i$ với $dx_i \neq 0$, và cho $v_{\lambda(i)}$ là số hạng cuối của $dx_i$. Các số $\lambda(i)$ với $i \in S$ là khác nhau. Vậy ta có thể thay $x_{\lambda(i)}$ bằng $dx_i$ với mọi $i \in S$, và cơ sở vẫn thích hợp. Ảnh của $d$ có cơ sở gồm mọi $dx_i$ với $i \in S$. Nó cũng được sinh bởi các $dx_h$ với những $h \in S$ không bị thay, vì $d(dx_i) = 0$. Vậy không có gì trong $S$ bị thay, và cơ sở mới có tính chất thứ nhất.

Từ đó, $C$ là một tổng trực tiếp của các phức có lọc với một hoặc hai phần tử cơ sở, và các cặp khớp cùng các cặp dẫn xuất của chúng tương thích với tổng trực tiếp. Một phần tử $x$ đơn lẻ với $dx = 0$ có $k = 0$, nên nó ở lại trên mọi trang. Với một cặp $dx = y$ có các tầng $p$ và $p + r$, nhóm $H(F^sC)$ được sinh bởi lớp của $y$ với $p < s \leq p + r$, và nó bằng $0$ với mọi $s$ khác. Nếu $r = 0$, thì $E_1 = 0$. Nếu $r \geq 1$, thì $k[x] = [y] = i^{r-1}[y]$, trong đó $[y]$ cuối cùng ở trong $H(F^{p+r}C)$. Theo @prop:spsq-explicit, $d_1, \dots, d_{r-1}$ bằng $0$, và $d_r$ gửi lớp của $x$ đến lớp của $y$.
:::

::: algorithm alg:spsq-pages (Các trang của một phức có lọc trên một trường hữu hạn)
Đầu vào: một phức trên $\mathbb{F}_\ell$ với một cơ sở thích hợp $v_1, \dots, v_m$ trong đó các tầng không tăng, và các hệ số của mỗi $dv_i$. Đầu ra: các cặp $(i, t)$ của chứng minh, và do đó số chiều của mọi trang.

1. Với $i = 1, \dots, m$, cho $w = dv_i$.
2. Chừng nào $w \neq 0$ và có một vectơ đã lưu có cùng số hạng cuối, hãy trừ đi khỏi $w$ một bội của nó sao cho số hạng này triệt tiêu.
3. Nếu $w \neq 0$, hãy lưu $w$ dưới chỉ số $t$ của số hạng cuối của nó, và viết ra cặp $(i, t)$. Cặp này bị xóa bởi $d_r$, trong đó $r$ là tầng của $v_t$ trừ đi tầng của $v_i$.
:::

```go file=examples/A10/spsq/pages.go region=reduce
for i, w := range c.D {
    w = slices.Clone(w)
    t := last(w)
    for t >= 0 && stored[t] != nil {
        subtract(w, stored[t], w[t], c.P)
        t = last(w)
    }
    if t >= 0 {
        stored[t] = normalize(w, c.P)
        pairs = append(pairs, Pair{i, t})
    }
}
```

Phép khử ở đây là phép khử thông thường, với một thứ tự cố định của các hàng và các cột. Vậy một phép khử chứa mọi trang. Điều này là riêng của các trường. Với các nhóm abel hữu hạn, tệp `couple.go` lấy cặp dẫn xuất của một cặp khớp từng bước một, như trong @thm:spsq-derived-couple. Các bài kiểm thử chạy cả hai chương trình trên $500$ phức có lọc ngẫu nhiên, và số chiều của mọi cột của mọi trang đều trùng nhau.

::: check chk:spsq-couples
1. Tìm cặp dẫn xuất của một cặp có $E = 0$. Trong trường hợp này $i$ là gì?
2. Trong @ex:spsq-bockstein, thay $4$ bằng $8$. Vi phân nào khác $0$?
3. Chạy @alg:spsq-pages bằng tay trên phức @eq:spsq-opening. Bạn dùng thứ tự nào của cơ sở, và tìm được những cặp nào?
:::

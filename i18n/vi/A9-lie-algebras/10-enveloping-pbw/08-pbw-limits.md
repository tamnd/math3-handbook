---
title: "Lý thuyết đi tiếp ở đâu"
source: content/A9-lie-algebras/10-enveloping-pbw/08-pbw-limits.md
source_hash: "0c0f15fa"
translator: agent
reviewed_by: ""
---

## Đặc số p

Cho $k$ có đặc số $p > 0$. Định lý PBW vẫn đúng, nhưng tâm của $U(L)$ trở nên lớn hơn nhiều. Lý do là một phép tính.

::: lemma lem:pbw-p-power (Các lũy thừa của $\operatorname{ad} x$)
Cho $A$ là một đại số trên một trường có đặc số $p$, và cho $x, u \in A$. Khi đó $(\operatorname{ad} x)^p u = x^pu - ux^p$.
:::

::: proof
Ánh xạ $\operatorname{ad} x$ là hiệu $\lambda - \rho$ của phép nhân trái $\lambda$ và phép nhân phải $\rho$ với $x$. Hai ánh xạ này giao hoán, nên định lý nhị thức áp dụng được. Với $0 < i < p$ hệ số $\binom pi$ chia hết cho $p$. Vậy $(\lambda - \rho)^p = \lambda^p + (-1)^p\rho^p = \lambda^p - \rho^p$. Với $p = 2$ bước cuối dùng $1 = -1$.
:::

::: lean lem:pbw-p-power
:::

::: proposition prop:pbw-char-p (Các phần tử mới trong tâm) {lean="none: needs the PBW theorem to show the elements are new, which Mathlib does not have"}
Cho $k$ có đặc số $p$, trong đó cho phép $p = 2$.

1. Các phần tử $e^p$, $f^p$ và $h^p - h$ nằm trong tâm của $U(\mathfrak{sl}_2)$.
2. $U(\mathfrak{sl}_2)$ là một môđun tự do hạng $p^3$ trên đại số con giao hoán sinh bởi ba phần tử này.
:::

::: proof
1. Theo bổ đề, $e^p$ nằm trong tâm khi $(\operatorname{ad} e)^p = 0$ trên $\mathfrak{sl}_2$, vì $\mathfrak{sl}_2$ sinh ra $U(\mathfrak{sl}_2)$. Ánh xạ $\operatorname{ad} e$ đưa $f \mapsto h \mapsto -2e \mapsto 0$. Vậy $(\operatorname{ad} e)^3 = 0$, và điều này đủ cho $p \ge 3$. Với $p = 2$ ta có $-2e = 0$, nên đã có $(\operatorname{ad} e)^2 = 0$. Lập luận cho $f$ cũng như vậy, với $e \mapsto -h \mapsto -2f \mapsto 0$. Ánh xạ $\operatorname{ad} h$ có các trị riêng $2, 0, -2$ trên $e, h, f$. Chúng nằm trong $\mathbb{F}_p$, ở đó $a^p = a$ theo định lý Fermat. Vậy $(\operatorname{ad} h)^p = \operatorname{ad} h$ trên $\mathfrak{sl}_2$, và $h^p - h$ nằm trong tâm.
2. Xét các tích
$$ (f^p)^a (h^p - h)^b (e^p)^c \, f^ih^je^l \qquad \text{với } a, b, c \ge 0 \text{ và } 0 \le i, j, l < p . $$
Hạng tử cao nhất của một tích như vậy trong $\operatorname{gr} U(\mathfrak{sl}_2) = k[f, h, e]$ là $f^{pa+i}h^{pb+j}e^{pc+l}$, theo @lem:pbw-leading. Bằng phép chia có dư, mỗi đơn thức của $k[f, h, e]$ xuất hiện đúng một lần. Vậy các tích là một cơ sở của $U(\mathfrak{sl}_2)$, theo quy nạp trên bậc. Vậy $p^3$ phần tử $f^ih^je^l$ là một cơ sở trên đại số con.
:::

Trong đặc số $0$ tâm chỉ là $k[c]$ (@exr:pbw-center-sl2), và $U(\mathfrak{sl}_2)$ còn xa mới hữu hạn trên nó. Trong đặc số $p$ cách dựng tương tự dùng được cho một đại số Lie $L$ gồm các ma trận $n \times n$ chứa lũy thừa ma trận $x^{[p]}$ của mỗi $x \in L$. Theo bổ đề trong $\mathfrak{gl}_n$, $(\operatorname{ad} x)^p = \operatorname{ad} x^{[p]}$ trên $L$. Vậy $x^p - x^{[p]}$, với $x^p$ được lập trong $U(L)$, nằm trong tâm của $U(L)$. Với $\mathfrak{sl}_2$, $e^{[p]} = f^{[p]} = 0$ và $h^{[p]} = h$.

## Một cơ sở của đại số Lie tự do

Công thức Witt cho các số chiều $\ell_m$, nhưng không cho cơ sở nào. Người ta biết các cơ sở của $\mathcal{L}(X)$ gồm các móc lặp của các chữ cái ở mọi bậc. Chúng được gọi là các cơ sở Hall, và các móc trong chúng được chọn bằng một quy tắc trên một tập hợp có thứ tự các cây. Ta không chứng minh rằng chúng tồn tại, và ta không dùng điều đó. Chứng minh có trong [@hall1950].

## Đối đồng điều

Vì các $L$-môđun là các môđun trên một vành, các phương pháp của đại số đồng điều áp dụng được cho chúng. Các nhóm $\operatorname{Ext}$ của các $U(L)$-môđun, với $k$ là môđun tầm thường, định nghĩa đối đồng điều của đại số Lie $L$. Bổ đề Whitehead của Chương 5 (@prop:ssla-whitehead) là một phát biểu về nhóm thứ nhất trong các nhóm này. A10 Đại số đồng điều trình bày chúng. Ở đó định lý PBW cho một giải thức của $k$ gồm các $U(L)$-môđun tự do.

::: check chk:pbw-limits
1. Với $p = 2$, chứng tỏ trực tiếp rằng chính $h$ nằm trong tâm của $U(\mathfrak{sl}_2)$.
2. Cho $L$ có cơ sở $x, y$ với $[x, y] = y$ trên một trường có đặc số $p$. Tìm trong tâm của $U(L)$ hai phần tử có bậc $p$.
3. Cho $k$ có đặc số $0$. Chứng tỏ rằng $e^m$, $m \ge 1$, không nằm trong tâm của $U(\mathfrak{sl}_2)$.
:::

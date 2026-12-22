---
title: "Đầy đủ hóa"
source: content/A7-commutative-algebra/08-completion-artin-rees/03-acmp-completion.md
source_hash: "71e71ce7"
translator: agent
reviewed_by: ""
---

Thương $M/I^nM$ ghi lại một phần tử của $M$ sai khác một phần tử của $I^nM$. Các thương này tạo thành một tháp $\cdots \to M/I^3M \to M/I^2M \to M/IM$, với các toàn cấu tự nhiên (@fig:acmp-inverse-limit). Đó là một hệ ngược theo nghĩa của A5, @def:igal-inverse-limit, gồm các môđun hoặc các vành.

::: definition def:acmp-completion (Đầy đủ hóa $I$-adic)
**Đầy đủ hóa $I$-adic** của một $A$-môđun $M$ là giới hạn ngược
$$ \hat{M} = \varprojlim M/I^nM = \Big\{ (x_n)_{n \ge 1} : x_n \in M/I^nM , \; x_{n+1} \mapsto x_n \text{ với mọi } n \Big\} . $$
Với $M = A$, đây là một vành $\hat{A}$, với các phép toán trên từng thành phần, và $\hat{M}$ là một $\hat{A}$-môđun qua $(a_n)(x_n) = (a_nx_n)$.
:::

::: lean def:acmp-completion
:::

::: figure fig:acmp-inverse-limit {fig=a7-acmp-inverse-limit width=0.7}
Tháp các vành $A/I^n$ cùng các toàn cấu tự nhiên giữa chúng, và đầy đủ hóa $\hat{A}$ ở trên cùng. Một phần tử của $\hat{A}$ ứng với một phần tử trên mỗi tầng, và các phần tử này tương thích với nhau.
:::

Ánh xạ tự nhiên $M \to \hat{M}$ gửi $x$ tới dãy các lớp của nó. Hạt nhân của nó là
$$ \ker(M \to \hat{M}) = \bigcap_{n \ge 1} I^nM , $$ {#eq:acmp-kernel}
nên nó đơn ánh đúng khi tôpô $I$-adic của $M$ là Hausdorff. Phép chiếu $\hat{M} \to M/I^nM$ là toàn ánh, vì bản thân $M$ đã chiếu lên $M/I^nM$. Một phần tử của $\hat{M}$ được cho bởi một dãy $m_1, m_2, \dots$ các phần tử của $M$ với $m_{n+1} - m_n \in I^nM$, và hai dãy như vậy cho cùng một phần tử khi $m_n - m'_n \in I^nM$ với mọi $n$. Nói riêng, một tổng vô hạn $\sum_{n \ge 0} y_n$ với $y_n \in I^nM$ xác định một phần tử của $\hat{M}$.

Hai trường hợp cực biên rất có ích. Nếu $I^n = 0$ với một $n$ nào đó, thì tháp là hằng từ đó trở đi, và $\hat{M} = M$. Nếu $I = A$, thì mọi thương đều bằng $0$, và $\hat{M} = 0$.

::: lemma lem:acmp-compare (Đầy đủ hóa theo một bộ lọc khác)
Cho $(M_n)$ là một bộ lọc của $M$ sao cho có một $c \ge 0$ với $I^nM \subseteq M_n$ và $M_{n+c} \subseteq I^nM$ với mọi $n$. Khi đó ánh xạ tự nhiên $\hat{M} \to \varprojlim M/M_n$ là một đẳng cấu.
:::

::: proof
Các bao hàm thức $I^nM \subseteq M_n$ cho ánh xạ $(x_n) \mapsto (x_n \bmod M_n)$. Theo chiều ngược lại, $M_{n+c} \subseteq I^nM$ cho các ánh xạ $M/M_{n+c} \to M/I^nM$. Chúng gửi $(y_n)$ tới dãy có thành phần $y_{n+c} \bmod I^nM$. Cả hai ánh xạ hợp đều gửi một dãy về chính nó, vì các thành phần của dãy tương thích với nhau.
:::

::: lean lem:acmp-compare
:::

Theo chứng minh của @prop:acmp-same-topology, mọi bộ lọc $I$-ổn định đều thỏa mãn điều kiện này.

## Chuỗi lũy thừa và số nguyên $p$-adic

::: proposition prop:acmp-power-series (Chuỗi lũy thừa như một đầy đủ hóa)
Với mọi vành $A$, đầy đủ hóa của $A[x_1, \dots, x_n]$ theo $(x_1, \dots, x_n)$ là vành $A[[x_1, \dots, x_n]]$ các chuỗi lũy thừa hình thức.
:::

::: proof
Đặt $\mathfrak{a} = (x_1, \dots, x_n)$. Iđêan $\mathfrak{a}^m$ gồm các đa thức mà mọi hạng tử đều có bậc ít nhất $m$. Vậy mỗi lớp modulo $\mathfrak{a}^m$ có đúng một đại diện có bậc nhỏ hơn $m$. Một dãy tương thích là một dãy các đa thức $s_m$ có bậc nhỏ hơn $m$, trong đó $s_m$ là $s_{m+1}$ bỏ đi các hạng tử bậc $m$. Điều này cũng như một tổng hình thức các hạng tử, tức một chuỗi lũy thừa $f$ với các phần cắt cụt $s_m$ (@fig:acmp-power-series). Các hạng tử bậc nhỏ hơn $m$ của một tổng hay một tích chỉ phụ thuộc vào các hạng tử như vậy của các nhân tử, nên các phép toán khớp nhau.
:::

::: lean prop:acmp-power-series
:::

::: figure fig:acmp-power-series {fig=a7-acmp-power-series width=0.75}
Chuỗi lũy thừa $1/(1 - x) = 1 + x + x^2 + \cdots$ trong $k[[x]]$. Các phần cắt cụt của nó là một điểm trên mỗi tầng $k[x]/(x^n)$ của tháp. Mỗi mũi tên bỏ đi hạng tử bậc cao nhất.
:::

Ta tính toán với một chuỗi lũy thừa đến một bậc cố định. Nghịch đảo của $f = f_0 + f_1x + \cdots$ tồn tại đúng khi $f_0$ khả nghịch. Các hệ số của nó lần lượt được suy ra từ $f g = 1$.

::: algorithm alg:acmp-power-series (Nghịch đảo của một chuỗi lũy thừa cắt cụt)
Đầu vào: một số nguyên tố $p$, một số nguyên $m \ge 1$, và $f$ modulo $x^m$ trên trường $\mathbb{F}_p$, với $f_0 \neq 0$. Đầu ra: $g$ modulo $x^m$ với $fg = 1$.

1. Đặt $g_0 = f_0^{-1}$.
2. Với $n = 1, \dots, m - 1$, đặt $g_n = -g_0(f_1g_{n-1} + f_2g_{n-2} + \dots + f_ng_0)$.
:::

```go file=examples/A7/completion/completion.go region=power-series
g[0] = inv
for n := 1; n < len(f); n++ {
    var s int64 // the coefficient of x^n in f*g without the term f_0*g_n
    for i := 1; i <= n; i++ {
        s = (s + f[i]*g[n-i]) % p
    }
    g[n] = (p - s) % p * inv % p // so that the coefficient of x^n in f*g is 0
}
```

Với $\mathbb{Z}$ và $I = (p)$, đầy đủ hóa là vành $\mathbb{Z}_p$ các số nguyên $p$-adic, theo định nghĩa của nó trong A5. Mỗi $x_n \in \mathbb{Z}/p^n$ có đúng một đại diện $c_0 + c_1p + \dots + c_{n-1}p^{n-1}$ với các chữ số $0 \le c_j < p$, và $x_{n+1}$ giữ lại các chữ số của $x_n$. Vậy một số nguyên $p$-adic là một dãy chữ số, viết là $c_0 + c_1p + c_2p^2 + \cdots$. Một số nguyên $b$ nguyên tố với $p$ khả nghịch modulo mọi $p^n$, nên $\mathbb{Z}_p$ chứa địa phương hóa $\mathbb{Z}_{(p)}$, gồm các phân số $a/b$ với $p \nmid b$.

::: algorithm alg:acmp-digits (Các chữ số $p$-adic của một phân số)
Đầu vào: một số nguyên tố $p$, các số nguyên $a$ và $b$ với $p \nmid b$, và $n \ge 0$. Đầu ra: $n$ chữ số đầu tiên của $a/b$ trong $\mathbb{Z}_p$. Lặp lại $n$ lần:

1. Xuất chữ số $c$ với $0 \le c < p$ và $bc \equiv a \pmod p$.
2. Thay $a$ bởi $(a - bc)/p$.
:::

Bước này đúng, vì $a/b = c + p\,a'/b$ với $a' = (a - bc)/p$. Với $1/3$ trong $\mathbb{Z}_5$, các giá trị của $a$ là $1, -1, -2, -1, -2, \dots$, và các chữ số là $2, 3, 1, 3, 1, \dots$. Các chữ số của một phân số tuần hoàn từ một chỗ nào đó trở đi: vì $|a'| \le \max(|a|, |b|)$, số $a$ chỉ nhận hữu hạn giá trị. Ngược lại, các chữ số tuần hoàn từ một chỗ nào đó trở đi cho một phân số. Nếu một khối $l$ chữ số với giá trị $u$ lặp lại, tổng của nó là $u(1 + p^l + p^{2l} + \cdots) = u/(1 - p^l)$, còn các chữ số đứng trước chỉ thêm vào một số nguyên và một nhân tử $p^j$. Một căn bậc hai của $-1$ trong $\mathbb{Z}_5$ không hữu tỉ, nên các chữ số $2, 1, 2, 1, 3, 4, \dots$ của nó không bao giờ trở nên tuần hoàn.

## Đầy đủ hóa là đầy đủ

::: definition def:acmp-complete-local (Vành địa phương đầy đủ)
Một $A$-môđun $M$ là đầy đủ $I$-adic khi $M \to \hat{M}$ là một đẳng cấu. Một **vành địa phương đầy đủ** là một vành địa phương $A$ với iđêan tối đại $\mathfrak{m}$ và đầy đủ $\mathfrak{m}$-adic.
:::

::: lean def:acmp-complete-local
:::

Vậy một môđun đầy đủ là Hausdorff, và mọi tổng $\sum y_n$ với $y_n \in I^nM$ có đúng một giá trị trong $M$. Bản thân $\hat{M}$ có đầy đủ không? Tôpô của nó cho bởi các môđun con $I^n\hat{M}$. Ta phải so sánh chúng với hạt nhân của các ánh xạ $\hat{M} \to M/I^nM$, và ở đây iđêan phải hữu hạn sinh.

::: proposition prop:acmp-complete (Đầy đủ hóa là đầy đủ)
Cho $I$ là một iđêan hữu hạn sinh của $A$, và $M$ là một $A$-môđun bất kỳ. Với mọi $n \ge 1$, hạt nhân của $\hat{M} \to M/I^nM$ là $I^n\hat{M}$, nên
$$ \hat{M}/I^n\hat{M} \cong M/I^nM . $$ {#eq:acmp-same-quotients}
Môđun $\hat{M}$ đầy đủ $I$-adic. Vành $\hat{A}$ đầy đủ $I\hat{A}$-adic.
:::

::: proof
Ảnh của $I^n\hat{M}$ trong $M/I^nM$ bằng $0$. Ngược lại, cho $\xi$ thuộc hạt nhân, được cho bởi $m_1, m_2, \dots$ với $m_{j+1} - m_j \in I^jM$. Ta có thể lấy $m_n = 0$. Đặt $I^n = (b_1, \dots, b_s)$. Với $j \ge n$, ta có $I^jM = I^nI^{j-n}M$, nên
$$ m_{j+1} - m_j = \sum_{i=1}^{s} b_i\, y_{ij} \qquad \text{với } y_{ij} \in I^{j-n}M . $$
Tổng $\eta_i = \sum_{j \ge n} y_{ij}$ xác định một phần tử của $\hat{M}$. Khi đó $\sum_i b_i\eta_i$ và $\xi$ trùng nhau trong mọi $M/I^mM$, vì cả hai đều là lớp của $\sum_{n \le j < l} (m_{j+1} - m_j) = m_l$ với $l$ đủ lớn. Vậy $\xi = \sum_i b_i\eta_i \in I^n\hat{M}$.

Theo @eq:acmp-same-quotients, các tháp của $M$ và của $\hat{M}$ là một, và $\hat{M}$ ánh xạ đẳng cấu lên giới hạn của chính tháp của nó. Với $\hat{A}$, lưu ý rằng $I^n\hat{A} = (I\hat{A})^n$.
:::

::: lean prop:acmp-complete
:::

Trong một vành Noether, mọi iđêan đều hữu hạn sinh, nên ở đó mệnh đề luôn áp dụng được. Với một iđêan không hữu hạn sinh, $\hat{M}$ có thể không đầy đủ. Ta không chứng minh điều này ở đây.

::: proposition prop:acmp-local (Đầy đủ hóa theo một iđêan tối đại)
Cho $\mathfrak{m}$ là một iđêan tối đại của một vành $A$, và $\hat{A}$ là đầy đủ hóa $\mathfrak{m}$-adic.

1. Vành $\hat{A}$ là vành địa phương. Iđêan tối đại của nó là hạt nhân của $\hat{A} \to A/\mathfrak{m}$, và trường thặng dư của nó là $A/\mathfrak{m}$.
2. Nếu $\mathfrak{m}$ hữu hạn sinh, thì iđêan tối đại là $\mathfrak{m}\hat{A}$, và $\hat{A}$ là một vành địa phương đầy đủ.
:::

::: proof
Cho $\mathfrak{n}$ là hạt nhân của toàn cấu $\hat{A} \to A/\mathfrak{m}$. Đó là một iđêan thực sự, và $\hat{A}/\mathfrak{n} \cong A/\mathfrak{m}$. Cho $a = (a_n)$ là một phần tử nằm ngoài $\mathfrak{n}$. Iđêan nguyên tố duy nhất của $A/\mathfrak{m}^n$ là $\mathfrak{m}/\mathfrak{m}^n$, và $a_n$ không nằm trong nó. Vậy $a_n$ khả nghịch, với nghịch đảo $b_n$. Nghịch đảo là duy nhất, nên các $b_n$ tương thích, và $(b_n)$ là nghịch đảo của $a$. Như vậy mọi phần tử nằm ngoài $\mathfrak{n}$ đều khả nghịch, và $\hat{A}$ là vành địa phương với iđêan tối đại $\mathfrak{n}$ (A6, @prop:flen-local-ideal). Phần 2 là @prop:acmp-complete, với $n = 1$, cho iđêan $\mathfrak{n} = \mathfrak{m}\hat{A}$.
:::

::: lean prop:acmp-local
:::

Vậy $\mathbb{Z}_p$ là một vành địa phương đầy đủ với iđêan tối đại $(p)$ và trường thặng dư $\mathbb{F}_p$, và $k[[x_1, \dots, x_n]]$ là một vành như vậy với trường thặng dư $k$. Với mọi iđêan tối đại $\mathfrak{m}$, phép địa phương hóa $A \to A_{\mathfrak{m}}$ cho các đẳng cấu $A/\mathfrak{m}^n \cong A_{\mathfrak{m}}/\mathfrak{m}^nA_{\mathfrak{m}}$, vì $A/\mathfrak{m}^n$ vốn đã là vành địa phương. Vậy $A$ và $A_{\mathfrak{m}}$ có cùng một đầy đủ hóa.

::: check chk:acmp-completion
1. Cho ba thành phần đầu tiên của dãy ứng với $1/3$ trong $\mathbb{Z}_5$, và kiểm tra chúng.
2. Tìm nghịch đảo của $1 + 2x + x^2$ trong $\mathbb{F}_3[[x]]$ modulo $x^4$.
3. Tìm đầy đủ hóa của $k[x]$ theo $I = (x^2)$ và theo $I = (1)$.
:::

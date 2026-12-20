---
title: Dãy khớp
source: content/A4-rings/08-modules/06-modh-exact.md
source_hash: "e565f5de"
translator: agent
reviewed_by: ""
---

## Dãy khớp của các môđun

A2, Chương 2 định nghĩa [[exact-sequence|dãy khớp]] của các không gian vectơ (@def:quo-exact-sequence). Định nghĩa chỉ dùng hạt nhân và ảnh, nên nó dùng được cho môđun. Một dãy các đồng cấu
$$ \cdots \to M_{i-1} \xrightarrow{\ f_{i-1}\ } M_i \xrightarrow{\ f_i\ } M_{i+1} \to \cdots $$
là khớp tại $M_i$ khi $\operatorname{im} f_{i-1} = \ker f_i$, và là khớp khi nó khớp tại mỗi môđun ở giữa. Một [[short-exact-sequence|dãy khớp ngắn]] là một dãy khớp
$$ 0 \to N \xrightarrow{\ f\ } M \xrightarrow{\ g\ } P \to 0 . $$
Tính khớp tại $N$ nói rằng $f$ là đơn ánh, tính khớp tại $P$ nói rằng $g$ là toàn ánh, và tính khớp tại $M$ nói rằng $\operatorname{im} f = \ker g$. Vậy $N$ là một bản sao của một môđun con của $M$, và $P \cong M/f(N)$ theo định lý đẳng cấu thứ nhất.

::: example ex:modh-exact (Dãy khớp ngắn)
1. Với một môđun con $N$ của $M$, phép nhúng và ánh xạ thương cho $0 \to N \to M \to M/N \to 0$.
2. Với một đồng cấu $\varphi: M \to N$, dãy $0 \to \ker\varphi \to M \to N \to \operatorname{coker}\varphi \to 0$ là khớp.
3. Với $n \geq 1$, dãy $0 \to \mathbb{Z} \xrightarrow{\ n\ } \mathbb{Z} \to \mathbb{Z}/n \to 0$ là khớp, trong đó ánh xạ thứ nhất là phép nhân với $n$ và ánh xạ thứ hai là phép rút gọn modulo $n$. @fig:modh-exact vẽ nó với $n = 3$.
4. Dãy $0 \to \mathbb{Z}/2 \xrightarrow{\ f\ } \mathbb{Z}/4 \xrightarrow{\ g\ } \mathbb{Z}/2 \to 0$ với $f(x) = 2x$ và $g(x) = x$ modulo $2$ là khớp.
5. Với hai môđun, $0 \to N \xrightarrow{\ \iota_1\ } N \oplus P \xrightarrow{\ p_2\ } P \to 0$ là khớp.
:::

::: figure fig:modh-exact {fig=a4-modh-exact width=0.85}
Dãy khớp ngắn $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/3 \to 0$. Trên: các số nguyên. Giữa: ảnh của chúng qua phép nhân với $3$, các bội của $3$, giữa các số nguyên. Dưới: ba lớp modulo $3$. Ảnh của ánh xạ thứ nhất là lớp của $0$, hạt nhân của ánh xạ thứ hai.
:::

## Dãy chẻ ra

Các ví dụ 3 và 5 trông giống nhau: trong mỗi ví dụ, môđun ở giữa được dựng từ hai đầu. Trong ví dụ 5 nó là tổng trực tiếp của chúng. Trong ví dụ 3 thì không: $\mathbb{Z}$ không đẳng cấu với $\mathbb{Z} \oplus \mathbb{Z}/n$ khi $n \geq 2$, vì $\mathbb{Z}$ không có phần tử khác không $a$ nào với $na = 0$.

::: definition def:modh-split (Dãy khớp chẻ ra)
Một dãy khớp ngắn $0 \to N \xrightarrow{f} M \xrightarrow{g} P \to 0$ là một **dãy khớp chẻ ra**, hay *chẻ ra*, khi có một đồng cấu $s: P \to M$ với $g s = \mathrm{id}_P$.
:::

::: lean def:modh-split
:::

::: theorem thm:modh-split (Bổ đề chẻ ra)
Với một dãy khớp ngắn $0 \to N \xrightarrow{f} M \xrightarrow{g} P \to 0$ của các $R$-môđun, các điều sau tương đương.

1. Có một đồng cấu $s: P \to M$ với $gs = \mathrm{id}_P$.
2. Có một đồng cấu $r: M \to N$ với $rf = \mathrm{id}_N$.
3. Có một đẳng cấu $h: N \oplus P \to M$ với $h(n, 0) = f(n)$ và $g(h(n, p)) = p$ với mọi $n \in N$, $p \in P$.
:::

::: proof
3 kéo theo 1 và 2. Đặt $s(p) = h(0, p)$, sao cho $gs(p) = p$. Đặt $r = p_1 h^{-1}$, trong đó $p_1(n, p) = n$. Khi đó $rf(n) = p_1 h^{-1} h(n, 0) = n$.

1 kéo theo 3. Đặt $h(n, p) = f(n) + s(p)$. Nó là một đồng cấu, $h(n, 0) = f(n)$, và $g h(n, p) = gf(n) + gs(p) = 0 + p = p$, vì $gf = 0$. Nó là đơn ánh: nếu $f(n) + s(p) = 0$, áp dụng $g$ để được $p = 0$, và khi đó $f(n) = 0$ cho $n = 0$. Nó là toàn ánh: với $m \in M$ đặt $p = g(m)$. Khi đó $g(m - s(p)) = p - p = 0$, nên $m - s(p) = f(n)$ với một $n$ nào đó, theo tính khớp tại $M$, và $m = h(n, p)$.

Việc 2 kéo theo 3 là @exr:modh-splitting-lemma. Bài tập đó dựng $h^{-1}(m) = (r(m), g(m))$.
:::

::: lean thm:modh-split
:::

Vậy một dãy khớp ngắn chẻ ra khi và chỉ khi môđun ở giữa là tổng trực tiếp của hai đầu, theo một cách khớp với các ánh xạ. Khi đó $f(N)$ là một hạng tử trực tiếp của $M$, với phần bù $s(P)$.

::: example ex:modh-split (Các dãy chẻ ra và các dãy không chẻ ra)
1. Trên một trường mọi dãy khớp ngắn đều chẻ ra (A2, @prop:quo-split): một cơ sở của $P$ được nâng lên $M$, và phép nâng xác định $s$.
2. Dãy $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ không chẻ ra khi $n \geq 2$. Một ánh xạ $s: \mathbb{Z}/n \to \mathbb{Z}$ bằng không, vì $\mathbb{Z}$ không có phần tử khác không nào bị $n$ triệt tiêu. Vậy $gs = 0 \neq \mathrm{id}$.
3. Dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ của @ex:modh-exact không chẻ ra. Một ánh xạ $s$ với $gs = \mathrm{id}$ sẽ biến $1$ thành một phần tử $y$ cấp $2$ với $g(y) = 1$. Nhưng $2$ là phần tử cấp $2$ duy nhất trong $\mathbb{Z}/4$, và $g(2) = 0$. Dãy láng giềng $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ của nó thì chẻ ra. @fig:modh-split vẽ hai dãy cạnh nhau.
:::

::: figure fig:modh-split {fig=a4-modh-split width=0.85}
Hai dãy khớp ngắn có cùng hai đầu $\mathbb{Z}/2$. Trái: môđun ở giữa $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ có một phần tử cấp $2$ nằm trên mỗi phần tử của đầu bên phải, và mũi tên nét đứt chọn một phần tử, một phép chẻ. Phải: trong $\mathbb{Z}/4$ các phần tử nằm trên $1$ là $1$ và $3$, cả hai đều có cấp $4$, nên không đồng cấu nào chọn được một trong hai.
:::

Tính chất phổ dụng của môđun tự do cho một lớp lớn các dãy chẻ ra.

::: proposition prop:modh-free-splits (Dãy kết thúc ở một môđun tự do thì chẻ ra)
Nếu $P$ tự do, thì mọi dãy khớp ngắn $0 \to N \to M \xrightarrow{g} P \to 0$ đều chẻ ra, và $M \cong N \oplus P$.
:::

::: proof
Cho $(e_i)$ là một cơ sở của $P$. Vì $g$ là toàn ánh, chọn $m_i \in M$ với $g(m_i) = e_i$. Theo @thm:modh-free-universal có một đồng cấu $s: P \to M$ với $s(e_i) = m_i$. Khi đó $gs$ và $\mathrm{id}_P$ bằng nhau trên cơ sở, nên $gs = \mathrm{id}_P$ theo tính duy nhất trong cùng định lý đó.
:::

::: lean prop:modh-free-splits
:::

Chẳng hạn, cho $\varphi: M \to \mathbb{Z}^k$ là một đồng cấu toàn ánh giữa các nhóm abel. Khi đó $M \cong \ker\varphi \oplus \mathbb{Z}^k$. Chương 9 dùng điều này để tách phần tự do ra khỏi một môđun trên một miền iđêan chính.

::: check chk:modh-exact
1. Dãy $0 \to \mathbb{Z}/3 \xrightarrow{f} \mathbb{Z}/9 \xrightarrow{g} \mathbb{Z}/3 \to 0$, với $f(x) = 3x$ và $g(x) = x$ modulo $3$, có khớp không? Nó có chẻ ra không?
2. Dãy $0 \to \mathbb{Z}/2 \xrightarrow{f} \mathbb{Z}/6 \xrightarrow{g} \mathbb{Z}/3 \to 0$, với $f(x) = 3x$ và $g(x) = x$ modulo $3$, có khớp không? Nó có chẻ ra không?
3. Cho $\varphi: \mathbb{Z}^3 \to \mathbb{Z}$, $\varphi(a, b, c) = a + b + c$. Tìm một phép chẻ $s$, và một cơ sở của $\ker\varphi$.
:::

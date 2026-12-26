---
title: Nhóm abel trong thực hành
source: content/A3-groups/08-abelian-groups/06-fab-applications.md
source_hash: "6a7772a1"
translator: agent
reviewed_by: ""
---

Mọi phần tử khả nghịch modulo 7 đều là một lũy thừa của 3:
$$ 3^1 = 3, \quad 3^2 = 2, \quad 3^3 = 6, \quad 3^4 = 4, \quad 3^5 = 5, \quad 3^6 = 1 \pmod 7 . $$
Vậy $U(7)$ là nhóm cyclic cấp 6. Modulo 8, mọi phần tử khả nghịch $u$ đều có $u^2 = 1$, vì $1^2 = 1$, $3^2 = 9$, $5^2 = 25$ và $7^2 = 49$ đều bằng $1$ modulo 8. Vậy $U(8)$ không cyclic, và $U(8) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. Mục này tìm cấu trúc của mọi nhóm $U(n)$. Công cụ chính là cấp lớn nhất của một phần tử.

## Số mũ

::: definition def:fab-exponent (Số mũ)
**Số mũ của nhóm** hữu hạn $G$ là số nguyên nhỏ nhất $m \geq 1$ sao cho $g^m = e$ với mọi $g \in G$. Theo lối viết cộng, điều kiện là $mg = 0$.
:::

::: lean def:fab-exponent
:::

Số mũ là bội chung nhỏ nhất của cấp các phần tử, vì $g^m = e$ khi và chỉ khi cấp của $g$ chia hết $m$ (@prop:grp-order-divides). Theo định lý Lagrange (@thm:cos-lagrange), mọi cấp đều chia hết $|G|$, nên số mũ chia hết $|G|$. Số mũ của $S_3$ là $\operatorname{lcm}(1, 2, 3) = 6 = |S_3|$, nhưng $S_3$ không có phần tử cấp 6. Với nhóm abel, điều này không thể xảy ra.

::: proposition prop:fab-exponent-element (Số mũ là một cấp)
Cho $G$ là một nhóm abel hữu hạn với các nhân tử bất biến $d_1 \mid \dots \mid d_t$. Khi đó số mũ của $G$ là $d_t$, và $G$ có một phần tử cấp $d_t$. Vậy $G$ cyclic khi và chỉ khi số mũ của nó là $|G|$.
:::

::: proof
Viết $G = \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$. Mỗi $d_i$ chia hết $d_t$, nên $d_t g = 0$ với mọi $g$, và số mũ chia hết $d_t$. Phần tử $(0, \dots, 0, 1)$ có cấp $d_t$, nên số mũ là $d_t$. Nhóm là cyclic khi nó có một phần tử cấp $|G|$, tức là khi $d_t = |G|$.
:::

::: lean prop:fab-exponent-element
:::

@exr:fab-exponent-element cho một chứng minh thứ hai, không dùng định lý cấu trúc.

## Các nhóm hữu hạn các phần tử khả nghịch trong một trường

Các nhóm $U(p)$ với $p$ nguyên tố là các phần tử khác không của trường $\mathbb{Z}/p$ với phép nhân. Ta dùng một sự kiện về đa thức trên một trường $F$: một đa thức bậc $e \geq 1$ với hệ số trong $F$ có nhiều nhất $e$ nghiệm trong $F$.

::: proposition prop:fab-field-cyclic (Nhóm con hữu hạn của một trường là cyclic)
Cho $F$ là một trường, và cho $H$ là một nhóm con hữu hạn của nhóm $F^\times$ gồm các phần tử khác không của $F$ với phép nhân. Khi đó $H$ là cyclic. Nói riêng, $U(p)$ là cyclic với mọi số nguyên tố $p$.
:::

::: proof
Nhóm $H$ là abel. Cho $e$ là số mũ của nó. Mọi $h \in H$ đều thỏa mãn $h^e = 1$, nên nó là một nghiệm của $x^e - 1$. Đa thức này có nhiều nhất $e$ nghiệm, nên $|H| \leq e$. Vì $e$ chia hết $|H|$, ta được $e = |H|$, và $H$ là cyclic theo @prop:fab-exponent-element.
:::

::: lean prop:fab-field-cyclic
:::

Một phần tử sinh của $U(p)$ được gọi là một *căn nguyên thủy* modulo $p$. Chứng minh cho thấy căn nguyên thủy tồn tại, nhưng không tìm ra nó. Trong thực hành, ta lần lượt thử $2, 3, \dots$: $a$ là một căn nguyên thủy khi và chỉ khi $a^{(p-1)/q} \neq 1$ với mọi số nguyên tố $q$ chia hết $p - 1$. Với $p = 7$, các số nguyên tố đó là $2$ và $3$, và $3^3 = 6$ và $3^2 = 2$, nên $3$ là một căn nguyên thủy, như ở đầu mục. Số $2$ thì không, vì $2^3 = 1$.

## Các nhóm phần tử khả nghịch

Theo @cor:sdp-units-crt, nếu $n = 2^a p_1^{a_1} \cdots p_k^{a_k}$ với các số nguyên tố lẻ phân biệt $p_i$, thì
$$ U(n) \cong U(2^a) \times U(p_1^{a_1}) \times \dots \times U(p_k^{a_k}) . $$
Vậy chỉ cần tìm $U(p^k)$ với các lũy thừa nguyên tố. Nhóm $U(p^k)$ có $\varphi(p^k) = p^{k-1}(p - 1)$ phần tử (@def:euler-phi).

::: proposition prop:fab-units-structure (Các nhóm phần tử khả nghịch modulo một lũy thừa nguyên tố)
1. Nếu $p$ là một số nguyên tố lẻ và $k \geq 1$, thì $U(p^k)$ là nhóm cyclic cấp $p^{k-1}(p - 1)$.
2. $U(2)$ tầm thường và $U(4) \cong \mathbb{Z}/2$. Với $k \geq 3$,
   $$ U(2^k) = \langle -1 \rangle \times \langle 5 \rangle \cong \mathbb{Z}/2 \times \mathbb{Z}/2^{k-2} . $$
:::

::: lean prop:fab-units-structure
:::

Chứng minh phần 1 cần cấp của $1 + p$.

::: lemma lem:fab-one-plus-p (Các lũy thừa của $1 + p$)
Cho $p$ là một số nguyên tố lẻ. Với mọi $j \geq 0$,
$$ (1 + p)^{p^j} \equiv 1 + p^{j+1} \pmod{p^{j+2}} . $$
:::

::: proof
Với $j = 0$, cả hai vế đều là $1 + p$. Giả sử $(1 + p)^{p^j} = 1 + p^{j+1} u$ với $u \equiv 1 \pmod p$. Nâng cả hai vế lên lũy thừa $p$ bằng định lý nhị thức:
$$ (1 + p^{j+1} u)^p = 1 + p \cdot p^{j+1} u + \binom{p}{2} p^{2j+2} u^2 + \dots + p^{p(j+1)} u^p . $$
Vì $p$ lẻ, $p$ chia hết $\binom{p}{2} = p(p-1)/2$, nên số hạng thứ ba chia hết cho $p^{2j+3}$. Các số hạng sau chia hết cho $p^{3j+3}$. Cả hai số mũ đều lớn hơn hoặc bằng $j + 3$. Vậy lũy thừa đó bằng $1 + p^{j+2} u$ modulo $p^{j+3}$, và $p^{j+2} u \equiv p^{j+2}$ modulo $p^{j+3}$, vì $u \equiv 1 \pmod p$.
:::

::: lean lem:fab-one-plus-p
:::

::: proof
Chứng minh @prop:fab-units-structure. Phần 1. Nếu $k = 1$, đây là @prop:fab-field-cyclic. Cho $k \geq 2$. Theo @lem:fab-one-plus-p với $j = k - 1$, $(1 + p)^{p^{k-1}} \equiv 1 \pmod{p^k}$, và với $j = k - 2$, $(1 + p)^{p^{k-2}} \equiv 1 + p^{k-1} \not\equiv 1 \pmod{p^k}$. Vậy cấp của $1 + p$ trong $U(p^k)$ chia hết $p^{k-1}$ và không chia hết $p^{k-2}$. Nó bằng $p^{k-1}$.

Cho $g$ là một căn nguyên thủy modulo $p$, và cho $m$ là cấp của $g$ trong $U(p^k)$. Nếu $g^m \equiv 1 \pmod{p^k}$, thì điều đó cũng đúng modulo $p$, nên $p - 1$ chia hết $m$. Theo @prop:grp-order-of-power, $h = g^{m/(p-1)}$ có cấp $p - 1$ trong $U(p^k)$. Các cấp $p - 1$ và $p^{k-1}$ của $h$ và $1 + p$ nguyên tố cùng nhau, và $U(p^k)$ là abel, nên $h(1 + p)$ có cấp $p^{k-1}(p - 1)$ (@prop:sdp-order-lcm). Đây là $|U(p^k)|$, nên $U(p^k)$ là cyclic.

Phần 2. $U(2) = \{1\}$ và $U(4) = \{1, 3\}$. Với $k \geq 3$, @exr:fab-units-two cho thấy $5$ có cấp $2^{k-2}$ modulo $2^k$. Mọi lũy thừa của $5$ đều bằng $1$ modulo 4, và có đúng $2^{k-2}$ lớp dư modulo $2^k$ bằng $1$ modulo 4. Vậy $\langle 5 \rangle$ là tập các lớp dư này. Phần tử khả nghịch $-1$ bằng $3$ modulo 4, nên $\langle -1 \rangle \cap \langle 5 \rangle = \{1\}$. Hai nhóm con có $2 \cdot 2^{k-2} = 2^{k-1} = |U(2^k)|$ tích, và $U(2^k)$ là abel. Theo @thm:sdp-internal-direct, $U(2^k)$ là tích trực tiếp trong của chúng.
:::

::: corollary cor:fab-units-cyclic (Khi nào $U(n)$ cyclic?)
Nhóm $U(n)$ là cyclic khi và chỉ khi $n$ là $1$, $2$, $4$, $p^k$ hoặc $2p^k$ với một số nguyên tố lẻ $p$ và $k \geq 1$.
:::

::: proof
Với các $n$ này, nhóm là cyclic theo @prop:fab-units-structure, vì $U(2p^k) \cong U(2) \times U(p^k) \cong U(p^k)$. Một nhóm cyclic có nhiều nhất một phần tử cấp 2. Nếu $n$ không nằm trong danh sách, thì hoặc $8$ chia hết $n$, hoặc $n = m_1 m_2$ với $m_1, m_2 \geq 3$ nguyên tố cùng nhau. Trong trường hợp thứ nhất, $U(2^a)$ với $a \geq 3$ là một thừa số, và nó có ba phần tử cấp 2. Trong trường hợp thứ hai, $U(n) \cong U(m_1) \times U(m_2)$, và $-1$ là một phần tử cấp 2 trong mỗi thừa số, vì $m_i \geq 3$. Nếu $x$ và $y$ có cấp 2, thì $(x, 1)$, $(1, y)$ và $(x, y)$ là ba phần tử cấp 2 trong tích. Trong cả hai trường hợp, $U(n)$ không cyclic.
:::

::: lean cor:fab-units-cyclic
:::

@fig:fab-units tô đậm các số $n \leq 60$ mà $U(n)$ là cyclic. Chúng thưa dần khi $n$ tăng, vì phần lớn các $n$ lớn là tích của hai thừa số nguyên tố cùng nhau và lớn hơn hoặc bằng 3.

::: figure fig:fab-units {fig=a3-fab-units width=0.8}
Các số $n \leq 60$. Ô của $n$ được tô đậm khi $U(n)$ là cyclic, tức là khi $n$ là $1$, $2$, $4$, $p^k$ hoặc $2p^k$ với một số nguyên tố lẻ $p$.
:::

::: example ex:fab-units (Các nhóm phần tử khả nghịch)
1. $U(72) \cong U(8) \times U(9) \cong (\mathbb{Z}/2 \times \mathbb{Z}/2) \times \mathbb{Z}/6$. Các ước sơ cấp là $2, 2, 2, 3$, các nhân tử bất biến là $2, 2, 6$, và số mũ là $6$. Vậy $u^6 \equiv 1 \pmod{72}$ với mọi $u$ nguyên tố cùng nhau với 72, mạnh hơn định lý Euler $u^{24} \equiv 1$.
2. $U(100) \cong U(4) \times U(25) \cong \mathbb{Z}/2 \times \mathbb{Z}/20$, với số mũ 20. Vậy $u^{20} \equiv 1 \pmod{100}$ với $u$ nguyên tố cùng nhau với 10, và hai chữ số cuối của $u^{20}$ là $01$.
3. $U(54) \cong U(2) \times U(27)$ là nhóm cyclic cấp 18. Có thể kiểm tra rằng $5$ sinh ra nó.
:::

Định lý Euler (@prop:euler-theorem) nói rằng $u^{\varphi(n)} \equiv 1 \pmod n$. Các ví dụ cho thấy số mũ của $U(n)$, thường nhỏ hơn nhiều so với $\varphi(n)$, cũng dùng được. Số mũ của $U(n)$ được gọi là hàm Carmichael của $n$.

::: check chk:fab-applications
1. Tìm số mũ của $\mathbb{Z}/4 \times \mathbb{Z}/6 \times \mathbb{Z}/10$, và một phần tử có cấp đó.
2. Chứng minh rằng $2$ là một căn nguyên thủy modulo 11.
3. Viết $U(45)$ và $U(50)$ thành tích các nhóm cyclic, và xác định nhóm nào là cyclic.
:::

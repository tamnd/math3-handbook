---
title: Hàm Carmichael
source: content/T1-elementary-number-theory/02-primitive-roots/06-ord-carmichael.md
source_hash: "489e0102"
translator: agent
reviewed_by: ""
---

Modulo 15 không có căn nguyên thủy, và mọi phần tử khả nghịch đều có $a^4 \equiv 1$, dù $\varphi(15) = 8$. Với các môđun không có căn nguyên thủy, số mũ của Euler quá lớn. Số mũ tốt nhất có một tên gọi.

::: definition def:ord-carmichael (Hàm Carmichael)
Cho $n \geq 2$. **Hàm Carmichael** $\lambda_C(n)$ là số $e \geq 1$ nhỏ nhất sao cho $a^e \equiv 1 \pmod n$ với mọi phần tử khả nghịch $a$ modulo $n$.
:::

::: lean def:ord-carmichael
:::

Phần lớn các sách viết $\lambda(n)$. Tập này viết $\lambda_C(n)$, vì Chương 5 dùng $\lambda(n)$ cho hàm Liouville. Theo @prop:ord-divides, $a^e \equiv 1$ với mọi phần tử khả nghịch khi và chỉ khi mọi cấp đều chia hết $e$. Vậy $\lambda_C(n)$ là bội chung nhỏ nhất của các cấp của các phần tử khả nghịch, và nó chia hết $\varphi(n)$.

::: proposition prop:ord-carmichael-formula (Tính hàm Carmichael)
1. Với một số nguyên tố lẻ $p$ và $k \geq 1$, $\lambda_C(p^k) = \varphi(p^k) = p^{k-1}(p - 1)$. Ngoài ra $\lambda_C(2) = 1$, $\lambda_C(4) = 2$, và $\lambda_C(2^k) = 2^{k-2}$ với $k \geq 3$.
2. Nếu $\gcd(m, n) = 1$, thì $\lambda_C(mn) = \operatorname{lcm}(\lambda_C(m), \lambda_C(n))$.
3. Có một phần tử khả nghịch modulo $n$ có cấp $\lambda_C(n)$.

Vậy $\lambda_C(n) = \varphi(n)$ khi và chỉ khi $n$ có một căn nguyên thủy.
:::

::: proof
1. Khi $n$ có một căn nguyên thủy, cấp $\varphi(n)$ của nó là một trong các cấp, nên $\lambda_C(n) = \varphi(n)$. Với $2^k$ và $k \geq 3$, mọi phần tử khả nghịch đều có $a^{2^{k-2}} \equiv 1$, và 5 có cấp $2^{k-2}$, theo @prop:ord-two-power.
2. Theo @thm:zn-crt-map, các phần tử khả nghịch modulo $mn$ tương ứng với các cặp gồm một phần tử khả nghịch modulo $m$ và một phần tử khả nghịch modulo $n$. Một phần tử khả nghịch $a$ có $a^e \equiv 1 \pmod{mn}$ khi và chỉ khi $a^e \equiv 1$ modulo $m$ và modulo $n$. Vậy $a^e \equiv 1$ với mọi phần tử khả nghịch modulo $mn$ khi và chỉ khi $\lambda_C(m) \mid e$ và $\lambda_C(n) \mid e$.
3. Viết $n = q_1 \cdots q_r$ với các lũy thừa nguyên tố $q_i$ đôi một nguyên tố cùng nhau. Theo phần 1, mỗi $q_i$ có một phần tử khả nghịch $g_i$ cấp $\lambda_C(q_i)$. Theo định lý phần dư Trung Hoa có một $a$ với $a \equiv g_i \pmod{q_i}$ với mỗi $i$. Cấp của nó modulo $n$ là bội chung nhỏ nhất của các cấp của nó modulo các $q_i$, bằng $\lambda_C(n)$ theo phần 2.

Khẳng định cuối suy ra từ phần 3: $\lambda_C(n) = \varphi(n)$ nói rằng có một phần tử khả nghịch có cấp $\varphi(n)$.
:::

Một số giá trị:

$$
\begin{array}{c|ccccccccc} n & 8 & 12 & 15 & 16 & 20 & 24 & 65 & 105 & 561 \\ \hline \varphi(n) & 4 & 4 & 8 & 8 & 8 & 8 & 48 & 48 & 320 \\ \lambda_C(n) & 2 & 2 & 4 & 4 & 4 & 2 & 12 & 12 & 80 \end{array}
$$

Với $561 = 3 \cdot 11 \cdot 17$, $\lambda_C(561) = \operatorname{lcm}(2, 10, 16) = 80$. Vì 80 chia hết $560$, mọi phần tử khả nghịch đều có $a^{560} \equiv 1 \pmod{561}$, như thể 561 là một số nguyên tố. Carmichael tìm ra số này năm 1910, và Chương 11 nghiên cứu những số như vậy, chúng đánh lừa phép thử Fermat. Modulo 24, $\lambda_C(24) = 2$, nên mọi phần tử khả nghịch là nghịch đảo của chính nó.

Hàm Carmichael cũng cho số mũ tốt nhất cho RSA. Nếu $n = pq$ và $ed \equiv 1 \pmod{\lambda_C(n)}$, thì $(m^e)^d \equiv m$ với mọi phần tử khả nghịch $m$, vì $m^{ed} = m \cdot (m^{\lambda_C(n)})^t \equiv m$. Ở đây $\lambda_C(pq) = \operatorname{lcm}(p - 1, q - 1)$, nhỏ hơn $\varphi(pq) = (p - 1)(q - 1)$, vì cả hai thừa số đều chẵn.

::: check chk:ord-carmichael
1. Hãy tính $\lambda_C(100)$ và $\lambda_C(1001)$, với $1001 = 7 \cdot 11 \cdot 13$.
2. Hãy tìm một phần tử khả nghịch modulo 15 có cấp 4.
3. Hãy chỉ ra rằng $a^{12} \equiv 1 \pmod{65}$ với mọi $a$ nguyên tố cùng nhau với 65.
:::

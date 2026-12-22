---
title: Tổng trực tiếp và tích trực tiếp
source: content/A4-rings/08-modules/04-modh-direct-sums.md
source_hash: "2537d068"
translator: agent
reviewed_by: ""
---

## Tổng trực tiếp ngoài

::: definition def:modh-direct-sum (Tổng trực tiếp của các môđun)
Cho $M_1, \dots, M_k$ là các $R$-môđun. **Tổng trực tiếp của các môđun** $M_1 \oplus \dots \oplus M_k$ là tập các bộ $(m_1, \dots, m_k)$ với $m_i \in M_i$, với phép cộng và phép nhân với vô hướng theo từng thành phần.
:::

::: lean def:modh-direct-sum
:::

Các tiên đề đúng theo từng thành phần. Môđun $R^n$ là tổng trực tiếp của $n$ bản sao của $R$. Với hai môđun, các ánh xạ
$$ \iota_1(m) = (m, 0), \quad \iota_2(n) = (0, n), \quad p_1(m, n) = m, \quad p_2(m, n) = n $$
là các đồng cấu, với $p_1 \iota_1 = \mathrm{id}$, $p_2 \iota_2 = \mathrm{id}$ và $\iota_1 p_1 + \iota_2 p_2 = \mathrm{id}$.

Với một họ vô hạn $(M_i)_{i \in I}$ có hai cách dựng. *Tích trực tiếp* $\prod_i M_i$ là tập mọi họ $(m_i)_{i \in I}$. Tổng trực tiếp $\bigoplus_i M_i$ là môđun con gồm các họ chỉ có hữu hạn $m_i \neq 0$. Với một họ hữu hạn, hai cách dựng là một. Môđun các đa thức $R[x]$ là tổng trực tiếp của đếm được bản sao của $R$, mỗi bản cho một lũy thừa của $x$. Môđun các chuỗi lũy thừa $R[[x]]$ là tích trực tiếp.

## Tổng trực tiếp trong

Thường thì một môđun là tổng trực tiếp của hai môđun con của chính nó. Phép kiểm tra là phép kiểm tra của A2 cho không gian con.

::: proposition prop:modh-internal (Tổng trực tiếp trong)
Cho $N$ và $K$ là các môđun con của $M$ với $N + K = M$ và $N \cap K = 0$. Khi đó $\alpha: N \oplus K \to M$, $\alpha(n, k) = n + k$, là một đẳng cấu. Mỗi $m \in M$ bằng $n + k$ với đúng một cặp $n \in N$, $k \in K$.
:::

::: proof
Ánh xạ $\alpha$ là một đồng cấu, và nó là toàn ánh vì $N + K = M$. Nếu $\alpha(n, k) = 0$, thì $n = -k$ nằm trong $N \cap K = 0$, nên $n = k = 0$. Vậy $\alpha$ là đơn ánh (@prop:modh-kernel-image). Câu cuối phát biểu lại rằng $\alpha$ là một song ánh.
:::

::: lean prop:modh-internal
:::

Khi $N + K = M$ và $N \cap K = 0$ ta viết $M = N \oplus K$, và gọi nó là một tổng trực tiếp trong. Khi đó $K$ là một *phần bù* của $N$, và $N$ là một *hạng tử trực tiếp* của $M$.

::: example ex:modh-z6 (Số nguyên modulo 6)
Trong $\mathbb{Z}/6$ cho $N = \{0, 3\}$ và $K = \{0, 2, 4\}$. Chúng là các môđun con, $N \cap K = 0$, và $N + K$ có $2 \cdot 3 = 6$ phần tử, nên $N + K = \mathbb{Z}/6$. Vậy $\mathbb{Z}/6 = N \oplus K \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$. @fig:modh-direct-sum xếp sáu phần tử thành một lưới. Đây là định lý phần dư Trung Hoa của Chương 7 trong ngôn ngữ môđun.
:::

::: figure fig:modh-direct-sum {fig=a4-modh-direct-sum width=0.55}
Các phần tử của $\mathbb{Z}/6$ trong một lưới có hai hàng và ba cột. Mỗi phần tử $x$ nằm ở hàng của phần của nó trong $N = \{0, 3\}$ và ở cột của phần của nó trong $K = \{0, 2, 4\}$, sao cho $x$ là tổng của nhãn hàng và nhãn cột.
:::

## Hạng tử trực tiếp

Trên một trường, mọi không gian con đều có một phần bù (A2, Chương 4). Trên một vành điều này không đúng.

::: example ex:modh-not-summand (Môđun con không có phần bù)
1. Môđun con $2\mathbb{Z}$ của $\mathbb{Z}$ không có phần bù. Một phần bù $K$ sẽ là một nhóm con khác không, vì $2\mathbb{Z} \neq \mathbb{Z}$, nên $K = k\mathbb{Z}$ với $k \neq 0$. Khi đó $2k \in 2\mathbb{Z} \cap K$, và $2k \neq 0$.
2. Môđun con $\{0, 2\}$ của $\mathbb{Z}/4$ không có phần bù. Các môđun con duy nhất của $\mathbb{Z}/4$ là $0$, $\{0, 2\}$ và $\mathbb{Z}/4$, và không môđun con nào trong số đó vừa giao với $\{0, 2\}$ bằng $0$ vừa cộng với nó thành $\mathbb{Z}/4$.
:::

Mệnh đề sau nhận ra một hạng tử trực tiếp nhờ một ánh xạ trở lại lên nó.

::: proposition prop:modh-summand (Hạng tử trực tiếp và phép chiếu)
Một môđun con $N$ của $M$ là một hạng tử trực tiếp của $M$ khi và chỉ khi có một đồng cấu $p: M \to N$ với $p(n) = n$ với mọi $n \in N$. Khi đó $M = N \oplus \ker p$.
:::

::: proof
Nếu $M = N \oplus K$, viết $m = n + k$ và đặt $p(m) = n$. Ánh xạ này được xác định tốt theo @prop:modh-internal, nó là một đồng cấu, và $p(n) = n$ với $n \in N$. Ngược lại, cho $p$, và đặt $K = \ker p$. Mỗi $m$ bằng $p(m) + (m - p(m))$, với $p(m) \in N$ và $p(m - p(m)) = p(m) - p(m) = 0$. Vậy $N + K = M$. Nếu $n \in N \cap K$, thì $n = p(n) = 0$. Vậy $M = N \oplus K$.
:::

::: lean prop:modh-summand
:::

Một tổng trực tiếp cũng được cố định bởi các ánh xạ đi vào và đi ra. Một đồng cấu $M \oplus N \to P$ là một cặp đồng cấu $M \to P$ và $N \to P$, và một đồng cấu $P \to M \oplus N$ là một cặp $P \to M$ và $P \to N$. Viết bằng ký hiệu,
$$ \begin{gathered} \operatorname{Hom}_R(M \oplus N, P) \cong \operatorname{Hom}_R(M, P) \oplus \operatorname{Hom}_R(N, P), \\ \operatorname{Hom}_R(P, M \oplus N) \cong \operatorname{Hom}_R(P, M) \oplus \operatorname{Hom}_R(P, N) . \end{gathered} $$
Ánh xạ thứ nhất là $\varphi \mapsto (\varphi\iota_1, \varphi\iota_2)$ và ánh xạ thứ hai là $\psi \mapsto (p_1\psi, p_2\psi)$.

::: check chk:modh-direct-sums
1. Viết $\mathbb{Z}/10$ thành một tổng trực tiếp trong của hai môđun con khác không.
2. $\{(a, a) : a \in \mathbb{Z}\}$ có phải một hạng tử trực tiếp của $\mathbb{Z}^2$ không? Cho một phần bù hoặc chỉ ra rằng không có phần bù nào.
3. $\mathbb{Z}/4 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2$ có đúng không?
:::

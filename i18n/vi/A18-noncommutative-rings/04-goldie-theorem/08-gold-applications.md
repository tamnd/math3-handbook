---
title: "Ứng dụng"
source: content/A18-noncommutative-rings/04-goldie-theorem/08-gold-applications.md
source_hash: "38f4ab1a"
translator: agent
reviewed_by: ""
---

Định lý có ba hệ quả: các môđun xoắn trên các vành Goldie, các vành thương nguyên tố của các vành Noether nằm trong các vành ma trận, và một chứng minh thứ hai cho sự kiện các miền Noether là miền Ore.

## Xoắn

::: proposition prop:gold-torsion (Môđun con xoắn) {lean="none: Mathlib has no Goldie rings"}
Cho $R$ là một vành nửa nguyên tố Goldie trái, $C$ là tập các phần tử chính quy của nó, và $M$ là một $R$-môđun trái. Khi đó
$$ T(M) = \{ m \in M : cm = 0 \text{ với một } c \in C \} $$
là một môđun con của $M$.
:::

::: proof
Nếu $R = 0$, thì $M = 0$ và không có gì phải chứng minh. Cho $R \neq 0$. Theo @thm:gold-goldie, $C$ thỏa điều kiện Ore trái. Ta có $0 \in T(M)$, và $-m \in T(M)$ khi $m \in T(M)$. Cho $m, m' \in T(M)$ với $cm = 0$ và $c'm' = 0$, trong đó $c, c' \in C$. Điều kiện Ore cho $s' \in C$ và $r' \in R$ với $s' c = r' c'$. Phần tử $d = s'c$ chính quy, và $dm = s'cm = 0$, $dm' = r'c'm' = 0$. Vậy $d(m + m') = 0$. Tiếp theo, cho $r \in R$. Điều kiện Ore cho $s'' \in C$ và $r'' \in R$ với $s'' r = r'' c$. Khi đó $s''(rm) = r''cm = 0$, nên $rm \in T(M)$.
:::

Chứng minh chỉ dùng điều kiện Ore trái. Trên $\mathbb{Z}$, $T(M)$ là nhóm con xoắn thông thường. Trong $R$, chỉ có $0$ bị một phần tử chính quy triệt tiêu, nên $T(R) = 0$.

## Vành thương nguyên tố của vành Noether

Cho $R$ là Noether trái, và cho $P$ là một iđêan nguyên tố. Vành $R/P$ là nguyên tố theo câu cuối của @prop:prsr-elements, và nó là Noether trái, vì các iđêan trái của nó đến từ các iđêan trái của $R$ chứa $P$. Theo @prop:gold-goldie-rings[3], nó là Goldie trái. Theo @prop:gold-rank[2],
$$ R/P \subseteq Q(R/P) \cong M_n(D) , \qquad n = \operatorname{u.dim} R/P , $$
với một vành chia $D$. Vậy mỗi vành thương nguyên tố của một vành Noether trái là một vành con của một vành ma trận trên một vành chia. Với $R = M_2(\mathbb{Z})$, iđêan nguyên tố $0$ cho $M_2(\mathbb{Q})$, và iđêan nguyên tố $M_2(p\mathbb{Z})$ cho $R/P = M_2(\mathbb{F}_p)$, vành này là vành các thương của chính nó.

## Lại nói về miền Noether

Cho $R$ là một miền Noether trái. Nó là Goldie trái theo @prop:gold-goldie-rings[3], và nó là nguyên tố, vì $aRb = 0$ cho $ab = 0$. Các phần tử chính quy của nó là các phần tử khác không của nó. Vậy @thm:gold-goldie biến $R \setminus \{0\}$ thành một tập mẫu số trái, và $R$ là một miền Ore trái. Đây là một chứng minh thứ hai của @prop:oreq-noetherian-domain. Chứng minh ở Chương 2 thực chất là chiều đều trong một dạng khác: nếu $Ra \cap Rb = 0$, nó dựng một tổng trực tiếp vô hạn $Ra \oplus Rab \oplus Rab^2 \oplus \cdots$.

::: check chk:gold-applications

1. Cho $R = M_2(\mathbb{Z})$ và $M = M_2(\mathbb{Z}/2)$. Tìm $T(M)$.
2. Với iđêan nguyên tố $P = M_2(3\mathbb{Z})$ của $M_2(\mathbb{Z})$, tìm $n$ và $D$.
3. Vì sao $T(M)$ là một môđun con trên mọi vành mà trong đó các phần tử chính quy tạo thành một tập mẫu số trái?
:::

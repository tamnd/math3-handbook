---
title: Siêu lọc trong trường hợp tổng quát
source: content/F2-logic/02-boolean-algebras-sat/06-bool-zorn.md
source_hash: "fd3a7fa6"
translator: agent
reviewed_by: ""
---

## Bổ đề siêu lọc qua bổ đề Zorn {#sec:bool-zorn-link link=A2}

Mục này nối chương với [[zorns-lemma|bổ đề Zorn]] của A2 (@thm:fld-zorn), và phần còn lại của cuốn sách không phụ thuộc vào nó, trừ một lần dùng ở Chương 8. Mục này bỏ điều kiện “đếm được” khỏi @lem:bool-ultrafilter-exists, và do đó khỏi định lý Stone.

::: theorem thm:bool-ultrafilter-lemma (Bổ đề siêu lọc)
Cho $B$ là một đại số Boole. Mỗi lọc thực sự $F$ của $B$ nằm trong một siêu lọc.
:::

::: proof
Gọi $P$ là tập các lọc thực sự của $B$ chứa $F$, sắp thứ tự theo $\subseteq$. Tập này khác rỗng, vì $F \in P$. Cho $C$ là một xích khác rỗng trong $P$ và $G$ là hợp của các phần tử của nó. Hai phần tử của $G$ nằm trong hai phần tử $G_1$ và $G_2$ của $C$, và một trong hai lọc này chứa lọc kia vì $C$ là một xích. Vậy cả hai phần tử nằm trong cùng một lọc thực sự của $C$, và các điều kiện của một lọc đúng với $G$. Ngoài ra $0 \notin G$. Vậy $G \in P$, và $G$ là một cận trên của $C$. Theo bổ đề Zorn, $P$ có một phần tử tối đại $U$. Một lọc thực sự $U_1 \supseteq U$ cũng chứa $F$, nên nó thuộc $P$, và $U_1 = U$ theo tính tối đại. Vậy $U$ là một siêu lọc.
:::

::: lean thm:bool-ultrafilter-lemma
:::

Cùng với @thm:bool-stone, mỗi đại số Boole đẳng cấu với một đại số tập hợp. Chứng minh của @lem:bool-ultrafilter-exists đưa ra một danh sách các quyết định; bổ đề Zorn thay thế danh sách đó, và nó không cho phương pháp nào để tìm $U$.

Áp dụng bổ đề cho lọc gồm các tập con đối hữu hạn của một tập vô hạn $I$ trong $\mathcal{P}(I)$. Ta được một siêu lọc $U$ chứa mọi tập đối hữu hạn. Không tập hữu hạn nào thuộc $U$, vì phần bù của nó thì thuộc. Vậy $U$ không phải là lọc chính $\{A : i \in A\}$ của một điểm $i$: nó là một siêu lọc không chính. Chứng minh không cho mô tả nào của một siêu lọc như vậy của $\mathcal{P}(\mathbb{N})$, nhưng chúng tồn tại, và Chương 8 dùng chúng để xây dựng siêu tích.

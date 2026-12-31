---
title: "Tiếp theo là gì"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/09-divr-next.md
source_hash: "a857c3b9"
translator: agent
reviewed_by: ""
---

Không phải mọi đại số chia đều là một tích chéo. Trên các trường số, mọi đại số chia đều là đại số cyclic. Trong các bậc nguyên tố $2$ và $3$, mọi đại số chia đều là đại số cyclic; một bản thảo khẳng định rằng điều này đúng với bậc $5$, và với các số nguyên tố khác, chúng tôi chưa biết câu trả lời nào.

## Các đại số không phải tích chéo

Cho $D$ là một đại số chia tâm bậc $n$ trên $F$. Đại số $D$ là một tích chéo khi nó có một trường con $K$ với $[K : F] = n$ và $K$ có một nhóm gồm $n$ tự đẳng cấu với trường cố định $F$. Khi đó, theo @prop:divr-crossed-converse, $D$ đẳng cấu với một $(K, G, c)$ nào đó. Nếu không, $D$ là một **đại số không phải tích chéo** (noncrossed product).

::: theorem thm:divr-amitsur-noncrossed (Các đại số không phải tích chéo của Amitsur) {lean="none: stated without proof"}
Cho $n$ chia hết cho $8$, hoặc chia hết cho $p^2$ với một số nguyên tố lẻ $p$. Khi đó có một trường $F$ đặc số $0$ và một đại số chia tâm bậc $n$ trên $F$ là đại số không phải tích chéo.
:::

Amitsur chứng minh định lý này năm 1972 [@amitsur1972]. Đại số của ông là đại số chia tổng quát bậc $n$, được dựng từ các ma trận $n \times n$ có các phần tử là các biến độc lập. Ta không chứng minh định lý này. Theo @prop:divr-degree-two và @thm:divr-wedderburn-cubic, mọi đại số chia bậc $2$ hoặc $3$ đều là một tích chéo.

## Trường số

Trên một mở rộng hữu hạn $F$ của $\mathbb{Q}$, mọi đại số chia tâm đều là một đại số cyclic $(K/F, \sigma, b)$. Điều này được chứng minh năm 1932 bởi Brauer, Hasse và Noether [@brauerhassenoether1932] và bởi Albert và Hasse [@alberthasse1932]. A6 chỉ phát biểu kết quả này trong @sec:csa-crossed-products. Chứng minh dùng lý thuyết địa phương và toàn cục của Hasse, và tập này không trình bày lý thuyết đó. Đại số của @sec:divr-degree-three là một ví dụ trên $\mathbb{Q}$.

## Bài toán Kurosh cho vành chia

Kurosh hỏi: một vành chia đại số trên tâm của nó và được sinh bởi hữu hạn phần tử trên tâm đó thì có nhất thiết hữu hạn chiều trên tâm của nó hay không? Một bản thảo của OpenAI (tháng 9 năm 2026) khẳng định rằng câu trả lời là không. Bản thảo này mô tả một vành chia đếm được, có đặc số $0$, đại số trên tâm của nó và có số chiều vô hạn trên tâm đó. Hai phần tử sinh ra vành này như một đại số trên tâm [@openai2026kurosh]; vào ngày 2026-12-30, bản thảo này chưa qua phản biện.

## Bậc nguyên tố

Có phải mọi đại số chia tâm bậc nguyên tố $p$ đều là đại số cyclic? Với $p = 2$, điều này đúng trong đặc số $\neq 2$ theo @prop:divr-degree-two (nó cũng đúng trong đặc số $2$, nhưng chương này không chứng minh điều đó), và với $p = 3$, điều này đúng theo @thm:divr-wedderburn-cubic. Một bản thảo của Belmans và Van den Bergh (tháng 12 năm 2026) khẳng định rằng mọi đại số chia tâm bậc $5$ đều là đại số cyclic [@belmansvandenbergh2026]; vào ngày 2026-12-30, bản thảo này chưa qua phản biện. Với các số nguyên tố $p \geq 7$, vào ngày 2026-12-30, chúng tôi chưa biết câu trả lời nào. Bài báo năm 2024 của Saltman liệt kê tính cyclic trong bậc nguyên tố như một câu hỏi mở [@saltman2024]. Trên các trường đặc số $0$ có một căn nguyên thủy bậc $p$ của đơn vị, bài báo này nối câu hỏi đó với tính hữu tỉ ổn định của tâm của đại số chia tổng quát.

::: check chk:divr-next

1. Vì sao $\mathbb{H}$ là một tích chéo?
2. @thm:divr-amitsur-noncrossed bao quát những bậc $n \leq 16$ nào?
:::

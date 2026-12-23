---
title: "Liên kết: một tập Cantor"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/09-padl-link-g1.md
source_hash: "003a0d45"
translator: agent
reviewed_by: ""
---

Mục này nhìn về phía trước, tới G1 Tôpô. Các chương sau không phụ thuộc vào nó.

## Các số nguyên 2-adic như một tập Cantor {#sec:padl-link-cantor link=G1}

Tập Cantor $C \subset [0, 1]$ gồm các số có một khai triển trong cơ số $3$ chỉ có các chữ số $0$ và $2$. Mỗi số trong $C$ có đúng một khai triển như vậy (N3, @prop:cpt-cantor-digits). Một phần tử của $\mathbb{Z}_2$ cũng là một dãy của hai chữ số.

::: proposition prop:padl-cantor (Vành $\mathbb{Z}_2$ và tập Cantor) {lean="none: phép đồng phôi giữa các số nguyên 2-adic và tập Cantor cần khai triển chữ số, mà Mathlib không có"}
Ánh xạ
$$ h \colon \mathbb{Z}_2 \to C , \qquad \sum_{i \geq 0} a_i2^i \mapsto \sum_{i \geq 0} \frac{2a_i}{3^{i + 1}} \qquad (a_i \in \{0, 1\}) $$ {#eq:padl-cantor}
là một phép đồng phôi.
:::

::: proof
Theo @thm:padl-expansion và @prop:cpt-cantor-digits, ánh xạ là song ánh. Cho $x, y \in \mathbb{Z}_2$ với $\lvert x - y \rvert_2 \leq 2^{-k}$. Khi đó $k$ chữ số đầu trùng nhau, và $\lvert h(x) - h(y) \rvert \leq \sum_{i \geq k} 2 \cdot 3^{-i - 1} = 3^{-k}$. Vậy $h$ liên tục. Vì $\mathbb{Z}_2$ compact (@prop:padl-compact), ánh xạ ngược cũng liên tục (@thm:mcont-compact-bijection).
:::

Chữ số đầu quyết định $x$ chẵn hay lẻ, và trong $C$ nó quyết định giữa một phần ba bên trái và một phần ba bên phải (@fig:padl-cantor).

::: figure fig:padl-cantor {fig=t2-padl-cantor width=0.95}
Ba bước trong phép dựng $C$. Mỗi đoạn mang lớp modulo $2$, $4$ hoặc $8$ của các phần tử của $\mathbb{Z}_2$ mà $h$ đưa tới nó.
:::

G1 nghiên cứu những không gian các dãy như vậy dưới dạng tích của các không gian hữu hạn.

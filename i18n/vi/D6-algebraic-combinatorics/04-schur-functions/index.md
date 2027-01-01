---
title: "Hàm Schur: bảng Young và định thức luân phiên"
source: content/D6-algebraic-combinatorics/04-schur-functions/index.md
source_hash: "34383007"
translator: agent
reviewed_by: ""
---

Chương 3 đặt câu hỏi về một $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^n$. Chương này tìm ra cơ sở đó. Các phần tử của nó là các hàm Schur $s_\lambda$, tức là các tổng của $x^T$ theo các bảng Young nửa chuẩn $T$ có hình dạng $\lambda$. Theo $n$ biến, cùng hàm này là thương của hai định thức luân phiên, và trong $\Lambda$ nó là một định thức của các $h_k$. Mỗi công thức chứng minh một điều mà các công thức kia che khuất. Các bảng Young cho thấy $s_\lambda$ có các hệ số $\ge 0$, thương hai định thức cho thấy các $s_\lambda$ trực chuẩn, và định thức của các $h_k$ đếm các đường đi. @fig:schf-tournaments cho ví dụ nhỏ nhất không tầm thường, với tám bảng Young và tám giải đấu.

::: figure fig:schf-tournaments {fig=d6-schf-tournaments width=0.97}
Hàng trên: tám giải đấu giữa ba người chơi 1, 2, 3, với một mũi tên từ người thắng đến người thua trong mỗi trận. Hàng dưới: tám bảng Young nửa chuẩn có hình dạng $(2, 1)$ với các số không quá 3. Mỗi giải đấu đứng trên một bảng Young có cùng tích, và tích này được viết giữa chúng.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính một đa thức Schur $s_{\lambda/\mu}(x_1, \dots, x_n)$ từ các bảng Young, từ các định thức luân phiên và từ một định thức;
- giải thích vì sao các $s_\lambda$ với $\lvert \lambda \rvert = n$ là một $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^n$;
- nhân $s_\mu$ với $h_k$ hoặc $e_k$ bằng các quy tắc Pieri, và áp dụng $\omega$ và các toán tử làm lệch cho các hàm Schur;
- biến một bảng Young thành một họ đường đi không giao nhau, và biến ngược lại;
- tính $s_\lambda(1, q, \dots, q^{n-1})$ bằng các móc và các số nội dung, và đếm các phân hoạch phẳng trong một hộp.

## Kiến thức cần có

Từ Chương 1, bạn cần các [[skew-tableau|bảng Young lệch]] (@def:ptab-skew-tableau), các dải của chúng (@lem:ptab-strips) và phép đối hợp của Bender và Knuth (@thm:ptab-bender-knuth). Từ Chương 2, bạn cần vành $\Lambda$ (@def:symf-ring), các phép cắt cụt (@prop:symf-truncation), các $h_k$ và $\omega$ (@thm:symf-omega), và các phép đặc biệt hóa (@def:symf-principal, @def:symf-ex). Từ Chương 3, bạn cần tích trong Hall (@def:hinn-hall-inner-product), @thm:hinn-dual-bases và các toán tử làm lệch (@def:hinn-skewing). Từ D2, bạn cần định thức Vandermonde (@eq:invol-vandermonde), bổ đề về các đường đi không giao nhau (@thm:lgv-lemma) và các [[q-integer|q-số nguyên]] (@def:qan-q-integer). Từ A1, bạn cần các [[determinant|định thức]] (@thm:det-formula), và từ A4, bạn cần biết rằng $\mathbb{Z}[x_1, \dots, x_n]$ là một miền nhân tử hóa duy nhất (@cor:pring-z-ufd).

---
title: "Đồng điều modulo 2 biết gì?"
source: content/A10-homological-algebra/02-long-exact-sequences/01-lexh-opening.md
source_hash: "320209af"
translator: agent
reviewed_by: ""
---

## Một phép đếm không khớp

Một phức $C$ các nhóm abel tự do có các nhóm đồng điều
$$ H_0(C) = \mathbb{Z}, \qquad H_1(C) = \mathbb{Z}/2, \qquad H_2(C) = 0 , $$ {#eq:lexh-opening}
và mọi nhóm khác là $0$. Cho $C/2C$ là phức với các số hạng $C_i/2C_i$. Đồng điều của nó là gì?

Một phỏng đoán nhanh rút gọn câu trả lời modulo $2$. Các thương $H_i(C)/2H_i(C)$ có số chiều $1, 1, 0$ trên $\mathbb{F}_2$. Phỏng đoán này sai. Lấy phức nhỏ nhất có đồng điều @eq:lexh-opening,
$$ C\colon \quad 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \to 0 $$ {#eq:lexh-plane}
ở các bậc xích $2, 1, 0$. Modulo $2$, cả hai ánh xạ là $0$, nên đồng điều của $C/2C$ có số chiều $1, 1, 1$. Có một lớp ở bậc $2$, nơi $C$ không có lớp nào. @fig:lexh-opening cho thấy hai câu trả lời.

::: figure fig:lexh-opening {fig=a10-lexh-opening width=0.95}
Đồng điều của $C$ và của $C/2C$ với phức của @eq:lexh-plane. Nhóm $\mathbb{Z}/2$ ở bậc $1$ để lại hai dấu vết modulo $2$: một dấu vết ở chính bậc của nó, và dấu vết có màu ở bậc ngay trên.
:::

## Lớp này đến từ đâu

Cho $e$ là phần tử sinh của $C_2$. Biên của nó bằng $2$ lần phần tử sinh $u$ của $C_1$. Trong $C/2C$, phần tử $e$ là một chu trình, vì ở đó $2u = 0$. Ta có thể chia $de$ cho $2$: $u = de/2$ là một chu trình của $C$, và lớp của nó là phần tử cấp $2$ trong $H_1(C)$.

Vậy lớp mới $[e]$ nhớ một phần tử của $H_1(C)$, thấp hơn bậc của chính nó một bậc. Cách làm là: nâng chu trình từ $C/2C$ lên $C$, áp dụng $d$, chia cho $2$, lấy lớp. Đây là cách làm của bổ đề con rắn cho dãy khớp ngắn các phức
$$ 0 \to C \xrightarrow{\ 2\ } C \to C/2C \to 0 . $$ {#eq:lexh-two}
A6 có dãy khớp dài thu được cho các phức môđun (@thm:exsq-long-exact), và @exr:exsq-mod-two áp dụng nó cho @eq:lexh-two.

## Ba câu hỏi

1. Dãy khớp dài có tồn tại trong mọi phạm trù abel không, và ta tính cấu xạ nối của nó như thế nào? @sec:lexh-sequence trả lời câu này, và @sec:lexh-bockstein tìm $H(C/nC)$ với mọi $n$.
2. Cấu xạ nối đi từ đối đồng điều của $C$ đến đối đồng điều của $A[1]$. Có một cấu xạ phức nào đứng sau nó không? Nói chung không có cấu xạ nào từ $C$, nhưng có một cấu xạ từ nón, và nón tựa đẳng cấu với $C$ (@sec:lexh-cone và @sec:lexh-ses-cone).
3. Phức nào trong ba phức của một dãy khớp ngắn là đặc biệt? Trên đối đồng điều, không phức nào cả. @sec:lexh-rotation làm chính xác điều này.

::: check chk:lexh-opening
1. Cho $C$ là $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ ở các bậc xích $1$ và $0$. Tìm đồng điều của $C$, của $C/2C$ và của $C/3C$.
2. Với phức của @eq:lexh-plane, tính tổng đan dấu của các hạng của các $H_i(C)$, và tổng đan dấu của các số chiều của các $H_i(C/2C)$. Vì sao chúng phải bằng nhau?
:::

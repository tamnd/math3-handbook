---
title: "Các khối lập phương trong một góc"
source: content/D6-algebraic-combinatorics/04-schur-functions/09-schf-plane-partitions.md
source_hash: "b472b2f5"
translator: agent
reviewed_by: ""
---

Một phân hoạch phẳng trong hộp $a \times b \times c$ (@def:lgv-plane-partition) là một bảng $a \times b$ $\pi$ gồm các số nguyên từ $0$ đến $c$. Các số của nó không tăng dọc theo các hàng và xuống theo các cột. Đặt $\pi_{ij}$ khối lập phương lên ô vuông $(i, j)$ của đáy hộp. Khi đó các khối lập phương tạo thành một chồng khối trong góc của hộp, và thể tích của chồng khối là $\lvert \pi \rvert = \sum_{i,j} \pi_{ij}$. D2 đã đếm các chồng khối này bằng @thm:lgv-macmahon-box. Giờ ta đếm chúng theo thể tích.

Phép đếm đến từ một song ánh với các bảng Young có hình dạng hình chữ nhật $(b^a)$, tức là hình dạng có $a$ hàng độ dài $b$. Trước hết ta thực hiện song ánh này trên một ví dụ. Cho $a = b = c = 2$ và

$$ \pi = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \lvert \pi \rvert = 4 . $$

Xoay bảng một góc $180$ độ, để các hàng và các cột tăng. Sau đó cộng $i$ vào mỗi số của hàng $i$:

$$ \rho = \begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix} , \qquad T = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} . $$

Bảng $T$ là một bảng Young có hình dạng $(2, 2)$ với các số không quá $a + c = 4$. Tổng của các $T_{ij} - 1$ theo các ô của nó là $6 = \lvert \pi \rvert + 2$. @fig:schf-boxes cho chồng khối và bảng Young của nó.

::: figure fig:schf-boxes {fig=d6-schf-boxes width=0.8}
Bên trái: chồng $4$ khối lập phương trong góc của hộp $2 \times 2 \times 2$, ứng với phân hoạch phẳng có các hàng $2, 1$ và $1, 0$. Bên phải: bảng Young có các hàng $1, 2$ và $3, 4$ mà song ánh cho. Mũi tên mang dòng chữ “xoay và cộng $i$ vào hàng $i$”.
:::

::: theorem thm:schf-macmahon-box (Công thức hộp của MacMahon theo thể tích) {lean="none: dựa trên công thức móc và nội dung, chưa có trong Mathlib"}
Với $a, b, c \ge 1$,

$$ \sum_{\pi} q^{\lvert \pi \rvert} = \prod_{i=1}^{a} \prod_{j=1}^{b} \prod_{k=1}^{c} \frac{1 - q^{i+j+k-1}}{1 - q^{i+j+k-2}} = \prod_{i=1}^{a} \prod_{j=1}^{b} \frac{[i + j + c - 1]}{[i + j - 1]} , $$ {#eq:schf-macmahon-box}

trong đó $\pi$ chạy qua các phân hoạch phẳng trong hộp $a \times b \times c$.
:::

::: proof
Cho $\lambda = (b^a)$ và $n = a + c$. Với một phân hoạch phẳng $\pi$ trong hộp, đặt $\rho_{ij} = \pi_{a+1-i, \, b+1-j}$ và $T_{ij} = \rho_{ij} + i$. Các hàng của $\rho$ và của $T$ không giảm. Các cột của $T$ tăng ngặt, vì $T_{i+1, j} = \rho_{i+1, j} + i + 1 > \rho_{ij} + i$. Các số thỏa mãn $1 \le T_{ij} \le c + a = n$. Vậy $T$ là một bảng Young có hình dạng $\lambda$ với các số không quá $n$.

Ngược lại, cho $T$ là một bảng Young như vậy, và đặt $\rho_{ij} = T_{ij} - i$. Tính tăng ngặt theo cột cho $T_{ij} \ge i$, nên $\rho_{ij} \ge 0$. Nó cũng cho $T_{ij} \le T_{aj} - (a - i) \le c + i$, nên $\rho_{ij} \le c$. Các hàng của $\rho$ không giảm, và $T_{i+1, j} \ge T_{ij} + 1$ cho $\rho_{i+1, j} \ge \rho_{ij}$. Xoay $\rho$ một góc $180$ độ, ta được một phân hoạch phẳng trong hộp. Hai ánh xạ là nghịch đảo của nhau.

Khi $x_k = q^{k-1}$, bảng Young $T$ có trọng số $q^{e}$ với

$$ e = \sum_{i, j} (T_{ij} - 1) = \sum_{i, j} \rho_{ij} + b \sum_{i=1}^{a} (i - 1) = \lvert \pi \rvert + n(\lambda) , $$

vì $n(\lambda) = \sum_i (i - 1) \lambda_i = b \binom{a}{2}$. Bảng Young nhỏ nhất, với $T_{ij} = i$, đến từ $\pi = 0$ và có trọng số $q^{n(\lambda)}$. Vậy

$$ \sum_\pi q^{\lvert \pi \rvert} = q^{-n(\lambda)} s_\lambda(1, q, \dots, q^{n-1}) = \prod_{i=1}^{a} \prod_{j=1}^{b} \frac{[a + c + j - i]}{[(b - j) + (a - i) + 1]} , $$

theo @thm:schf-hook-content. Ở đây ô $(i, j)$ của hình chữ nhật có số nội dung $j - i$ và độ dài móc $(b - j) + (a - i) + 1$. Ở tử số, thay $i$ bằng $a + 1 - i$. Ở mẫu số, thay $i$ bằng $a + 1 - i$ và thay $j$ bằng $b + 1 - j$. Cả hai phép thế chỉ sắp xếp lại các nhân tử, và vế phải trở thành $\prod_{i,j} [i + j + c - 1]/[i + j - 1]$. Với tích ba lớp, khi cố định $i, j$, các nhân tử với $k = 1, \dots, c$ rút gọn liên tiếp:

$$ \prod_{k=1}^{c} \frac{1 - q^{i+j+k-1}}{1 - q^{i+j+k-2}} = \frac{1 - q^{i+j+c-1}}{1 - q^{i+j-1}} = \frac{[i + j + c - 1]}{[i + j - 1]} . $$

Điều này chứng minh cả hai dạng của @eq:schf-macmahon-box.
:::

Với hộp $2 \times 2 \times 2$, công thức cho

$$ \frac{[3]}{[1]} \cdot \frac{[4]}{[2]} \cdot \frac{[4]}{[2]} \cdot \frac{[5]}{[3]} = (1 + q^2)^2 \, [5] = 1 + q + 3q^2 + 3q^3 + 4q^4 + 3q^5 + 3q^6 + q^7 + q^8 . $$

Vậy $20$ chồng khối trong hộp này có các thể tích từ $0$ đến $8$, với các số lượng $1, 1, 3, 3, 4, 3, 3, 1, 1$. Tại $q = 1$, công thức cho số đếm của @thm:lgv-macmahon-box. Chương trình kiểm thử của chúng tôi đã kiểm tra @eq:schf-macmahon-box và song ánh của chứng minh với mọi $a, b, c \le 4$.

## Mọi phân hoạch phẳng

Một phân hoạch phẳng không có hộp là một bảng $(\pi_{ij})_{i, j \ge 1}$ gồm các số nguyên $\pi_{ij} \ge 0$, chỉ có hữu hạn $\pi_{ij} \ne 0$. Các số của nó không tăng dọc theo các hàng và xuống theo các cột.

::: corollary cor:schf-macmahon (Hàm sinh của MacMahon) {lean="none: dựa trên công thức hộp và trên giới hạn của các chuỗi lũy thừa"}
Trong $\mathbb{Z}[\![q]\!]$,

$$ \sum_{\pi} q^{\lvert \pi \rvert} = \prod_{m \ge 1} \frac{1}{(1 - q^m)^m} , $$ {#eq:schf-macmahon}

trong đó $\pi$ chạy qua mọi phân hoạch phẳng.
:::

::: proof
Tích này là một chuỗi lũy thừa, vì nhân tử $(1 - q^m)^{-m}$ bằng $1$ modulo $q^m$. Vậy modulo $q^{d+1}$, chỉ các nhân tử với $m \le d$ có ảnh hưởng.

Cố định $d \ge 1$. Cho $\pi$ là một phân hoạch phẳng với $\lvert \pi \rvert = d$. Nếu $\pi_{ij} \ge 1$, thì $\pi_{i'j'} \ge 1$ với mọi $i' \le i$ và $j' \le j$, nên $ij \le d$. Do đó $\pi$ nằm trong hộp $d \times d \times d$. Vậy với mọi $a, b, c \ge d$, hệ số của $q^d$ ở vế trái của @eq:schf-macmahon-box là số phân hoạch phẳng có thể tích $d$.

Giờ lấy $a = b = c = d$ và làm việc modulo $q^{d+1}$ ở vế phải của @eq:schf-macmahon-box. Viết mỗi nhân tử dưới dạng $(1 - q^{i+j+c-1})/(1 - q^{i+j-1})$. Tử số bằng $1$ modulo $q^{d+1}$, vì $i + j + c - 1 > d$. Nhân tử cũng bằng $1$ nếu $i + j - 1 > d$. Với mỗi $m \le d$, có đúng $m$ cặp $(i, j)$ với $i + j - 1 = m$, và mọi cặp đó đều có $i, j \le d$. Vậy vế phải bằng $\prod_{m \le d} (1 - q^m)^{-m}$ modulo $q^{d+1}$. Hai vế của @eq:schf-macmahon có cùng hệ số của $q^d$ với mọi $d$, và cả hai đều có số hạng tự do $1$.
:::

Các hệ số đầu tiên của @eq:schf-macmahon là $1, 1, 3, 6, 13, 24, 48$.

::: check chk:schf-plane-partitions
1. Áp dụng song ánh cho phân hoạch phẳng có các hàng $1, 1$ và $1, 0$ trong hộp $2 \times 2 \times 2$.
2. Tính công thức cho hộp $1 \times 1 \times c$. Nó đếm những chồng khối nào?
3. Liệt kê sáu phân hoạch phẳng của $3$.
:::

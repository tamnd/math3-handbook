---
title: "Nhân Cauchy"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/03-hinn-kernel.md
source_hash: "840a38a4"
translator: agent
reviewed_by: ""
---

Bây giờ ta lấy hai bộ biến, $x_1, x_2, \dots$ và $y_1, y_2, \dots$. Một đơn thức là $x^\alpha y^\beta$, với hai số mũ $\alpha$ và $\beta$ như trong Chương 2. Song bậc của nó là $(\lvert \alpha \rvert, \lvert \beta \rvert)$. Gọi $\mathbb{Z}[\![x, y]\!]$ là tập mọi tổng hình thức $\sum_{\alpha, \beta} c_{\alpha\beta} \, x^\alpha y^\beta$ với hệ số nguyên, có bậc tùy ý. Ta cộng theo từng hệ số và nhân theo quy tắc

$$ \Bigl( \sum a_{\alpha\beta} x^\alpha y^\beta \Bigr) \Bigl( \sum b_{\alpha\beta} x^\alpha y^\beta \Bigr) = \sum_{\gamma, \delta} \Bigl( \sum_{\alpha + \alpha' = \gamma , \; \beta + \beta' = \delta} a_{\alpha\beta} \, b_{\alpha'\beta'} \Bigr) x^\gamma y^\delta . $$

Tổng bên trong là hữu hạn, vì $\gamma$ và $\delta$ chỉ có hữu hạn cách tách. Vậy $\mathbb{Z}[\![x, y]\!]$ là một vành giao hoán, và $\mathbb{Q}[\![x, y]\!]$ là cùng vành đó với hệ số hữu tỉ. Với $f \in \Lambda$, ta viết $f(x)$ cho $f$ theo các biến $x_i$, và $f(y)$ cho $f$ theo các biến $y_j$. Cả hai đều nằm trong $\mathbb{Z}[\![x, y]\!]$.

Với $N \ge 1$, gọi $\pi_N$ là phép đặt $x_i = 0$ và $y_j = 0$ với mọi $i, j > N$. Nó giữ các số hạng theo $N$ biến đầu tiên của mỗi loại và bỏ các số hạng khác. Giống như phép cắt cụt $\pi_n$ của @prop:symf-truncation, $\pi_N$ là một đồng cấu vành lên tập các chuỗi theo $x_1, \dots, x_N, y_1, \dots, y_N$. Mỗi đơn thức chỉ chứa hữu hạn biến. Vậy hai chuỗi $F$ và $G$ bằng nhau nếu $\pi_N(F) = \pi_N(G)$ với mọi $N$.

## Hai tích

Gọi $K$ là tổng của các đơn thức $x^{\operatorname{row}(A)} y^{\operatorname{col}(A)}$ lấy theo mọi ma trận $A = (a_{ij})_{i, j \ge 1}$ có phần tử trong $\mathbb{N}$ và chỉ có hữu hạn phần tử $\ne 0$. Ở đây $\operatorname{row}(A)$ là dãy các tổng theo hàng của $A$, và $\operatorname{col}(A)$ là dãy các tổng theo cột. Hệ số của $x^\alpha y^\beta$ trong $K$ là số ma trận có tổng theo hàng $\alpha$ và tổng theo cột $\beta$. Số này hữu hạn, vì một ma trận như vậy chỉ có phần tử khác 0 ở các hàng với $\alpha_i > 0$ và các cột với $\beta_j > 0$, và mỗi phần tử không lớn hơn $\lvert \alpha \rvert$. Vậy $K \in \mathbb{Z}[\![x, y]\!]$. Theo cùng cách, gọi $L$ là tổng lấy theo các ma trận có phần tử $0$ và $1$.

Vì sao ta gọi $K$ là một tích? Áp dụng $\pi_N$. Nó giữ các ma trận có $a_{ij} = 0$ bên ngoài hình vuông $i, j \le N$. Bây giờ khai triển tích hữu hạn của các chuỗi hình học $1/(1 - x_i y_j) = \sum_{k \ge 0} x_i^k y_j^k$, một chuỗi cho mỗi cặp $i, j \le N$. Một số hạng của tích là một cách chọn $a_{ij} \ge 0$ cho mỗi cặp, và số hạng đó là $\prod_{i,j} (x_i y_j)^{a_{ij}} = x^{\operatorname{row}(A)} y^{\operatorname{col}(A)}$. Vậy

$$ \pi_N(K) = \prod_{i, j \le N} \frac{1}{1 - x_i y_j} , \qquad \pi_N(L) = \prod_{i, j \le N} (1 + x_i y_j) . $$

Chuỗi $K$ là chuỗi duy nhất có các phép cắt cụt này. Vậy ta viết

$$ K = \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} , \qquad L = \prod_{i, j \ge 1} (1 + x_i y_j) . $$ {#eq:hinn-kernel}

Chuỗi $K$ là **nhân Cauchy**. Nó đối xứng theo hai bộ biến: việc chuyển vị $A$ đổi chỗ các tổng theo hàng và các tổng theo cột. Chuỗi $L$ là nhân Cauchy đối ngẫu.

## Bốn khai triển

Vế phải của định lý sau là các tổng vô hạn, một số hạng cho mỗi phân hoạch $\lambda$. Nếu $f, g \in \Lambda^n$, thì mỗi số hạng của $f(x) g(y)$ có song bậc $(n, n)$. Vậy đơn thức $x^\alpha y^\beta$ chỉ xuất hiện trong các số hạng với $\lambda \vdash \lvert \alpha \rvert$, và chỉ khi $\lvert \alpha \rvert = \lvert \beta \rvert$. Do đó mỗi hệ số của tổng là một tổng hữu hạn. Phần có song bậc $(n, n)$ là tổng hữu hạn lấy theo $\lambda \vdash n$, và các phần có song bậc $(a, b)$ với $a \ne b$ bằng $0$.

::: theorem thm:hinn-cauchy-kernel (Nhân Cauchy) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trong $\mathbb{Z}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_{\lambda} h_\lambda(x) \, m_\lambda(y) , \qquad \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_{\lambda} e_\lambda(x) \, m_\lambda(y) . $$ {#eq:hinn-kernel-hm}

Trong $\mathbb{Q}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_{\lambda} \frac{p_\lambda(x) \, p_\lambda(y)}{z_\lambda} , \qquad \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_{\lambda} \varepsilon_\lambda \frac{p_\lambda(x) \, p_\lambda(y)}{z_\lambda} . $$ {#eq:hinn-kernel-p}

Mọi tổng đều lấy theo mọi phân hoạch $\lambda$, kể cả $\emptyset$.
:::

::: proof
Ta so sánh các phép cắt cụt $\pi_N$ của hai vế. Cố định $N$, và viết $x_{\le N}$ cho $x_1, \dots, x_N$.

Trước hết là khai triển theo $h_\lambda$. Với một $j$, tích $\prod_{i \le N} \sum_{k} x_i^k y_j^k$ là tổng của mọi $x^\alpha y_j^{\lvert \alpha \rvert}$ với $\alpha$ nằm trong $N$ vị trí đầu tiên. Theo @def:symf-complete, tích đó bằng $\sum_{k \ge 0} h_k(x_{\le N}) \, y_j^k$. Nhân $N$ chuỗi này với nhau:

$$ \pi_N(K) = \prod_{j=1}^{N} \sum_{k \ge 0} h_k(x_{\le N}) \, y_j^k = \sum_{\beta} h_{\beta_1}(x_{\le N}) \cdots h_{\beta_N}(x_{\le N}) \, y^\beta , $$

lấy tổng theo các $\beta$ với $\beta_j = 0$ khi $j > N$. Tích $h_{\beta_1} \cdots h_{\beta_N}$ là $h_\lambda$, trong đó $\lambda$ là $\beta$ sau khi sắp lại theo thứ tự giảm dần. Các đơn thức $y^\beta$ mà $\beta$ sắp lại thành $\lambda$ cộng lại thành $m_\lambda(y_{\le N})$. Vậy $\pi_N(K) = \sum_\lambda h_\lambda(x_{\le N}) \, m_\lambda(y_{\le N})$, và đây là $\pi_N$ của vế phải. Khai triển của $L$ cũng như vậy, với $\prod_{i \le N} (1 + x_i y_j) = \sum_k e_k(x_{\le N}) \, y_j^k$.

Bây giờ đến các tổng lũy thừa. Lấy $N^2$ biến mới $w_{ij}$ với $i, j \le N$, và xếp chúng theo một thứ tự nào đó thành $N^2$ biến đầu tiên của một bộ biến thứ ba. Tích $\prod_{i,j} \sum_k w_{ij}^k$ là tổng của mọi đơn thức theo các $w_{ij}$, nên nó bằng $\sum_{n \ge 0} h_n(w)$. Theo @eq:symf-power-expansions và đồng cấu cắt cụt, $h_n(w) = \sum_{\lambda \vdash n} p_\lambda(w)/z_\lambda$. Vậy

$$ \prod_{i, j \le N} \frac{1}{1 - w_{ij}} = \sum_{\lambda} \frac{p_\lambda(w)}{z_\lambda} . $$

Bây giờ đặt $w_{ij} = x_i y_j$. Một đơn thức bậc $d$ theo các $w_{ij}$ đi đến một đơn thức có song bậc $(d, d)$, và chỉ có hữu hạn đơn thức theo các $w_{ij}$ có một bậc cho trước. Vậy phép thế này là một đồng cấu vành từ các chuỗi theo các $w_{ij}$ đến các chuỗi theo $x_{\le N}, y_{\le N}$. Nó gửi vế trái đến $\pi_N(K)$. Nó gửi $p_k(w) = \sum_{i,j} w_{ij}^k$ đến $\sum_{i,j} x_i^k y_j^k = p_k(x_{\le N}) \, p_k(y_{\le N})$, nên nó gửi $p_\lambda(w)$ đến $p_\lambda(x_{\le N}) \, p_\lambda(y_{\le N})$. Ảnh của vế phải là $\pi_N$ của vế phải của @eq:hinn-kernel-p. Tích $\prod (1 + w_{ij})$ là tổng của các đơn thức không chứa bình phương nào, tức là $\sum_n e_n(w) = \sum_\lambda \varepsilon_\lambda p_\lambda(w)/z_\lambda$, và cùng phép thế đó cho khai triển của $L$.
:::

Chứng minh này không dùng hàm mũ và không dùng lôgarit. Nó dùng các khai triển của $h_n$ và $e_n$ ở Chương 2 và một phép thế. Định lý này là đẳng thức mà phần còn lại của chương dựa vào.

::: example ex:hinn-kernel-degree-two (Nhân Cauchy đến bậc 2) {lean="none: một ví dụ tính cụ thể"}
Phần có song bậc $(1, 1)$ là $h_1(x) m_1(y) = p_1(x) p_1(y) = \sum_{i,j} x_i y_j$. Phần có song bậc $(2, 2)$ là

$$ h_2(x) m_2(y) + h_{11}(x) m_{11}(y) = \frac{p_2(x) p_2(y)}{2} + \frac{p_{11}(x) p_{11}(y)}{2} . $$

Ta kiểm tra hai hệ số. Ma trận duy nhất có tổng theo hàng $(2)$ và tổng theo cột $(2)$ là $(2)$. Ở vế trái, $x_1^2 y_1^2$ đến từ $h_2(x) m_2(y)$ với hệ số $1$. Ở vế phải, nó nhận $\tfrac{1}{2}$ từ mỗi số hạng. Các ma trận có tổng theo hàng $(1, 1)$ và tổng theo cột $(1, 1)$ là hai ma trận hoán vị. Ở vế trái, $x_1 x_2 y_1 y_2$ đến từ $h_{11}(x) m_{11}(y)$, và hệ số của $x_1 x_2$ trong $h_{11} = (x_1 + x_2 + \cdots)^2$ là $2$. Ở vế phải, $p_{11}(x) p_{11}(y)/2$ cho $2 \cdot 2/2 = 2$.
:::

Nhân Cauchy cũng chứng minh lại tính đối xứng của $N$. Theo @eq:hinn-kernel-hm và tính đối xứng của $K$, ta có $\sum_\lambda h_\lambda(x) m_\lambda(y) = \sum_\lambda m_\lambda(x) h_\lambda(y)$. Ở vế trái, hệ số của $x^\mu y^\lambda$ là $N_{\lambda\mu}$, theo @prop:hinn-transition. Ở vế phải, hệ số đó là $N_{\mu\lambda}$.

::: check chk:hinn-kernel
1. Tìm phần có song bậc $(2, 2)$ của $L$ theo các tích $e_\lambda(x) m_\lambda(y)$ và theo các tổng lũy thừa.
2. Trong khai triển của $K$, những số hạng nào chứa đơn thức $x_1^2 x_2 y_1 y_2 y_3$? Tìm hệ số của nó theo hai cách.
3. Vì sao $\prod_{i, j \ge 1} (1 - x_i y_j)$ là phần tử nghịch đảo của $K$ trong $\mathbb{Z}[\![x, y]\!]$?
:::

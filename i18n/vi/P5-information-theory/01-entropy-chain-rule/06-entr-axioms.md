---
title: "Vì sao lại là công thức này"
source: content/P5-information-theory/01-entropy-chain-rule/06-entr-axioms.md
source_hash: "5b6fc7cc"
translator: agent
reviewed_by: ""
---

Có những số khác cũng nhỏ với một phân phối tập trung tại một chữ cái và lớn với một phân phối đều: số chữ cái trong giá, hoặc $1 - \max p(x)$, hoặc $1 - \sum p(x)^2$. Vì sao ta đo độ bất định bằng $\sum p(x) \log(1/p(x))$? Shannon đưa ra một câu trả lời trong bài báo năm 1948 của ông. Ông viết ra những điều mà một số đo cần thỏa mãn, và chứng minh rằng chỉ entropy thỏa mãn các điều đó. Đòi hỏi chính nói về một lựa chọn được thực hiện trong hai bước.

## Lựa chọn trong hai bước

Cho $p$ là một phân phối trên $\mathcal{X}$, và chia $\mathcal{X}$ thành các nhóm không rỗng, đôi một rời nhau $G_1, \ldots, G_k$. Gọi $P_j = \sum_{x \in G_j} p(x)$ là tổng của nhóm $j$. Khi đó $P = (P_1, \ldots, P_k)$ là một phân phối trên $k$ chữ cái. Nếu $P_j > 0$, thì $p_j(x) = p(x)/P_j$ là một phân phối trên $G_j$. Vậy việc chọn $x$ có thể thực hiện trong hai bước: trước hết chọn nhóm theo $P$, rồi chọn một chữ cái trong nhóm theo $p_j$. **Quy tắc nhóm cho entropy** nói rằng entropy tính cả hai bước.

::: proposition prop:entr-grouping (Quy tắc nhóm) {lean="none: đã dự kiến"}
Dùng các ký hiệu này. Với mỗi phân phối trên một bảng chữ cái hữu hạn và mỗi cách chia bảng chữ cái đó thành các nhóm, ta có
$$ H(p) = H(P) + \sum_{j : P_j > 0} P_j \, H(p_j) . $$
Một nhóm có tổng 0 không đóng góp gì.
:::

::: proof
Cho $X$ có phân phối $p$, và gọi $J$ là số thứ tự của nhóm chứa $X$. Khi đó $H(X, J) = H(X)$, vì các cặp $(x, j)$ có xác suất dương chính là các chữ cái $x$ của giá, mỗi chữ cái đi với nhóm của nó. Quy tắc dây chuyền (@thm:entr-chain-rule) cho $H(X) = H(J) + H(X \mid J)$. Phân phối của $J$ là $P$, và phân phối có điều kiện của $X$ khi biết $J = j$ là $p_j$ với $P_j > 0$.
:::

::: example ex:entr-grouping (Ví dụ của Shannon)
Một lựa chọn có các xác suất $\frac12$, $\frac13$ và $\frac16$. Nhóm hai xác suất cuối lại: tổng của chúng là $\frac12$, và bên trong nhóm chúng trở thành các xác suất $\frac23$ và $\frac13$. Quy tắc cho
$$ H\big(\tfrac12, \tfrac13, \tfrac16\big) = H\big(\tfrac12, \tfrac12\big) + \tfrac12 H\big(\tfrac23, \tfrac13\big) = 1 + \tfrac12 \cdot 0.918 = 1.459 . $$
Thừa số $\frac12$ có mặt vì lựa chọn thứ hai chỉ cần đến trong một nửa số lần. @fig:entr-grouping cho thấy hai cách này.
:::

::: figure fig:entr-grouping {fig=p5-entr-grouping width=0.9}
Một lựa chọn với các xác suất $\frac12$, $\frac13$, $\frac16$ (bên trái), và cũng lựa chọn đó trong hai bước (bên phải). Các tích dọc theo các đường đi ở bên phải là các xác suất ở bên trái. Hình này có trong bài báo của Shannon.
:::

Các số đo khác không vượt qua được phép thử này. Chẳng hạn, $R(p) = \log \big(1/\sum p(x)^2\big)$ cũng có giá trị $\log m$ với phân phối đều trên $m$ chữ cái. Với phân phối $(\frac12, \frac14, \frac14)$ ta được $R = \log \frac83 = 1.415$. Nhưng khi lấy hai chữ cái cuối làm một nhóm, hai bước cho $R(\frac12, \frac12) + \frac12 R(\frac12, \frac12) = 1.5$.

## Định lý Shannon

::: theorem thm:entr-uniqueness (Đặc trưng của Shannon) {lean="none: đã dự kiến"}
Cho $F$ gán một số thực $F(p)$ cho mỗi phân phối $p$ trên mỗi tập hữu hạn không rỗng. Giả sử:

1. (Tên gọi) Nếu $\sigma : \mathcal{X} \to \mathcal{X}'$ là song ánh, và $p'(\sigma(x)) = p(x)$ với mỗi $x$, thì $F(p') = F(p)$.
2. (Tính liên tục) Với mỗi $m \ge 1$, $F(p_1, \ldots, p_m)$ là một hàm liên tục trên tập tất cả các $(p_1, \ldots, p_m)$ có $p_i \ge 0$ và $p_1 + \cdots + p_m = 1$.
3. (Nhiều lựa chọn hơn) Gọi $A(m)$ là giá trị của $F$ với phân phối đều trên $m$ chữ cái. Khi đó $A(m) < A(m + 1)$ với mỗi $m \ge 1$.
4. (Phép nhóm) Ta có $F(p) = F(P) + \displaystyle\sum_{j : P_j > 0} P_j F(p_j)$ với mỗi cách chia thành các nhóm không rỗng, với các ký hiệu ở trên.

Khi đó $F(p) = c \, H(p)$ với mỗi phân phối $p$, trong đó hằng số $c = A(2) > 0$.
:::

Theo điều kiện 1, giá trị chỉ phụ thuộc vào danh sách các xác suất, nên ký hiệu $F(p_1, \ldots, p_m)$ trong điều kiện 2 có nghĩa. Shannon không viết ra điều kiện 1. Ngược lại, hàm $c H$ với $c > 0$ thỏa mãn cả bốn điều kiện: hàm này liên tục theo @eq:entr-small, và $A(m) = c \log m$ tăng.

Ý tưởng của chứng minh là bắt đầu với các phân phối đều. Một phân phối đều trên một tích $mn$ là một lựa chọn đều trong hai bước, nên $A$ biến tích thành tổng, như lôgarit vẫn làm. Sau đó mỗi phân phối có các xác suất hữu tỉ xuất hiện khi chia nhóm một phân phối đều.

::: proof
*Bước 1: các phân phối đều.* Chia một tập có $mn$ chữ cái thành $m$ nhóm, mỗi nhóm $n$ chữ cái. Với phân phối đều, mỗi nhóm có tổng $\frac1m$, và bên trong một nhóm phân phối là đều. Theo điều kiện 4,
$$ A(mn) = A(m) + A(n) . $$
Với $m = n = 1$ ta được $A(1) = 0$, và theo quy nạp $A(m^a) = a A(m)$ với $a \ge 0$. Theo điều kiện 3, $A(2) > A(1) = 0$.

Cố định $n \ge 2$. Với mỗi $a \ge 1$ có một số nguyên $b \ge 0$ với $2^b \le n^a < 2^{b+1}$. Hàm $A$ tăng, nên $b A(2) \le a A(n) < (b + 1) A(2)$. Lôgarit cũng tăng, nên $b \le a \log n < b + 1$. Chia dãy bất đẳng thức thứ nhất cho $a A(2)$ và dãy thứ hai cho $a$. Cả $A(n)/A(2)$ và $\log n$ đều nằm trong đoạn từ $\frac ba$ đến $\frac{b+1}a$, và do đó
$$ \Big| \frac{A(n)}{A(2)} - \log n \Big| \le \frac1a . $$
Điều này đúng với mỗi $a$, nên $A(n) = c \log n$ với $c = A(2)$. Với $n = 1$ cả hai vế đều bằng 0.

*Bước 2: các xác suất hữu tỉ lớn hơn 0.* Cho $p = (m_1/M, \ldots, m_k/M)$ với các số nguyên $m_i \ge 1$ và $m_1 + \cdots + m_k = M$. Lấy phân phối đều trên $M$ chữ cái, và chia các chữ cái thành các nhóm có số phần tử $m_1, \ldots, m_k$. Tổng của các nhóm là các số $m_i/M$, và bên trong các nhóm các phân phối là đều. Vậy $A(M) = F(p) + \sum_i \frac{m_i}{M} A(m_i)$, và theo bước 1
$$ F(p) = c \sum_{i=1}^k \frac{m_i}M \big( \log M - \log m_i \big) = c \sum_{i=1}^k p_i \log \frac1{p_i} = c \, H(p) . $$

*Bước 3: mọi phân phối.* Cho $p = (p_1, \ldots, p_k)$ là một phân phối, trong đó một số xác suất được phép bằng 0. Với $n \ge 1$, đặt $m_i = \lfloor n p_i \rfloor + 1$ và $M = m_1 + \cdots + m_k$. Khi đó $n p_i < m_i \le n p_i + 1$, và cộng lại ta được $n < M \le n + k$. Vậy $m_i / M \to p_i$ khi $n \to \infty$, với mỗi $i$. Theo bước 2, $F = c H$ tại các phân phối $(m_1/M, \ldots, m_k/M)$. Cả $F$ và $H$ đều liên tục tại $p$, theo điều kiện 2 và theo @eq:entr-small. Vậy $F(p) = c \, H(p)$.
:::

Hằng số $c$ là cách chọn đơn vị. Điều kiện $c = 1$ nói rằng một lần tung đồng xu cân đối có một bit. Bản thân Shannon không đặt lý thuyết của mình trên định lý này. Ông viết rằng các điều kiện này không cần thiết cho lý thuyết, và lý do thật sự để chấp nhận các định nghĩa nằm ở những gì suy ra từ chúng. Với chúng ta, điều này bắt đầu ở @sec:entr-coins.

::: check chk:entr-axioms
1. Dùng quy tắc nhóm để tính entropy của một phân phối có xác suất $\frac12$ tại một chữ cái và chia đều tổng $\frac12$ cho tám chữ cái khác.
2. Dùng điều kiện 4 với một nhóm cho phân phối tập trung tại chữ cái duy nhất của một bảng chữ cái có một chữ cái. Bạn được giá trị nào của $F$ tại phân phối này?
3. Cho $F(p)$ là lôgarit của số chữ cái trong giá. Những điều kiện nào không được thỏa mãn?
:::

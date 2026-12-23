---
title: "Các ngoại lệ"
source: content/N16-ergodic-theory/06-continued-fraction-digits/08-gkm-exceptions.md
source_hash: "9653359b"
translator: agent
reviewed_by: ""
---

Các định lý này sai với những số nào? Một số vô tỉ bậc hai là một số vô tỉ $x$ có $A x^2 + B x + C = 0$ với các số nguyên $A \ne 0$, $B$ và $C$ nào đó. Theo @exr:gkm-quadratic đó chính là các số mà các chữ số lặp lại từ một vị trí nào đó trở đi. Vậy các chữ số của chúng bị chặn, và mọi chữ số lớn hơn cận ấy có tần suất $0$. Vậy không số vô tỉ bậc hai nào có các tần suất của @cor:gkm-frequencies.

::: example ex:gkm-e (Số e)
Các chữ số của $e - 2$ là $1, 2, 1, \ 1, 4, 1, \ 1, 6, 1, \dots$ [@euler1744]. Tích của $3N$ chữ số đầu tiên là $2 \cdot 4 \cdots 2N = 2^N N!$. Theo $N! \ge (N/3)^N$ trung bình nhân của chúng ít nhất là $(\frac{2N}{3})^{1/3}$, và số này dần tới $\infty$. Với $10$, $100$ và $1000$ chữ số nó là $1.473$, $2.943$ và $6.270$. Ta có $q_n \ge a_1 a_2 \cdots a_n$ theo @eq:gkm-recurrence. Vậy cũng có $\frac1n \log q_n \to \infty$. Khi đó $\frac1n \log m(I_n) \to -\infty$ theo @eq:gkm-length, và cận trên trong chứng minh của @thm:gkm-lochs cho $\frac{d_n}{n} \to 0$. Vậy $e$ là một ngoại lệ của mọi định lý của Mục 6.5.
:::

::: definition def:gkm-badly-approximable (Số xấp xỉ kém)
Một số vô tỉ $x$ là một **số xấp xỉ kém** nếu có một $c > 0$ sao cho $\lvert x - \frac pq \rvert \ge \frac{c}{q^2}$ với mọi phân số $\frac pq$.
:::

::: proposition prop:gkm-badly-approximable (Các chữ số bị chặn)
Một số vô tỉ là số xấp xỉ kém khi và chỉ khi các chữ số của nó bị chặn. Tập các số xấp xỉ kém có độ đo $0$.
:::

::: proof
Ta có thể lấy $x \in X$. Cho $\lvert x - \frac pq \rvert \ge \frac{c}{q^2}$ với mọi phân số. Khi đó @eq:gkm-error cho $\frac{1}{a_{n+1} q_n^2} > \frac{c}{q_n^2}$, nên $a_{n+1} < \frac1c$ với mỗi $n \ge 0$. Ngược lại, cho $a_n \le M$ với mọi $n \ge 1$. Theo @eq:gkm-error mỗi phân số hội tụ có $\lvert x - \frac{p_n}{q_n} \rvert \ge \frac{1}{(M + 2) q_n^2}$. Một phân số tối giản $\frac pq$ không phải là phân số hội tụ có $\lvert x - \frac pq \rvert \ge \frac{1}{2q^2}$ theo @lem:gkm-legendre. Vậy ta lấy được $c = \frac{1}{M + 2}$.

Theo @thm:gkm-borel-bernstein với $b_n = M + 1$ hầu mọi $x$ có một chữ số lớn hơn $M$. Vậy các số có mọi chữ số nhiều nhất $M$ tạo thành một tập có độ đo không. Lấy hợp theo $M$.
:::

Vậy mọi số vô tỉ bậc hai là số xấp xỉ kém, còn $e$ thì không. Tập có độ đo không này là không đếm được: mỗi dãy gồm các chữ số $1$ và $2$ cho một phần tử của nó.

Với phần lớn các số nổi tiếng, chưa có gì được chứng minh. Người ta chưa biết các chữ số của $\pi$ có bị chặn hay không. Câu hỏi này còn mở với mỗi số đại số thực có bậc lớn hơn $2$ (xem bài tổng quan [@shallit1992]). Các chữ số của $\sqrt[3]{2}$, tính đến chữ số thứ $9782$, trông giống các chữ số của một số ngẫu nhiên (@exr:gkm-cube-root). Nhưng một phép tính chỉ cho thấy hữu hạn chữ số, và thay đổi hữu hạn chữ số bất kỳ thì mọi giới hạn của chương này vẫn như cũ. Vậy không phép tính nào có thể chứng minh hay bác bỏ rằng một số tuân theo luật Gauss.

::: check chk:gkm-exceptions
1. Với $x = [0; 1, 1, 1, \dots]$, giới hạn của $\frac1n \log q_n$ là gì?
2. Những số nào trong các số $\sqrt 3$, $e$ và $\frac{1 + \sqrt 5}{2}$ là số xấp xỉ kém?
3. Tìm một số có các chữ số không bị chặn mà trong đó chữ số $1$ có tần suất $1$.
:::

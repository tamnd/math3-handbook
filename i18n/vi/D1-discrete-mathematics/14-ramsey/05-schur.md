---
title: Định lý Schur
source: content/D1-discrete-mathematics/14-ramsey/05-schur.md
source_hash: "072a493d"
translator: agent
reviewed_by: ""
---

Lý thuyết Ramsey không chỉ nói về đồ thị. Năm 1916, I. Schur nghiên cứu phương trình $x^m + y^m = z^m$ theo modulo một số nguyên tố $p$ [@schur1916]. Trên đường đi, ông chứng minh một phát biểu về phương trình $x + y = z$ trên các số nguyên dương. Khi đó định lý Ramsey chưa được biết, nhưng ngày nay nó cho một chứng minh ngắn.

## Tập không chứa tổng

::: definition def:sum-free (Tập không chứa tổng)
Một tập $A$ các số nguyên dương là **tập không chứa tổng** nếu không có $x, y \in A$ nào với $x + y \in A$. Ở đây cho phép $x = y$: một tập không chứa tổng không bao giờ chứa cả $x$ và $2x$.
:::

::: lean def:sum-free
:::

Các số lẻ tạo thành một tập không chứa tổng, vì tổng của hai số lẻ là số chẵn. Tập $\{n + 1, \dots, 2n\}$ không chứa tổng, vì tổng của hai phần tử của nó ít nhất là $2n + 2$. Tập $\{1, 2, 3\}$ không phải là tập không chứa tổng, vì $1 + 2 = 3$, và $\{2, 4\}$ cũng không, vì $2 + 2 = 4$.

Tô màu các số nguyên $1, \dots, N$ bằng $r$ màu. Khi đó mỗi lớp màu là tập không chứa tổng khi và chỉ khi không có $x$, $y$ và $x + y$ nào cùng màu. Bạn có thể chia $\{1, \dots, N\}$ thành $r$ tập không chứa tổng không? Với $r = 2$, cách chia $\{1, 4\}$ và $\{2, 3\}$ thỏa mãn với $N = 4$. Với $N = 5$, không có cách chia nào thành hai tập không chứa tổng (@chk:ram-schur). Định lý Schur nói rằng với mỗi $r$, câu trả lời là không khi $N$ đủ lớn.

## Định lý

::: theorem thm:schur (Định lý Schur)
Cho $r \ge 1$ và $N = R_r(3) - 1$. Khi đó với mọi cách tô màu $\{1, \dots, N\}$ bằng $r$ màu, có $x, y \in \{1, \dots, N\}$ sao cho $x$, $y$ và $x + y$ cùng màu.
:::

::: proof
Gọi $c$ là một cách tô màu $\{1, \dots, N\}$ bằng $r$ màu. Lấy đồ thị đầy đủ trên $N + 1$ đỉnh $1, \dots, N + 1$. Cho cạnh $\{i, j\}$ màu $c(|i - j|)$. Đây là một cách tô màu các cạnh của $K_{N+1}$ bằng $r$ màu, vì $|i - j|$ nằm giữa 1 và $N$. Vì $N + 1 = R_r(3)$, có một tam giác đơn sắc $\{i, j, k\}$, chẳng hạn với $i < j < k$. Đặt $x = j - i$, $y = k - j$ và $z = k - i$. Khi đó $x + y = z$, và $x$, $y$, $z$ cho các màu của các cạnh $\{i, j\}$, $\{j, k\}$ và $\{i, k\}$ qua $c$. Ba cạnh này cùng màu, nên $c(x) = c(y) = c(z)$.
:::

::: lean thm:schur
:::

Chứng minh biến một cách tô màu các số thành một cách tô màu các cạnh bằng các hiệu. Một tam giác đơn sắc cho ba hiệu, và các hiệu của ba số luôn thỏa mãn $x + y = z$.

Theo ngôn ngữ tập không chứa tổng: không thể chia $\{1, \dots, N\}$ thành $r$ tập không chứa tổng khi $N \ge R_r(3) - 1$. Với $r = 2$, điều này cho $N = R(3, 3) - 1 = 5$, đúng là câu trả lời chính xác. Với $r = 3$, nó cho $N = 16$ từ @prop:ram-r333.

## Có thể đi xa đến đâu?

Gọi $S(r)$ là số $N$ lớn nhất sao cho $\{1, \dots, N\}$ có thể chia thành $r$ tập không chứa tổng. Theo @thm:schur, $S(r) \le R_r(3) - 2$. Các giá trị đầu tiên là $S(1) = 1$, $S(2) = 4$ và $S(3) = 13$. @fig:schur-coloring cho một cách chia $\{1, \dots, 13\}$ thành ba tập không chứa tổng. Không có cách chia nào của $\{1, \dots, 14\}$.

::: figure fig:schur-coloring {fig=d1-schur-coloring width=0.95}
Các số $1, \dots, 13$ với ba màu, mỗi lớp là một tập không chứa tổng: $\{1, 4, 10, 13\}$, $\{2, 3, 11, 12\}$ và $\{5, 6, 7, 8, 9\}$. Mỗi cung nối hai số cùng một lớp có tổng bằng 14. Vậy số 14 không thể vào lớp nào trong ba lớp.
:::

::: example ex:ram-schur-check (Kiểm tra ba lớp)
Trong lớp $\{5, 6, 7, 8, 9\}$, mỗi tổng ít nhất là 10, nên nó là tập không chứa tổng. Trong $\{1, 4, 10, 13\}$, các hiệu của hai phần tử là $3$, $9$, $12$, $6$, $9$ và $3$, và các số gấp đôi là $2$, $8$, $20$ và $26$. Không số nào trong đó nằm trong lớp, nên không có $x + y$ nào trong lớp bằng một phần tử khác của nó. Lớp $\{2, 3, 11, 12\}$ có các hiệu $1$, $9$, $10$, $8$, $9$, $1$ và các số gấp đôi $4$, $6$, $22$, $24$, cũng không số nào nằm trong lớp.
:::

Các giá trị tiếp theo là $S(4) = 44$, được L. D. Baumert tìm ra năm 1965 bằng máy tính, và $S(5) = 160$. M. Heule chứng minh $S(5) = 160$ năm 2017 bằng một bộ giải SAT, trong một phép tính mất 14 năm thời gian bộ xử lý [@heule2018]. Giá trị $S(6)$ chưa được biết.

Schur dùng định lý của ông cho các đồng dư. Với mỗi $m$ và mỗi số nguyên tố $p$ đủ lớn, ông chứng minh rằng $x^m + y^m \equiv z^m \pmod p$ có một nghiệm với $x$, $y$, $z$ không chia hết cho $p$. Vậy không thể loại trừ phương trình Fermat $x^m + y^m = z^m$ bằng cách chỉ làm việc theo modulo một số nguyên tố.

::: check chk:ram-schur
1. Hãy chỉ ra rằng không thể chia $\{1, \dots, 5\}$ thành hai tập không chứa tổng. (Bắt đầu với lớp của 1 và lớp của 2.)
2. Dùng hàm Go `Schur` hoặc kiểm tra bằng tay để xác nhận rằng $\{1, 4, 10, 13\}$ là tập không chứa tổng.
3. Hãy chỉ ra rằng tập các số $x$ với $x \equiv 1 \pmod 3$ là tập không chứa tổng.
:::

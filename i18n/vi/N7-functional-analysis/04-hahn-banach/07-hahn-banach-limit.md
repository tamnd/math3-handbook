---
title: Giới hạn Banach
source: content/N7-functional-analysis/04-hahn-banach/07-hahn-banach-limit.md
source_hash: "3e302729"
translator: agent
reviewed_by: ""
---

Mục 4.1 đặt câu hỏi về một mở rộng của giới hạn từ $c$ lên $\ell^\infty$ với chuẩn $1$. @thm:hahn-norming cho ngay một mở rộng như vậy. Banach đòi hỏi nhiều hơn: một phiếm hàm gán một giới hạn cho mỗi dãy bị chặn, và bảo toàn các tính chất của giới hạn có nghĩa với mọi dãy bị chặn [@banach1932].

## Định nghĩa

Cho $S^*$ là phép dịch trái trên $\ell^\infty$, tức là $S^* (x_1, x_2, \ldots) = (x_2, x_3, \ldots)$, như trong Chương 3. Viết $x \ge 0$ khi $x_k \ge 0$ với mọi $k$, và đặt $\mathbf{1} = (1, 1, \ldots)$.

::: definition def:hahn-banach-limit (Giới hạn Banach)
Một **giới hạn Banach** là một phiếm hàm tuyến tính $L$ trên $\ell^\infty$ có ba tính chất sau:

1. $L(S^* x) = L(x)$ với mỗi $x \in \ell^\infty$;
2. $L(x) \ge 0$ với mỗi $x \ge 0$;
3. $L(\mathbf{1}) = 1$.
:::

::: lean def:hahn-banach-limit
:::

Giới hạn thông thường có ba tính chất này trên $c$. Tính chất 1 nói rằng số hạng đầu tiên không quan trọng. Tính chất 2 cho $L(x) \le L(y)$ khi $x_k \le y_k$ với mọi $k$.

## Sự tồn tại

::: theorem thm:hahn-banach-limit-exists (Giới hạn Banach tồn tại)
Có một giới hạn Banach. Mỗi giới hạn Banach $L$ thỏa
$$ \liminf_k x_k \le L(x) \le \limsup_k x_k \qquad \text{với mỗi } x \in \ell^\infty . $$
Vậy $L(x) = \lim_k x_k$ với mỗi $x \in c$, $L$ bị chặn, và $\lVert L \rVert = 1$.
:::

::: proof
Với $x \in \ell^\infty$, gọi $A_n x = (x_1 + \dots + x_n)/n$ là trung bình của $n$ số hạng đầu tiên, và đặt
$$ p(x) = \limsup_n A_n x . $$
Mỗi $|A_n x| \le \lVert x \rVert_\infty$, nên $p(x)$ là một số thực. Mỗi $A_n$ tuyến tính, nên $p$ dưới tuyến tính, theo các nhận xét sau @def:hahn-sublinear. Áp dụng @thm:hahn-dominated với $M = \{0\}$ và $f = 0$. Định lý cho một $L$ tuyến tính trên $\ell^\infty$ với $L \le p$, và do đó $-p(-x) \le L(x) \le p(x)$.

Ta kiểm tra ba tính chất. Với mỗi $x$,
$$ A_n (S^* x - x) = \frac{(x_2 + \dots + x_{n+1}) - (x_1 + \dots + x_n)}{n} = \frac{x_{n+1} - x_1}{n} , $$
dần tới $0$. Vậy $p(S^* x - x) = 0$ và $p(x - S^* x) = 0$, và cả hai cận cho $L(S^* x - x) = 0$. Nếu $x \ge 0$ thì $A_n(-x) \le 0$, nên $L(-x) \le p(-x) \le 0$ và $L(x) \ge 0$. Cuối cùng $A_n \mathbf{1} = 1$ với mỗi $n$, nên $p(\mathbf{1}) = 1 = -p(-\mathbf{1})$ và $L(\mathbf{1}) = 1$.

Bây giờ cho $L$ là một giới hạn Banach bất kỳ, cho $x \in \ell^\infty$ và cho $s > \limsup_k x_k$. Khi đó $x_k \le s$ với mọi $k > N$, với một $N$ nào đó. Dãy $(S^*)^N x$ có các số hạng $x_{N+1}, x_{N+2}, \ldots$, nên $s \mathbf{1} - (S^*)^N x \ge 0$. Theo các tính chất 1, 2 và 3, $L(x) = L((S^*)^N x) \le s$. Vậy $L(x) \le \limsup_k x_k$. Cùng cận đó cho $-x$ cho $L(x) \ge \liminf_k x_k$. Với $x \in c$, hai cận đều bằng $\lim_k x_k$. Chúng cũng cho $|L(x)| \le \lVert x \rVert_\infty$, và $L(\mathbf{1}) = 1$, nên $\lVert L \rVert = 1$.
:::

::: lean thm:hahn-banach-limit-exists
:::

Giới hạn Banach trong chứng minh có cận mạnh hơn $\liminf_n A_n x \le L(x) \le \limsup_n A_n x$, vì $L \le p$. Vậy nó gán giá trị trung bình $\lim_n A_n x$ cho mỗi dãy có các trung bình hội tụ. Chẳng hạn, các trung bình của $x = (1, 0, 1, 0, \ldots)$ dần tới $\frac12$, như @fig:hahn-banach-limit cho thấy, nên $L(x) = \frac12$. Thực ra mọi giới hạn Banach đều có giá trị $\frac12$ tại $x$ này (@exr:hahn-banach-limit-alternating).

::: figure fig:hahn-banach-limit {fig=n7-hahn-banach-limit width=0.95}
Bên trái: dãy $x = (1, 0, 1, 0, \ldots)$, với $k \le 20$. Bên phải: trung bình $A_n x$ của $n$ số hạng đầu tiên của nó, với $n \le 40$. Trung bình này bằng $\frac12$ với $n$ chẵn và bằng $(n + 1)/(2n)$ với $n$ lẻ, nên nó dần tới $\frac12$.
:::

Mọi giới hạn Banach đều trùng nhau trên một dãy có các trung bình trên những cửa sổ dài gần đều một số. Ví dụ tiếp theo cho thấy điều này.

::: example ex:hahn-squares (Các số chính phương)
Đặt $x_k = 1$ nếu $k$ là một số chính phương và $x_k = 0$ trong trường hợp còn lại. Cố định $n$, và đặt $y_k = (x_k + x_{k+1} + \dots + x_{k+n-1})/n$ là trung bình trên cửa sổ $n$ số hạng bắt đầu tại $k$. Khi đó $y = \frac1n \sum_{j < n} (S^*)^j x$, nên mỗi giới hạn Banach có $L(y) = L(x)$. Căn bậc hai của các số chính phương trong cửa sổ nằm trong $[\sqrt{k}, \sqrt{k + n - 1}]$, một khoảng có độ dài nhỏ hơn $\sqrt{n}$. Vậy cửa sổ chứa nhiều nhất $1 + \sqrt{n}$ số chính phương, và $0 \le y_k \le (1 + \sqrt{n})/n$. Theo @thm:hahn-banach-limit-exists, $0 \le L(x) = L(y) \le (1 + \sqrt{n})/n$. Cho $n \to \infty$ ta được $L(x) = 0$ với mỗi giới hạn Banach $L$.
:::

## Đối ngẫu của $\ell^\infty$

Chương 3 cho thấy đối ngẫu của $\ell^\infty$ chứa $\ell^1$ qua $b \mapsto \varphi_b$, và hứa rằng đối ngẫu này lớn hơn.

::: corollary cor:hahn-ellinfty-dual (Đối ngẫu của $\ell^\infty$ lớn hơn $\ell^1$)
Không giới hạn Banach nào có dạng $\varphi_b(x) = \sum_k b_k x_k$ với $b \in \ell^1$. Vậy ánh xạ $b \mapsto \varphi_b$ từ $\ell^1$ vào $(\ell^\infty)^*$ không là toàn ánh.
:::

::: proof
Cho $L$ là một giới hạn Banach. Mỗi $e_k$ thuộc $c$ với giới hạn $0$, nên $L(e_k) = 0$ theo @thm:hahn-banach-limit-exists. Nếu $L = \varphi_b$ thì $b_k = \varphi_b(e_k) = 0$ với mỗi $k$, nên $L = 0$. Điều này sai, vì $L(\mathbf{1}) = 1$.
:::

::: lean cor:hahn-ellinfty-dual
:::

Cùng chứng minh đó áp dụng cho mỗi mở rộng của giới hạn từ $c$ lên $\ell^\infty$, như trong Mục 4.1. Chưa ai biết một công thức cho giới hạn Banach, và chứng minh của ta dùng bổ đề Zorn, vì $\ell^\infty$ không khả li.

## Một mật độ cộng tính hữu hạn

Một giới hạn Banach gán một kích thước cho mỗi tập con của các số nguyên dương. Với $A \subseteq \{1, 2, 3, \ldots\}$, gọi $1_A$ là dãy có $1$ tại các phần tử của $A$ và $0$ ở những chỗ khác, và đặt $\mu(A) = L(1_A)$. Khi đó:

- $0 \le \mu(A) \le 1$, và $\mu$ của tập mọi số nguyên dương bằng $1$;
- $\mu(A \cup B) = \mu(A) + \mu(B)$ với $A$ và $B$ rời nhau, vì $1_{A \cup B} = 1_A + 1_B$;
- $\mu(A + 1) = \mu(A)$, vì $S^* 1_{A + 1} = 1_A$, trong đó $A + 1 = \{ a + 1 : a \in A \}$;
- $\mu(A) = 0$ với mỗi $A$ hữu hạn, vì khi đó $1_A \in c_0$;
- $\mu$ của tập các số chính phương bằng $0$, theo @ex:hahn-squares.

Với giới hạn Banach trong chứng minh của @thm:hahn-banach-limit-exists, $\mu(A)$ là mật độ tự nhiên $\lim_n |A \cap \{1, \dots, n\}|/n$ khi giới hạn này tồn tại. Nhưng $\mu$ không là một độ đo theo nghĩa của N6. Tập các số nguyên dương là hợp của một họ đếm được các tập $\{ k \}$, mỗi tập có $\mu(\{ k \}) = 0$, trong khi $\mu$ của hợp bằng $1$. Vậy $\mu$ cộng tính với hợp hữu hạn, nhưng không cộng tính với hợp đếm được.

::: check chk:hahn-banach-limit
1. Đặt $x_k = 1$ nếu $k$ là một lũy thừa của $2$ và $x_k = 0$ trong trường hợp còn lại. Chứng minh rằng $L(x) = 0$ với mỗi giới hạn Banach $L$.
2. Ánh xạ $x \mapsto \limsup_k x_k$ có tuyến tính trên $\ell^\infty$ không? Hãy dùng dãy của @ex:hahn-squares để trả lời.
3. Cho $L$ là một giới hạn Banach và $x \in \ell^\infty$. Chứng minh rằng $L(x) = L(y)$ khi $x_k = y_k$ với mọi $k \ge 100$.
:::

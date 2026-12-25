---
title: "Số mũ tốt nhất"
source: content/T8-diophantine-approximation/08-roth/01-drot-opening.md
source_hash: "30ad895f"
translator: agent
reviewed_by: ""
---

Liên phân số của $\sqrt[3]2 = 1.259921\ldots$ bắt đầu bằng $[1; 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2, \dots]$. Với một phân số $p/q$ có $q \geq 2$, ta gọi số $e$ với $\lvert\sqrt[3]2 - p/q\rvert = q^{-e}$ là *số mũ* của phân số đó.

::: example ex:drot-convergents (Các số mũ đầu tiên của căn bậc ba của hai)
Các phân số hội tụ $\frac43$, $\frac54$, $\frac{29}{23}$, $\frac{34}{27}$ và $\frac{63}{50}$ có các số mũ $2.3772\ldots$, $3.3276\ldots$, $2.2199\ldots$, $2.2211\ldots$ và $2.4147\ldots$. Về sau, các số mũ đến gần $2$ hơn. Phân số hội tụ có $q_{12} = 76504$ cho $2.2155\ldots$. Phân số hội tụ có $q_{34} = 57348453460122131$ cho $2.1627\ldots$, vì thương riêng tiếp theo là $a_{35} = 534$.
:::

Theo @thm:cfr-error, một phân số hội tụ của $\xi$ với $n \geq 1$ thỏa mãn $\lvert\xi - p_n/q_n\rvert < 1/(q_nq_{n+1}) < 1/(a_{n+1}q_n^2)$. Vậy số mũ của nó lớn hơn $2$, và số mũ đó lớn khi thương riêng tiếp theo lớn so với $q_n$. Số mũ $3.33$ của $\frac54$ là do $a_3 = 5$ với $q_2 = 4$.

@fig:drot-convergents so sánh các số mũ này với các định lý của Chương 7 cho bậc $3$ (@ex:dsie-five-exponents).

## Định lý Roth

Một số được chọn ngẫu nhiên cũng như vậy. Cho $\nu > 2$. Các số $\xi \in [0, 1]$ với $\lvert\xi - p/q\rvert < q^{-\nu}$ với một $p$ nào đó và một $q$ cho trước có độ đo không quá $2(q + 1)q^{-\nu}$. Tổng trên mọi $q \geq Q$ tiến đến $0$ khi $Q \to \infty$, nên các $\xi$ có vô hạn phân số như vậy có độ đo $0$. Cùng với @prop:cfr-dirichlet, hầu mọi số thực có số mũ vô tỉ bằng $2$ (@def:dcfr-irrationality-exponent). Roth chứng minh rằng mọi số vô tỉ đại số cũng vậy [@roth1955].

::: theorem thm:drot-roth (Roth) {lean="none: Mathlib has Liouville.transcendental and LiouvilleWith, but no theorem beyond Liouville's"}
Cho $\alpha$ là một số đại số thực không hữu tỉ, và cho $\varepsilon > 0$. Khi đó chỉ có hữu hạn phân số $p/q$ với các số nguyên $p$ và $q \geq 1$ thỏa mãn
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac1{q^{2+\varepsilon}} . $$ {#eq:drot-roth}
:::

Đây là **định lý Roth về xấp xỉ**. Ở đây, “hữu hạn phân số” có nghĩa là hữu hạn số hữu tỉ. Nói “hữu hạn cặp $(p, q)$” cũng tương đương. Nếu $kp'/kq'$ thỏa mãn @eq:drot-roth, thì dạng tối giản $p'/q'$ cũng vậy. Mặt khác, với $p'/q'$ cố định, bất đẳng thức $\lvert\alpha - p'/q'\rvert < (kq')^{-2-\varepsilon}$ sai khi $k$ lớn.

Số mũ $2$ là tốt nhất có thể, vì mọi số vô tỉ $\xi$ có vô hạn phân số với $\lvert\xi - p/q\rvert < q^{-2}$ (@prop:cfr-dirichlet). Vậy định lý Roth nói rằng $\mu(\alpha) = 2$, và không thể bỏ $\varepsilon$ (@exr:drot-epsilon-zero). Với một số bậc hai, bất đẳng thức Liouville mạnh hơn (@exr:drot-quadratic).

Với các thương riêng của $\alpha$, định lý nói rằng với mỗi $\varepsilon > 0$, ta có $a_{n+1} \leq q_n^\varepsilon$ với mọi $n$ đủ lớn (@thm:dcfr-exponent với $\mu(\alpha) = 2$).

::: remark rem:drot-bounded (Các thương riêng bị chặn)
Một số vô tỉ bậc hai có liên phân số tuần hoàn (@thm:cfr-lagrange-periodic), nên các thương riêng của nó bị chặn. Với một số đại số thực bậc ít nhất $3$, chưa ai trả lời được câu hỏi này. Tính đến ngày 24 tháng 12 năm 2026, ta xét các tài liệu đã qua phản biện mà ta biết. Trong đó, chưa có số nào như vậy được chứng minh là có các thương riêng bị chặn. Cũng chưa có số nào được chứng minh là có các thương riêng không bị chặn. Hầu mọi số thực có các thương riêng không bị chặn, theo khẳng định thứ nhất của @exr:drot-almost-all và Chương 11.
:::

## Các số nguyên đại số

Chứng minh đơn giản hơn nếu $\alpha$ là một số nguyên đại số. Cho $f(x) = a_nx^n + \dots + a_0$ là đa thức tối tiểu nguyên bản của $\alpha$ trong $\mathbb{Z}[x]$, với $a = a_n \geq 1$. Khi đó $a\alpha$ là một nghiệm của
$$ a^{n-1}f\Bigl(\frac xa\Bigr) = x^n + a_{n-1}x^{n-1} + a_{n-2}a\,x^{n-2} + \dots + a_0a^{n-1} , $$
một đa thức monic, bất khả quy, có hệ số nguyên. Vậy $a\alpha$ là một số nguyên đại số bậc $n$.

::: lemma lem:drot-integer (Đưa về các số nguyên đại số) {lean="none: for this chapter only"}
Nếu @thm:drot-roth đúng với mọi số nguyên đại số thực bậc ít nhất $2$, thì nó đúng với mọi số vô tỉ đại số thực.
:::

::: proof
Cho $\alpha$ và $a$ như trên, và giả sử @eq:drot-roth có vô hạn nghiệm $p/q$ với một $\varepsilon > 0$ nào đó. Với mỗi nghiệm này,
$$ \left\lvert a\alpha - \frac{ap}q\right\rvert < \frac a{q^{2+\varepsilon}} \leq \frac1{q^{2+\varepsilon/2}} \qquad\text{khi } q^{\varepsilon/2} \geq a . $$
Chỉ có hữu hạn nghiệm với $q < a^{2/\varepsilon}$, bởi vì với mỗi $q$, có nhiều nhất hai phân số $p/q$ nằm trong một khoảng mở có độ dài $2q^{-2}$. Vậy có vô hạn số hữu tỉ $ap/q$ thỏa mãn @eq:drot-roth cho số nguyên đại số $a\alpha$, với $\frac\varepsilon2$ thay cho $\varepsilon$. Các số $p/q$ khác nhau cho các số $ap/q$ khác nhau. Điều này mâu thuẫn với định lý cho $a\alpha$.
:::

Từ đây đến hết Mục 8.7, $\alpha$ là một số nguyên đại số thực bậc $n \geq 2$, với đa thức tối tiểu monic $f \in \mathbb{Z}[x]$.

## Kế hoạch

Chứng minh có bốn bước, và @fig:drot-plan cho thấy chúng theo thứ tự các lựa chọn.

1. *Một đa thức.* Dựng $P \in \mathbb{Z}[x_1, \dots, x_m]$ với các hệ số nhỏ và chỉ số lớn tại $(\alpha, \dots, \alpha)$ (các Mục 8.2 đến 8.4).
2. *Các giá trị nhỏ.* Tại $m$ phân số tốt, $P$ cũng có chỉ số lớn, vì một giá trị khác không sẽ nhỏ hơn mức mà mẫu số của nó cho phép (Mục 8.5).
3. *Bổ đề Roth.* Một đa thức nguyên không có chỉ số lớn tại một điểm có các mẫu số lớn, nếu các bậc của nó giảm nhanh (Mục 8.6).
4. *Các lựa chọn.* Chọn $m$, các phân số và các bậc sao cho bước 2 và bước 3 mâu thuẫn với nhau (Mục 8.7).

::: figure fig:drot-plan {fig=t8-drot-plan width=0.95}
Kế hoạch của chứng minh. Các lựa chọn đi từ trái sang phải: $\varepsilon$ và bậc $n$ xác định $m$, sau đó là các phân số, và các bậc đến cuối cùng. Hai cận của chỉ số gặp nhau ở bên phải.
:::

Bước 3 là ý tưởng mới của Roth. Thue và Siegel dùng hai biến, và ở đó một định thức làm công việc của bước 3 (@lem:dsie-nonvanishing).

::: check chk:drot-opening
1. Tìm số mũ của phân số hội tụ $\frac{29}{23}$ của $\sqrt[3]2$ đến hai chữ số thập phân, và so sánh sơ bộ nó với cận $2 + \log a_4/\log q_3$.
2. Tìm số $a$ của @lem:drot-integer cho $\alpha = \frac{\sqrt2}3$, và đa thức tối tiểu monic của $a\alpha$.
3. Liệu @thm:drot-roth có nói gì về các phân số với $q^{2+\varepsilon}\lvert\alpha - p/q\rvert < 10$ không?
:::

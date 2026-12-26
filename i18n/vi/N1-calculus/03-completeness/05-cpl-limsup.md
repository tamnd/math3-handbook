---
title: Giới hạn trên và giới hạn dưới
source: content/N1-calculus/03-completeness/05-cpl-limsup.md
source_hash: "58601340"
translator: agent
reviewed_by: ""
---

Một dãy bị chặn có thể không có giới hạn, nhưng nó luôn có một giới hạn lớn nhất và một giới hạn nhỏ nhất của các dãy con. Hai số này đo biên độ dao động còn lại của dãy khi $n$ tăng. Chúng tồn tại với mọi dãy bị chặn, nên là một công cụ tốt khi bạn chưa biết giới hạn có tồn tại hay không.

## Cận trên đúng của các phần đuôi

Cho $(a_n)$ bị chặn. Với mỗi $n$, lấy cận trên đúng và cận dưới đúng của phần đuôi bắt đầu từ $n$:
$$ S_n = \sup \{ a_k : k \ge n \} , \qquad I_n = \inf \{ a_k : k \ge n \} . $$
Chúng tồn tại nhờ tính đầy đủ. Phần đuôi từ $n + 1$ là một phần của phần đuôi từ $n$, nên cận trên đúng của nó không lớn hơn và cận dưới đúng của nó không nhỏ hơn:
$$ I_1 \le I_2 \le I_3 \le \dots \le S_3 \le S_2 \le S_1 . $$
Vậy $(S_n)$ giảm và bị chặn dưới bởi $I_1$, còn $(I_n)$ tăng và bị chặn trên bởi $S_1$. Cả hai đều hội tụ theo @thm:monotone-convergence.

::: definition def:limsup (Giới hạn trên)
**Giới hạn trên** của một dãy bị chặn $(a_n)$ là
$$ \limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup \{ a_k : k \ge n \} = \inf_{n \ge 1} \sup \{ a_k : k \ge n \} . $$
:::

::: lean def:limsup
:::

::: definition def:liminf (Giới hạn dưới)
**Giới hạn dưới** của một dãy bị chặn $(a_n)$ là
$$ \liminf_{n \to \infty} a_n = \lim_{n \to \infty} \inf \{ a_k : k \ge n \} = \sup_{n \ge 1} \inf \{ a_k : k \ge n \} . $$
:::

::: lean def:liminf
:::

Dạng thứ hai trong mỗi định nghĩa đến từ @thm:monotone-convergence: một dãy giảm dần tới cận dưới đúng của nó, và một dãy tăng dần tới cận trên đúng của nó. Vì $I_n \le S_n$ với mọi $n$, @prop:limit-preserves-le cho $\liminf a_n \le \limsup a_n$.

::: example ex:cpl-limsup-alternating (Một dãy dao động giữa hai giá trị)
Cho $a_n = (-1)^n (1 + 1/n)$. Số hạng lớn nhất của phần đuôi từ $n$ là số hạng chẵn đầu tiên trong đó, nên $S_n = 1 + 1/m$, trong đó $m$ là số chẵn nhỏ nhất với $m \ge n$. Chẳng hạn $S_1 = S_2 = \tfrac32$ và $S_3 = S_4 = \tfrac54$. Tương tự, $I_n = -(1 + 1/m')$, trong đó $m'$ là số lẻ nhỏ nhất với $m' \ge n$. Vậy
$$ \limsup_{n \to \infty} a_n = 1 , \qquad \liminf_{n \to \infty} a_n = -1 . $$
@fig:cpl-limsup-liminf vẽ hai đường bậc thang.
:::

::: figure fig:cpl-limsup-liminf {fig=n1-limsup-liminf width=1}
Dãy $a_n = (-1)^n (1 + 1/n)$ với $n = 1, \dots, 24$. Các bậc trên là $S_n = \sup \{ a_k : k \ge n \}$ và đi xuống về $\limsup a_n = 1$; các bậc dưới là $I_n = \inf \{ a_k : k \ge n \}$ và đi lên về $\liminf a_n = -1$. Các bậc chỉ thay đổi tại những số hạng mà ở đó phần đuôi mất đi phần tử lớn nhất hoặc nhỏ nhất của nó.
:::

Thêm vài ví dụ:

1. $a_n = 1/n$: $S_n = 1/n$ và $I_n = 0$, nên cả hai đều bằng 0.
2. $a_n = (-1)^n$: $S_n = 1$ và $I_n = -1$ với mọi $n$, nên $\limsup a_n = 1$ và $\liminf a_n = -1$.
3. $a_n = \cos(n \pi / 3)$: các giá trị lặp lại với chu kỳ 6 và là $\tfrac12, -\tfrac12, -1, -\tfrac12, \tfrac12, 1$. Vậy $\limsup a_n = 1$ và $\liminf a_n = -1$.

Lưu ý rằng $\limsup a_n$ không nhất thiết là một số hạng của dãy, và $\sup_n a_n$ có thể lớn hơn nó. Với $a_n = (-1)^n (1 + 1/n)$, cận trên đúng của mọi số hạng là $\tfrac32$, nhưng giới hạn trên là 1. Hữu hạn số hạng có thể làm thay đổi cận trên đúng, nhưng không làm thay đổi giới hạn trên.

## Một tiêu chuẩn với epsilon

Định nghĩa là giới hạn của các cận trên đúng, và khó dùng trong chứng minh. Mệnh đề sau cho biết $\limsup a_n = L$ có nghĩa gì đối với chính các số hạng.

::: proposition prop:limsup-characterization (Giới hạn trên theo epsilon)
Cho $(a_n)$ bị chặn và $L \in \mathbb{R}$. Khi đó $L = \limsup a_n$ khi và chỉ khi với mọi $\varepsilon > 0$:

1. $a_n < L + \varepsilon$ với mọi $n$ từ một chỉ số $N$ nào đó trở đi, và
2. $a_n > L - \varepsilon$ với vô số $n$.
:::

::: proof
Giả sử $L = \limsup a_n$, và cho $\varepsilon > 0$. Vì $S_n$ giảm về $L$ nên có $N$ với $S_N < L + \varepsilon$, và khi đó $a_n \le S_N < L + \varepsilon$ với $n \ge N$. Đó là điều kiện 1. Ngoài ra $S_n \ge L$ với mọi $n$, vì $L$ là cận dưới đúng của các $S_n$. Vậy $L - \varepsilon$ nhỏ hơn cận trên đúng $S_n$ của phần đuôi từ $n$, và theo @prop:reals-sup-approx có một $k \ge n$ với $a_k > L - \varepsilon$. Điều này đúng với mọi $n$, nên đúng với vô số $k$. Đó là điều kiện 2.

Tiếp theo, giả sử điều kiện 1 và 2 được thỏa, và cho $\varepsilon > 0$. Theo điều kiện 1, $S_n \le L + \varepsilon$ với $n \ge N$, do đó $\limsup a_n \le L + \varepsilon$. Theo điều kiện 2, mọi phần đuôi đều chứa một số hạng lớn hơn $L - \varepsilon$, nên $S_n > L - \varepsilon$ với mọi $n$, và $\limsup a_n \ge L - \varepsilon$. Điều này đúng với mọi $\varepsilon > 0$, nên $\limsup a_n = L$.
:::

::: lean prop:limsup-characterization
:::

Nói bằng lời: chỉ có hữu hạn số hạng nằm trên $L + \varepsilon$, nhưng có vô số số hạng nằm trên $L - \varepsilon$. Điều tương tự đúng cho giới hạn dưới, với các bất đẳng thức đổi chiều.

## Giới hạn lớn nhất của một dãy con

::: proposition prop:cpl-limsup-subsequence (Giới hạn lớn nhất và nhỏ nhất của các dãy con)
Cho $(a_n)$ bị chặn. Khi đó có một dãy con dần tới $\limsup a_n$, và có một dãy con dần tới $\liminf a_n$. Nếu một dãy con dần tới $x$ thì $\liminf a_n \le x \le \limsup a_n$.
:::

::: proof
Đặt $L = \limsup a_n$. Ta chọn $n_1 < n_2 < \dots$ lần lượt từng bước. Với $\varepsilon = 1/k$, điều kiện 1 của @prop:limsup-characterization cho một $N_k$, và điều kiện 2 cho một chỉ số $n_k > \max\{ n_{k-1}, N_k \}$ với $a_{n_k} > L - 1/k$. Khi đó $L - 1/k < a_{n_k} < L + 1/k$, nên $a_{n_k} \to L$. Chứng minh cho $\liminf a_n$ tương tự.

Nếu $a_{n_k} \to x$ thì $I_{n_k} \le a_{n_k} \le S_{n_k}$ với mọi $k$. Theo @prop:cpl-subsequence-limit, các dãy con $(S_{n_k})$ và $(I_{n_k})$ dần tới $\limsup a_n$ và $\liminf a_n$, và @prop:limit-preserves-le cho các bất đẳng thức.
:::

::: lean prop:cpl-limsup-subsequence
:::

Vậy $\limsup a_n$ là giới hạn lớn nhất của một dãy con hội tụ, và $\liminf a_n$ là giới hạn nhỏ nhất. Mệnh đề này cho chứng minh thứ ba của @thm:bolzano-weierstrass, và chứng minh này chỉ ra được giới hạn.

::: proposition prop:cpl-converges-iff-equal (Hội tụ qua limsup và liminf)
Một dãy bị chặn $(a_n)$ hội tụ khi và chỉ khi $\limsup a_n = \liminf a_n$. Khi đó giá trị chung là giới hạn của dãy.
:::

::: proof
Nếu $\limsup a_n = \liminf a_n = L$ thì $I_n \le a_n \le S_n$, và cả hai dãy ở hai bên đều dần tới $L$. Vậy $a_n \to L$ theo @thm:squeeze. Nếu $a_n \to L$ thì cả dãy là một dãy con của chính nó dần tới $L$, và mọi dãy con đều dần tới $L$ theo @prop:cpl-subsequence-limit. Theo @prop:cpl-limsup-subsequence, các số $\limsup a_n$ và $\liminf a_n$ là giới hạn của các dãy con, nên cả hai đều bằng $L$.
:::

::: lean prop:cpl-converges-iff-equal
:::

Với một dãy không bị chặn trên, ta viết $\limsup a_n = \infty$, và với một dãy không bị chặn dưới, ta viết $\liminf a_n = -\infty$. Với các quy ước này, mọi dãy đều có giới hạn trên và giới hạn dưới. Tiêu chuẩn căn ở Chương 4 (@prop:ser-root-test) đòi giới hạn của $\sqrt[n]{a_n}$. Tiêu chuẩn vẫn đúng khi thay giới hạn đó bằng $\limsup \sqrt[n]{a_n}$, nên nó còn kết luận được cả khi các căn không có giới hạn. @exr:cpl-root-test-limsup yêu cầu chứng minh điều này.

::: check chk:cpl-limsup
1. Tìm $\limsup a_n$ và $\liminf a_n$ với $a_n = (-1)^n + 1/n$.
2. Tìm $\sup_n a_n$ và $\limsup a_n$ với $a_n = 1 + (-1)^n / n$.
3. Một dãy bị chặn có $\limsup a_n = 3$. Có thể có vô số số hạng lớn hơn $3.01$ không? Có thể có vô số số hạng lớn hơn $2.99$ không? Có bắt buộc phải như vậy không?
:::

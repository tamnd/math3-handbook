---
title: "Định lý về nghiệm hữu tỉ"
source: content/S17-functions-and-graphs/09-rational-roots/02-rrt-theorem.md
source_hash: "7bf1895c"
translator: agent
reviewed_by: ""
---

Đa thức $f(x) = 2x^3 + 3x^2 - 8x + 3$ ở đầu chương có nghiệm $\frac{1}{2}$, không phải là số nguyên. Ta có thể nói gì về một nghiệm như vậy? Giả sử một phân số $\frac{p}{q}$ là một nghiệm. Hãy thay nó vào $f$ và nhân với $q^3$:
$$ 2p^3 + 3p^2q - 8pq^2 + 3q^3 = 0. $$
Mọi hạng tử trừ hạng tử cuối đều có nhân tử $p$, và mọi hạng tử trừ hạng tử đầu đều có nhân tử $q$. Vậy
$$ 3q^3 = -p\left(2p^2 + 3pq - 8q^2\right), \qquad 2p^3 = -q\left(3p^2 - 8pq + 3q^2\right). $$
Vậy $p$ là ước của $3q^3$, và $q$ là ước của $2p^3$. Nếu phân số là tối giản, thì $p$ và $q$ không có ước nguyên tố chung. Khi đó các nhân tử $q^3$ và $p^3$ không giúp gì cho các phép chia, và ta chờ đợi rằng $p$ là ước của 3 và $q$ là ước của 2. Bổ đề tiếp theo làm cho bước này trở nên chính xác.

## Một bổ đề về các số nguyên tố cùng nhau

Nhắc lại từ S10 rằng hai số nguyên là nguyên tố cùng nhau khi ước chung dương duy nhất của chúng là 1. Quan hệ chia hết không phụ thuộc vào dấu: $b$ là ước của $m$ khi và chỉ khi $-b$ là ước của $m$, và khi và chỉ khi $b$ là ước của $-m$.

::: lemma lem:rrt-coprime (Một nhân tử nguyên tố cùng nhau không giúp gì)
Cho $b$, $c$ và $m$ là các số nguyên với $b \ne 0$. Nếu $b$ và $c$ nguyên tố cùng nhau và $b$ là ước của $cm$, thì $b$ là ước của $m$.
:::

::: proof
Dấu không quan trọng, nên ta có thể lấy $b > 0$. Ta dùng quy nạp theo số $k$ các thừa số nguyên tố của $b$, đếm cả lặp lại. Chẳng hạn, $12 = 2 \cdot 2 \cdot 3$ có $k = 3$.

Nếu $k = 0$, thì $b = 1$, và 1 là ước của $m$.

Bây giờ cho $k \ge 1$, và giả sử bổ đề đúng với mọi số dương có $k - 1$ thừa số nguyên tố. Gọi $P$ là một ước nguyên tố của $b$, và viết $b = Pb'$. Khi đó $b'$ có $k - 1$ thừa số nguyên tố. Vì $P$ là ước của $b$ và $b$ là ước của $cm$, số nguyên tố $P$ là ước của $cm$. Theo @prop:prm-euclid, dùng cho các số tự nhiên $|c|$ và $|m|$, số nguyên tố $P$ là ước của $c$ hoặc của $m$. Nó không phải là ước của $c$: nếu không thì $P$ sẽ là một ước chung lớn hơn 1 của $b$ và $c$. Vậy $P$ là ước của $m$, và ta có thể viết $m = Pm'$.

Bây giờ $Pb'$ là ước của $cPm'$, nên $cPm' = Pb'e$ với một số nguyên $e$. Ta giản ước $P \ne 0$ và được $cm' = b'e$, nên $b'$ là ước của $cm'$. Mỗi ước chung của $b'$ và $c$ là ước của $b$ và $c$, nên $b'$ và $c$ nguyên tố cùng nhau. Theo giả thiết quy nạp, $b'$ là ước của $m'$. Khi đó $b = Pb'$ là ước của $Pm' = m$.
:::

Ta dùng bổ đề nhiều lần liên tiếp. Nếu $b$ và $c$ nguyên tố cùng nhau và $b$ là ước của $c^km$, thì bổ đề cho $b$ là ước của $c^{k-1}m$, rồi $b$ là ước của $c^{k-2}m$, và sau $k$ bước thì $b$ là ước của $m$.

## Định lý

::: theorem thm:rrt-rational-root (Định lý về nghiệm hữu tỉ)
Cho $f(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0$ là một đa thức với hệ số nguyên, với $n \ge 1$ và $a_n \ne 0$. Cho $p$ và $q$ là các số nguyên nguyên tố cùng nhau với $q > 0$. Nếu $\frac{p}{q}$ là một nghiệm của $f$, thì $p$ là ước của hạng tử tự do $a_0$, và $q$ là ước của hệ số cao nhất $a_n$. Mệnh đề này là **định lý về nghiệm hữu tỉ**.
:::

::: proof
Từ $f\left(\frac{p}{q}\right) = 0$, hãy nhân với $q^n$. Hạng tử $a_k\left(\frac{p}{q}\right)^k$ trở thành $a_kp^kq^{n-k}$, nên
$$ a_np^n + a_{n-1}p^{n-1}q + \cdots + a_1pq^{n-1} + a_0q^n = 0. $$
Mọi hạng tử trừ hạng tử cuối đều có nhân tử $p$. Vậy
$$ a_0q^n = -p\left(a_np^{n-1} + a_{n-1}p^{n-2}q + \cdots + a_1q^{n-1}\right). $$
Biểu thức trong ngoặc là một số nguyên, nên $p$ là ước của $a_0q^n$. Nếu $p = 0$, thì $a_0 = 0$ theo đẳng thức này, và 0 là ước của 0. Nếu $p \ne 0$, thì $p$ và $q$ nguyên tố cùng nhau, và @lem:rrt-coprime, dùng $n$ lần, cho $p$ là ước của $a_0$.

Tương tự, mọi hạng tử trừ hạng tử đầu đều có nhân tử $q$:
$$ a_np^n = -q\left(a_{n-1}p^{n-1} + a_{n-2}p^{n-2}q + \cdots + a_0q^{n-1}\right). $$
Vậy $q$ là ước của $a_np^n$. Vì $q$ và $p$ nguyên tố cùng nhau, @lem:rrt-coprime, dùng $n$ lần, cho $q$ là ước của $a_n$.
:::

Mỗi số hữu tỉ có thể viết thành một phân số tối giản $\frac{p}{q}$ với $q > 0$ (@prop:gcl-simplest). Vậy định lý cho một danh sách hữu hạn chứa mọi nghiệm hữu tỉ: các phân số $\pm\frac{p}{q}$, trong đó $p$ là một ước dương của $a_0$ và $q$ là một ước dương của $a_n$. Ở đây ta cần $a_0 \ne 0$. Nếu $a_0 = 0$, trước hết ta đặt nhân tử $x$ ra ngoài, như trong Mục 1.

::: example ex:rrt-opening-list (Phương trình mở đầu)
Với $f(x) = 2x^3 + 3x^2 - 8x + 3$, tử số $p$ là ước của 3 và mẫu số $q$ là ước của 2. Với $p \in \{1, 3\}$ và $q \in \{1, 2\}$ và cả hai dấu, ta được tám nghiệm khả dĩ, được sắp xếp trong @fig:rrt-candidates:
$$ \pm 1, \quad \pm 3, \quad \pm\tfrac{1}{2}, \quad \pm\tfrac{3}{2}. $$
Ta thử chúng. $f(1) = 2 + 3 - 8 + 3 = 0$ và $f(-3) = -54 + 27 + 24 + 3 = 0$. Ngoài ra
$$ f\left(\tfrac{1}{2}\right) = \tfrac{2}{8} + \tfrac{3}{4} - 4 + 3 = 0. $$
Vậy các nghiệm là 1, $-3$ và $\frac{1}{2}$, và $f(x) = (x - 1)(x + 3)(2x - 1)$. Nhân tử là $2x - 1$, chứ không phải $x - \frac{1}{2}$, để các hệ số vẫn là số nguyên và hệ số cao nhất là 2.
:::

::: figure fig:rrt-candidates {fig=s17-rrt-candidates width=0.8}
Các nghiệm khả dĩ của $2x^3 + 3x^2 - 8x + 3$. Đường trên ứng với mẫu số 1 và đường dưới ứng với mẫu số 2. Các tử số là 1 và 3, với cả hai dấu. Ba nghiệm $-3$, 1 và $\frac{1}{2}$ được tô đậm.
:::

## Đa thức monic

Một đa thức [[monic-polynomial|monic]] có hệ số cao nhất bằng 1. Khi đó mẫu số của một nghiệm phải là ước của 1.

::: corollary cor:rrt-monic (Nghiệm hữu tỉ của một đa thức monic)
Cho $f$ là một đa thức monic với hệ số nguyên. Khi đó mỗi nghiệm hữu tỉ của $f$ là một số nguyên, và nó là ước của hạng tử tự do nếu hạng tử tự do khác 0.
:::

::: proof
Viết một nghiệm hữu tỉ thành phân số tối giản $\frac{p}{q}$ với $q > 0$. Theo @thm:rrt-rational-root, $q$ là ước của hệ số cao nhất 1. Vậy $q = 1$, và nghiệm là số nguyên $p$. Nếu $a_0 \ne 0$, thì $p$ là ước của $a_0$ theo cùng định lý đó.
:::

::: example ex:rrt-monic (Một đa thức bậc ba monic không có nghiệm hữu tỉ)
Cho $f(x) = x^3 - 3x + 1$. Theo @cor:rrt-monic, một nghiệm hữu tỉ là một số nguyên là ước của 1, nên nó là 1 hoặc $-1$. Nhưng $f(1) = 1 - 3 + 1 = -1$ và $f(-1) = -1 + 3 + 1 = 3$. Vậy $f$ không có nghiệm hữu tỉ.

@fig:rrt-monic cho thấy $f$ vẫn có ba nghiệm thực. Chúng ở gần $-1.88$, $0.35$ và $1.53$, và cả ba đều vô tỉ. Từ $f(0) = 1$, $f(1) = -1$ và $f(2) = 3$ ta thấy dấu thay đổi giữa 0 và 1 và giữa 1 và 2. Trong Mục 5 ta sẽ thấy vì sao các công thức quen thuộc không cho các nghiệm này ở dạng đơn giản.
:::

::: figure fig:rrt-monic {fig=s17-rrt-monic width=0.8}
Đồ thị của $f(x) = x^3 - 3x + 1$. Các nghiệm khả dĩ duy nhất là $\pm 1$, với các giá trị $f(-1) = 3$ và $f(1) = -1$. Đồ thị cắt trục $x$ ba lần, tại các số vô tỉ.
:::

## Phân số tối giản

::: example ex:rrt-lowest-terms (Một phản ví dụ: một phân số chưa tối giản)
Số $\frac{2}{4}$ là một nghiệm của $f(x) = 2x - 1$. Nhưng tử số 2 không phải là ước của hạng tử tự do $-1$, và mẫu số 4 không phải là ước của hệ số cao nhất 2. Điều này không mâu thuẫn với định lý, vì $\frac{2}{4}$ chưa tối giản. Ở dạng tối giản nó là $\frac{1}{2}$, và 1 là ước của $-1$ và 2 là ước của 2.
:::

::: pitfall pit:rrt-candidates-not-roots (Một nghiệm khả dĩ không phải là một nghiệm)
Định lý cho một danh sách các số có thể là nghiệm. Nó không nói rằng số nào trong đó là nghiệm. Với $x^3 - 3x + 1$ danh sách là $\pm 1$, và không số nào là nghiệm. Mỗi nghiệm khả dĩ đều phải được thử. Nếu không nghiệm khả dĩ nào qua được phép thử, thì đa thức không có nghiệm hữu tỉ. Nó vẫn có thể có nghiệm vô tỉ.
:::

::: check chk:rrt-theorem
1. Liệt kê các nghiệm khả dĩ của $3x^3 - x^2 + 6x - 2$, và tìm nghiệm hữu tỉ.
2. Một đa thức với hệ số nguyên có hệ số cao nhất 6 và hạng tử tự do 10. Những số nào trong $\frac{5}{3}$, $\frac{2}{5}$, $\frac{5}{6}$ và $\frac{1}{4}$ có thể là nghiệm?
3. Chứng minh rằng $x^4 + 3x^2 + 7x - 1$ không có nghiệm hữu tỉ.
:::

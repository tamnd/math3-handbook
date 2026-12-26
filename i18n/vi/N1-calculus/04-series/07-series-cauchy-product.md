---
title: Tích của các chuỗi
source: content/N1-calculus/04-series/07-series-cauchy-product.md
source_hash: "44bb1e58"
translator: agent
reviewed_by: ""
---

Hai tổng hữu hạn nhân với nhau theo quy tắc “mỗi số hạng nhân với mỗi số hạng”. Với hai chuỗi, ta còn phải quyết định thứ tự cộng vô hạn tích đó. Đa thức gợi ý một thứ tự. Nhân $1 + x + x^2 + \cdots$ với chính nó và gom các lũy thừa của $x$:
$$ (1 + x + x^2 + \cdots)(1 + x + x^2 + \cdots) = 1 + 2x + 3x^2 + 4x^3 + \cdots , $$
vì $x^n$ xuất hiện dưới dạng $x^k \cdot x^{n-k}$ với $k = 0, 1, \dots, n$, tức là theo $n + 1$ cách. Với $|x| < 1$, vế trái bằng $1/(1 - x)^2$ theo @prop:ser-geometric. Nếu tích của các chuỗi là chuỗi của các tích đã gom, thì
$$ \sum_{n=0}^\infty (n + 1) x^n = \frac{1}{(1 - x)^2} \quad\text{với } |x| < 1 . $$
Với $x = \tfrac12$, đẳng thức này nói rằng $1 + \tfrac22 + \tfrac34 + \tfrac48 + \cdots = 4$, và các tổng riêng $1, 2, 2.75, 3.25, 3.5625, \dots$ quả thật tiến gần tới 4. Mục này chứng minh rằng quy tắc đó đúng khi cả hai chuỗi đều hội tụ tuyệt đối.

::: definition def:cauchy-product (Tích Cauchy)
**Tích Cauchy** của các chuỗi $\sum_{n=0}^\infty a_n$ và $\sum_{n=0}^\infty b_n$ là chuỗi $\sum_{n=0}^\infty c_n$ với
$$ c_n = \sum_{k=0}^{n} a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0 . $$
:::

::: lean def:cauchy-product
:::

Ở đây các chuỗi bắt đầu từ $n = 0$, như với chuỗi lũy thừa. @fig:ser-cauchy-grid biểu diễn các tích $a_i b_j$ thành các điểm của một lưới. Số hạng $c_n$ gom các điểm trên đường chéo $i + j = n$, và tổng riêng $c_0 + \dots + c_N$ gom tam giác $i + j \le N$.

::: figure fig:ser-cauchy-grid {fig=n1-cauchy-product-grid width=0.5}
Điểm $(i, j)$ đại diện cho tích $a_i b_j$. Số hạng $c_n$ của tích Cauchy là tổng dọc theo đường chéo $i + j = n$, gồm $n + 1$ điểm; hình vẽ các đường chéo $c_0, \dots, c_4$.
:::

::: theorem thm:cauchy-product (Tích Cauchy của các chuỗi hội tụ tuyệt đối)
Cho $\sum_{n=0}^\infty a_n = A$ và $\sum_{n=0}^\infty b_n = B$ hội tụ tuyệt đối. Khi đó tích Cauchy $\sum c_n$ của chúng hội tụ tuyệt đối, và $\sum_{n=0}^\infty c_n = AB$.
:::

::: proof
Gọi $A_N$, $B_N$ và $C_N$ là các tổng riêng tới chỉ số $N$, và đặt $\bar A = \sum |a_n|$ và $\bar B = \sum |b_n|$. Tích $A_N B_N$ là tổng các $a_i b_j$ trên hình vuông $0 \le i, j \le N$, còn $C_N$ là tổng trên tam giác $i + j \le N$. Vậy $A_N B_N - C_N$ là tổng trên các điểm của hình vuông có $i + j > N$. Tại mỗi điểm như vậy, $i > N/2$ hoặc $j > N/2$. Do đó
$$ |A_N B_N - C_N| \le \Bigl(\sum_{i > N/2} |a_i|\Bigr) \bar B + \bar A \Bigl(\sum_{j > N/2} |b_j|\Bigr) . $$
Theo @prop:ser-tail, hai phần đuôi dần tới 0 khi $N \to \infty$. Vì $A_N B_N \to AB$ theo @thm:limit-algebra nên cũng có $C_N \to AB$.

Về sự hội tụ tuyệt đối, $|c_n| \le \sum_{k=0}^n |a_k| |b_{n-k}|$, nên $\sum_{n=0}^N |c_n|$ nhiều nhất bằng tổng các $|a_i||b_j|$ trên tam giác, và tổng này nhiều nhất bằng $\bar A \bar B$. Theo @prop:ser-nonneg-bounded, chuỗi $\sum |c_n|$ hội tụ.
:::

::: lean thm:cauchy-product
:::

::: example ex:ser-cauchy-geometric (Hai chuỗi hình học)
Với $|x| < 1$ và $|y| < 1$, tích Cauchy của $\sum x^n$ và $\sum y^n$ có các số hạng $c_n = \sum_{k=0}^n x^k y^{n-k}$. Cả hai chuỗi đều hội tụ tuyệt đối, nên $\sum c_n = \frac{1}{(1 - x)(1 - y)}$. Với $y = x$, đây là chuỗi $\sum (n + 1)x^n$ ở phần mở đầu, giờ đã được chứng minh.
:::

::: example ex:ser-cauchy-exp (Chuỗi mũ)
Cho $E(x) = \sum_{n=0}^\infty \frac{x^n}{n!}$; chuỗi này hội tụ tuyệt đối với mọi số thực $x$ theo tiêu chuẩn tỉ số. Tích Cauchy của $E(x)$ và $E(y)$ có các số hạng
$$ c_n = \sum_{k=0}^n \frac{x^k}{k!} \frac{y^{n-k}}{(n - k)!} = \frac{1}{n!} \sum_{k=0}^n \binom{n}{k} x^k y^{n-k} = \frac{(x + y)^n}{n!} $$
theo định lý nhị thức. Vậy $E(x)E(y) = E(x + y)$. Ở Chương 16, hàm $E$ là hàm mũ, $E(x) = e^x$, và đẳng thức này là quy tắc $e^x e^y = e^{x+y}$.
:::

::: example ex:ser-cauchy-fails (Một tích Cauchy phân kỳ)
Cho $a_n = b_n = \frac{(-1)^n}{\sqrt{n + 1}}$. Chuỗi $\sum a_n$ hội tụ theo @thm:alternating-series-test, nhưng chỉ bán hội tụ. Tích Cauchy của nó với chính nó có các số hạng
$$ c_n = (-1)^n \sum_{k=0}^n \frac{1}{\sqrt{(k + 1)(n - k + 1)}} . $$
Hai thừa số $k + 1$ và $n - k + 1$ có tổng bằng $n + 2$, nên tích của chúng nhiều nhất bằng $\bigl(\frac{n + 2}{2}\bigr)^2$. Do đó mỗi phân số trong $n + 1$ phân số ít nhất bằng $\frac{2}{n + 2}$, và $|c_n| \ge \frac{2(n + 1)}{n + 2} \ge 1$. Các số hạng không dần tới 0, và tích Cauchy này phân kỳ. Không thể bỏ điều kiện hội tụ tuyệt đối ở cả hai chuỗi.
:::

::: remark rem:ser-mertens
Năm 1875, Franz Mertens chứng minh rằng chỉ cần một trong hai chuỗi hội tụ tuyệt đối và chuỗi kia hội tụ là đủ: khi đó tích Cauchy hội tụ về $AB$ [@mertens1875]. Khi đó tích có thể chỉ bán hội tụ. @exr:ser-mertens-check yêu cầu kiểm tra một trường hợp.
:::

::: pitfall pit:ser-product-termwise
Tích của hai chuỗi không phải là chuỗi của các tích $a_n b_n$. Với $\sum \frac{1}{2^n} = 2$ (từ $n = 0$), chuỗi $\sum \frac{1}{2^n}\cdot\frac{1}{2^n} = \sum \frac{1}{4^n}$ có tổng $\tfrac43$, chứ không phải $4$. Tích của hai tổng phải chứa mọi tích $a_i b_j$, chứ không chỉ những tích có $i = j$.
:::

::: check chk:ser-cauchy-product
1. Viết $c_0, c_1, c_2, c_3$ của tích Cauchy của $\sum a_n$ và $\sum b_n$.
2. Tìm tích Cauchy của $\sum_{n=0}^\infty x^n$ và $\sum_{n=0}^\infty (-x)^n$ với $|x| < 1$, và kiểm tra lại với $\frac{1}{1 - x^2}$.
3. Những tích $a_i b_j$ nào nằm trong hình vuông $i, j \le 4$ nhưng không nằm trong tam giác $i + j \le 4$? Có bao nhiêu tích như vậy?
:::

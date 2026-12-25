---
title: Đĩa hội tụ
source: content/N5-complex-analysis/02-complex-power-series/02-cps-disc.md
source_hash: "e4c88fb7"
translator: agent
reviewed_by: ""
---

Một [[power-series|chuỗi lũy thừa]] với tâm $c \in \mathbb{C}$ là một chuỗi
$$ \sum_{n=0}^{\infty} a_n (z - c)^n = a_0 + a_1 (z - c) + a_2 (z - c)^2 + \cdots $$ {#eq:cps-power-series}
với các hệ số phức $a_n$ và một biến phức $z$. N1 đã tìm tập mà trên đó một chuỗi lũy thừa thực hội tụ: một khoảng quanh tâm, với độ dài cho bởi công thức Cauchy-Hadamard (@thm:cauchy-hadamard). Trong mặt phẳng, khoảng trở thành một đĩa, và chứng minh vẫn như cũ.

## Định lý Cauchy-Hadamard

Nhắc lại rằng $\limsup x_n$ của một dãy $x_n \ge 0$ là giới hạn lớn nhất của một dãy con. Nếu $\rho = \limsup x_n$ hữu hạn thì với mỗi $q > \rho$ ta có $x_n < q$ với mọi $n$ đủ lớn, và với mỗi $q < \rho$ ta có $x_n > q$ với vô số $n$ (@prop:limsup-characterization).

::: theorem thm:cps-cauchy-hadamard (Công thức Cauchy-Hadamard)
Cho $\rho = \limsup_{n \to \infty} |a_n|^{1/n}$, và cho $R = 1/\rho$, với $1/0 = \infty$ và $1/\infty = 0$.

1. Nếu $|z - c| < R$, chuỗi @eq:cps-power-series hội tụ tuyệt đối.
2. Nếu $|z - c| > R$, các số hạng của chuỗi không dần tới $0$, và chuỗi phân kỳ.
3. Với mỗi $r$ thỏa $0 \le r < R$, chuỗi hội tụ đều trên đĩa đóng $|z - c| \le r$.
:::

::: proof
Lấy $c = 0$. Cho $0 \le r < R$, và chọn $s$ với $r < s < R$. Khi đó $1/s > \rho$, nên $|a_n|^{1/n} < 1/s$ với mọi $n \ge N$, tức là $|a_n| < s^{-n}$. Với $|z| \le r$ và $n \ge N$ điều này cho
$$ |a_n z^n| \le \left( \frac{r}{s} \right)^n , $$
và $\sum (r/s)^n$ là một chuỗi hình học hội tụ. Tiêu chuẩn M (@prop:cps-m-test), áp dụng cho các số hạng với $n \ge N$, cho sự hội tụ tuyệt đối tại mỗi điểm và sự hội tụ đều trên $|z| \le r$. Mỗi $z$ với $|z| < R$ nằm trong một đĩa như vậy, nên các phần 1 và 3 được chứng minh.

Cho $|z| > R$. Khi đó $1/|z| < \rho$, nên $|a_n|^{1/n} > 1/|z|$ với vô số $n$. Với các $n$ này ta có $|a_n z^n| > 1$. Vậy các số hạng không dần tới $0$, và chuỗi phân kỳ.
:::

::: lean thm:cps-cauchy-hadamard
:::

::: definition def:cps-disc-of-convergence (Đĩa hội tụ)
Số $R \in [0, \infty]$ của @thm:cps-cauchy-hadamard là [[radius-of-convergence|bán kính hội tụ]] của chuỗi lũy thừa @eq:cps-power-series. Đĩa mở $D(c, R) = \{ z : |z - c| < R \}$ là **đĩa hội tụ** của nó. Đĩa này là cả mặt phẳng nếu $R = \infty$, và là tập rỗng nếu $R = 0$. Đường tròn $|z - c| = R$ là đường tròn hội tụ.
:::

::: lean def:cps-disc-of-convergence
:::

Định lý không nói gì về các điểm trên đường tròn hội tụ (@ex:cps-boundary). Khi các tỉ số của các hệ số hội tụ, chúng cho bán kính mà không cần giới hạn trên. Nếu $a_n \ne 0$ với $n$ lớn và $|a_n/a_{n+1}| \to L$ thì $R = L$, theo cùng lập luận như trong N1 (@prop:ps-ratio-radius).

::: example ex:cps-radii (Các bán kính hội tụ)
1. Chuỗi $\sum z^n/n!$ có $|a_n/a_{n+1}| = n + 1 \to \infty$, nên $R = \infty$.
2. Chuỗi $\sum (2i)^n z^n/(n + 1)$ có $|a_n|^{1/n} = 2/(n + 1)^{1/n} \to 2$, nên $R = 1/2$.
3. Chuỗi $\sum z^{n^2}$ có $a_n = 1$ khi $n$ là số chính phương và $a_n = 0$ trong trường hợp còn lại. Các tỉ số không xác định, nhưng $\limsup |a_n|^{1/n} = 1$, nên $R = 1$.
:::

## Vì sao chuỗi thực dừng lại

Hàm $1/(1 + x^2)$ trơn trên đường thẳng thực, nhưng chuỗi của nó quanh $0$ chỉ hội tụ khi $|x| < 1$. Biến phức giải thích lý do.

::: example ex:cps-disc (Đĩa của $1/(1 + z^2)$)
Với $|z| < 1$, chuỗi hình học theo $-z^2$ cho
$$ \frac{1}{1 + z^2} = \sum_{n=0}^{\infty} (-1)^n z^{2n} = 1 - z^2 + z^4 - \cdots . $$
Các hệ số là $a_{2n} = (-1)^n$ và $a_{2n+1} = 0$, nên $\limsup |a_n|^{1/n} = 1$, và bán kính bằng $1$. Hàm không bị chặn gần $z = \pm i$, trong khi tổng của một chuỗi lũy thừa liên tục trên đĩa của nó (@pit:cps-uniform-open). Vậy đĩa không thể chạm tới $\pm i$, ở khoảng cách $1$ tính từ tâm.
:::

@fig:cps-disc cho thấy đĩa này.

::: figure fig:cps-disc {fig=n5-cps-disc width=0.45}
Đĩa hội tụ của chuỗi của $1/(1 + z^2)$ quanh $0$. Bán kính của nó là $1$, khoảng cách từ $0$ tới các điểm $\pm i$ nơi hàm không xác định. Chuỗi thực hội tụ trên phần $(-1, 1)$ của đĩa nằm trên trục thực.
:::

## Trên đường tròn hội tụ

::: example ex:cps-boundary (Ba chuỗi trên đường tròn đơn vị)
1. Chuỗi hình học $\sum z^n$ phân kỳ tại mỗi điểm của đường tròn, vì các số hạng của nó có môđun $1$.
2. Chuỗi $\sum_{n \ge 1} z^n/n^2$ hội tụ tuyệt đối và đều trên đĩa đóng, theo tiêu chuẩn M với $M_n = 1/n^2$.
3. Chuỗi $\sum_{n \ge 1} z^n/n$ phân kỳ tại $z = 1$, nơi nó là chuỗi điều hòa. Nó hội tụ tại mọi điểm khác của đường tròn.
:::

::: proof
Ta chứng minh phần 3. Cho $|z| = 1$ với $z \ne 1$, và đặt $S_k = z + z^2 + \dots + z^k = z(1 - z^k)/(1 - z)$, sao cho $|S_k| \le 2/|1 - z|$. Lấy tổng từng phần, với $z^k = S_k - S_{k-1}$, ta được với $1 \le m < n$
$$ \sum_{k=m}^{n} \frac{z^k}{k} = \frac{S_n}{n} - \frac{S_{m-1}}{m} + \sum_{k=m}^{n-1} S_k \left( \frac{1}{k} - \frac{1}{k + 1} \right) . $$
Các hiệu $1/k - 1/(k + 1)$ dương và có tổng bằng $1/m - 1/n$. Vậy môđun của tổng không quá
$$ \frac{2}{|1 - z|} \left( \frac{1}{n} + \frac{1}{m} + \frac{1}{m} - \frac{1}{n} \right) = \frac{4}{m \, |1 - z|} . $$
Đại lượng này dần tới $0$ khi $m \to \infty$, và tiêu chuẩn Cauchy cho sự hội tụ.
:::

Cận này cho sự hội tụ đều trên mỗi cung của đường tròn tránh xa $1$. @sec:cps-logarithm chứng tỏ rằng tổng bên trong đĩa là $-\operatorname{Log}(1 - z)$, và định lý Abel trong N1 (@thm:abel) cho cùng giá trị đó trên đường tròn.

@fig:cps-boundary cho thấy các tổng riêng tại ba điểm. Mỗi số hạng mới có môđun $1/n$ và quay thêm một góc bằng góc của $z$. Vì thế các tổng riêng di chuyển dọc một đường xoắn ốc quấn quanh giới hạn và tiến dần vào nó.

::: figure fig:cps-boundary {fig=n5-cps-boundary width=0.65}
60 tổng riêng đầu tiên của $\sum z^n/n$ tại ba điểm của đường tròn đơn vị, được nối theo thứ tự, và các giới hạn $-\operatorname{Log}(1 - z)$ của chúng (các chấm). Tại $z = -1$ các tổng nhảy tới nhảy lui trên trục thực quanh $-\ln 2 = -0.693$. Tại $z = i$ chúng quay quanh $-0.347 + 0.785i$, và tại $z = e^{2\pi i/3}$ quanh $-0.549 + 0.524i$. Tại $z = 1$ các tổng là các số điều hòa, chúng tăng không bị chặn.
:::

## Ước lượng bán kính

Giới hạn trên chỉ phụ thuộc vào phần đuôi của dãy, nên không chương trình nào tìm được bán kính từ một danh sách hữu hạn các hệ số. Nó chỉ có thể ước lượng bán kính.

::: algorithm alg:cps-radius (Ước lượng bán kính hội tụ)
1. cho các hệ số $a_0, a_1, \dots, a_N$
2. với mỗi $n$ thỏa $N/2 \le n \le N$ và $a_n \ne 0$, tính $|a_n|^{-1/n} = \exp(-\ln |a_n| / n)$
3. đặt ước lượng theo căn bằng số nhỏ nhất trong các số này
4. với mỗi $n$ thỏa $N/2 \le n < N$ và $a_n, a_{n+1} \ne 0$, tính tỉ số $|a_n/a_{n+1}|$
5. đặt ước lượng theo tỉ số bằng tỉ số cuối cùng, và độ phân tán bằng tỉ số lớn nhất trừ tỉ số nhỏ nhất
6. trả về hai ước lượng và độ phân tán
:::

Với $a_n = n$ và $N = 100$, ước lượng theo căn là $50^{-1/50} = 0.925$ và ước lượng theo tỉ số là $0.99$, so với bán kính $1$.

::: check chk:cps-disc
1. Tìm bán kính hội tụ của $\sum_{n \ge 0} \frac{(3 + 4i)^n}{n^2 + 1} z^n$.
2. Chuỗi $\sum a_n z^n$ có bán kính $2$. Bán kính của $\sum a_n z^{2n}$ là bao nhiêu?
3. Chuỗi $\sum_{n \ge 1} z^n/n$ có hội tụ tại $z = -i$ không?
:::

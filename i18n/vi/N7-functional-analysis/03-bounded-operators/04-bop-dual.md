---
title: Không gian đối ngẫu
source: content/N7-functional-analysis/03-bounded-operators/04-bop-dual.md
source_hash: "c7be0cc6"
translator: agent
reviewed_by: ""
---

Một phiếm hàm tuyến tính bị chặn trên $X$ là một ánh xạ tuyến tính bị chặn từ $X$ vào $\mathbb{R}$. Đại số tuyến tính đã có một không gian đối ngẫu $W^*$, gồm mọi phiếm hàm tuyến tính trên một không gian vectơ $W$ (@def:dual-space). Trên một không gian định chuẩn, ta chỉ giữ lại các phiếm hàm bị chặn.

::: definition def:bop-dual (Đối ngẫu của không gian định chuẩn)
Cho $X$ là một không gian định chuẩn. **Đối ngẫu của không gian định chuẩn** $X$ là không gian $X^* = B(X, \mathbb{R})$ các phiếm hàm tuyến tính bị chặn trên $X$. **Chuẩn của phiếm hàm** $f \in X^*$ là chuẩn toán tử của nó
$$ \lVert f \rVert = \sup \{ |f(x)| : x \in X, \ \lVert x \rVert \le 1 \} . $$
:::

::: lean def:bop-dual
:::

Trong số chiều hữu hạn, mỗi phiếm hàm tuyến tính đều bị chặn, nên $X^*$ là không gian đối ngẫu của A2 kèm thêm một chuẩn. Trong số chiều vô hạn, hai không gian này khác nhau. Trên $c_{00}$ với chuẩn sup, phiếm hàm $f(x) = \sum_k k \, x_k$ là tuyến tính, vì mỗi tổng là hữu hạn. Nó không bị chặn, vì $f(e_k) = k$ trong khi $\lVert e_k \rVert_\infty = 1$. Một cơ sở Hamel cho một phiếm hàm như vậy trên mỗi không gian định chuẩn số chiều vô hạn (@exr:bop-unbounded-functional).

::: proposition prop:bop-dual-complete (Đối ngẫu là đầy đủ)
Với mỗi không gian định chuẩn $X$, đối ngẫu $X^*$ với chuẩn của phiếm hàm là một không gian Banach.
:::

::: proof
Không gian $\mathbb{R}$ đầy đủ, nên đây là phần 1 của @thm:bop-complete với $Y = \mathbb{R}$.
:::

::: lean prop:bop-dual-complete
:::

Không gian $X$ không nhất thiết đầy đủ. Chẳng hạn, $c_{00}$ với chuẩn sup không đầy đủ, nhưng đối ngẫu của nó là một không gian Banach. Dưới đây ta sẽ thấy đối ngẫu này là $\ell^1$.

## Đối ngẫu của $c_0$

Mỗi $a \in \ell^1$ cho một phiếm hàm $\varphi_a(x) = \sum_k a_k x_k$ trên $c_0$, và N3 đã chứng minh rằng mọi phiếm hàm trên $c_0$ đều có dạng này, với $\lVert \varphi_a \rVert = \lVert a \rVert_1$ (@exr:nsp-dual-c0). Vậy $a \mapsto \varphi_a$ là một song ánh tuyến tính từ $\ell^1$ lên $c_0^*$ bảo toàn chuẩn. Mục 3.7 gọi một ánh xạ như vậy là một đẳng cấu đẳng cự. Theo nghĩa này, $c_0^* = \ell^1$.

Chuẩn của $\varphi_a$ là một cận trên đúng không nhất thiết đạt được. Dãy $x$ gồm các dấu của $a_1, \dots, a_n$, tiếp theo là các số không, có $\lVert x \rVert_\infty = 1$ và $\varphi_a(x) = \sum_{k \le n} |a_k|$. Khi $n \to \infty$, các giá trị này tiến tới $\lVert a \rVert_1$. Dãy các dấu của mọi $a_k$ sẽ cho ngay $\lVert a \rVert_1$, nhưng nó không thuộc $c_0$ khi có vô hạn $a_k \ne 0$.

::: example ex:bop-dual-c0 (Một phiếm hàm trên $c_0$)
Cho $a_k = (-1)^{k+1}/k^2$. Khi đó $\lVert \varphi_a \rVert = \sum_k 1/k^2 = \pi^2/6 \approx 1.645$. Các dãy dấu $x^{(n)} = (1, -1, 1, \dots, \pm 1, 0, 0, \ldots)$ cho $\varphi_a(x^{(n)}) = \sum_{k \le n} 1/k^2$, tiến tới $\pi^2/6$. @fig:bop-dual-c0 vẽ $a$ và $x^{(6)}$.
:::

::: figure fig:bop-dual-c0 {fig=n7-bop-dual-c0 width=0.8}
Dãy $a_k = (-1)^{k+1}/k^2$ của $\ell^1$ dưới dạng các cột, và dãy dấu $x^{(6)}$ của $c_0$, bằng $\pm 1$ với $k \le 6$ và bằng $0$ sau đó. Tổng $\sum a_k x^{(6)}_k = \sum_{k \le 6} 1/k^2 \approx 1.491$ gần với $\lVert a \rVert_1 = \pi^2/6$.
:::

Vì $c_{00}$ trù mật trong $c_0$, mỗi phiếm hàm bị chặn trên $c_{00}$ có đúng một thác triển bị chặn lên $c_0$, với cùng chuẩn. Vậy $c_{00}^*$ cũng là $\ell^1$.

## Đối ngẫu của $\ell^1$ và $\ell^p$

Với các không gian $\ell^p$ khác, phép ghép cặp vẫn như vậy, $\varphi_b(x) = \sum_k b_k x_k$. Mỗi lần, phiếm hàm được xác định bởi các giá trị $b_k = \varphi(e_k)$ của nó, và việc cần làm là tìm chuẩn của $b$ từ chuẩn của $\varphi$.

::: theorem thm:bop-dual-ell1 (Đối ngẫu của $\ell^1$)
Ánh xạ $b \mapsto \varphi_b$ là một song ánh tuyến tính từ $\ell^\infty$ lên $(\ell^1)^*$, và $\lVert \varphi_b \rVert = \lVert b \rVert_\infty$.
:::

::: proof
Với $b \in \ell^\infty$ và $x \in \ell^1$, $|\varphi_b(x)| \le \sum_k |b_k| |x_k| \le \lVert b \rVert_\infty \lVert x \rVert_1$. Vậy $\varphi_b \in (\ell^1)^*$ với $\lVert \varphi_b \rVert \le \lVert b \rVert_\infty$. Hơn nữa $\varphi_b(e_k) = b_k$ và $\lVert e_k \rVert_1 = 1$, nên $\lVert \varphi_b \rVert \ge |b_k|$ với mỗi $k$. Vậy $\lVert \varphi_b \rVert = \lVert b \rVert_\infty$, và ánh xạ là đơn ánh.

Cho $\varphi \in (\ell^1)^*$, và đặt $b_k = \varphi(e_k)$. Khi đó $|b_k| \le \lVert \varphi \rVert$, nên $b \in \ell^\infty$. Các phiếm hàm $\varphi$ và $\varphi_b$ trùng nhau trên mỗi $e_k$, nên trùng nhau trên $c_{00}$. Không gian $c_{00}$ trù mật trong $\ell^1$, vì phần đuôi của một chuỗi khả tổng tiến tới $0$. Hai phiếm hàm bị chặn trùng nhau trên một tập trù mật thì trùng nhau khắp nơi, nên $\varphi = \varphi_b$.
:::

::: lean thm:bop-dual-ell1
:::

::: theorem thm:bop-dual-ellp (Đối ngẫu của $\ell^p$)
Cho $1 < p < \infty$, và cho $q$ thỏa mãn $1/p + 1/q = 1$. Ánh xạ $b \mapsto \varphi_b$ là một song ánh tuyến tính từ $\ell^q$ lên $(\ell^p)^*$, và $\lVert \varphi_b \rVert = \lVert b \rVert_q$.
:::

::: proof
Với $b \in \ell^q$ và $x \in \ell^p$, bất đẳng thức Hölder cho tổng (@thm:lsp-holder với độ đo đếm) cho $|\varphi_b(x)| \le \lVert b \rVert_q \lVert x \rVert_p$. Vậy $\varphi_b \in (\ell^p)^*$ và $\lVert \varphi_b \rVert \le \lVert b \rVert_q$.

Cho $\varphi \in (\ell^p)^*$, và đặt $b_k = \varphi(e_k)$. Cố định $N$, và đặt $x_k = \operatorname{sgn}(b_k) |b_k|^{q-1}$ với $k \le N$ và $x_k = 0$ với $k > N$. Khi đó $(q - 1) p = q$, nên
$$ \varphi(x) = \sum_{k \le N} |b_k|^q = s_N , \qquad \lVert x \rVert_p = \Big( \sum_{k \le N} |b_k|^{(q-1) p} \Big)^{1/p} = s_N^{1/p} . $$
Cận $\varphi(x) \le \lVert \varphi \rVert \, \lVert x \rVert_p$ cho $s_N \le \lVert \varphi \rVert s_N^{1/p}$. Nếu $s_N > 0$, chia cho $s_N^{1/p}$ để được $s_N^{1/q} \le \lVert \varphi \rVert$. Cho $N \to \infty$: $b \in \ell^q$ và $\lVert b \rVert_q \le \lVert \varphi \rVert$. Như trong chứng minh của @thm:bop-dual-ell1, $\varphi$ và $\varphi_b$ trùng nhau trên $c_{00}$, là tập trù mật trong $\ell^p$ với $p < \infty$. Vậy $\varphi = \varphi_b$.

Với $\varphi = \varphi_b$ cho một $b \in \ell^q$ bất kỳ, điều này cho $\lVert b \rVert_q \le \lVert \varphi_b \rVert$. Cùng với đoạn đầu, $\lVert \varphi_b \rVert = \lVert b \rVert_q$, nên ánh xạ là đơn ánh.
:::

::: lean thm:bop-dual-ellp
:::

Vectơ thử $x$ trong chứng minh là trường hợp đẳng thức của bất đẳng thức Hölder. Với $p = 2$ nó chính là $b$, và định lý nói rằng mỗi phiếm hàm trên $\ell^2$ là $x \mapsto \langle x, b \rangle$. Đây là định lý Riesz-Fréchet cho $\ell^2$ (@thm:hilb-riesz-frechet), và N6 đã chứng minh nó cho $L^2(\mu)$ (@prop:lsp-l2-functional).

::: example ex:bop-harmonic-functional (Một dãy, ba chuẩn)
Cho $b_k = 1/k$, và đặt $\varphi(x) = \sum_k x_k/k$. Trên $\ell^2$, $\lVert \varphi \rVert = \lVert b \rVert_2 = (\sum_k 1/k^2)^{1/2} = \pi/\sqrt6 \approx 1.283$, đạt được tại $x = b$. Trên $\ell^1$, $\lVert \varphi \rVert = \lVert b \rVert_\infty = 1$, đạt được tại $e_1$. Trên $c_0$, tổng này không xác định một phiếm hàm bị chặn, vì $b \notin \ell^1$. Với $x_k = 1/\log(k + 1)$ trong $c_0$, chuỗi phân kỳ.
:::

Không gian $\ell^\infty$ không có trong danh sách. Đối ngẫu của nó chứa $\ell^1$ qua cùng phép ghép cặp, nhưng lớn hơn. Chương 4 xây dựng một phiếm hàm trên $\ell^\infty$ thác triển phép lấy giới hạn trên $c$, và phiếm hàm này không có dạng $\varphi_b$. Với các không gian $L^p(\mu)$, đối ngẫu của $L^p$ là $L^q$ khi $1 \le p < \infty$ và với một độ đo $\sigma$-hữu hạn $\mu$. Chứng minh dùng định lý Radon-Nikodym của N6, và Chương 6 trình bày nó.

::: check chk:bop-dual
1. Hãy tìm chuẩn của $x \mapsto x_1 - 2 x_2 + 3 x_3$ trên $\ell^1$, trên $\ell^2$ và trên $c_0$.
2. Cho $\varphi(x) = \sum_k 2^{-k} x_k$. Hãy tìm $\lVert \varphi \rVert$ trên $\ell^1$, trên $\ell^2$ và trên $c_0$. Chuẩn nào trong ba chuẩn này đạt được?
3. Trong chứng minh của @thm:bop-dual-ellp, ta dùng $p < \infty$ ở đâu?
:::

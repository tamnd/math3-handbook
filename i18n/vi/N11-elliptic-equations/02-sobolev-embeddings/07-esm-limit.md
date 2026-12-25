---
title: "Trường hợp giới hạn"
source: content/N11-elliptic-equations/02-sobolev-embeddings/07-esm-limit.md
source_hash: "f58bf0c2"
translator: agent
reviewed_by: ""
---

## Điều gì đúng khi $p = n$

Trong trường hợp giới hạn $p = n \ge 2$, ta có $\frac1n - \frac1n = 0$, và người ta sẽ đoán $q = \infty$. Phỏng đoán này sai. Hàm $\log \log \frac{e}{|x|}$ của @ex:esb-loglog có năng lượng $2\pi$ trên đĩa đơn vị và không bị chặn. Nhưng theo @thm:esm-embedding, nó thuộc mọi $L^q$ với $q < \infty$. Phải có một điều gì đó nằm giữa “mọi $q < \infty$” và “bị chặn”. Để tìm ra nó, ta hỏi hằng số tăng nhanh thế nào khi $q \to \infty$.

Cho $\varphi$ là một hàm thử trên $U$. Đi từ $x$ ra vô cực theo hướng $\xi$, rồi lấy trung bình theo mọi hướng như trong @lem:esm-riesz-potential. Điều này cho
$$ |\varphi(x)| \le \frac{1}{n \omega_n} \int_U \frac{|\nabla \varphi(y)|}{|x - y|^{n-1}} \, dy . $$ {#eq:esm-representation}

::: lemma lem:esm-potential-growth (Sự tăng của hằng số)
Cho $n \ge 2$, cho $U \subset \mathbb{R}^n$ mở với $|U| < \infty$, cho $f \in L^n(U)$, $f \ge 0$, và $n \le q < \infty$. Khi đó
$$ \lVert I_1 f \rVert_{L^q(U)} \le \omega_n^{1 - 1/n} \, q^{1 - 1/n + 1/q} \, |U|^{1/q} \, \lVert f \rVert_{L^n(U)} . $$ {#eq:esm-potential-growth}
:::

::: proof
Đặt $\frac1s = 1 - \frac1n + \frac1q$, nên $1 \le s < \frac{n}{n-1}$, và đặt $k(z) = |z|^{1-n}$. Ta viết
$$ f(y) \, k(x-y) = \big( f(y)^n k(x-y)^s \big)^{1/q} \cdot \big( k(x-y)^s \big)^{1 - 1/n} \cdot \big( f(y)^n \big)^{1/n - 1/q} . $$
Ba số mũ $\frac1q$, $1 - \frac1n$ và $\frac1n - \frac1q$ có tổng bằng $1$. Bất đẳng thức Hölder cho ba thừa số cho
$$ I_1 f(x) \le \Big( \int_U f(y)^n k(x-y)^s \, dy \Big)^{1/q} \Big( \int_U k(x-y)^s \, dy \Big)^{1 - 1/n} \lVert f \rVert_{L^n(U)}^{1 - n/q} . $$
Gọi $M$ là cận trên đúng theo $x \in \mathbb{R}^n$ của $\int_U k(x-y)^s \, dy$. Ta nâng bất đẳng thức lên lũy thừa $q$ và lấy tích phân theo $x \in U$ nhờ định lý Tonelli. Kết quả là
$$ \lVert I_1 f \rVert_{L^q(U)} \le M^{1/q + 1 - 1/n} \lVert f \rVert_{L^n(U)} = M^{1/s} \, \lVert f \rVert_{L^n(U)} . $$

*Số $M$.* Cho $B_R(x)$ là hình cầu với $|B_R| = |U|$. Hai phần $U \setminus B_R(x)$ và $B_R(x) \setminus U$ có cùng độ đo, và $k(x-y)$ nhỏ hơn trên phần thứ nhất. Vậy $\int_U k(x-y)^s \, dy \le \int_{B_R} |z|^{-(n-1)s} \, dz$. Từ $n - (n-1)s = ns \big( \frac1s - 1 + \frac1n \big) = \frac{ns}{q}$ và $R^n = |U| / \omega_n$, ta được
$$ M \le n \omega_n \frac{q}{ns} R^{ns/q} = \frac qs \, \omega_n^{1 - s/q} \, |U|^{s/q} . $$
Vì $s \ge 1$, lũy thừa $\frac1s$ của số này không vượt quá $q^{1/s} \, \omega_n^{1/s - 1/q} \, |U|^{1/q}$. Đây là điều phải chứng minh.
:::

Phần quan trọng của hằng số là $q^{1 - 1/n}$. Các chuẩn trong $L^q$ tăng như $q$ đi cùng với một hàm $e^{c|u|}$ khả tích, vì $q^q$ xấp xỉ $e^q \, q!$. Ở đây sự tăng chậm hơn, nên hàm mũ chứa được một lũy thừa cao hơn của $|u|$.

::: theorem thm:esm-trudinger (Bất đẳng thức Trudinger)
Cho $n \ge 2$. Có các hằng số $c > 0$ và $C$ chỉ phụ thuộc vào $n$ với tính chất sau. Với mỗi tập mở bị chặn $U \subset \mathbb{R}^n$ và mỗi $u \in W_0^{1,n}(U)$ có $\lVert \nabla u \rVert_{L^n(U)} \le 1$, ta có **bất đẳng thức Trudinger**
$$ \int_U \exp \big( c \, |u|^{n/(n-1)} \big) \, dx \le C \, |U| . $$ {#eq:esm-trudinger}
:::

::: proof
Kế hoạch: viết hàm mũ dưới dạng một chuỗi và chặn mỗi số hạng bằng bổ đề. Các giai thừa bù lại các lũy thừa của $q$.

*Hàm thử.* Đặt $n' = \frac{n}{n-1}$ và $A = \frac{1}{n \omega_n^{1/n}}$. Với một hàm thử $\varphi$ có $\lVert \nabla \varphi \rVert_{L^n} \le 1$, @eq:esm-representation và bổ đề cho
$$ \lVert \varphi \rVert_{L^q(U)} \le A \, q^{1 - 1/n + 1/q} \, |U|^{1/q} , \qquad q \ge n . $$ {#eq:esm-growth}
Với một số nguyên $m \ge n - 1$, lấy $q = m n' \ge n$. Khi đó $q \big( 1 - \frac1n \big) = m$, nên
$$ \frac{1}{|U|} \int_U |\varphi|^{m n'} \, dx \le A^{m n'} (m n')^{m+1} . $$
Vì $m^m \le e^m m!$, số hạng có chỉ số $m$ trong chuỗi của $\exp(c |\varphi|^{n'})$ thỏa mãn
$$ \frac{c^m}{m!} \cdot \frac{1}{|U|} \int_U |\varphi|^{m n'} \, dx \le n' m \, \big( c \, e \, n' A^{n'} \big)^m . $$
Chọn $c = \frac{1}{2 e n' A^{n'}}$. Khi đó các số hạng không vượt quá $n' m 2^{-m}$, và tổng của chúng không vượt quá $2 n'$. Với $0 \le m < n - 1$, ta có $m n' < n$, và bất đẳng thức Hölder cùng với @eq:esm-growth cho $q = n$ chặn trung bình của $|\varphi|^{m n'}$ bởi $(A n)^{m n'}$. Chỉ có hữu hạn số hạng như vậy, và cận của chúng chỉ phụ thuộc vào $n$. Chuỗi có các số hạng $\ge 0$, nên ta có thể lấy tích phân từng số hạng (@thm:mct-monotone). Điều này chứng minh khẳng định cho $\varphi$.

*Lấy giới hạn.* Cho $\varphi_j \to u$ trong $W^{1,n}(U)$ với các hàm thử $\varphi_j$. Ta chia $\varphi_j$ cho số lớn hơn trong hai số $1$ và $\lVert \nabla \varphi_j \rVert_{L^n}$, và số này tiến tới $1$. Với một dãy con, các hàm mới hội tụ tới $u$ hầu khắp nơi, và bổ đề Fatou (@thm:mct-fatou) cho khẳng định đối với $u$.
:::

Với một $u \in W_0^{1,n}(U)$ tổng quát, $u \ne 0$, hãy dùng định lý cho $u / \lVert \nabla u \rVert_{L^n}$.

::: example ex:esm-trudinger-plane (Các hằng số trong mặt phẳng)
Với $n = 2$, ta có $n' = 2$ và $A^2 = \frac{1}{4\pi}$, nên $c = \frac{4\pi}{4e} = \frac\pi e = 1.156$. Số hạng $m = 0$ là $1$, và các số hạng còn lại có tổng không vượt quá $4$. Vậy $C = 5$. Với $u \in H_0^1(U)$ có năng lượng $\int_U |\nabla u|^2 \, dx = 2\pi$ và $t > 0$, bất đẳng thức Chebyshev cho $u / \sqrt{2\pi}$ cho
$$ |\{ |u| > t \}| \le 5 \, |U| \, e^{-t^2/(2e)} . $$ {#eq:esm-gauss-tail}
Hàm $u = \log \log \frac{e}{|x|}$ trên đĩa đơn vị có năng lượng này. Ở đây $\{u > t\}$ là đĩa bán kính $e^{1 - e^t}$, nên $|\{u > t\}| = \pi e^{2 - 2e^t}$. Số này nhỏ hơn cận rất nhiều khi $t$ lớn, như @fig:esm-trudinger cho thấy.
:::

::: figure fig:esm-trudinger {fig=n11-esm-trudinger width=0.8}
Phần của đĩa đơn vị mà ở đó $u > t$, trên thang lôgarit, với các hàm có năng lượng $2\pi$ và giá trị biên $0$. Các đường liền: $u = \log\log \frac{e}{|x|}$, và $w_k = \min(\log \frac{1}{|x|}, \log k) / \sqrt{\log k}$ với $\log k = 1, 4, 9$. Mỗi $w_k$ dừng ở giá trị lớn nhất $\sqrt{\log k}$ của nó, và các điểm cuối nằm trên đường cong nét đứt $e^{-2t^2}$. Đường cong trên cùng là cận $5 e^{-t^2/(2e)}$ của định lý.
:::

Các hàm $w_k$ của hình vẽ cho thấy hai hạn chế. Không thể có một lũy thừa của $|u|$ lớn hơn $\frac{n}{n-1}$ (@exr:esm-trudinger-sharp). Và trong mặt phẳng, hằng số $c$ không thể lớn hơn $4\pi$. Moser chứng minh rằng $c = 4\pi$ được phép, và ông tìm ra hằng số tốt nhất cho mọi $n$ [@moser1971].

::: check chk:esm-limit
Trong bất đẳng thức Trudinger, $|u|$ có số mũ nào khi $n = 3$? Điều gì xảy ra với số mũ này khi $n \to \infty$?
:::

---
title: Tính compact theo dãy
source: content/N3-real-analysis/04-compactness/02-cpt-sequential.md
source_hash: "0629fcd4"
translator: agent
reviewed_by: ""
---

Các chứng minh trong N1 dùng $[a, b]$ không dùng phủ. Chúng lấy một dãy trong $[a, b]$ và chọn ra một dãy con hội tụ. Mục này biến bước đó thành một định nghĩa.

Một dãy con của một dãy $(x_n)$ trong $X$ là một dãy $(x_{n_k})$ với $n_1 < n_2 < n_3 < \cdots$, như trong N1 (@def:subsequence). Nếu $x_n \to x$, thì mỗi dãy con cũng hội tụ về $x$.

::: definition def:cpt-sequentially-compact (Tập compact theo dãy)
Một tập con $K$ của một không gian mêtric $X$ là **compact theo dãy** khi mỗi dãy các điểm của $K$ có một dãy con hội tụ về một điểm của $K$.
:::

::: lean def:cpt-sequentially-compact
:::

Giới hạn phải nằm trong $K$. Khoảng $(0, 1]$ không compact theo dãy: dãy $1/n$ hội tụ về $0$ trong $\mathbb{R}$, nên mỗi dãy con của nó cũng vậy, và $0$ không thuộc $(0, 1]$. Cũng như với tính compact, định nghĩa chỉ dùng khoảng cách giữa các điểm của $K$. Vậy $K$ compact theo dãy trong $X$ khi và chỉ khi không gian mêtric $K$ compact theo dãy.

## Các tập đóng bị chặn của $\mathbb{R}^m$

::: proposition prop:cpt-rm-sequential (Bolzano và Weierstrass trong $\mathbb{R}^m$)
Mỗi tập con đóng bị chặn $K$ của $\mathbb{R}^m$, với một mêtric bất kỳ trong các mêtric $d_1$, $d_2$ và $d_\infty$, là compact theo dãy.
:::

::: proof
Ba mêtric có cùng các dãy hội tụ và cùng các tập bị chặn, nên ta dùng $d_\infty$. Cho $(x_n)$ là một dãy trong $K$, với các tọa độ $x_n = (x_{n,1}, \dots, x_{n,m})$. Vì $K$ bị chặn, có một $R$ với $|x_{n,j}| \le R$ với mọi $n$ và $j$.

Theo @thm:bolzano-weierstrass, các tọa độ thứ nhất $(x_{n,1})$ có một dãy con hội tụ. Chuyển sang dãy con đó. Các tọa độ thứ hai của nó lại bị chặn, nên chúng có một dãy con hội tụ, và ta chuyển sang dãy con đó. Một dãy con của một dãy hội tụ vẫn hội tụ, nên các tọa độ thứ nhất vẫn hội tụ. Sau $m$ bước, ta có một dãy con $(x_{n_k})$ trong đó mỗi tọa độ hội tụ, chẳng hạn về $y_j$. Khi đó $d_\infty(x_{n_k}, y) \to 0$ với $y = (y_1, \dots, y_m)$, vì cực đại của $m$ đại lượng dần tới $0$ thì dần tới $0$. Vì $K$ đóng, $y \in K$ theo @thm:mtop-closed-sequential.
:::

::: lean prop:cpt-rm-sequential
:::

Với $m = 1$ và $K = [a, b]$, đây là định lý của N1 cùng với sự kiện rằng giới hạn giữ các bất đẳng thức $a \le x_n \le b$. Chiều ngược lại đúng trong mỗi không gian mêtric, như mệnh đề tiếp theo cho thấy.

::: proposition prop:cpt-sequential-closed-bounded (Tập compact theo dãy là đóng và bị chặn)
Mỗi tập compact theo dãy $K$ của một không gian mêtric $X$ là đóng và bị chặn.
:::

::: proof
Cho $x_n \in K$ với $x_n \to x$ trong $X$. Một dãy con hội tụ về một điểm của $K$, và nó cũng hội tụ về $x$, nên $x \in K$ vì giới hạn là duy nhất. Theo @thm:mtop-closed-sequential, $K$ đóng.

Giả sử $K$ không bị chặn, và cố định $a \in X$. Với mỗi $n$, chọn $x_n \in K$ với $d(x_n, a) > n$. Nếu một dãy con hội tụ về $y$, thì $d(x_{n_k}, a) \le d(x_{n_k}, y) + d(y, a)$ sẽ bị chặn. Nhưng $d(x_{n_k}, a) > n_k \ge k$. Vậy không dãy con nào hội tụ, một mâu thuẫn.
:::

::: lean prop:cpt-sequential-closed-bounded
:::

## Hai công cụ

Các chứng minh trong chương này dùng đi dùng lại hai sự kiện về dãy con. Sự kiện thứ nhất mô tả giới hạn của các dãy con qua các hình cầu.

::: lemma lem:cpt-cluster (Giới hạn của các dãy con)
Cho $(x_n)$ là một dãy trong $X$ và cho $x \in X$. Một dãy con nào đó của $(x_n)$ hội tụ về $x$ khi và chỉ khi mỗi hình cầu $B(x, r)$ chứa $x_n$ với vô hạn chỉ số $n$.
:::

::: proof
Nếu $x_{n_k} \to x$, thì mỗi hình cầu $B(x, r)$ chứa $x_{n_k}$ với mọi $k$ lớn, và đó là vô hạn chỉ số. Ngược lại, chọn $n_1$ với $x_{n_1} \in B(x, 1)$. Cho $n_k$, hình cầu $B(x, 1/(k + 1))$ chứa $x_n$ với vô hạn $n$, nên với một $n_{k+1} > n_k$ nào đó. Khi đó $d(x_{n_k}, x) < 1/k$, nên $x_{n_k} \to x$.
:::

::: lean lem:cpt-cluster
:::

Công cụ thứ hai nối tính compact theo dãy với tính đầy đủ.

::: proposition prop:cpt-sequential-complete (Không gian compact theo dãy là đầy đủ)
Mỗi không gian mêtric compact theo dãy là đầy đủ. Nói riêng, mỗi tập compact theo dãy của một không gian mêtric là đầy đủ với mêtric cảm sinh.
:::

::: proof
Cho $(x_n)$ là một dãy Cauchy của không gian compact theo dãy $K$. Một dãy con hội tụ về một điểm $x \in K$. Theo phần 3 của @prop:cmpl-cauchy-bounded, cả dãy hội tụ về $x$.
:::

::: lean prop:cpt-sequential-complete
:::

## Các dãy bị chặn không có dãy con hội tụ

Trong $\ell^1$, $\ell^2$ và $\ell^\infty$, cho $e^{(n)}$ là dãy có $1$ ở vị trí $n$ và $0$ ở mọi vị trí khác. Với $m \ne n$, các khoảng cách là $d_1(e^{(m)}, e^{(n)}) = 2$, $d_2(e^{(m)}, e^{(n)}) = \sqrt 2$ và $d_\infty(e^{(m)}, e^{(n)}) = 1$. Trong mỗi không gian trong ba không gian này, dãy bị chặn, vì nó nằm trong hình cầu đóng đơn vị quanh $0$.

Không dãy con nào của $(e^{(n)})$ hội tụ. Một dãy con hội tụ sẽ là một dãy Cauchy theo @prop:cmpl-cauchy-bounded, và các số hạng của nó sẽ cách nhau không quá $\tfrac12$, điều không xảy ra. Vậy các hình cầu đóng đơn vị của $\ell^1$, $\ell^2$ và $\ell^\infty$ là đóng, bị chặn, và không compact theo dãy. Chứng minh của @prop:cpt-rm-sequential không còn dùng được vì nó chuyển sang một dãy con một lần cho mỗi tọa độ. Với vô hạn tọa độ, quá trình không bao giờ kết thúc. @sec:cpt-products cho thấy lập luận đường chéo vẫn có thể hoàn tất nó khi các tọa độ bị chặn chặt hơn.

Trong $C[0, 1]$ với khoảng cách đều có một dãy tương tự. Cho $f_n$ là hàm lều bằng $0$ ngoài khoảng $[2^{-n-1}, 2^{-n}]$, tăng tuyến tính lên $1$ tại trung điểm của khoảng đó rồi giảm về $0$. Các khoảng không chồng lên nhau, nên $d_\infty(f_m, f_n) = 1$ với $m \ne n$, và không dãy con nào của $(f_n)$ hội tụ. Vậy hình cầu đóng đơn vị của $C[0, 1]$ cũng không compact theo dãy.

::: check chk:cpt-sequential
1. Chứng minh rằng $\mathbb{Z}$ không compact theo dãy. Những dãy nào trong $\mathbb{Z}$ có một dãy con hội tụ?
2. Cho $x_n = (\cos n, \sin n)$ trong mặt phẳng. Vì sao $(x_n)$ có một dãy con hội tụ, và vì sao giới hạn của nó nằm trên đường tròn đơn vị?
3. Chứng minh rằng một dãy trong $\ell^2$ có các số hạng đôi một cách nhau ít nhất $\delta > 0$ thì không có dãy con hội tụ.
:::

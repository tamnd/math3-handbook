---
title: "Phép nhúng trên các miền"
source: content/N11-elliptic-equations/02-sobolev-embeddings/04-esm-domains.md
source_hash: "12ecf106"
translator: agent
reviewed_by: ""
---

Trên một miền $U$, bất đẳng thức $\lVert u \rVert_{L^q} \le C \lVert \nabla u \rVert_{L^p}$ là sai, vì $u = 1$ có gradient $0$. Với chuẩn đầy đủ của $W^{1,p}(U)$ ở vế phải, nó đúng nếu mọi $u \in W^{1,p}(U)$ thác triển được ra $\mathbb{R}^n$. Với một miền Lipschitz, đây là @thm:esb-extension. Với $W_0^{1,p}(U)$, không cần điều kiện nào về biên: hãy thác triển bằng $0$.

## Định lý nhúng

Mỗi đạo hàm ứng với một bước $\frac1n$ trên thang các số $\frac1q$. Vậy $k$ đạo hàm thuộc $L^p$ sẽ dẫn tới $\frac1q = \frac1p - \frac kn$, chừng nào số này còn dương. Khi nó âm, ta chờ đợi tính liên tục, và còn dư lại một số đạo hàm.

::: theorem thm:esm-embedding (Định lý nhúng)
Cho $k \ge 1$ là một số nguyên, $1 \le p < \infty$, và cho $U \subset \mathbb{R}^n$ là một miền Lipschitz.

1. Nếu $kp < n$ thì $W^{k,p}(U) \subset L^q(U)$ với $1 \le q \le \frac{np}{n - kp}$.
2. Nếu $kp = n$ thì $W^{k,p}(U) \subset L^q(U)$ với $1 \le q < \infty$.
3. Nếu $kp > n$, gọi $m \ge 0$ là số nguyên lớn nhất với $m < k - \frac np$. Khi đó $W^{k,p}(U) \subset C^{m,\gamma}(\bar U)$ với $\gamma = k - \frac np - m$ nếu $\frac np$ không phải là số nguyên, và với mọi $\gamma \in (0, 1)$ nếu $\frac np$ là số nguyên.

Trong mỗi trường hợp, chuẩn của $u$ trong không gian lớn hơn không vượt quá $C \lVert u \rVert_{W^{k,p}(U)}$, trong đó $C$ chỉ phụ thuộc vào $U$, $k$, $p$ và vào $q$ hoặc $\gamma$. Với $W_0^{k,p}(U)$, điều tương tự đúng trên mọi tập mở bị chặn $U$.
:::

::: proof
Kế hoạch: với $k = 1$, thác triển rồi dùng các định lý cho $\mathbb{R}^n$. Với $k > 1$, dùng trường hợp $k = 1$ cho các đạo hàm của $u$, và đi xuống từng cấp một. Từ “bị chặn” dưới đây có nghĩa là: bởi $C \lVert u \rVert_{W^{k,p}(U)}$. Vì $|U| < \infty$, một hàm thuộc $L^q(U)$ thì thuộc $L^s(U)$ với mọi $s < q$, với một cận cho chuẩn.

*Trường hợp $k = 1$.* Với $p < n$, @thm:esm-sobolev chặn $Eu$ trong $L^{p^*}(\mathbb{R}^n)$, và do đó chặn $u$ trong $L^{p^*}(U)$. Với $p > n$, @thm:esm-morrey chặn $Eu$ trong $C^{0,\gamma}$ với $\gamma = 1 - \frac np$. Ở đây $m = 0$. Với $p = n \ge 2$ và $q < \infty$, chọn $s < n$ gần $n$ tới mức $s^* = \frac{ns}{n-s} \ge q$. Khi đó $u \in W^{1,n}(U) \subset W^{1,s}(U) \subset L^{s^*}(U) \subset L^q(U)$. Với $p = n = 1$, cận @eq:esm-lines, vốn vẫn đúng khi lấy giới hạn trong $W^{1,1}(\mathbb{R})$, cho $\sup |Eu| \le \frac12 \lVert (Eu)' \rVert_{L^1}$.

*Một bước đi xuống.* Cho $k \ge 2$, $p < n$ và $u \in W^{k,p}(U)$. Với $|\alpha| \le k - 1$, hàm $\partial^\alpha u$ thuộc $W^{1,p}(U)$, nên nó thuộc $L^{p^*}(U)$. Do đó
$$ W^{k,p}(U) \subset W^{k-1,p^*}(U) , \qquad \frac{1}{p^*} = \frac1p - \frac1n , $$ {#eq:esm-step}
với một cận cho chuẩn. Sau $l$ bước, số mũ là $q_l$ với $\frac{1}{q_l} = \frac1p - \frac ln$, và được phép đi $l$ bước nếu $l \le k - 1$ và $lp < n$.

*Phần 1.* Ở đây $k - 1$ bước dẫn tới $W^{1,q}(U)$ với $\frac1q = \frac1p - \frac{k-1}{n} > \frac1n$. Trường hợp $k = 1$ cho số mũ có nghịch đảo $\frac1p - \frac kn$.

*Phần 2.* Nếu $kp = n$ và $k \ge 2$ thì $k - 1$ bước dẫn tới $W^{1,n}(U)$, đó là trường hợp $p = n$ ở trên.

*Phần 3, $\frac np$ không phải là số nguyên.* Gọi $l$ là số nguyên lớn nhất nhỏ hơn $\frac np$. Khi đó $l \le k - 1$ và $lp < n$. Sau $l$ bước, $u \in W^{k-l,q}(U)$ với $\frac1q = \frac1p - \frac ln < \frac1n$, nên $q > n$. Ở đây $m = k - 1 - l$. Với $|\alpha| \le m$, đạo hàm $\partial^\alpha u$ thuộc $W^{1,q}(U)$. Theo trường hợp $k = 1$, nó thuộc $C^{0,\gamma}(\bar U)$ với $\gamma = 1 - \frac nq = 1 - \frac np + l = k - \frac np - m$.

*Phần 3, $\frac np$ là số nguyên.* Bây giờ $l = \frac np - 1$ bước dẫn tới $W^{k-l,n}(U)$, và $k - l \ge 2$. Theo trường hợp $p = n$, mọi $\partial^\alpha u$ với $|\alpha| \le k - l - 1$ đều thuộc $L^s(U)$ với mọi $s < \infty$. Vậy $u \in W^{k-l-1,s}(U)$. Ở đây $m = k - 1 - \frac np = k - l - 2$. Với $|\alpha| \le m$ và $s > n$, ta được $\partial^\alpha u \in C^{0,\gamma}(\bar U)$ với $\gamma = 1 - \frac ns$, và $s$ lớn tùy ý.

*Các đạo hàm yếu liên tục.* Trong phần 3, các đạo hàm yếu $\partial^\alpha u$, $|\alpha| \le m$, đều liên tục. Trên mỗi $V \Subset U$, các hàm được làm trơn $u * \rho_\varepsilon$ có các đạo hàm $(\partial^\alpha u) * \rho_\varepsilon$ (@lem:esb-mollify), và các đạo hàm này hội tụ đều trên $V$. Vậy $u \in C^m(U)$, và các đạo hàm cổ điển của nó chính là các $\partial^\alpha u$.

*Giá trị biên bằng không.* Cho $U$ là một tập mở bị chặn bất kỳ, cho $B$ là một hình cầu chứa $\bar U$, và cho $u \in W_0^{k,p}(U)$. Các hàm thử trên $U$ là các hàm thử trên $B$ với cùng chuẩn. Vậy $u$, thác triển bằng $0$, thuộc $W^{k,p}(B)$ với cùng chuẩn. Hình cầu là một miền Lipschitz, và các khẳng định cho $B$ kéo theo các khẳng định cho $U$.
:::

| Trường hợp | Không gian khi $k = 1$ | Trong $\mathbb{R}^3$ | Tốt nhất có thể? |
| --- | --- | --- | --- |
| $kp < n$ | $L^{p^*}$ | $H^1 \subset L^6$, $W^{2,1} \subset L^3$ | có, theo @ex:esm-power-sharp |
| $kp = n$ | $L^q$ với mọi $q < \infty$ | $W^{1,3} \subset L^q$, $W^{3,1} \subset L^q$ | không, xem @sec:esm-limit |
| $kp > n$ | $C^{0, 1 - n/p}$ | $H^2 \subset C^{0,1/2}$, $H^3 \subset C^{1,1/2}$ | có, theo @ex:esm-morrey-sharp |

Ở dòng giữa, trường hợp $p = 1$, $k = n$ là đặc biệt. Giá trị tại $x$ của một hàm thử $u$ trên $\mathbb{R}^n$ là tích phân của $\partial_1 \cdots \partial_n u$ trên tập các điểm $y$ có $y_i < x_i$ với mọi $i$. Vậy các hàm trong $W^{n,1}(\mathbb{R}^n)$ đều bị chặn.

Một hình vẽ chứa được toàn bộ định lý. Mỗi không gian $W^{k,p}$ là một điểm có các tọa độ $\frac1p$ và $k$, như trong @fig:esm-map. Một bước @eq:esm-step đưa điểm đó xuống $1$ và sang trái $\frac1n$, song song với đường thẳng $k = \frac np$. Số $k - \frac np$ không đổi. Nó là số mũ của $r$ trong chuẩn của các đạo hàm cấp $k$ của $u(rx)$.

::: figure fig:esm-map {fig=n11-esm-map width=0.75}
Các không gian $W^{k,p}$ trên $\mathbb{R}^3$ dưới dạng các điểm $(\frac1p, k)$. Trên đường thẳng $k = \frac3p$ là các trường hợp giới hạn. Phía dưới nó là các phép nhúng vào $L^q$, phía trên nó là các phép nhúng vào các không gian hàm liên tục. Các mũi tên là những bước bớt đi một đạo hàm: $H^1 \to L^6$, và $H^3 \to W^{2,6}$.
:::

::: example ex:esm-h2-space (Hai đạo hàm trong không gian)
Cho $n = 3$, $k = 2$ và $p = 2$. Khi đó $\frac np = \frac32$ không phải là số nguyên, $m = 0$ và $\gamma = 2 - \frac32 = \frac12$. Vậy các hàm trong $H^2(U)$ liên tục Hölder với số mũ $\frac12$. Chứng minh đi qua $W^{1,6}$, vì $2^* = 6 > 3$. Hàm $|x|^b$ thuộc $H^2(B_1)$ khi $b > \frac12$, nên không thể cải thiện số $\frac12$. Biến đổi Fourier cho một phần của kết quả này trên $\mathbb{R}^n$: theo @thm:tdis-sobolev-embedding, các hàm trong $H^k(\mathbb{R}^n)$ thuộc lớp $C^m$ khi $k > \frac n2 + m$. Nhưng phương pháp này không dùng được trên một miền hoặc khi $p \ne 2$.
:::

::: pitfall pit:esm-domain (Biên có vai trò quan trọng)
Với một miền có điểm lùi, định lý không còn đúng. Trên $\{0 < x < 1, \ 0 < y < x^5\}$, hàm $x^{-3/2}$ của @ex:esb-cusp thuộc $H^1$ nhưng không thuộc $L^4$, mặc dù $p = n = 2$. Với $W_0^{k,p}(U)$, hình dạng không quan trọng, nhưng từ “bị chặn” thì quan trọng. Trên một $U$ không bị chặn, các số mũ $q < p$ có thể bị mất.
:::

::: check chk:esm-domains
Cho $U \subset \mathbb{R}^4$ là một miền Lipschitz. $H^1(U)$ nằm trong những $L^q(U)$ nào, $H^2(U)$ nằm trong những $L^q(U)$ nào, và định lý nói gì về $H^3(U)$?
:::

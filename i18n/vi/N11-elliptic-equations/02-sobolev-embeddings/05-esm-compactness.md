---
title: "Tính compact"
source: content/N11-elliptic-equations/02-sobolev-embeddings/05-esm-compactness.md
source_hash: "0cfe7b6f"
translator: agent
reviewed_by: ""
---

Để giải một phương trình, ta thường lập một dãy $u_j$ các nghiệm gần đúng, chặn nó trong $H^1(U)$, rồi lấy giới hạn yếu $u$ của một dãy con. Với một phương trình tuyến tính, thế là đủ. Với một số hạng như $u_j^3$ hoặc $\lVert u_j \rVert_{L^2}$ thì không thể lấy giới hạn yếu như vậy. Để xử lý nó, ta cần sự hội tụ theo chuẩn của một $L^q$ nào đó. Một cận cho gradient cho ta điều này, nếu $q$ nhỏ hơn số mũ Sobolev.

## Định lý

Một ánh xạ tuyến tính là một [[compact-operator|toán tử compact]] nếu ảnh của mỗi dãy bị chặn có một dãy con hội tụ. Một phép nhúng là *compact* nếu ánh xạ $u \mapsto u$ là một toán tử compact.

::: theorem thm:esm-rellich-kondrachov (Định lý Rellich-Kondrachov)
Cho $U \subset \mathbb{R}^n$ là một miền Lipschitz và $1 \le p < \infty$. Các phép nhúng sau là compact, theo **định lý Rellich-Kondrachov**:

1. $W^{1,p}(U) \to L^q(U)$ với $1 \le q < p^*$, nếu $p < n$;
2. $W^{1,p}(U) \to L^q(U)$ với $1 \le q < \infty$, nếu $p = n$;
3. $W^{1,p}(U) \to C(\bar U)$ với chuẩn cực đại, nếu $p > n$.

Điều tương tự đúng cho $W_0^{1,p}(U)$ trên mọi tập mở bị chặn $U$. Nói riêng, $W^{1,p}(U) \to L^p(U)$ là compact với mọi $p$.
:::

::: proof
Cho $\lVert u_j \rVert_{W^{1,p}(U)} \le M$ với mọi $j$. Kế hoạch: một cận cho gradient làm cho các hàm tịnh tiến gần với hàm ban đầu trong $L^1$, và định lý Kolmogorov-Riesz cho một dãy con hội tụ trong $L^1$. Một cận trong $L^b$ với $b$ lớn hơn nâng điều này lên $L^q$.

*Thác triển.* Đặt $v_j = E u_j$ với toán tử của @thm:esb-extension. Với $W_0^{1,p}(U)$, lấy $v_j$ là thác triển của $u_j$ bằng $0$. Các $v_j$ bị chặn trong $W^{1,p}(\mathbb{R}^n)$, và tất cả đều bằng $0$ ngoài cùng một hình cầu $B_R$. Theo bất đẳng thức Hölder trên $B_R$, chúng bị chặn trong $W^{1,1}(\mathbb{R}^n)$.

*Tịnh tiến.* Với một hàm thử $v$ và $h \in \mathbb{R}^n$, ta có $v(x + h) - v(x) = \int_0^1 h \cdot \nabla v(x + th) \, dt$. Ta lấy tích phân theo $x$ và dùng định lý Tonelli:
$$ \int_{\mathbb{R}^n} |v(x + h) - v(x)| \, dx \le |h| \, \lVert \nabla v \rVert_{L^1(\mathbb{R}^n)} . $$ {#eq:esm-translates}
Nhờ tính trù mật, điều này đúng với mọi $v \in W^{1,1}(\mathbb{R}^n)$. Vậy $\lVert v_j(\cdot + h) - v_j \rVert_{L^1} \le C |h|$ với cùng một $C$ cho mọi $j$.

*Hội tụ trong $L^1$.* Tập $\{v_j\}$ bị chặn trong $L^1(\mathbb{R}^n)$, các hàm tịnh tiến gần với hàm ban đầu, đều theo $j$, và phần đuôi ngoài $B_R$ bằng $0$. Theo @thm:lsp-kolmogorov-riesz, một dãy con, vẫn gọi là $v_j$, hội tụ trong $L^1(\mathbb{R}^n)$.

*Hội tụ trong $L^q$ khi $p \le n$.* Cho $q > 1$ như trong phần 1 hoặc 2. Lấy $b = p^*$ khi $p < n$, và một $b > q$ hữu hạn bất kỳ khi $p = n$. Theo @thm:esm-embedding, kể cả trong trường hợp $W_0^{1,p}(U)$, các $u_j$ bị chặn trong $L^b(U)$. Khi đó @eq:esm-between với $a = 1$ cho
$$ \lVert u_j - u_k \rVert_{L^q(U)} \le \lVert u_j - u_k \rVert_{L^1(U)}^\theta \, \lVert u_j - u_k \rVert_{L^b(U)}^{1-\theta} \le (C M)^{1-\theta} \, \lVert u_j - u_k \rVert_{L^1(U)}^\theta $$
với một $\theta > 0$. Vậy $(u_j)$ là một dãy Cauchy trong $L^q(U)$.

*Hội tụ khi $p > n$.* Theo @thm:esm-embedding, các $u_j$ bị chặn trong $C^{0,\gamma}(\bar U)$. Vậy chúng bị chặn và đồng liên tục trên tập compact $\bar U$, và @thm:asc-arzela-ascoli cho một dãy con hội tụ đều. Đây cũng là một dãy hội tụ trong $L^p(U)$.
:::

Sau đây là dạng mà ta dùng định lý thường xuyên nhất. Cho $1 < p < \infty$, và cho $(u_j)$ bị chặn trong $W^{1,p}(U)$, với $U$ là một miền Lipschitz. Khi đó có một dãy con và một $u \in W^{1,p}(U)$ với
$$ u_j \to u \ \text{ trong } L^p(U) , \qquad \nabla u_j \rightharpoonup \nabla u \ \text{ yếu trong } L^p(U) . $$ {#eq:esm-weak-strong}
Giới hạn yếu tồn tại theo @thm:wtop-reflexive-ball, và một toán tử compact biến sự hội tụ yếu thành sự hội tụ theo chuẩn (@prop:fred-weak-to-norm). Các hàm hội tụ theo chuẩn. Các gradient của chúng nói chung thì không.

## Ba cách mất tính compact

Mỗi giả thiết chặn một lối thoát. @fig:esm-concentration cho thấy lối thoát thứ nhất và cũng quan trọng nhất.

::: example ex:esm-lost (Tập trung, tịnh tiến, dao động)
1. *Tập trung tại $q = p^*$.* Cho $\varphi \ne 0$ là một hàm thử trên $B_1 \subset \mathbb{R}^3$ và $u_k(x) = k^{1/2} \varphi(kx)$. Theo @eq:esm-scaling
$$ \lVert \nabla u_k \rVert_{L^2} = \lVert \nabla \varphi \rVert_{L^2} , \qquad \lVert u_k \rVert_{L^6} = \lVert \varphi \rVert_{L^6} , \qquad \lVert u_k \rVert_{L^2} = k^{-1} \lVert \varphi \rVert_{L^2} . $$ {#eq:esm-bubbles}
Dãy này bị chặn trong $H_0^1(B_1)$ và tiến tới $0$ trong $L^2$. Vậy mỗi giới hạn yếu của một dãy con trong $H_0^1(B_1)$ hoặc trong $L^6(B_1)$ là $0$, và cả dãy hội tụ yếu tới $0$. Nhưng chuẩn trong $L^6$ không đổi. Vậy không có dãy con nào hội tụ trong $L^6(B_1)$.
2. *Tịnh tiến ra vô cực.* Cho $\varphi \ne 0$ là một hàm thử trên $\mathbb{R}^n$ và $u_k(x) = \varphi(x - k e_1)$. Mọi chuẩn đều không đổi. Khi $|j - k|$ lớn, các giá rời nhau, và $\lVert u_j - u_k \rVert_{L^q}^q = 2 \lVert \varphi \rVert_{L^q}^q$. Vậy các phép nhúng của $W^{1,p}(\mathbb{R}^n)$ không compact với bất kỳ $q$ nào.
3. *Dao động.* Trên $U = (0, 1)$, cho $u_k(x) = \sin k \pi x$. Khi đó $\lVert u_k \rVert_{L^2}^2 = \frac12$, và $\lVert u_j - u_k \rVert_{L^2}^2 = 1$ với $j \ne k$. Không có dãy con nào hội tụ trong $L^2$. Các gradient không bị chặn: $\lVert u_k' \rVert_{L^2} = \frac{k \pi}{\sqrt 2}$.
:::

::: figure fig:esm-concentration {fig=n11-esm-concentration width=0.95}
Các hàm $u_k(x) = k^{1/2} \varphi(kx)$ trong $\mathbb{R}^3$ với $\varphi(x) = (1 - |x|^2)_+^2$ và $k = 1, 2, 4$. (a) Đồ thị của chúng theo $r = |x|$. (b) Mật độ $4 \pi r^2 u_k^6$ của tích phân của $u_k^6$. Diện tích dưới mỗi đường cong là như nhau, và nó dồn về $r = 0$. (c) Mật độ $4 \pi r^2 u_k^2$. Diện tích của nó bằng $k^{-2}$ lần diện tích khi $k = 1$.
:::

Các hàm $u_k$ được gọi là các *bong bóng*. Trong giới hạn, tích phân của $u_k^6$ dồn hết vào điểm $0$, và giới hạn yếu không ghi nhận được phần này. Chương 8 trở lại với các bong bóng, vì phương trình $-\Delta u = u^5$ gặp cùng khó khăn này.

## Đạo hàm ở giữa

Ứng dụng đầu tiên là chặn gradient bằng các đạo hàm cấp hai và bản thân hàm. Số hạng thứ nhất có một nhân tử nhỏ tùy ý.

::: lemma lem:esm-interpolation (Nội suy)
Cho $U$ là một miền Lipschitz và $1 \le p < \infty$. Với mỗi $\varepsilon > 0$ có một hằng số $C_\varepsilon$, chỉ phụ thuộc vào $\varepsilon$, $p$ và $U$, sao cho
$$ \lVert \nabla u \rVert_{L^p(U)} \le \varepsilon \lVert D^2 u \rVert_{L^p(U)} + C_\varepsilon \lVert u \rVert_{L^p(U)} \qquad\text{với mọi } u \in W^{2,p}(U) . $$ {#eq:esm-interpolation}
:::

::: proof
Giả sử điều này sai với một $\varepsilon$ nào đó. Khi đó với mỗi $j$ có một $u_j$ với $\lVert \nabla u_j \rVert_{L^p} = 1$ và
$$ 1 > \varepsilon \lVert D^2 u_j \rVert_{L^p} + j \lVert u_j \rVert_{L^p} . $$
Vậy $u_j \to 0$ trong $L^p(U)$, và mỗi $\partial_i u_j$ bị chặn trong $W^{1,p}(U)$. Theo @thm:esm-rellich-kondrachov, ta có thể chuyển sang một dãy con sao cho $\partial_i u_j \to g_i$ trong $L^p(U)$ với mọi $i$. Với một hàm thử $\varphi$, ta có $\int_U g_i \varphi \, dx = \lim_j \int_U \partial_i u_j \, \varphi \, dx = - \lim_j \int_U u_j \, \partial_i \varphi \, dx = 0$. Vậy $g = 0$. Điều này mâu thuẫn với $\lVert g \rVert_{L^p} = \lim_j \lVert \nabla u_j \rVert_{L^p} = 1$.
:::

Chứng minh này ngắn, nhưng nó không cho giá trị nào của $C_\varepsilon$. Đây là nét điển hình của các chứng minh bằng tính compact, và mục sau cũng có nét này.

::: check chk:esm-compactness
Phép nhúng $H^1(U) \to L^6(U)$ có compact không với một miền Lipschitz $U \subset \mathbb{R}^2$? Còn với $U \subset \mathbb{R}^3$?
:::

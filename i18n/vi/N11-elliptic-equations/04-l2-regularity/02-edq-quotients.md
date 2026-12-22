---
title: "Tỉ sai phân"
source: content/N11-elliptic-equations/04-l2-regularity/02-edq-quotients.md
source_hash: "eaf8b87b"
translator: agent
reviewed_by: ""
---

## Các bản tịnh tiến

Cho $e_k$ là vectơ đơn vị của trục thứ $k$, và cho $h \ne 0$ là một số thực. *Tỉ sai phân* của một hàm $u$ theo hướng $k$ với bước $h$ là
$$ D_k^h u(x) = \frac{u(x + h e_k) - u(x)}{h} . $$ {#eq:edq-quotient}
Nó được xác định ở nơi cả hai điểm nằm trong miền xác định của $u$. Hàm $u$ không cần có đạo hàm. Ta ký hiệu hàm tịnh tiến là $u^h(x) = u(x + h e_k)$.

::: lemma lem:edq-rules (Các quy tắc cho tỉ sai phân)
1. $D_k^h (uv) = u^h \, D_k^h v + v \, D_k^h u$.
2. Nếu $u$ có đạo hàm yếu $\partial_i u$, thì $\partial_i (D_k^h u) = D_k^h (\partial_i u)$ ở nơi các tỉ sai phân được xác định.
3. Cho $1 \le p \le \infty$, $u \in L^p(U)$ và $v \in L^{p'}(U)$, cho $v = 0$ ngoài một tập compact $K \subset U$, và cho $0 < |h| < \operatorname{dist}(K, \partial U)$. Thác triển $v$ bằng $0$. Khi đó
$$ \int_U u \, D_k^h v \, dx = -\int_U v \, D_k^{-h} u \, dx . $$ {#eq:edq-parts}
:::

::: proof
*Phần 1.* Ta có $u^h v^h - uv = u^h (v^h - v) + v (u^h - u)$. Chia cho $h$.

*Phần 2.* Tịnh tiến một hàm thì đạo hàm yếu của nó cũng tịnh tiến theo.

*Phần 3.* Đổi biến $x \to x - h e_k$ trong tích phân của $u(x) \, v(x + h e_k)$. Khi đó
$$ \int \frac{u(x) \, v(x + h e_k) - u(x) \, v(x)}{h} \, dx = \int v(x) \, \frac{u(x - h e_k) - u(x)}{h} \, dx = -\int v \, D_k^{-h} u \, dx . $$
Trong tích phân thứ nhất, $v$ và $v^h$ đều bằng $0$ trừ khi $x$ hoặc $x + h e_k$ thuộc $K$, và khi đó cả hai điểm đều nằm trong $U$.
:::

Quy tắc 3 là tích phân từng phần cho tỉ sai phân. Quy tắc 1 chỉ khác quy tắc đạo hàm của tích ở một phép tịnh tiến.

## Một tiêu chuẩn cho đạo hàm yếu

::: proposition prop:edq-quotients (Tỉ sai phân và đạo hàm yếu)
1. Cho $1 \le p < \infty$ và $u \in W^{1,p}(U)$. Cho $V \subset U$ là tập mở và $h \ne 0$, sao cho với mỗi $x \in V$ đoạn thẳng từ $x$ tới $x + h e_k$ nằm trong $U$. Khi đó
$$ \lVert D_k^h u \rVert_{L^p(V)} \le \lVert \partial_k u \rVert_{L^p(U)} . $$ {#eq:edq-easy}
2. Cho $1 < p < \infty$ và $u \in L^p(U)$. Giả sử có một hằng số $K$ sao cho với mỗi tập mở $V \Subset U$ và mọi $|h| > 0$ nhỏ ta có $\lVert D_k^h u \rVert_{L^p(V)} \le K$. Khi đó $u$ có đạo hàm yếu $\partial_k u \in L^p(U)$, và $\lVert \partial_k u \rVert_{L^p(U)} \le K$.
:::

::: proof
*Phần 1.* Với $h$ cố định, cả hai vế liên tục theo $u \in W^{1,p}(U)$. Vậy theo định lý Meyers-Serrin (@thm:esb-meyers-serrin) ta có thể giả sử $u \in C^\infty(U)$. Với $x \in V$
$$ D_k^h u(x) = \int_0^1 \partial_k u(x + t h e_k) \, dt , \qquad |D_k^h u(x)|^p \le \int_0^1 |\partial_k u(x + t h e_k)|^p \, dt $$
theo bất đẳng thức Hölder. Lấy tích phân trên $V$ và đổi thứ tự các tích phân. Với mỗi $t$, tích phân trên $V$ không vượt quá $\lVert \partial_k u \rVert_{L^p(U)}^p$.

*Phần 2.* Cho $\varphi \in C_c^\infty(U)$, và cho $V \Subset U$ là tập mở chứa giá của $\varphi$. Khi $h \to 0$, các hàm $D_k^{-h} \varphi$ hội tụ đều tới $\partial_k \varphi$, và chúng triệt tiêu ngoài một tập con compact chung của $U$. Vậy theo @eq:edq-parts
$$ \Big| \int_U u \, \partial_k \varphi \, dx \Big| = \lim_{h \to 0} \Big| \int_U u \, D_k^{-h} \varphi \, dx \Big| = \lim_{h \to 0} \Big| \int_V \varphi \, D_k^h u \, dx \Big| \le K \lVert \varphi \rVert_{L^{p'}(U)} . $$
Vì $p' < \infty$, các hàm $\varphi$ trù mật trong $L^{p'}(U)$. Vậy $\varphi \mapsto -\int_U u \, \partial_k \varphi \, dx$ thác triển thành một phiếm hàm tuyến tính bị chặn trên $L^{p'}(U)$ với chuẩn không vượt quá $K$. Theo @thm:refl-lp-dual, phiếm hàm này là $\varphi \mapsto \int_U g \varphi \, dx$ với $g \in L^p(U)$ và $\lVert g \rVert_{L^p(U)} \le K$. Điều này nói rằng $g = \partial_k u$.
:::

Chứng minh tính chính quy bằng mệnh đề này là **phương pháp tỉ sai phân**: lấy các tỉ sai phân của nghiệm làm hàm thử trong phương trình, tìm một cận không chứa $h$, và dùng phần 2.

::: example ex:edq-step (Một điểm gãy và một bậc nhảy)
Trên $U = (-1, 1)$ cho $u(x) = |x|$ và $s(x) = 1$ với $x > 0$, $s(x) = 0$ với $x < 0$. Với $h > 0$ nhỏ, tỉ sai phân $D^h u$ đi từ $-1$ tới $1$ trên khoảng $(-h, 0)$, nên giá trị tuyệt đối của nó không vượt quá $1$. Nó hội tụ tới đạo hàm yếu $\operatorname{sign} x$ trong mỗi $L^p$, $p < \infty$. Tỉ sai phân $D^h s$ bằng $\frac1h$ trên $(-h, 0)$ và bằng $0$ ở những chỗ khác (@fig:edq-quotient). Vậy
$$ \lVert D^h s \rVert_{L^p} = h^{1/p - 1} . $$
Với $p > 1$ lượng này không bị chặn, và đúng là $s \notin W^{1,p}$. Với $p = 1$ nó bằng $1$ với mọi $h$. Nhưng $s$ không có đạo hàm yếu trong $L^1$. Vậy phần 2 sai với $p = 1$. Trong chứng minh, các phiếm hàm bị chặn trên $L^\infty$ không nhất thiết là các hàm trong $L^1$.
:::

::: figure fig:edq-quotient {fig=n11-edq-quotient width=0.95}
Các tỉ sai phân với các bước $h = 0.4$, $0.2$ và $0.1$. (a) Với $|x|$ chúng nằm giữa $-1$ và $1$ và hội tụ tới hàm dấu. (b) Với một bậc nhảy chúng là các hình chữ nhật có chiều cao $\frac1h$ và chiều rộng $h$. Diện tích luôn là $1$.
:::

Với $p = \infty$ phần 2 đúng: một hàm có các tỉ sai phân bị chặn theo mọi hướng bằng hầu khắp nơi một hàm Lipschitz trên mỗi hình cầu trong $U$, và ta áp dụng được @prop:esb-lipschitz.

::: pitfall pit:edq-one-sequence (Một cận phụ thuộc vào tập)
Trong phần 2, hằng số $K$ không được phụ thuộc vào $V$. Nếu cận phụ thuộc vào $V$, ta được $\partial_k u \in L^p(V)$ với mỗi $V \Subset U$, và không biết gì về dáng điệu ở gần $\partial U$. Hàm $\log x$ trên $(0, 1)$ là một ví dụ với $p = 2$: các tỉ sai phân của nó bị chặn trên mỗi khoảng $(\delta, 1 - \delta)$.
:::

::: check chk:edq-quotients
1. Hãy tính $D^h u$ với $u(x) = x^2$ trên $\mathbb{R}$, và giới hạn của nó.
2. Trong phần 1 cho $U$ là nửa không gian $\{ x_n > 0 \}$ và $k < n$. Các tập $V$ nào được phép?
3. Chứng minh của phần 2 dùng $p > 1$ ở đâu?
4. Cho $u \in L^2(\mathbb{R}^n)$ và $\lVert D_k^{h} u \rVert \le 5$ chỉ với $h = 1, \frac12, \frac14, \dots$ Có đúng là $\partial_k u \in L^2$ không?
:::

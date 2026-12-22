---
title: "Các không gian"
source: content/N11-elliptic-equations/01-sobolev-spaces/03-esb-spaces.md
source_hash: "f9d9a777"
translator: agent
reviewed_by: ""
---

## Định nghĩa và tính đầy đủ

::: definition def:esb-sobolev-space (Không gian Sobolev)
Cho $k \ge 0$ là một số nguyên và $1 \le p \le \infty$.

1. **Không gian Sobolev trên tập mở** $U$, viết là $W^{k,p}(U)$, là tập mọi $u \in L^p(U)$ có các đạo hàm yếu $\partial^\alpha u \in L^p(U)$ với mọi $|\alpha| \le k$. Chuẩn của nó là
$$ \lVert u \rVert_{W^{k,p}(U)} = \Big( \sum_{|\alpha| \le k} \lVert \partial^\alpha u \rVert_{L^p(U)}^p \Big)^{1/p} , $$ {#eq:esb-norm}
và với $p = \infty$ là giá trị lớn nhất trong các chuẩn $\lVert \partial^\alpha u \rVert_{L^\infty(U)}$. Ta viết $H^k(U) = W^{k,2}(U)$, với tích trong $\sum_{|\alpha| \le k} \int_U \partial^\alpha u \, \partial^\alpha v \, dx$.
2. Với $p < \infty$, **không gian Sobolev với giá trị biên bằng không** $W_0^{k,p}(U)$ là bao đóng của $C_c^\infty(U)$ trong $W^{k,p}(U)$. Ta viết $H_0^k(U) = W_0^{k,2}(U)$.
:::

Theo phần 1, đạo hàm yếu phải tồn tại và phải thuộc $L^p$. Các phần tử là các lớp hàm bằng nhau hầu khắp nơi, và “$u$ liên tục” có nghĩa là một hàm trong lớp đó liên tục. Tên gọi của $W_0^{k,p}$ là một lời hứa. Với $k = 1$, @thm:esb-trace-kernel giữ lời hứa đó.

::: theorem thm:esb-complete (Không gian Sobolev là đầy đủ)
1. Với $1 \le p \le \infty$, không gian $W^{k,p}(U)$ là một không gian Banach, và $H^k(U)$ là một không gian Hilbert.
2. Với $1 \le p < \infty$, không gian $W^{k,p}(U)$ là khả li.
3. Với $1 < p < \infty$, không gian $W^{k,p}(U)$ là phản xạ.

Các điều này cũng đúng với không gian con đóng $W_0^{k,p}(U)$, $p < \infty$.
:::

::: proof
Kế hoạch: xếp các đạo hàm của $u$ cạnh nhau, để $W^{k,p}(U)$ trở thành một không gian con đóng của một không gian $L^p$.

*Không gian con.* Gọi $N$ là số các đa chỉ số $\alpha$ với $|\alpha| \le k$, và gọi $\tilde U$ là hợp của $N$ bản sao rời nhau của $U$, với độ đo Lebesgue trên mỗi bản sao. Một phần tử của $L^p(\tilde U)$ là một họ $(g_\alpha)$ các hàm trong $L^p(U)$. Ánh xạ $Ju = (\partial^\alpha u)_{|\alpha| \le k}$ từ $W^{k,p}(U)$ vào $L^p(\tilde U)$ tuyến tính và giữ nguyên chuẩn.

*Ảnh của nó là đóng.* Cho $Ju_j \to (g_\alpha)$ trong $L^p(\tilde U)$, nên $\partial^\alpha u_j \to g_\alpha$ trong $L^p(U)$ với mỗi $\alpha$. Với một hàm thử $\varphi$, bất đẳng thức Hölder cho phép lấy giới hạn trong
$$ \int_U u_j \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U \partial^\alpha u_j \, \varphi \, dx , $$
và kết quả là $\int_U g_0 \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U g_\alpha \varphi \, dx$. Vậy $g_\alpha = \partial^\alpha g_0$ với mọi $|\alpha| \le k$. Do đó $g_0 \in W^{k,p}(U)$ và $(g_\alpha) = Jg_0$.

*Kết luận.* $L^p(\tilde U)$ đầy đủ (@thm:lsp-riesz-fischer), và một không gian con đóng của một không gian đầy đủ là đầy đủ. Với $p < \infty$, các hàm bậc thang trên những hộp có đỉnh hữu tỉ, nhận giá trị hữu tỉ, cho thấy $L^p(\tilde U)$ là khả li (@thm:lsp-dense), và mọi tập con của một không gian mêtric khả li đều khả li. Với $1 < p < \infty$, không gian $L^p(\tilde U)$ là phản xạ (@prop:refl-ellp), và các không gian con đóng của nó cũng vậy (@thm:refl-subspace). Chuẩn của $H^k(U)$ sinh bởi tích trong. Các lý do trên cũng áp dụng cho các không gian con đóng của $W^{k,p}(U)$.
:::

Bước thứ hai là lý do của định nghĩa. Đạo hàm yếu giữ nguyên ý nghĩa khi lấy giới hạn trong $L^p$, còn đạo hàm cổ điển thì không. Bước này còn cần ít hơn thế: chỉ cần các giới hạn yếu của $u_j$ và $\partial^\alpha u_j$. Ta sẽ dùng điều sau nhiều lần: *một dãy bị chặn trong $H^1(U)$ có một dãy con hội tụ yếu trong $H^1(U)$* (@thm:wtop-reflexive-ball).

::: remark rem:esb-whole-space (Các không gian của N8)
Với $U = \mathbb{R}^n$, không gian $H^k(\mathbb{R}^n)$ của @def:esb-sobolev-space là không gian của @def:tdis-sobolev, theo @prop:tdis-sobolev-integer. Có hai chuẩn đang được dùng. Theo định lý Plancherel
$$ \lVert u \rVert_{W^{1,2}(\mathbb{R}^n)}^2 = \int_{\mathbb{R}^n} (1 + 4\pi^2 |\xi|^2) \, |\hat u(\xi)|^2 \, d\xi , $$ {#eq:esb-plancherel}
còn N8 có trọng số $1 + |\xi|^2$. Vậy chuẩn của N11 nằm giữa chuẩn của N8 và $2\pi$ lần chuẩn của N8. Trong cuốn sách này, @eq:esb-norm là chuẩn được dùng.
:::

## Những lũy thừa nào thuộc không gian

Các hàm có một điểm xấu là phép thử đầu tiên cho mọi phát biểu về $W^{1,p}$.

::: proposition prop:esb-powers (Các lũy thừa của $|x|$)
Cho $a \ne 0$ là số thực và $1 \le p < \infty$. Hàm $u(x) = |x|^{-a}$ thuộc $W^{1,p}(B_1)$ khi và chỉ khi $(a + 1) p < n$. Khi đó $\nabla u = -a |x|^{-a-2} x$.
:::

::: proof
Với $x \ne 0$, gradient là $g(x) = -a |x|^{-a-2} x$, với $|g| = |a| \, |x|^{-(a+1)}$. Theo @prop:cvar-power-integrable, $g \in L^p(B_1)$ khi và chỉ khi $(a + 1) p < n$, và khi đó $u \in L^p(B_1)$.

*Điều kiện cần.* Cho $u \in W^{1,p}(B_1)$. Dùng các hàm thử bằng $0$ gần $0$, ta thấy $\nabla u = g$ hầu khắp nơi. Vậy $g \in L^p(B_1)$.

*Điều kiện đủ.* Cho $(a + 1) p < n$, nên $a + 1 < n$. Với một hàm thử $\varphi$ và $0 < \varepsilon < 1$, định lý divergence ngoài $B_\varepsilon$ cho
$$ \int_{|x| > \varepsilon} u \, \partial_i \varphi \, dx = -\int_{|x| > \varepsilon} g_i \varphi \, dx - \int_{|x| = \varepsilon} u \varphi \, \frac{x_i}{|x|} \, dS . $$
Tích phân cuối có giá trị tuyệt đối không vượt quá $n \omega_n \varepsilon^{n-1} \cdot \varepsilon^{-a} \max |\varphi|$, và $n - 1 - a > 0$. Cho $\varepsilon \to 0$ ta được @eq:esb-weak-derivative.
:::

@fig:esb-powers cho thấy miền các cặp $(a, p)$ khi $n = 3$.

::: figure fig:esb-powers {fig=n11-esb-powers width=0.7}
Các cặp $(a, p)$ mà với chúng $|x|^{-a}$ thuộc $W^{1,p}(B_1)$ khi $n = 3$, được tô bóng: $(a + 1) p < 3$. Đường cong nét đứt là $ap = 3$, giới hạn cho $L^p(B_1)$. Giữa hai đường cong, hàm thuộc $L^p$ còn gradient của nó thì không. Các điểm ứng với $a = 0.4$ và $a = 0.6$ với $p = 2$ nằm ở hai phía khác nhau.
:::

::: example ex:esb-energy (Năng lượng hữu hạn với một giá trị vô hạn)
Với $n = 3$ và $p = 2$, điều kiện là $a < \frac12$. Với $0 < a < \frac12$, hàm $|x|^{-a}$ bằng vô hạn tại $0$, và
$$ \int_{B_1} |\nabla u|^2 \, dx = 4\pi \int_0^1 a^2 r^{-2a-2} \, r^2 \, dr = \frac{4\pi a^2}{1 - 2a} . $$ {#eq:esb-power-energy}
Với $a = 0.4$, giá trị này là $10.05$. Với $a = \frac12$, tích phân bằng vô hạn.
:::

Đặt các bản sao nhỏ của một hàm như vậy quanh các điểm $q_1, q_2, \dots$ của một tập trù mật, ta được một hàm còn xấu hơn: $\sum_j 2^{-j} |x - q_j|^{-a}$ thuộc $H^1(B_1)$ và không bị chặn trên mọi tập con mở khác rỗng. Trong mặt phẳng, không lũy thừa $a > 0$ nào có năng lượng hữu hạn, nhưng vẫn có thể có một sự tăng chậm hơn.

::: example ex:esb-loglog (Mặt phẳng)
Cho $n = 2$ và $u(x) = \log \log \frac{e}{|x|}$ trên $B_1$. Hàm này tiến tới $\infty$ tại $0$, và $u = 0$ khi $|x| = 1$. Với $s = \log \frac er$ ta được $u_r = -\frac{1}{r s}$ và
$$ \int_{B_1} |\nabla u|^2 \, dx = 2\pi \int_0^1 \frac{r \, dr}{r^2 \log^2 \frac er} = 2\pi \int_1^\infty \frac{ds}{s^2} = 2\pi . $$
Hàm này tăng chậm tới mức $\varepsilon u(\varepsilon) \to 0$, và lập luận khi $\varepsilon \to 0$ trong @prop:esb-powers lại dùng được. Vậy $u \in H^1(B_1)$. @fig:esb-loglog cho thấy $u$ và năng lượng của nó trong các đĩa nhỏ.
:::

::: figure fig:esb-loglog {fig=n11-esb-loglog width=0.95}
(a) Hàm $\log\log \frac er$ với $0 < r \le 1$. Nó không bị chặn, nhưng tại $r = 10^{-6}$ nó chỉ bằng $2.7$. (b) Năng lượng của nó bên trong đĩa bán kính $r$, bằng $\frac{2\pi}{\log(e/r)}$. Năng lượng này tiến chậm tới $0$ khi $r \to 0$.
:::

::: check chk:esb-spaces
1. Với những $p$ nào thì $|x|$ thuộc $W^{1,p}(B_1)$? Nó có thuộc $W^{2,1}(B_1)$ khi $n = 3$ không?
2. Với những $a > 0$ nào thì $|x|^{-a}$ thuộc $W^{2,1}(B_1)$ khi $n = 3$? Giả sử các đạo hàm cấp hai cũng xử sự như các đạo hàm cấp một.
3. Cho $u_j \to u$ trong $L^2(U)$ với $\lVert \nabla u_j \rVert_{L^2(U)} \le 1$ với mọi $j$. Hãy chứng tỏ rằng $u \in H^1(U)$.
:::

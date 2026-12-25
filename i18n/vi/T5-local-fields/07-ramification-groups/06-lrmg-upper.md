---
title: "Cách đánh số trên"
source: content/T5-local-fields/07-ramification-groups/06-lrmg-upper.md
source_hash: "d8bb2f93"
translator: agent
reviewed_by: ""
---

Các số của cách đánh số dưới gắn với $L$, và chúng phù hợp với các nhóm con. Định lý Herbrand cho biết phải đổi các số như thế nào để chúng phù hợp với các nhóm thương.

::: definition def:lrmg-upper (Cách đánh số trên)
**Cách đánh số trên** của các nhóm phân nhánh của $L/K$ là
$$ G^v = G_{\psi_{L/K}(v)} \quad (v \geq -1) , \qquad \text{do đó} \quad G^{\varphi_{L/K}(u)} = G_u . $$ {#eq:lrmg-upper}
Một số $v$ là một điểm nhảy theo cách đánh số trên nếu $G^v \neq G^{v + \varepsilon}$ với mọi $\varepsilon > 0$.
:::

::: lean def:lrmg-upper
:::

Đây vẫn là dãy nhóm đó, chỉ có các nhãn là khác. Ta có $G^{-1} = G$ và $G^0 = G_0$. Các điểm nhảy theo cách đánh số trên là các số $\varphi_{L/K}(t)$, trong đó $t$ là các điểm nhảy theo cách đánh số dưới. Với $\mathbb{Q}_2(\zeta_8)$, đó là $1$ và $2$, còn với $\mathbb{Q}_3(\zeta_9)$, đó là $0$ và $\frac{3 + 3}6 = 1$.

::: theorem thm:lrmg-upper (Cách đánh số trên tương thích với nhóm thương) {lean="none: chứng minh cần định lý Herbrand, mà thư viện này chưa phát biểu"}
Cho $H$ là một nhóm con chuẩn tắc của $G$. Với mọi $v \geq -1$, ta có
$$ (G/H)^v = G^vH/H . $$ {#eq:lrmg-upper-quotient}
:::

::: proof
Gọi $M$ là trường cố định của $H$, và đặt $u = \psi_{L/K}(v)$. Theo @eq:lrmg-tower, $u = \psi_{L/M}(\psi_{M/K}(v))$, nên $\varphi_{L/M}(u) = \psi_{M/K}(v)$. Định lý Herbrand cho
$$ G^vH/H = G_uH/H = (G/H)_{\varphi_{L/M}(u)} = (G/H)_{\psi_{M/K}(v)} = (G/H)^v . $$
:::

Cách đánh số trên cho mọi điểm nhảy của một trường hợp thành từ các điểm nhảy của các thành phần. @fig:lrmg-subquotient minh họa cả hai quy tắc cho một trường.

::: figure fig:lrmg-subquotient {fig=t5-lrmg-subquotient width=0.95}
Hai cách đánh số đối với $L = \mathbb{Q}_2(\zeta_8)$. Hàng giữa ghi các điểm nhảy của $G$. Hàng trên: nhóm $H = \operatorname{Gal}(L/\mathbb{Q}_2(i))$ giữ điểm nhảy dưới $3$, nhưng điểm nhảy trên của nó cũng là $3$ chứ không phải $2$. Hàng dưới: nhóm thương $\operatorname{Gal}(\mathbb{Q}_2(\sqrt2)/\mathbb{Q}_2)$ giữ điểm nhảy trên $2$, nhưng điểm nhảy dưới của nó là $2$ chứ không phải $3$.
:::

::: example ex:lrmg-composite (Ba trường bậc hai trong một trường)
Trường $L = \mathbb{Q}_2(\zeta_8)$ chứa $\mathbb{Q}_2(i)$, $\mathbb{Q}_2(\sqrt2)$ và $\mathbb{Q}_2(\sqrt{-2})$. Ở đây $-1$ thuộc lớp bình phương của $7$, và $-2$ thuộc lớp bình phương của $14$. Theo @ex:lrmg-quadratic-two, các điểm nhảy lần lượt là $1$, $2$ và $2$. Với một mở rộng bậc hai, điểm nhảy dưới và điểm nhảy trên bằng nhau, vì $\varphi(u) = u$ cho đến điểm nhảy đầu tiên.

Bây giờ ta có thể tìm dãy nhóm của $L$ mà không phải tính gì trong $L$. Theo @thm:lrmg-upper, nhóm $G^v$ tầm thường trên $\mathbb{Q}_2(i)$ khi và chỉ khi $v > 1$, và nó tầm thường trên mỗi trường trong hai trường còn lại khi và chỉ khi $v > 2$. Do đó $G^v = G$ khi $v \leq 1$. Khi $1 < v \leq 2$, đó là một nhóm con tầm thường trên $\mathbb{Q}_2(i)$ và không tầm thường trên $\mathbb{Q}_2(\sqrt2)$, nên nó là $\{1, \sigma_5\}$. Khi $v > 2$, nhóm này tầm thường. Hàm ngược có hệ số góc $1$ cho đến điểm $1$, và sau đó có hệ số góc $2$. Do đó $\psi(1) = 1$ và $\psi(2) = 3$, và đây là các điểm nhảy dưới trong @ex:lrmg-zeta-eight.
:::

::: corollary cor:lrmg-infinite (Các mở rộng vô hạn) {lean="none: phát biểu dùng các nhóm Galois vô hạn với cách đánh số trên, mà thư viện này chưa phát biểu"}
Cho $\Omega/K$ là một mở rộng Galois vô hạn sao cho mỗi mở rộng Galois hữu hạn của $K$ trong $\Omega$ có mở rộng thặng dư tách được, và đặt $G = \operatorname{Gal}(\Omega/K)$. Với $v \geq -1$, gọi $G^v$ là tập các $\sigma \in G$ mà với mỗi mở rộng Galois hữu hạn $L$ của $K$ trong $\Omega$, ảnh của $\sigma$ trong $\operatorname{Gal}(L/K)$ thuộc $\operatorname{Gal}(L/K)^v$. Khi đó $G^v$ là một nhóm con chuẩn tắc đóng của $G$, và ảnh của nó trong $\operatorname{Gal}(L/K)$ là $\operatorname{Gal}(L/K)^v$ với mỗi $L$ như thế.
:::

::: proof
Theo @thm:igal-galois-limit, $G$ là giới hạn ngược của các nhóm hữu hạn $\operatorname{Gal}(L/K)$. Các nhóm $\operatorname{Gal}(L/K)^v$ là các nhóm con chuẩn tắc. Theo @thm:lrmg-upper, ánh xạ $\operatorname{Gal}(L'/K) \to \operatorname{Gal}(L/K)$ với $L \subseteq L'$ biến $\operatorname{Gal}(L'/K)^v$ thành toàn bộ $\operatorname{Gal}(L/K)^v$. Do đó $G^v$ là giới hạn ngược của các nhóm này. Nó đóng và chuẩn tắc.

Còn phải chứng tỏ rằng $G^v \to \operatorname{Gal}(L/K)^v$ là toàn ánh. Lấy $s \in \operatorname{Gal}(L/K)^v$. Với mỗi mở rộng Galois hữu hạn $L' \supseteq L$ trong $\Omega$, gọi $C_{L'}$ là tập các $\sigma \in G$ có ảnh $s$ trong $\operatorname{Gal}(L/K)$ và có ảnh trong $\operatorname{Gal}(L'/K)$ thuộc $\operatorname{Gal}(L'/K)^v$. Tập này đóng và khác rỗng. Giao của hữu hạn tập như thế chứa một tập cùng loại, ứng với hợp thành của các trường tương ứng. Nhóm $G$ là compact, nên giao của mọi $C_{L'}$ là khác rỗng. Các phần tử của giao này thuộc $G^v$ và có ảnh là $s$.
:::

Vậy nhóm Galois tuyệt đối của một trường địa phương có một dãy $G^v$ duy nhất chứa thông tin về dãy nhóm của mọi mở rộng Galois hữu hạn. Với cách đánh số dưới thì không có dãy nào như thế.

## Các điểm nhảy trên có phải là số nguyên không?

Các số $\varphi_{L/K}(t)$ là các phân số có mẫu số là ước của $\lvert G_0 \rvert$. Trong các ví dụ với nhóm abel, ta đã tìm được các số nguyên. Đó không phải là ngẫu nhiên.

::: theorem thm:lrmg-hasse-arf (Định lý Hasse-Arf) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Cho $L/K$ là một mở rộng Galois hữu hạn có nhóm Galois abel. Khi đó mọi điểm nhảy theo cách đánh số trên đều là số nguyên.
:::

Đây là **định lý Hasse-Arf**. Hasse chứng minh định lý này khi trường thặng dư hữu hạn [@hasse1930], và Arf chứng minh cho mọi mở rộng thặng dư tách được [@arf1940]. Ta không chứng minh nó ở đây, và không chứng minh nào trong cuốn này dùng tới nó. Có một chứng minh trong [@serre1979, Chương V, Mục 7]. @exr:lrmg-hasse-arf chứng minh định lý khi cấp của $G_1$ là một ước của $p^2$.

::: example ex:lrmg-breaks-s3 (Các phân số đối với nhóm $S_3$)
Với trường phân rã của $x^3 - 2$ trên $\mathbb{Q}_3$, các điểm nhảy dưới là $0$ và $1$, và $\varphi(1) = \frac{\lvert G_1 \rvert}6 = \frac12$. Với $x^3 - 3$, chúng là $0$ và $3$, và $\varphi(3) = \frac32$. Vậy các điểm nhảy trên là $0, \frac12$ đối với trường thứ nhất và $0, \frac32$ đối với trường thứ hai. Nhóm $S_3$ không phải là nhóm abel, nên định lý không nói gì về nó.
:::

Trong @fig:lrmg-s3, điểm nhảy $3$ của $M/\mathbb{Q}_3(\zeta_3)$ là một số nguyên, như định lý đòi hỏi đối với mở rộng abel này. Trên $\mathbb{Q}_3$, bước phân nhánh hiền biến nó thành $\varphi(3) = \frac32$.

::: figure fig:lrmg-s3 {fig=t5-lrmg-s3 width=0.95}
Các trường con của $M = \mathbb{Q}_3(\sqrt[3]3, \zeta_3)$. Bước $M/\mathbb{Q}_3(\zeta_3)$ có nhóm $A_3$ với điểm nhảy dưới $3$. Bước $\mathbb{Q}_3(\zeta_3)/\mathbb{Q}_3$ phân nhánh hiền với điểm nhảy $0$. Bước từ một trường bậc ba lên $M$ cũng phân nhánh hiền. Một trường bậc ba không phải là Galois trên $\mathbb{Q}_3$, nên nó không có điểm nhảy.
:::

::: pitfall pit:lrmg-numbering (Hai quy tắc, hai cách đánh số)
Cách đánh số dưới dùng cho nhóm con, cách đánh số trên dùng cho nhóm thương. Không được trộn lẫn hai quy tắc: nói chung $H^v \neq H \cap G^v$, và ảnh của $G_u$ không phải là $(G/H)_u$. Trước khi dùng một bảng các điểm nhảy trong một cuốn sách, bạn cần kiểm tra xem bảng đó dùng cách đánh số nào. Một số sách còn dịch các số đi $1$ đơn vị, và khi đó một mở rộng không phân nhánh có điểm nhảy $0$.
:::

::: check chk:lrmg-upper
1. Hai mở rộng bậc hai của $\mathbb{Q}_2$ đều có điểm nhảy là $1$. Điểm nhảy của trường bậc hai thứ ba trong hợp thành của chúng là bao nhiêu? Nêu các trường đó.
2. Tìm $G^v$ với mọi $v$ đối với trường phân rã của $x^3 - 3$ trên $\mathbb{Q}_3$.
3. Cho $G$ là nhóm abel có đúng hai điểm nhảy dưới $1$ và $t$, với $\lvert G_0 \rvert = 9$ và $\lvert G_t \rvert = 3$. Định lý Hasse-Arf nói gì về $t$?
:::

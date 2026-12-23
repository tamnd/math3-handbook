---
title: "Công thức Hilbert"
source: content/T5-local-fields/08-different-discriminant/04-ldif-hilbert.md
source_hash: "36d959ab"
translator: agent
reviewed_by: ""
---

Trong mục này, $L/K$ là một mở rộng Galois với nhóm $G$, và $\ell/k$ tách được. Khi đó các phần tử liên hợp của một phần tử sinh $x$ của $\mathcal{O}_L$ là các phần tử $\sigma(x)$, và trong Chương 7, định giá của $\sigma(x) - x$ đã được ký hiệu là $i_G(\sigma)$.

::: theorem thm:ldif-hilbert (Công thức Hilbert) {lean="none: chứng minh cần một phần tử sinh cho vành các số nguyên, mà thư viện này chưa phát biểu"}
Cho $L/K$ là một mở rộng Galois hữu hạn có mở rộng thặng dư tách được. Khi đó
$$ d(L/K) = \sum_{\sigma \neq 1} i_G(\sigma) = \sum_{i = 0}^\infty \bigl( \lvert G_i \rvert - 1 \bigr) . $$ {#eq:ldif-hilbert}
:::

::: proof
Theo @thm:lrmg-monogenic, có một $x$ sao cho $\mathcal{O}_L = \mathcal{O}_K[x]$. Các nghiệm của đa thức tối tiểu của $x$ là các phần tử $\sigma(x)$ với $\sigma \in G$. Do đó @eq:ldif-distances chính là đẳng thức thứ nhất, theo phần 1 của @prop:lrmg-lower.

Để chứng minh đẳng thức thứ hai, ta đếm các cặp $(\sigma, i)$ với $\sigma \neq 1$, $i \geq 0$ và $\sigma \in G_i$ theo hai cách. Với một $\sigma$ cố định, điều kiện là $i_G(\sigma) \geq i + 1$, và có đúng $i_G(\sigma)$ số nguyên $i \geq 0$ thỏa mãn điều kiện này. Với một $i$ cố định, có $\lvert G_i \rvert - 1$ phần tử $\sigma$.
:::

Đẳng thức @eq:ldif-hilbert là **công thức Hilbert cho iđêan sai phân**. Tổng này hữu hạn, vì $G_i = 1$ khi $i$ đủ lớn. Công thức nói rằng số mũ của iđêan sai phân là diện tích giữa đồ thị cấp của các nhóm $G_i$ và đường thẳng có độ cao $1$.

::: example ex:ldif-hilbert (Bốn tổng)
Cấp của các nhóm nằm trong bảng ở cuối Chương 7.

- Với $\mathbb{Q}_3(\zeta_9)$, các cấp là $6, 3, 3, 1$, nên $d = 5 + 2 + 2 = 9$, như trong @ex:ldif-zeta-nine. Đây là diện tích trong @fig:ldif-hilbert.
- Với $\mathbb{Q}_2(\zeta_8)$, các cấp là $4, 4, 2, 2, 1$, nên $d = 3 + 3 + 1 + 1 = 8$.
- Với một mở rộng bậc hai phân nhánh có điểm nhảy $t$, ta được $d = t + 1$. Đây là nhận xét ở cuối @ex:lrmg-quadratic-two.
- Với trường phân rã của $x^3 - 2$ trên $\mathbb{Q}_3$, các cấp là $6, 3, 1$, nên $d = 5 + 2 = 7$. Với $x^3 - 3$, các cấp là $6, 3, 3, 3, 1$, nên $d = 5 + 2 + 2 + 2 = 11$.
:::

::: figure fig:ldif-hilbert {fig=t5-ldif-hilbert width=0.95}
Công thức Hilbert cho $\mathbb{Q}_3(\zeta_9)$ và cho trường phân rã của $x^3 - 3$ trên $\mathbb{Q}_3$. Mỗi cột có chiều cao $\lvert G_i \rvert$. Phần nằm trên đường thẳng ở độ cao $1$ được tính vào iđêan sai phân. Các diện tích là $9$ và $11$.
:::

Một mở rộng không phải là mở rộng Galois thì không có các nhóm phân nhánh. Nhưng nếu nó nằm trong một mở rộng Galois thì công thức vẫn có ích.

::: corollary cor:ldif-subfield (Các trường con) {lean="none: chứng minh cần công thức Hilbert, mà thư viện này chưa phát biểu"}
Cho $H$ là một nhóm con của $G$ với trường cố định $M$. Khi đó
$$ d(L/M) = \sum_{\sigma \in H,\, \sigma \neq 1} i_G(\sigma) , \qquad e(L/M)\,d(M/K) = \sum_{\sigma \notin H} i_G(\sigma) . $$ {#eq:ldif-subfield}
:::

::: proof
Công thức thứ nhất là định lý áp dụng cho $L/M$, vì $i_H = i_G$ trên $H$ theo phần 5 của @prop:lrmg-lower. Theo quy tắc cho tháp mở rộng, $e(L/M)d(M/K) = d(L/K) - d(L/M)$, và đây là tổng thứ hai.
:::

::: example ex:ldif-cubic-from-six (Hai trường bậc ba thuần túy)
Gọi $L$ là trường phân rã của $x^3 - 2$ trên $\mathbb{Q}_3$, và đặt $M = \mathbb{Q}_3(\sqrt[3]2)$. Nhóm $H$ có cấp $2$, và $L/M$ phân nhánh hiền. Do đó $d(L/M) = 1$ và $e(L/M) = 2$. Vậy $d(M/\mathbb{Q}_3) = \frac{7 - 1}2 = 3$. Với $M = \mathbb{Q}_3(\sqrt[3]3)$, ta được $\frac{11 - 1}2 = 5$. Cả hai kết quả đều phù hợp với các đa thức: $(x + 2)^3 - 2$ và $x^3 - 3$ là các đa thức Eisenstein có biệt thức $-108 = -2^2 \cdot 3^3$ và $-243 = -3^5$.
:::

## Công thức theo cách đánh số trên

Số $d(L/K)$ tăng khi ta lấy $L$ lớn hơn, và riêng việc $v_L$ thay đổi đã đủ làm cho nó tăng. Ta chia cho $e$: gọi $v_K$ là định giá trên $L$ thác triển định giá của $K$. Các phần tử sinh của $\mathfrak{D}_{L/K}$ có định giá $v_K(\mathfrak{D}_{L/K}) = \frac{d(L/K)}e$.

::: corollary cor:ldif-upper (Công thức Hilbert theo cách đánh số trên) {lean="none: chứng minh cần công thức Hilbert và định lý Herbrand, mà thư viện này chưa phát biểu"}
Ta có
$$ v_K(\mathfrak{D}_{L/K}) = \int_{-1}^\infty \Bigl( 1 - \frac1{\lvert G^v \rvert} \Bigr) dv . $$ {#eq:ldif-upper}
:::

::: proof
Với một số nguyên $i \geq 0$ và $i - 1 < u \leq i$, ta có $G_u = G_i$. Do đó công thức Hilbert trở thành $d(L/K) = \int_{-1}^\infty (\lvert G_u \rvert - 1)du$. Ta đổi biến $v = \varphi_{L/K}(u)$. Hệ số góc của hàm này là $\frac{\lvert G_u \rvert}e$ với mọi $u > -1$, trừ tại các điểm nhảy. Điều này cũng đúng khi $-1 < u < 0$, vì ở đó $\lvert G_u \rvert = \lvert G_0 \rvert = e$. Do đó $du = \frac e{\lvert G^v \rvert}dv$, và
$$ d(L/K) = \int_{-1}^\infty \bigl( \lvert G^v \rvert - 1 \bigr) \frac e{\lvert G^v \rvert}\,dv . $$
Chia hai vế cho $e$, ta được công thức cần chứng minh.
:::

::: example ex:ldif-upper (Cùng một diện tích với thang đo khác)
Với $\mathbb{Q}_3(\zeta_9)$, ta có $\lvert G^v \rvert = 6$ khi $-1 < v \leq 0$ và bằng $3$ khi $0 < v \leq 1$. Do đó $v_K(\mathfrak{D}) = \frac56 + \frac23 = \frac32 = \frac96$. Với $\mathbb{Q}_2(\zeta_8)$, các cấp là $4$ khi $-1 < v \leq 1$ và $2$ khi $1 < v \leq 2$. Tích phân bằng $2 \cdot \frac34 + \frac12 = 2 = \frac84$. @fig:ldif-upper minh họa cả hai trường hợp.
:::

::: figure fig:ldif-upper {fig=t5-ldif-upper width=0.95}
Tích phân cho $\mathbb{Q}_3(\zeta_9)$ và cho $\mathbb{Q}_2(\zeta_8)$. Độ cao của mỗi bậc thang là $1 - \frac1{\lvert G^v \rvert}$. Độ cao này luôn nhỏ hơn $1$. Do đó diện tích không vượt quá điểm nhảy trên lớn nhất cộng thêm $1$.
:::

Hàm dưới dấu tích phân có các giá trị nhỏ hơn $1$. Với một mở rộng phân nhánh có điểm nhảy trên lớn nhất $v_{\max}$, ta có $v_K(\mathfrak{D}_{L/K}) < v_{\max} + 1$. Theo chiều ngược lại, cho đến điểm $v_{\max}$, giá trị của hàm dưới dấu tích phân ít nhất là $\frac12$, nên $v_K(\mathfrak{D}_{L/K}) \geq \frac{v_{\max} + 1}2$. Như vậy điểm nhảy trên và iđêan sai phân đo gần như cùng một thứ, và cả hai đều ít phụ thuộc vào bậc của $L/K$.

::: check chk:ldif-hilbert
1. Tính $d(L/K)$ khi $L = \mathbb{Q}_2(\sqrt5, \sqrt3)$ từ các cấp $4, 2, 2, 1$ của $G_{-1}, G_0, G_1, G_2$. Kiểm tra kết quả bằng tháp mở rộng.
2. Cho $L/K$ là một mở rộng cyclic bậc $p$, phân nhánh hoàn toàn với điểm nhảy $t$. Tìm $d(L/K)$.
3. Dùng @eq:ldif-subfield, tìm $d(M/\mathbb{Q}_3)$ cho trường bậc ba $M \subset \mathbb{Q}_3(\zeta_9)$.
:::

---
title: "Định lý Hölder"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/05-ogh-holder.md
source_hash: "862d02d8"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh **định lý Hölder**: sai khác đẳng cấu, các nhóm sắp thứ tự Archimedes là các nhóm con của $(\mathbb{R}, +)$. Cố định $e > 1$ làm đơn vị đo. Để đo $g$, so sánh các lũy thừa $g^n$ với các lũy thừa của $e$. Nếu $e^m \le g^n$, thì $n$ bản sao của $g$ chứa $m$ đơn vị, và số đo của $g$ ít nhất là $m/n$.

::: theorem thm:ogh-holder (Định lý Hölder) {lean="none: Mathlib has Archimedean.exists_orderAddMonoidHom_real_injective, the embedding for abelian groups, at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm sắp thứ tự Archimedes.

1. Nhóm $G$ là nhóm abel.
2. Cho $e \in G$ với $e > 1$. Với $g \in G$, cho $L(g)$ là tập hợp trong dấu ngoặc nhọn dưới đây, và đặt
$$ \varphi_e(g) = \sup \{ m/n : m \in \mathbb{Z}, \ n \ge 1, \ e^m \le g^n \} . $$ {#eq:ogh-holder}
Khi đó $\varphi_e$ là một đồng cấu đơn ánh $G \to (\mathbb{R}, +)$ với $\varphi_e(e) = 1$, và $g \le h$ khi và chỉ khi $\varphi_e(g) \le \varphi_e(h)$.
:::

Chứng minh có bốn bước. Bước 1 chứng minh rằng $G$ là nhóm abel, với sự trợ giúp của @lem:ogh-halves. Bước 2 chỉ ra rằng [[supremum|cận trên đúng]] tồn tại và kẹp nó giữa hai phân số. Bước 3 chứng minh rằng $\varphi_e$ có tính cộng tính, và Bước 4 chứng minh rằng nó là đơn ánh và bảo toàn thứ tự.

::: proof
*Bước 1.* Nếu $G$ có một phần tử nhỏ nhất ở trên $1$, thì $G$ đẳng cấu với $\mathbb{Z}$ theo @prop:ogh-discrete, nên nó là nhóm abel. Nếu không, giả sử $a, b \in G$ không giao hoán. Sau khi đổi tên, $ba < ab$. Đặt $g = (ba)^{-1} ab$, như vậy $g > 1$. @lem:ogh-halves cho một $f > 1$ thỏa mãn $f^2 \le g$. Theo @eq:ogh-floor có các số nguyên $m, n$ thỏa mãn $f^m \le a < f^{m+1}$ và $f^n \le b < f^{n+1}$. Khi đó
$$ ab < f^{m+1} f^{n+1} = f^{m+n} f^2 \le b a f^2 , $$ {#eq:ogh-commute}
trong đó bất đẳng thức thứ nhất là ngặt vì $a < f^{m+1}$ và $b < f^{n+1}$, và bất đẳng thức cuối dùng $f^n f^m \le ba$. Nhân ở bên trái với $(ba)^{-1}$: $g < f^2$ (@fig:ogh-commute). Điều này mâu thuẫn với $f^2 \le g$. Vậy $G$ là nhóm abel.

*Bước 2.* Viết $\varphi$ thay cho $\varphi_e$. Vì $G$ là nhóm abel, $(gh)^n = g^n h^n$. Trong một nhóm sắp thứ tự bất kỳ, $a \le b$ cho $a^n \le b^n$ với $n \ge 1$, vì $a^k a \le b^k a \le b^k b$. Ta khẳng định điều sau.

(H) Nếu $e^k \le g^n$ với $n \ge 1$, thì $k/n$ nằm trong tập $L(g)$ của @eq:ogh-holder. Nếu $g^n \le e^k$ với $n \ge 1$, thì mỗi phần tử của $L(g)$ không vượt quá $k/n$.

Phần thứ nhất là định nghĩa. Với phần thứ hai, cho $e^m \le g^q$ với $q \ge 1$. Khi đó $e^{mn} \le g^{qn} \le e^{kq}$. Các lũy thừa của $e$ tăng ngặt, nên $mn \le kq$ và $m/q \le k/n$.

Với $n \ge 1$, @eq:ogh-floor cho chỉ có đúng một số nguyên $m_n(g)$ thỏa mãn
$$ e^{m_n(g)} \le g^n < e^{m_n(g) + 1} . $$ {#eq:ogh-mn}
Theo (H), tập $L(g)$ khác rỗng và bị chặn trên, nên cận trên đúng của nó tồn tại (@def:reals-complete-field). Lại theo (H),
$$ \frac{m_n(g)}{n} \le \varphi(g) \le \frac{m_n(g) + 1}{n} \qquad (n \ge 1) . $$ {#eq:ogh-bracket}
Nói riêng, $\varphi(g) = \lim_{n \to \infty} m_n(g)/n$, và $m_n(e) = n$ cho $\varphi(e) = 1$.

*Bước 3.* Cho $g, h \in G$, $n \ge 1$, $m = m_n(g)$ và $k = m_n(h)$. Nhân các bất đẳng thức @eq:ogh-mn cho $g$ và $h$:
$$ e^{m + k} \le g^n h^n = (gh)^n < e^{m + k + 2} . $$ {#eq:ogh-add}
Theo (H), $(m + k)/n \le \varphi(gh) \le (m + k + 2)/n$. Cùng với @eq:ogh-bracket cho $g$ và $h$, điều này cho $\lvert \varphi(gh) - \varphi(g) - \varphi(h) \rvert \le 2/n$. Điều này đúng với mỗi $n$, nên $\varphi(gh) = \varphi(g) + \varphi(h)$.

*Bước 4.* Nếu $g \le h$, thì $g^n \le h^n$ với mỗi $n$, nên $L(g) \subseteq L(h)$ và $\varphi(g) \le \varphi(h)$. Cho $g > 1$. Vì $G$ là nhóm Archimedes, có một $n$ thỏa mãn $e < g^n$, nên $1/n \in L(g)$ và $\varphi(g) \ge 1/n > 0$. Bây giờ cho $g < h$. Khi đó $g^{-1} h > 1$, nên $\varphi(h) - \varphi(g) = \varphi(g^{-1} h) > 0$. Vậy $\varphi$ tăng ngặt. Vì thứ tự của $G$ là toàn phần, $\varphi$ là đơn ánh, và $\varphi(g) \le \varphi(h)$ cho $g \le h$.
:::

::: figure fig:ogh-commute {fig=a14-ogh-commute width=0.8}
Bước 1 của chứng minh @thm:ogh-holder, vẽ trên một đường thẳng với $f$ làm đơn vị. Cả $ba$ và $ab$ đều nằm trong $[f^{m+n}, f^{m+n+2})$, nên $ab < f^{m+n+2} \le ba f^2$. Vì $ab = ba \, g$ và phép nhân với $ba$ ở bên trái bảo toàn thứ tự, $g < f^2$.
:::

Hölder chứng minh định lý này năm 1901 cho các hệ các đại lượng dương, không phải cho các nhóm. Mục 5 của ông chứng minh tính giao hoán của phép cộng [@holder1901, pp. 13-14]. Mục 10 của ông định nghĩa số đo bằng các lát cắt các phân số, và Mục 12 của ông chứng minh rằng số đo này có tính cộng tính [@holder1901, pp. 22 and 25]. Hai chú thích nói rằng các mục này chỉ cần các tiên đề I đến VI của ông và tiên đề Archimedes [@holder1901, pp. 14-15 and 22]. Bước 1 theo cách của Clay và Rolfsen; họ phát biểu định lý cho các nhóm [@clayrolfsen2015, Lemma 2.4; compare Lemma 2.5 and Theorem 2.6]. Bổ đề 2.5 của họ là một dạng ngặt của @lem:ogh-halves, và chứng minh @lem:ogh-halves ở đây là của chúng tôi.

::: proposition prop:ogh-holder-unique (Tính duy nhất sai khác một hệ số) {lean="none: Mathlib has OrderRingHom.subsingleton for ordered fields, and this book found no uniqueness statement for group embeddings at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm sắp thứ tự Archimedes, và cho $\varphi, \psi \colon G \to \mathbb{R}$ là các đồng cấu đơn ánh bảo toàn thứ tự. Khi đó có một $c > 0$ thỏa mãn $\psi = c \varphi$.
:::

::: proof
Nếu $G = \{1\}$, lấy $c = 1$. Nếu không, cố định $e > 1$. Khi đó $\varphi(e) \ge \varphi(1) = 0$, và $\varphi(e) \ne 0$ vì $\varphi$ là đơn ánh, nên $\varphi(e) > 0$. Cho $g \in G$ và $n \ge 1$. Áp dụng $\varphi$ cho @eq:ogh-mn: $m_n(g) \varphi(e) \le n \varphi(g) \le (m_n(g) + 1) \varphi(e)$. Vậy $\varphi(g)/\varphi(e)$ nằm giữa $m_n(g)/n$ và $(m_n(g) + 1)/n$ với mỗi $n$, và nó bằng $\lim m_n(g)/n$. Điều tương tự đúng với $\psi$. Vậy $\psi(g) = c \varphi(g)$ với $c = \psi(e)/\varphi(e) > 0$.
:::

Chứng minh này cũng cho thấy $\varphi = \varphi(e) \, \varphi_e$. Vậy mỗi phép nhúng là một bội của ánh xạ Hölder. Theo Bước 1, nhóm $\mathrm{Aff}$ của @ex:ogh-affine không phải là nhóm Archimedes. Thật vậy, $T_{1,1}^n = T_{1,n} < T_{2,0}$ với mọi $n$, vì $T_{1,n}^{-1} T_{2,0} = T_{2,-n}$ có hệ số góc $2$.

::: example ex:ogh-z2-orders (Các thứ tự Archimedes của ℤ²)
Cho $\le$ là một thứ tự toàn phần Archimedes của $\mathbb{Z}^2$ được phép cộng bảo toàn. @thm:ogh-holder cho một phép nhúng $\varphi$, và $\varphi(a, b) = as + bt$ với $s = \varphi(1, 0)$ và $t = \varphi(0, 1)$. Ở đây $s \ne 0$, và $\alpha = t/s$ là số vô tỉ. Thật vậy, $\alpha = p/q$ sẽ cho $\varphi(-p, q) = 0$ với $(-p, q) \ne (0, 0)$. Cho $\varepsilon$ là dấu của $s$. Khi đó $(a, b) > 0$ khi và chỉ khi $\varepsilon(a + b\alpha) > 0$.

Ngược lại, mỗi số vô tỉ $\alpha$ và mỗi dấu $\varepsilon$ cho một thứ tự như thế, kéo lùi từ $\mathbb{R}$ qua ánh xạ đơn ánh $(a, b) \mapsto \varepsilon(a + b\alpha)$. Theo @prop:ogh-holder-unique, thứ tự xác định $\varphi$ sai khác một hệ số dương, nên nó xác định $\alpha$ và $\varepsilon$. Vậy các thứ tự Archimedes của $\mathbb{Z}^2$ tương ứng với các cặp $(\alpha, \varepsilon)$, và có không đếm được các thứ tự như thế.
:::

::: example ex:ogh-sqrt2 (Nhóm ℤ + ℤ√2)
Cho $G = \mathbb{Z} + \mathbb{Z}\sqrt{2}$, một nhóm con của $\mathbb{R}$, với $e = 1$ và $g = \sqrt{2}$. Nhóm này là nhóm cộng, nên @eq:ogh-mn đòi hỏi số nguyên $m_n$ thỏa mãn $m_n \le n\sqrt{2} < m_n + 1$. Ta chỉ so sánh với các số nguyên: với $m \ge 0$, $m \le n\sqrt{2}$ khi và chỉ khi $m^2 \le 2n^2$. Với $n = 5$, ta được $49 \le 50 < 64$, nên $m_5 = 7$.

| $n$ | 1 | 2 | 5 | 12 | 29 | 50 |
| --- | --- | --- | --- | --- | --- | --- |
| $m_n$ | 1 | 2 | 7 | 16 | 41 | 70 |
| $m_n / n$ | 1 | 1 | 1.4 | 1.3333 | 1.41379 | 1.4 |

Theo @eq:ogh-bracket, $41/29 \le \varphi_1(\sqrt{2}) \le 42/29$. Phép bao hàm $G$ vào $\mathbb{R}$ là một phép nhúng có giá trị $1$ tại $e = 1$. Vậy theo @prop:ogh-holder-unique, $\varphi_1$ là phép bao hàm và $\varphi_1(\sqrt{2}) = \sqrt{2}$. @fig:ogh-holder cho thấy các phân số này.
:::

::: figure fig:ogh-holder {fig=a14-ogh-holder width=0.85}
Các phân số $m/n$ với $n \le 12$ và $1 \le m/n \le \sqrt{2}$, mỗi hàng cho một $n$. Phân số lớn nhất trong mỗi hàng là $m_n/n$. Tất cả chúng đều nằm dưới $\varphi_1(\sqrt{2}) = \sqrt{2}$, và phân số lớn nhất trong số đó là $7/5$.
:::

::: check chk:ogh-holder

1. Trong $(\mathbb{Z}, +)$ với $e = 3$, hãy tìm $\varphi_e(g)$ với mỗi số nguyên $g$.
2. Với $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển, $e = (1, 0)$ và $g = (0, 1)$, @eq:ogh-holder cho giá trị nào? Bước nào của chứng minh không đúng?
:::

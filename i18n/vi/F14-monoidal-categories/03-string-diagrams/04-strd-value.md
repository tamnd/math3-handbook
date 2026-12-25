---
title: Giá trị của một biểu đồ
source: content/F14-monoidal-categories/03-string-diagrams/04-strd-value.md
source_hash: "0f270ed9"
translator: agent
reviewed_by: ""
---

Trong phạm trù các không gian vectơ, tích không ngặt. Vậy giá trị của hình trong @fig:strd-value là gì, khi $g \colon () \to b$ đứng ở trên $f \colon a \, b \to c$, và một sợi $c$ chạy ở bên phải? Bước đầu tiên phải tạo ra một vật đơn vị trong $A \otimes C$, và có hai cách.

::: figure fig:strd-value {fig=f14-strd-value width=0.95}
Một hình và hai cách chọn dấu ngoặc. Bên trái: một hộp $g$ không có sợi nào ở trên, hộp $f$, và một sợi $c$. Bên phải: hai hợp thành cho hình này. Đường đi bên trái đặt vật đơn vị cạnh $A$, và đường đi bên phải đặt nó cạnh $C$. Các mũi tên không có $X_f$ hay $X_g$ là các đẳng cấu hình thức, nên hai đường đi cho cùng một cấu xạ.
:::

Cho $\mathcal{C}$ là một phạm trù monoidal. Trong mục này, $r(p)$ là dạng chuẩn của một từ $p$, với mọi dấu ngoặc ở bên phải (@def:mlch-word). Với các vật $X_a$ và một từ có dấu ngoặc $v$, vật $v(X)$ là tích của các $X_a$ với các dấu ngoặc và các vật đơn vị của $v$. Bây giờ, một phép gán $X$ của $\Sigma$ trong $\mathcal{C}$ có một vật $X_a$ cho mỗi chữ và một cấu xạ $X_f \colon r(s(f))(X) \to r(t(f))(X)$ cho mỗi hộp $f$. Với $f \colon a \, b \to c$, đó là $X_a \otimes X_b \to X_c$, và với $g \colon () \to b$, đó là $I \to X_b$.

Một *dạng có dấu ngoặc* của một tầng $(u, f, v)$ là một từ có dấu ngoặc $z$ gồm các chữ của $S$ và một chữ mới $\bullet$, có dãy chữ là $u \bullet v$. Với một từ có dấu ngoặc $y$, cho $z[y]$ là $z$ với $y$ ở chỗ của $\bullet$. *Bước* của dạng này là cấu xạ $z[X_f] \colon z[r(s(f))](X) \to z[r(t(f))](X)$, bằng $X_f$ ở chỗ của $\bullet$ và bằng cấu xạ đồng nhất ở mọi chỗ khác. Với $z = (a \otimes \bullet) \otimes c$, bước này là $(1 \otimes X_f) \otimes 1$.

::: definition def:strd-bracketed (Hợp thành có dấu ngoặc)
Cho $d \colon p \to q$ là một biểu đồ với các tầng $l_1, \dots, l_n$, và cho $v$ và $w$ là các từ có dấu ngoặc với các dãy chữ $p$ và $q$. Một *hợp thành có dấu ngoặc* của $d$ từ $v$ tới $w$ là một cấu xạ $v(X) \to w(X)$ có dạng
$$ c_n \circ z_n[X_{f_n}] \circ c_{n-1} \circ \dots \circ c_1 \circ z_1[X_{f_1}] \circ c_0 , $$
trong đó $z_i$ là một dạng có dấu ngoặc của tầng $l_i$ và mỗi $c_i$ là một đẳng cấu hình thức giữa các từ đứng trước và sau nó. Với $n = 0$, nó là một đẳng cấu hình thức $c_0$.
:::

Các hợp thành như thế tồn tại: lấy các dạng $z_i$ bất kỳ, và các đẳng cấu hình thức $c_i$ từ @thm:mlch-coherence.

::: theorem thm:strd-value (Một biểu đồ có một giá trị)
Cho $X$ là một phép gán của $\Sigma$ trong một phạm trù monoidal $\mathcal{C}$. Cho $d \colon p \to q$ là một biểu đồ, và cho $v$ và $w$ là các từ có dấu ngoặc với $\bar v = p$ và $\bar w = q$.

1. Mọi hợp thành có dấu ngoặc của $d$ từ $v$ tới $w$ đều bằng nhau. Ta gọi cấu xạ này là *giá trị* $d_{v, w}(X) \colon v(X) \to w(X)$.
2. Nếu $d \sim d'$, thì $d_{v, w}(X) = d'_{v, w}(X)$.
3. Với $e \colon q \to q'$ và $h \colon x \to y$, và các từ có dấu ngoặc $w'$, $v_1$, $w_1$ cho $q'$, $x$ và $y$,
$$ (e \circ d)_{v, w'}(X) = e_{w, w'}(X) \circ d_{v, w}(X) , \qquad (d \otimes h)_{v \otimes v_1, \, w \otimes w_1}(X) = d_{v, w}(X) \otimes h_{v_1, w_1}(X) . $$
:::

::: proof
Ta dựng một phạm trù monoidal ngặt từ các vật $X_a$. @thm:strd-free cho $d$ một giá trị ở đó, và ta so sánh mỗi hợp thành có dấu ngoặc với giá trị này.

*Một phạm trù ngặt.* Cho $\mathcal{C}_X$ có các từ $p \in S^*$ làm vật. Một cấu xạ $p \to q$ trong $\mathcal{C}_X$ là một cấu xạ $r(p)(X) \to r(q)(X)$ của $\mathcal{C}$, và phép hợp thành là phép hợp thành của $\mathcal{C}$. Cho $c_{p, q} \colon r(p) \otimes r(q) \to r(p \, q)$ là đẳng cấu hình thức, duy nhất theo @thm:mlch-coherence. Ta dùng cùng ký hiệu này cho giá trị của nó trong $\mathcal{C}$. Đặt $p \otimes q = p \, q$, và với $h \colon p \to p'$ và $k \colon q \to q'$ trong $\mathcal{C}_X$
$$ h \mathbin{\underline{\otimes}} k = c_{p', q'} \circ (h \otimes k) \circ c_{p, q}^{-1} . $$
Đây là một hàm tử theo luật hoán đổi của $\mathcal{C}$, vì $c_{p', q'}^{-1} \circ c_{p', q'} = 1$ ở giữa một hợp thành. Nó kết hợp ngặt: với cấu xạ thứ ba $l$, hai tích là $(h \otimes k) \otimes l$ và $h \otimes (k \otimes l)$, mỗi tích nằm giữa hai đẳng cấu hình thức. Theo tính tự nhiên của $\alpha$, hai cấu xạ này chỉ khác nhau các phép kết hợp, và các đẳng cấu hình thức giữa cùng hai từ thì bằng nhau theo @thm:mlch-coherence. Cũng như vậy, $h \mathbin{\underline{\otimes}} 1_{()} = h$ suy ra từ tính tự nhiên của $\rho$, vì $c_{p, ()} = \rho$, và $1_{()} \mathbin{\underline{\otimes}} h = h$ từ tính tự nhiên của $\lambda$. Vậy $\mathcal{C}_X$ là một phạm trù monoidal ngặt.

*Giá trị ngặt.* Các chữ $a$, xem như các vật của $\mathcal{C}_X$, và các cấu xạ $X_f \colon s(f) \to t(f)$ của $\mathcal{C}_X$ là một phép gán của $\Sigma$ trong $\mathcal{C}_X$. Theo @thm:strd-free, có một hàm tử monoidal ngặt $D \colon \mathcal{D}(\Sigma) \to \mathcal{C}_X$ với $D(p) = p$ và $D(f) = X_f$. Cấu xạ $D(d) \colon r(p)(X) \to r(q)(X)$ chỉ phụ thuộc vào lớp của $d$. Với một tầng, $D(u, f, v) = 1_u \mathbin{\underline{\otimes}} X_f \mathbin{\underline{\otimes}} 1_v$. Theo định nghĩa, đó là $1 \otimes (X_f \otimes 1)$ trên từ $r(u) \otimes (\bullet \otimes r(v))$, nằm giữa hai đẳng cấu hình thức.

*So sánh cho một tầng.* Cho $z$ là một dạng có dấu ngoặc của $(u, f, v)$. Các từ $z$ và $r(u) \otimes (\bullet \otimes r(v))$ trên các chữ $S \cup \{\bullet\}$ có cùng dãy chữ $u \bullet v$. Vậy có một đẳng cấu hình thức giữa chúng, và nó tự nhiên theo vật ở chỗ của $\bullet$ (@cor:mlch-diagrams). Tính tự nhiên tại cấu xạ $X_f$ nói rằng $z[X_f]$ là $1 \otimes (X_f \otimes 1)$ nằm giữa hai đẳng cấu hình thức. Nếu ta đặt từ $r(s(f))$ hoặc $r(t(f))$ vào chỗ của $\bullet$, một đẳng cấu hình thức vẫn là hình thức. Vậy $z[X_f] = k' \circ D(u, f, v) \circ k$ với các đẳng cấu hình thức $k$ và $k'$.

*Kết luận.* Thay điều này vào hợp thành của @def:strd-bracketed cho mỗi tầng. Giữa hai cấu xạ kề nhau $D(l_i)$ và $D(l_{i+1})$ có một hợp thành các đẳng cấu hình thức từ $r(p_i)$ tới $r(p_i)$, trong đó $p_i$ là từ nằm giữa hai tầng. Theo @thm:mlch-coherence, nó là cấu xạ đồng nhất. Còn lại là
$$ c' \circ D(l_n) \circ \dots \circ D(l_1) \circ c = c' \circ D(d) \circ c , $$ {#eq:strd-value-formula}
với các đẳng cấu hình thức $c \colon v \to r(p)$ và $c' \colon r(q) \to w$. Chúng cũng là duy nhất. Vậy vế phải của @eq:strd-value-formula chỉ phụ thuộc vào $v$, $w$ và lớp của $d$. Điều này chứng minh các phần 1 và 2.

Với phần 3, một hợp thành có dấu ngoặc của $d$ từ $v$ tới $w$, rồi tới một hợp thành có dấu ngoặc của $e$ từ $w$ tới $w'$, là một hợp thành có dấu ngoặc của $e \circ d$. Cấu xạ $d_{v, w}(X) \otimes h_{v_1, w_1}(X)$ là $(1 \otimes h_{v_1, w_1}(X)) \circ (d_{v, w}(X) \otimes 1)$. Nếu ta viết đầy đủ cả hai nhân tử, mỗi bước có thêm một nhân tử $v_1$ ở bên phải hoặc $w$ ở bên trái. Vậy đây là một hợp thành có dấu ngoặc của $d \otimes h$.
:::

Các vật đơn vị đi vào qua các từ. Nếu một hộp có nguồn rỗng, thì $r(s(f)) = I$, và một đẳng cấu hình thức có $\lambda^{-1}$ hoặc $\rho^{-1}$ tạo ra vật đơn vị này.

::: example ex:strd-three-values (Một hình trong ba phạm trù)
Cho $f \colon a \to ()$ đứng ở trên $g \colon () \to b$, như trong @ex:strd-cup. Giá trị là $X_g \circ X_f \colon X_a \to I \to X_b$.

1. Trong $(\mathsf{Vect}_K, \otimes, K)$, hộp $f$ là một dạng tuyến tính và $g$ là một vectơ $y = X_g(1)$. Giá trị là $x \mapsto X_f(x) \, y$, một ánh xạ tuyến tính có hạng nhiều nhất là 1.
2. Trong $(\mathsf{Set}, \times, 1)$ có đúng một ánh xạ $X_a \to 1$, và $g$ là một phần tử $y$ của $X_b$. Giá trị là ánh xạ hằng $y$.
3. Trong $\mathsf{Set}$ với hợp rời, vật đơn vị là $\emptyset$ (@ex:mnct-union). Một ánh xạ $X_a \to \emptyset$ chỉ tồn tại khi $X_a = \emptyset$, và khi đó giá trị là ánh xạ rỗng.
:::

## Tính đúng đắn và tính đầy đủ

Hai biểu đồ là *song song* nếu chúng có cùng nguồn và cùng đích.

::: corollary cor:strd-sound (Các đẳng thức giữa các hình là đúng)
Cho $X$ là một phép gán của $\Sigma$ trong một phạm trù monoidal $\mathcal{C}$. Cho $R$ là một tập hợp các cặp biểu đồ song song $(d_i, e_i)$ có cùng giá trị theo $X$. Giả sử ta đi từ một biểu đồ $d$ tới một biểu đồ $d'$ bằng hữu hạn bước, và mỗi bước là một bước hoán đổi hoặc thay các tầng kề nhau $x \cdot d_i \cdot y$ bằng $x \cdot e_i \cdot y$ hay ngược lại. Khi đó $d_{v, w}(X) = d'_{v, w}(X)$ với mọi từ có dấu ngoặc $v$ và $w$ của nguồn và của đích.
:::

::: proof
Theo @eq:strd-value-formula, chỉ cần chứng minh $D(d) = D(d')$ cho hàm tử ngặt $D$ trong chứng minh của @thm:strd-value. Một bước hoán đổi không làm thay đổi $D(d)$. Theo giả thiết, $D(d_i) = D(e_i)$, nên $D(x \cdot d_i \cdot y) = 1_x \mathbin{\underline{\otimes}} D(d_i) \mathbin{\underline{\otimes}} 1_y = D(x \cdot e_i \cdot y)$. Các tầng ở trên và ở dưới cho cùng những nhân tử ở hai vế.
:::

::: corollary cor:strd-complete (Bước hoán đổi tìm được mọi đẳng thức tổng quát)
Cho $d$ và $e$ là các biểu đồ song song trên $\Sigma$. Nếu chúng có cùng giá trị cho mỗi phép gán của $\Sigma$ trong mỗi phạm trù monoidal ngặt, thì $d \sim e$.
:::

::: proof
Phạm trù $\mathcal{D}(\Sigma)$ là ngặt theo @thm:strd-free. Trong nó, lấy phép gán $X_a = a$ và $X_f = f$. Hàm tử đồng nhất của $\mathcal{D}(\Sigma)$ là monoidal ngặt và gửi $a$ tới $X_a$ và $f$ tới $X_f$. Theo tính duy nhất trong @thm:strd-free, nó cho các giá trị, nên giá trị của $d$ là lớp của $d$. Giá trị bằng nhau nghĩa là lớp bằng nhau, tức là $d \sim e$.
:::

Ở đây, chỉ một phạm trù có thể là chưa đủ. Trong $\mathsf{Set}$ với $\times$, hai hộp $a \to ()$ bất kỳ có cùng giá trị, nhưng hai hộp khác nhau thì không tương đương.

::: check chk:strd-value
1. Viết một hợp thành có dấu ngoặc cho hình có $i \colon () \to a$ ở bên phải một sợi $a$, rồi tới $m \colon a \, a \to a$. Nó chứa ánh xạ đơn vị nào?
2. Cho $f \colon a \to a$. Có phép gán nào mà $f \circ f$ và $f$ có cùng giá trị không? Từ đó có suy ra $f \circ f \sim f$ không?
3. Vì sao @cor:strd-complete chỉ cần các phạm trù monoidal ngặt trong giả thiết của nó?
:::

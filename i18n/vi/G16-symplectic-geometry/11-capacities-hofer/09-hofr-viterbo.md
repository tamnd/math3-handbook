---
title: "Dung lượng và thể tích"
source: content/G16-symplectic-geometry/11-capacities-hofer/09-hofr-viterbo.md
source_hash: "9c6cfbca"
translator: agent
reviewed_by: ""
---

Cận theo thể tích $w_G(A)^n \le n!\operatorname{vol}(A)$ đúng với mọi tập mở $A \subseteq \mathbb{R}^{2n}$, vì một hình cầu có dung lượng $\pi r^2$ có thể tích $(\pi r^2)^n/n!$. Viterbo đã hỏi liệu mọi dung lượng có tuân theo cận này trên các tập lồi hay không. Mục này giải thích câu hỏi đó, một phản ví dụ năm 2024, và mối liên hệ với một bài toán của hình học lồi.

## Giả thuyết của Viterbo

Một *miền lồi* là một tập lồi bị chặn trong $\mathbb{R}^{2n}$ có phần trong khác rỗng. Với một miền lồi $K$ có biên trơn, dung lượng Hofer-Zehnder là tác dụng nhỏ nhất của một đường đặc trưng đóng trên $\partial K$, theo một định lý trong cuốn sách của Hofer và Zehnder [@hoferzehnder1994]. Tác dụng là diện tích symplectic mà đường cong bao quanh. Một số dung lượng khác bằng nó trên các miền lồi. Giá trị chung là *dung lượng Ekeland-Hofer-Zehnder* $c_{EHZ}(K)$, và nó mở rộng được ra mọi miền lồi [@haimkislevostrover2026]. Với ellipsoid $E(a)$ nó là $a_j$ nhỏ nhất, theo @cor:hofr-ellipsoid-width.

Năm 2000 Viterbo nêu giả thuyết [@viterbo2000] rằng với mỗi dung lượng $c$ và mỗi miền lồi $K \subseteq \mathbb{R}^{2n}$,
$$ c(K)^n \le n!\operatorname{vol}(K) . $$ {#eq:hofr-viterbo}
Đẳng thức xảy ra với các hình cầu. Vậy giả thuyết nói rằng trong các miền lồi có thể tích cố định, hình cầu có dung lượng lớn nhất. Với $c = w_G$ nó là cận theo thể tích. Với $n = 1$ dung lượng Hofer-Zehnder của phần trong của một miền lồi là diện tích của miền, theo định lý của Siburg được dẫn trong @sec:hofr-hofer-zehnder.

Giả thuyết đã được chứng minh ở gần hình cầu: trong một lân cận $C^3$, và sau đó trong một lân cận $C^2$. Nó cũng đã được chứng minh cho một số lớp miền đặc biệt. Haim-Kislev và Ostrover liệt kê các kết quả này cùng với tài liệu tham khảo [@haimkislevostrover2026].

## Hai ngũ giác

Cho $K \subset \mathbb{R}^2_q$ là ngũ giác đều với các đỉnh $v_k = (\cos\frac{2\pi k}{5}, \sin\frac{2\pi k}{5})$, và cho $T \subset \mathbb{R}^2_p$ là $K$ quay đi $90^\circ$ theo chiều kim đồng hồ, với các đỉnh $w_k = (\cos(-\frac{\pi}{2} + \frac{2\pi k}{5}), \sin(-\frac{\pi}{2} + \frac{2\pi k}{5}))$. Tích $K \times T$ là một miền lồi trong $\mathbb{R}^4$.

Với một tích như vậy, $c_{EHZ}(K \times T)$ là độ dài nhỏ nhất của một đường gấp khúc đóng mà không phép tịnh tiến nào đưa được vào phần trong của $K$ [@haimkislevostrover2026]. Ở đây một bước $u$ có độ dài $h_T(u) = \max_{y \in T} \langle u, y \rangle$. Đường gấp khúc với các đỉnh $x_1, \dots, x_m$ có độ dài $\sum_i h_T(x_{i+1} - x_i)$, với $x_{m+1} = x_1$. Độ dài nhỏ nhất đạt được tại một đường bi-a đóng trong $K$, với luật phản xạ ứng với $h_T$.

::: theorem thm:hofr-pentagon (Haim-Kislev và Ostrover) {lean="none: rests on the billiard formula for the capacity"}
Một đường đi tới rồi quay về dọc theo một đường chéo là một đường bi-a đóng ngắn nhất trong $K$, và
$$ c_{EHZ}(K \times T) = 2\cos\tfrac{\pi}{10}\bigl( 1 + \cos\tfrac{\pi}{5} \bigr) = 3.44095\ldots . $$ {#eq:hofr-pentagon}
:::

Ta kiểm tra độ dài của đường đi dọc theo đường chéo và thể tích. Đường chéo $d = v_2 - v_0$ là một dây cung chắn góc $\frac{4\pi}{5}$. Vậy $|d| = 2\sin\frac{2\pi}{5} = 2\cos\frac{\pi}{10}$, và $d$ chỉ theo hướng của góc $\frac{9\pi}{10}$. Các đỉnh của $T$ nằm tại các góc $-\frac{\pi}{2} + \frac{2\pi k}{5}$. Các đỉnh gần $\frac{9\pi}{10}$ nhất cách nó $\frac{\pi}{5}$, nên $h_T(d) = |d|\cos\frac{\pi}{5}$. Đỉnh $w_1$ nằm tại góc $-\frac{\pi}{10}$, là hướng của $-d$, nên $h_T(-d) = |d|$. Tổng là @eq:hofr-pentagon.

Ngũ giác gồm năm tam giác có góc $\frac{2\pi}{5}$ ở tâm, nên diện tích của nó là $A = \frac52\sin\frac{2\pi}{5}$. Thể tích của tích là $A^2$. Với $\cos\frac{\pi}{5} = \frac14(1 + \sqrt5)$ và $\sin\frac{2\pi}{5} = \cos\frac{\pi}{10}$,
$$ \frac{c_{EHZ}(K \times T)^2}{2!\operatorname{vol}(K \times T)} = \frac{4\cos^2\frac{\pi}{10}\,(1 + \cos\frac{\pi}{5})^2}{\frac{25}{2}\cos^2\frac{\pi}{10}} = \frac{8}{25}\Bigl( \frac{5 + \sqrt5}{4} \Bigr)^2 = \frac{3 + \sqrt5}{5} . $$ {#eq:hofr-systole}
Số này là $1.0472 > 1$. Vậy @eq:hofr-viterbo sai với $c_{EHZ}$ và $n = 2$. Một cách dựng kết hợp $K \times T$ với một hình cầu cho các phản ví dụ với mỗi $n \ge 2$ [@haimkislevostrover2026]. Phép thử của gói `capacities` kiểm tra các số $3.440955$, $2.377641$ và $1.047214$.

@fig:hofr-pentagons cho thấy đường đi và hàm tựa.

::: figure fig:hofr-pentagons {fig=g16-hofr-pentagons width=0.95}
(a) Ngũ giác $K$ với đường chéo từ $v_0$ đến $v_2$; một đường bi-a đóng chạy dọc theo đường chéo này theo cả hai chiều. (b) Ngũ giác $T$ đã quay, với các mũi tên chỉ các hướng $d$ và $-d$. Các giá trị $h_T(d)$ và $h_T(-d)$ đạt được trên cạnh từ $w_3$ đến $w_4$ và tại đỉnh $w_1$, cả hai được đánh dấu.
:::

Ví dụ này cũng cho thấy hai dung lượng có thể khác nhau trên một miền lồi. Cận theo thể tích cho $w_G(K \times T) \le \sqrt2 A = 3.36249$, nhỏ hơn $c_{EHZ}(K \times T)$.

## Giả thuyết Mahler

Với một vật thể lồi $K \subset \mathbb{R}^n$ đối xứng qua $0$, vật đối cực là $K^\circ = \{ y : \langle x, y \rangle \le 1 \text{ với mọi } x \in K \}$. Giả thuyết Mahler cho các vật thể đối xứng nói rằng $\operatorname{vol}(K)\operatorname{vol}(K^\circ) \ge 4^n/n!$, với đẳng thức cho hình lập phương. Artstein-Avidan, Karasev và Ostrover chứng minh rằng nó tương đương với @eq:hofr-viterbo cho $c_{EHZ}$ trên các tích $K \times K^\circ \subset \mathbb{R}^n_q \times \mathbb{R}^n_p$ [@artsteinkarasevostrover2014]. Với $n = 3$ nó đã được chứng minh, như Haim-Kislev và Ostrover nhắc lại [@haimkislevostrover2026]. Ngũ giác không đối xứng qua tâm của nó, nên nó không nói gì về trường hợp này.

Ngày 22 tháng 9 năm 2026 OpenAI đăng một bản thảo tuyên bố rằng $w_G(\operatorname{int} K \times \operatorname{int} K^\circ) = 4$ với mỗi $K$ như vậy có $n \ge 2$ [@openai2026cd]. Nhờ cận theo thể tích, tuyên bố này nếu đúng sẽ chứng minh được giả thuyết Mahler cho các vật thể đối xứng. Một bản thảo của Tang và Zhang ngày 11 tháng 12 năm 2026 kết hợp tuyên bố này với một cận đã biết cho $c_Z$. Nó kết luận rằng mọi dung lượng bằng nhau trên các tích Lagrange của các vật thể lồi đối xứng qua $0$ [@tangzhang2026]. Khi chương này được viết, cả hai bản thảo đều chưa được bình duyệt, và không kết quả nào của cuốn sách này dựa trên chúng.

Vào tháng 12 năm 2026 còn lại hai câu hỏi. @eq:hofr-viterbo có đúng với các miền lồi đối xứng qua $0$ không? Và một dung lượng của một miền lồi có thể tích $1$ trong $\mathbb{R}^{2n}$ có thể lớn đến đâu? Giá trị lớn nhất đã biết của thương $c(K)^n/(n!\operatorname{vol} K)$ là $((3 + \sqrt5)/5)^{\lfloor n/2 \rfloor}$, từ một cách dựng với các bản sao của $K \times T$ [@haimkislevostrover2026].

::: check chk:hofr-viterbo
1. Kiểm tra @eq:hofr-viterbo, với đẳng thức, cho $c = w_G$ và $K = \overline{B^{2n}(r)}$.
2. Tính $c_{EHZ}$ và thương của @eq:hofr-systole cho đa đĩa đóng $\overline{P(1, 1)}$, dùng @prop:hofr-ellipsoid. Nó có tuân theo giả thuyết không?
3. Tìm $h_T(u)$ với $u = (1, 0)$.
:::

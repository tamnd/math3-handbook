---
title: "Tập khả trường"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/02-rcfb-definition.md
source_hash: "09d4cf5b"
translator: agent
reviewed_by: ""
---

Trong cả chương, $m$ và $n$ là các số nguyên với $1 \le m \le n$. Một tập là đo được nếu nó là $\mathcal{H}^m$-đo được.

::: definition def:rcfb-rectifiable (Tập khả trường)
Một tập đo được $E \subset \mathbb{R}^n$ là một tập $m$-khả trường, gọi gọn là **tập khả trường**, nếu có một số đếm được các ánh xạ Lipschitz $f_i \colon \mathbb{R}^m \to \mathbb{R}^n$ với
$$ \mathcal{H}^m \Big( E \setminus \bigcup_i f_i(\mathbb{R}^m) \Big) = 0 . $$ {#eq:rcfb-rectifiable}
:::

Từ “khả trường” không chỉ nói về độ dài. Một số sách nói “$m$-khả trường đếm được”. Với $m = 0$, cùng lời văn đó sẽ cho các tập đếm được, và ta bỏ qua trường hợp này. Theo @thm:lipf-kirszbraun, chỉ cần mỗi $f_i$ xác định trên một tập con của $\mathbb{R}^m$.

Định nghĩa cho phép hai điều mà từ “mặt” không gợi ra. Mọi tập $E$ với $\mathcal{H}^m(E) = 0$ là $m$-khả trường. Và $E$ có thể có độ đo vô hạn: toàn bộ $\mathbb{R}^m$ là $m$-khả trường. Nhưng $f_i$ biến hình cầu $B(0, k)$ thành một tập có độ đo không quá $\operatorname{Lip}(f_i)^m \omega_m k^m$. Vậy một tập khả trường là hợp của một số đếm được các tập có độ đo hữu hạn: độ đo của nó là *σ-hữu hạn*.

::: pitfall pit:rcfb-null (Một tập có độ đo không có thể rất phức tạp)
Với một tập có độ đo không, khả trường không có ý nghĩa gì. Một tập Cantor trong mặt phẳng có số chiều $\frac12$ là $1$-khả trường, vì độ dài của nó là $0$. Trong một phát biểu về các tập khả trường, hãy luôn đọc thêm “sai khác một tập có độ đo $\mathcal{H}^m$ bằng không”.
:::

::: example ex:rcfb-dense (Một tập trù mật có độ dài hữu hạn)
Cho $q_1, q_2, \dots$ là các điểm của $\mathbb{Q}^2$, và cho $S_j$ là một đoạn thẳng có độ dài $2^{-j}$ với tâm $q_j$, theo một hướng bất kỳ. Tập $E = \bigcup_j S_j$ là $1$-khả trường, và $\mathcal{H}^1(E) \le \sum_j 2^{-j} = 1$. Nó trù mật trong mặt phẳng, như @fig:rcfb-dense gợi ra. Bao đóng của $E$ có diện tích vô hạn, nên bao đóng không nói gì về $E$. Tuy vậy, ta sẽ thấy rằng $E$ có tiếp tuyến tại hầu hết mọi điểm của nó, vì các đoạn thẳng khác ở gần một điểm như vậy có tổng độ dài nhỏ.
:::

::: figure fig:rcfb-dense {fig=n20-rcfb-dense width=0.9}
(a) Đây là $60$ đoạn thẳng đầu tiên của một tập như trong @ex:rcfb-dense, bên trong một hình vuông. Ở đây các độ dài giảm chậm hơn $2^{-j}$, để bạn thấy được nhiều đoạn thẳng hơn. (b) Hình vuông nhỏ của (a), được phóng to. Phần lớn độ dài trong đó thuộc về một đoạn thẳng.
:::

## Các mảnh compact

Hai sự kiện từ lý thuyết độ đo được dùng thường xuyên. Cho $E$ đo được với $\mathcal{H}^m(E) < \infty$. Khi đó độ đo $\mathcal{H}^m \llcorner E$ là một độ đo Radon (@sec:hcov-densities), và nó chính quy trong (@prop:rmk-inner-finite). Vậy $E$ chứa các tập compact rời nhau $K_1, K_2, \dots$ với $\mathcal{H}^m(E \setminus \bigcup_i K_i) = 0$. Với độ đo σ-hữu hạn, ta áp dụng điều này cho một số đếm được các mảnh. Nói riêng, một tập đo được có độ đo σ-hữu hạn là một tập Borel, sai khác một tập có độ đo không.

Cho $M \subset \mathbb{R}^n$. Giả sử mỗi $x \in M$ có một lân cận mở $W$ sao cho $M \cap W$ là đồ thị của một hàm $\varphi \colon U \to T^\perp$ lớp $C^1$. Ở đây $T \in \mathbf{G}(n, m)$, và $U \subset T$ là mở. Khi đó $M$ là một *đa tạp con lớp $C^1$* có số chiều $m$. *Không gian tiếp xúc* $T_xM$ là đồ thị của $D\varphi$ tại điểm nằm dưới $x$. Ta có thể lấy $T = T_xM$ rồi lấy một $U$ nhỏ hơn, trên đó $|D\varphi| \le \varepsilon$ với một $\varepsilon > 0$ cho trước.

::: theorem thm:rcfb-c1 (Tập khả trường và các mặt lớp $C^1$)
Một tập đo được $E \subset \mathbb{R}^n$ là $m$-khả trường khi và chỉ khi có một số đếm được các đa tạp con $M_i$ lớp $C^1$ có số chiều $m$ với $\mathcal{H}^m(E \setminus \bigcup_i M_i) = 0$.
:::

::: proof
Trước hết giả sử có các $M_i$ như vậy. Các hình cầu có tâm và bán kính hữu tỉ là một cơ sở đếm được của các tập mở. Vậy mỗi $M_i$ là hợp của một số đếm được các đồ thị của các hàm $\varphi \colon U \to T^\perp$ với $|D\varphi| \le 1$ trên một hình cầu $U$. Ánh xạ $u \mapsto u + \varphi(u)$ là Lipschitz trên $U$, và nó mở rộng được lên $T \cong \mathbb{R}^m$ theo @thm:lipf-kirszbraun. Vậy $E$ là khả trường.

Với chiều ngược lại, chỉ cần phủ $f(\mathbb{R}^m)$, sai khác một tập có độ đo không, với một ánh xạ Lipschitz $f$. Theo @thm:lipf-lusin có các ánh xạ $g_j$ lớp $C^1$ với $|\{f \ne g_j\}| < \frac1j$. Tập $Z = \bigcap_j \{f \ne g_j\}$ có độ đo không, nên $\mathcal{H}^m(f(Z)) = 0$, và ta có
$$ f(\mathbb{R}^m) \subset f(Z) \cup \bigcup_j g_j(\mathbb{R}^m) . $$
Cho $g$ là một trong các $g_j$. Trên một hình cầu, $g$ là Lipschitz, nên @sec:arco-area áp dụng được ở đó. Theo công thức diện tích (@thm:arco-area), các điểm mà tại đó $Dg$ không đơn ánh có ảnh với độ đo không quá $\int 0 \, dx = 0$.

Cho $Dg(u)$ là đơn ánh, cho $T$ là ảnh của nó, và cho $P$ là phép chiếu trực giao lên $T$. Ánh xạ $P \circ g$ có đạo hàm khả nghịch tại $u$. Theo định lý hàm ngược (@thm:bder-inverse-function), nó biến một lân cận mở $U$ của $u$ thành một tập mở của $T$, với ánh xạ ngược $\psi$ lớp $C^1$. Vậy $g(U)$ là đồ thị của $(I - P) \circ g \circ \psi$, một đa tạp con. Một số đếm được các $U$ như vậy phủ mọi điểm $u$ này.
:::

Bổ đề tiếp theo có dạng mà phần lớn các chứng minh cần: các mảnh compact của những đồ thị có hằng số nhỏ.

::: lemma lem:rcfb-pieces (Các mảnh gần như phẳng)
Cho $E \subset \mathbb{R}^n$ là $m$-khả trường và $\varepsilon > 0$. Có các tập compact rời nhau $K_1, K_2, \dots \subset E$ với $\mathcal{H}^m(E \setminus \bigcup_i K_i) = 0$ sao cho điều sau đúng với mỗi $i$. Tập $K_i$ nằm trong đồ thị $G_i$ của một hàm $\varphi_i \colon U_i \to T_i^\perp$ lớp $C^1$ có hằng số Lipschitz $\varepsilon$, trên một hình cầu mở $U_i$ của một không gian $T_i \in \mathbf{G}(n, m)$ nào đó.
:::

::: proof
Phủ mỗi $M_i$ của @thm:rcfb-c1 bằng một số đếm được các đồ thị như trên, với $|D\varphi| \le \varepsilon$ trên một hình cầu. Điều này cho các đồ thị $G_1, G_2, \dots$ có độ đo hữu hạn. Các tập $E_i = E \cap G_i \setminus (G_1 \cup \dots \cup G_{i-1})$ đo được và rời nhau, và chúng phủ hầu hết $E$. Trong mỗi $E_i$, chọn các tập compact rời nhau lấp đầy nó, sai khác một tập có độ đo không, rồi đánh số tất cả thành một dãy.
:::

Với ánh xạ đồ thị $g_i(u) = u + \varphi_i(u)$ và với $T_i \cong \mathbb{R}^m$, ta có
$$ |u - v| \le |g_i(u) - g_i(v)| \le \sqrt{1 + \varepsilon^2} \, |u - v| . $$ {#eq:rcfb-graph-map}
Vậy, sai khác một tập có độ đo không, một tập khả trường gồm các mảnh compact, và mỗi mảnh là một tập con compact của $\mathbb{R}^m$ với các khoảng cách gần như không đổi.

::: check chk:rcfb-definition
1. Tập $\mathbb{Q}^2$ có phải là một tập con $1$-khả trường của mặt phẳng không? Bản thân mặt phẳng có $1$-khả trường không?
2. Những tập đo được nào của $\mathbb{R}^n$ là $n$-khả trường?
3. Chứng minh của @thm:rcfb-c1 dùng ở đâu việc $f$ là Lipschitz, chứ không chỉ liên tục?
:::

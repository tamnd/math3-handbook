---
title: "Forcing và phân cấp các bản số lớn"
source: content/F9-forcing/10-measurable-cardinals/08-msbl-hierarchy.md
source_hash: "69326d9a"
translator: agent
reviewed_by: ""
---

Một bản số đo được quyết định $\mathbf{V} = \mathbf{L}$ có đúng hay không. Nó có quyết định cả CH không? Năm 1947, Kurt Gödel hy vọng rằng các tiên đề mới thuộc loại này có thể làm được điều đó [@godel1947]. Đối với các bản số đo được, câu trả lời đến không lâu sau công trình của Cohen, từ Azriel Lévy và Robert Solovay [@levysolovay1967], và câu trả lời là “không”. Lý do là CH là một phát biểu về các tập nhỏ, và ta có thể thay đổi nó bằng một poset nhỏ.

## Forcing nhỏ giữ các bản số lớn

::: theorem thm:msbl-levy-solovay (Lévy và Solovay)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC. Cho $\kappa$ là một bản số đo được trong $M$, và cho $\mathbb{P} \in M$ là một poset với $|\mathbb{P}| < \kappa$ trong $M$. Cho $G$ là generic trên $\mathbb{P}$ đối với $M$. Khi đó $\kappa$ là một bản số đo được trong $M[G]$.
:::

::: proof
Đây là chứng minh khó nhất của mục này. Khi đọc lần đầu, bạn có thể bỏ qua nó.

Cho $U \in M$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$ trong $M$. Trong $M[G]$, tập $\kappa$ có thể có các tập con mới, nên ở đó $U$ có thể không còn là một siêu lọc. Ta lấy bộ lọc do $U$ sinh ra. Trong $M[G]$, đặt
$$ W = \{X \subseteq \kappa : A \subseteq X \text{ với một } A \in U\} . $$ {#eq:msbl-generated}
Khi đó $\kappa \in W$ và $\emptyset \notin W$, và $W$ đóng lên trên và đóng với các giao hữu hạn. Mỗi tập thuộc $U$ là vô hạn, nên $W$ không chứa tập một phần tử nào.

*Họ $W$ là một siêu lọc.* Cho $X \in M[G]$ với $X \subseteq \kappa$, và cho $\tau$ là một tên của $X$. Với $p \in \mathbb{P}$, đặt
$$ A^1_p = \{\xi < \kappa : p \Vdash \check{\xi} \in \tau\}, \qquad A^0_p = \{\xi < \kappa : p \Vdash \check{\xi} \notin \tau\} . $$ {#eq:msbl-decided}
Theo @thm:fnam-definability, ánh xạ $p \mapsto (A^0_p, A^1_p)$ thuộc $M$. Ta chỉ ra trong $M$ rằng tập
$$ D = \{p \in \mathbb{P} : A^0_p \in U \text{ hoặc } A^1_p \in U\} $$
trù mật. Cho $q \in \mathbb{P}$. Theo @cor:fnam-rules, với mỗi $\xi < \kappa$ có một $r \le q$ quyết định phát biểu $\check{\xi} \in \tau$. Vậy
$$ \kappa = \bigcup_{r \le q} (A^0_r \cup A^1_r) . $$
Đây là hợp của không quá $2 \cdot |\mathbb{P}|$ tập. Số tập này nhỏ hơn $\kappa$, vì $\kappa$ là một bản số vô hạn. Vậy một trong các tập này thuộc $U$, và điều kiện $r \le q$ ứng với tập đó thuộc $D$. Vì $G$ là generic, có một $p \in G \cap D$. Nếu $A^1_p \in U$, thì $A^1_p \subseteq X$ theo định lý về tính đúng trong mở rộng (@thm:fnam-truth), và $X \in W$. Nếu $A^0_p \in U$, thì $A^0_p \subseteq \kappa \setminus X$, và $\kappa \setminus X \in W$.

*Họ $W$ đóng với giao của ít hơn $\kappa$ tập.* Trong $M[G]$, cho $\gamma < \kappa$ và $X_\alpha \in W$ với $\alpha < \gamma$. Theo tiên đề chọn trong $M[G]$, có một hàm $g : \gamma \to U$ với $g(\alpha) \subseteq X_\alpha$. Cho $\dot{g}$ là một tên của $g$, và cho $p_0 \in G$ cưỡng bức rằng $\dot{g}$ là một hàm từ $\check{\gamma}$ vào $\check{U}$. Ta không thể tìm thấy $g$ trong $M$, nhưng ta tìm được một số ít ứng viên cho các giá trị của nó. Trong $M$, đặt
$$ \mathcal{A} = \{A \in U : p \Vdash \dot{g}(\check{\alpha}) = \check{A} \text{ với một } p \le p_0 \text{ và một } \alpha < \gamma\} . $$
Với $p$ và $\alpha$ cho trước, có nhiều nhất một $A$ như vậy (@lem:fnam-decide). Vậy $\mathcal{A}$ có không quá $|\mathbb{P}| \cdot |\gamma| < \kappa$ phần tử. Vì $U$ là $\kappa$-đầy đủ trong $M$, tập $A^* = \bigcap \mathcal{A}$ thuộc $U$. Theo định lý về tính đúng trong mở rộng, $g(\alpha) \in \mathcal{A}$ với mỗi $\alpha < \gamma$. Vậy $A^* \subseteq g(\alpha) \subseteq X_\alpha$ với mỗi $\alpha < \gamma$, và $\bigcap_{\alpha < \gamma} X_\alpha \in W$.

*Số thứ tự $\kappa$ là một bản số không đếm được trong $M[G]$.* Nếu trong $M[G]$ có một song ánh giữa $\kappa$ và một $\gamma < \kappa$ nào đó, thì $\kappa$ sẽ là hợp của $\gamma$ tập một phần tử. Phần bù của các tập này thuộc $W$ và có giao rỗng, trái với bước trước. Vậy $\kappa$ là một bản số, và nó lớn hơn $\omega$.
:::

Vậy một poset nhỏ không nhìn thấy $\kappa$. Chứng minh cắt $\kappa$ thành các phần, mỗi điều kiện một phần, và siêu lọc chọn một trong các phần đó.

::: corollary cor:msbl-ch (Các bản số đo được không quyết định CH)
Nếu ZFC với tiên đề “có một bản số đo được” phi mâu thuẫn, thì hai lý thuyết sau cũng phi mâu thuẫn:

1. ZFC với “có một bản số đo được” và CH;
2. ZFC với “có một bản số đo được” và phủ định của CH.
:::

::: proof
Cho $\kappa$ đo được trong $M$. Theo @thm:msbl-inaccessible, nó không đạt tới được trong $M$. Đối với lý thuyết 1, lấy $\operatorname{Fn}(\omega_1, 2, \omega_1)^M$. Poset này có $2^{\aleph_0} < \kappa$ phần tử trong $M$, và CH đúng trong $M[G]$ theo @thm:cnch-force-ch. Đối với lý thuyết 2, lấy $\operatorname{Fn}(\omega_2 \times \omega, 2)^M$. Poset này có $\aleph_2 < \kappa$ phần tử, và CH sai trong $M[G]$ theo @thm:cnch-not-ch. Theo @thm:msbl-levy-solovay, $\kappa$ đo được trong $M[G]$ trong cả hai trường hợp.

Bước đi từ các mô hình đến tính phi mâu thuẫn là @thm:fnam-consistency, với lý thuyết cơ sở là ZFC và “có một bản số đo được”, như Mục 5.8 giải thích sau định lý đó.
:::

Theo cùng cách đó, sự tồn tại của một bản số đo được phi mâu thuẫn với $2^{\aleph_0} = \aleph_5$, nếu bản thân sự tồn tại ấy là phi mâu thuẫn.

## Các bản số lớn hơn

Các phép nhúng sơ cấp cho ta một cách làm chung. Ta đòi hỏi một phép nhúng $j : \mathbf{V} \to M$ có điểm tới hạn $\kappa$, và đòi hỏi $M$ gần $\mathbf{V}$ hơn. Với một bản số đo được, ta có $V_{\kappa + 1} \subseteq M$, và nói chung không có gì tốt hơn.

::: definition def:msbl-large (Bản số mạnh, bản số Woodin và bản số siêu compact)
Mọi phép nhúng ở đây là các phép nhúng sơ cấp của vũ trụ vào các lớp bắc cầu.

1. Bản số $\kappa$ là một *bản số mạnh* nếu với mỗi số thứ tự $\lambda$ có một $j : \mathbf{V} \to M$ với $\operatorname{crit}(j) = \kappa$, $j(\kappa) > \lambda$ và $V_\lambda \subseteq M$.
2. Ta gọi $\delta$ là một **bản số Woodin** nếu nó là một bản số, và với mỗi $f : \delta \to \delta$ có một $\kappa < \delta$ sao cho $f(\alpha) < \kappa$ với mọi $\alpha < \kappa$, và có một $j : \mathbf{V} \to M$ với $\operatorname{crit}(j) = \kappa$ và $V_{j(f)(\kappa)} \subseteq M$.
3. Bản số $\kappa$ là một **bản số siêu compact** nếu với mỗi $\lambda \ge \kappa$ có một $j : \mathbf{V} \to M$ với $\operatorname{crit}(j) = \kappa$ và $j(\kappa) > \lambda$ sao cho mỗi dãy $(a_\alpha)_{\alpha < \lambda}$ các phần tử của $M$ đều thuộc $M$.
:::

Cụm từ “có một $j$” nói về các lớp. Như đối với các bản số đo được, có các dạng tương đương nói về các siêu lọc và các hệ siêu lọc, và đó là các tập [@kanamori2003]. Mỗi bản số siêu compact là một bản số mạnh. Mỗi bản số siêu compact cũng là một bản số Woodin, và có nhiều bản số Woodin nhỏ hơn nó. Bản thân một bản số Woodin không nhất thiết phải đo được, nhưng có nhiều bản số đo được nhỏ hơn nó.

Các bản số lớn cũng đứng sau mỗi trường hợp mà giả thuyết về bản số kỳ dị không đúng (Mục 8.8). Menachem Magidor bắt đầu từ một mô hình có một bản số siêu compact và được một mô hình mà trong đó $\aleph_\omega$ là một bản số giới hạn mạnh và $2^{\aleph_\omega} > \aleph_{\omega + 1}$ [@magidor1977]. Trong một bài báo thứ hai, ông dùng các bản số lớn hơn, và trong mô hình thu được, $\aleph_\omega$ là nơi đầu tiên mà GCH không đúng [@magidor1977a]. Ở đây không thể tránh các bản số lớn. Nếu $\mu$ là một bản số kỳ dị giới hạn mạnh với $2^\mu > \mu^+$, thì có một mô hình trong có các bản số đo được [@mitchell1992].

Cách làm này có thể đi xa đến đâu? Trường hợp tốt nhất sẽ là $M = \mathbf{V}$. Kenneth Kunen chứng minh rằng điều đó không thể xảy ra.

::: theorem thm:msbl-kunen (Kunen)
Không có phép nhúng sơ cấp không tầm thường nào $j : \mathbf{V} \to \mathbf{V}$.
:::

Với một $j$ được định nghĩa bởi một công thức, như trong @def:msbl-embedding, đây là một sơ đồ của ZFC. Định lý trong [@kunen1971] mạnh hơn. Định lý đó cho phép một lớp $j$ bất kỳ, kể cả một lớp không có định nghĩa, nếu ta được dùng tiên đề thay thế cho các công thức có nhắc đến $j$. @exr:msbl-kunen dẫn bạn từng bước qua một chứng minh của dạng này. Mọi chứng minh đã biết của dạng này đều dùng tiên đề chọn. Với một $j$ được định nghĩa bởi một công thức, ZF là đủ [@suzuki1999]. Người ta chưa biết liệu một phép nhúng không có định nghĩa có thể tồn tại trong một mô hình của ZF không có tiên đề chọn hay không.

## Mỗi bậc quyết định điều gì

@fig:msbl-hierarchy cho thấy cái thang, và bảng liệt kê các hệ quả đầu tiên. Các tập *xạ ảnh* là các tập mà ta được từ các tập Borel trong các không gian $\mathbb{R}^n$ bằng hữu hạn phép chiếu và phép lấy phần bù. Chương 11 định nghĩa các tập này, và nói rõ trò chơi xác định nghĩa là gì: một trong hai người chơi có một chiến lược thắng. Lớp $\mathbf{L}(\mathbb{R})$ là lớp của @def:cstr-relative.

::: figure fig:msbl-hierarchy {fig=f9-msbl-hierarchy width=0.9}
Thang các bản số lớn của chương này. Bên trái mỗi bậc là tên của nó, và bên phải là một điều mà nó cho ta. Giả thiết mạnh dần lên từ bậc này sang bậc tiếp theo. Trên đỉnh là bức tường của Kunen.
:::

::: example ex:msbl-ladder (Các hệ quả đầu tiên cho các số thực)

| giả thiết | một hệ quả | nguồn |
| --- | --- | --- |
| một bản số không đạt tới được, trong một mô hình | một mô hình khác của ZFC, mà trong đó mỗi tập xạ ảnh đo được theo Lebesgue | [@solovay1970] |
| một bản số đo được | chỉ có đếm được số thực thuộc $\mathbf{L}$ | @thm:msbl-reals-of-l |
| một bản số đo được | mỗi trò chơi với một tập giải tích đều được xác định | [@martin1970] |
| vô hạn bản số Woodin | mỗi trò chơi xạ ảnh đều được xác định | [@martinsteel1989] |
| một bản số siêu compact | mỗi tập số thực thuộc $\mathbf{L}(\mathbb{R})$ đo được theo Lebesgue | [@shelahwoodin1990] |

Dòng đầu là một phát biểu về tính phi mâu thuẫn: forcing dựng mô hình mới từ mô hình đã cho. Các dòng khác là các định lý trong $\mathbf{V}$. Không giả thiết nào trong bảng quyết định CH, vì forcing nhỏ bảo toàn tất cả các giả thiết đó [@kanamori2003].
:::

Vậy các bản số lớn quả thật quyết định những phát biểu tự nhiên về các tập số thực có một định nghĩa đơn giản. CH nói về *mọi* tập số thực, và ở đó các bản số lớn trong danh sách này im lặng.

## HOD, Ultimate L và các bản số khắt khe

Phần cuối này tường thuật về các câu hỏi còn mở. Chúng tôi đã kiểm tra các nguồn vào ngày 25 tháng 12 năm 2026.

Lớp $\mathbf{L}$ quá nhỏ cho một bản số đo được, còn $\mathbf{L}[U]$ chỉ có một bản số như vậy. Có hay không một mô hình trong trông giống $\mathbf{L}$, gần với $\mathbf{V}$, và có mọi bản số lớn mà $\mathbf{V}$ có? Chương trình nghiên cứu của W. Hugh Woodin tìm một mô hình như vậy, gọi là *Ultimate L* (L tối hậu) [@woodin2017]. Chương trình này có liên hệ với lớp $\mathbf{HOD}$ của @thm:cstr-hod. Woodin chứng minh một định lý phân đôi: phía trên một bản số đủ lớn, gọi là bản số mở rộng được (extendible), $\mathbf{HOD}$ hoặc gần với $\mathbf{V}$, hoặc xa $\mathbf{V}$. *Giả thuyết HOD* của ông nói rằng, một cách sơ lược, ZFC với một bản số như vậy chứng minh được trường hợp thứ nhất. Giả thuyết này còn mở.

Năm 2024, Juan P. Aguilera, Joan Bagaria và Philipp Lücke định nghĩa *các bản số khắt khe* (exacting cardinals) [@aguilerabagarialucke2024]. Họ khẳng định rằng một bản số khắt khe kéo theo $\mathbf{V} \ne \mathbf{HOD}$. Họ cũng khẳng định rằng một bản số khắt khe nằm trên một bản số mở rộng được cho trường hợp thứ hai của định lý phân đôi. Vậy nếu ZFC với một cặp bản số như vậy phi mâu thuẫn, thì giả thuyết HOD sai. Họ chứng minh tính phi mâu thuẫn của lý thuyết này từ tính phi mâu thuẫn của ZF cùng với một số bản số lớn mà sự tồn tại của chúng mâu thuẫn với tiên đề chọn. Không ai biết lý thuyết đó có phi mâu thuẫn hay không. Bài báo là một bản thảo công bố trước (preprint), và vào ngày chúng tôi kiểm tra, trang của nó trên arXiv không nêu tên tạp chí nào.

::: check chk:msbl-hierarchy
1. Trong chứng minh của @thm:msbl-levy-solovay, bước nào không còn đúng với phép sụp $\operatorname{Fn}(\omega, \kappa)$?
2. Cho $\kappa$ đo được trong $M$. Cho $n \ge 1$. Chỉ ra rằng bằng hai mở rộng generic liên tiếp, ta có thể đi từ $M$ đến một mô hình mà trong đó $\kappa$ đo được và $2^{\aleph_0} = \aleph_n$.
3. Cho $\kappa$ là một bản số mạnh. Dùng $\lambda = \kappa + 2$ để chỉ ra rằng có một bản số đo được nhỏ hơn $\kappa$.
4. Cho $j : \mathbf{V} \to M$ là phép nhúng ứng với một siêu lọc trên $\kappa$. Phép nhúng $j$ thỏa mãn điều kiện nào trong định nghĩa của bản số siêu compact với $\lambda = \kappa$? Nó có thỏa mãn điều kiện đó với $\lambda = \kappa^+$ không?
:::

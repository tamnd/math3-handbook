---
title: Bài tập
source: content/F2-logic/04-propositional-completeness/exercises.md
source_hash: "a6478023"
translator: agent
reviewed_by: ""
---

::: exercise exr:psc-not-derivable {level=1}
Dùng tính đúng đắn để chỉ ra mỗi khẳng định. Hãy đưa ra phản mô hình.

1. $p \to q \nvdash \neg p \to \neg q$
2. $\nvdash (p \to q) \to (q \to p)$
3. $\neg (p \wedge q) \nvdash \neg p$
4. $p \vee q, \ p \to r \nvdash r$
:::

::: exercise exr:psc-consistent-sets {level=1}
Những tập nào sau đây là phi mâu thuẫn? Với một tập phi mâu thuẫn hãy đưa ra một phép gán thỏa, và với một tập mâu thuẫn hãy đưa ra một phép suy dẫn của $\bot$.

1. $\{p \vee q, \ \neg p, \ \neg q\}$
2. $\{p \to q, \ \neg q, \ p \vee q\}$
3. $\{p_n \vee p_{n + 1} : n \in \mathbb{N}\} \cup \{\neg p_n \vee \neg p_{n + 1} : n \in \mathbb{N}\}$
4. $\{p_0\} \cup \{p_n \to \neg p_{n + 1} : n \in \mathbb{N}\} \cup \{p_2 \to p_3\}$
:::

::: exercise exr:psc-maximal-basic {level=1}
Cho $\Gamma$ là một tập phi mâu thuẫn tối đại. Chỉ ra:

1. $\Gamma$ chứa mỗi hằng đúng;
2. nếu $\varphi \vee \psi \in \Gamma$ và $\neg \varphi \in \Gamma$ thì $\psi \in \Gamma$;
3. $\neg (\varphi \wedge \psi) \in \Gamma$ khi và chỉ khi $\neg \varphi \in \Gamma$ hoặc $\neg \psi \in \Gamma$;
4. tập $\Gamma \setminus \{\varphi\}$ không phi mâu thuẫn tối đại, với mỗi $\varphi \in \Gamma$.
:::

::: exercise exr:psc-completeness-converse {level=2}
1. Chứng minh chiều đảo của @prop:psc-completeness-form: nếu $\Gamma \models \varphi$ kéo theo $\Gamma \vdash \varphi$ với mọi $\Gamma$ và $\varphi$, thì mỗi tập phi mâu thuẫn đều thỏa được.
2. Chỉ ra rằng $\Gamma$ là mâu thuẫn khi và chỉ khi $\Gamma \vdash \varphi$ và $\Gamma \vdash \neg \varphi$ với một công thức $\varphi$ nào đó.
3. Chỉ ra rằng $\Gamma$ là phi mâu thuẫn khi và chỉ khi $\Gamma \nvdash \varphi \wedge \neg \varphi$ với mỗi $\varphi$.
:::

::: exercise exr:psc-iff-case {level=2}
Chương 3 đọc $\varphi \leftrightarrow \psi$ là $(\varphi \to \psi) \wedge (\psi \to \varphi)$. Cho $\Gamma$ là phi mâu thuẫn tối đại.

1. Chỉ ra rằng $\varphi \leftrightarrow \psi \in \Gamma$ khi và chỉ khi cả hai hoặc không công thức nào trong $\varphi$ và $\psi$ nằm trong $\Gamma$.
2. Suy ra trường hợp $\leftrightarrow$ của bổ đề chân trị (@lem:psc-truth-lemma) mà không viện dẫn trường hợp $\wedge$.
:::

::: exercise exr:psc-maximal-is-assignment {level=2}
Với một phép gán $v$, cho $\Gamma_v$ là tập các công thức $\varphi$ với $\overline{v}(\varphi) = 1$.

1. Cho $\Gamma$ là phi mâu thuẫn tối đại và $v$ là phép gán của @sec:psc-completeness. Chỉ ra rằng $\Gamma = \Gamma_v$.
2. Chỉ ra rằng $v \neq u$ kéo theo $\Gamma_v \neq \Gamma_u$.
3. Kết luận rằng $v \mapsto \Gamma_v$ là một song ánh từ các phép gán vào các tập phi mâu thuẫn tối đại.
:::

::: exercise exr:psc-infinite-path {level=2}
Với mỗi tập, hãy quyết định nó có là một cây xâu nhị phân không. Với mỗi cây vô hạn, hãy tìm mọi đường đi vô hạn của nó.

1. Các xâu trong đó mỗi ký hiệu $1$ được theo ngay sau bởi một $0$, hoặc là ký hiệu cuối cùng.
2. Các xâu $0^n 1^m$ với $m \leq n$, trong đó $0^n$ là xâu gồm $n$ ký hiệu $0$.
3. Các xâu có số ký hiệu $0$ ít nhất bằng số ký hiệu $1$.
4. Các xâu $\sigma$ sao cho mỗi đoạn đầu của $\sigma$ có số ký hiệu $1$ nhiều hơn số ký hiệu $0$ nhiều nhất là một.
:::

::: exercise exr:psc-three-valued {level=2}
Dùng ba giá trị của @prop:psc-peirce-not-intuitionistic.

1. Chỉ ra $\nvdash_{\mathrm{i}} (\neg p \to \neg q) \to (q \to p)$.
2. Chỉ ra rằng $(p \to q) \vee (q \to p)$ có giá trị $1$ dưới mỗi phép gán ba giá trị. Có suy ra được $\vdash_{\mathrm{i}} (p \to q) \vee (q \to p)$ không?
3. Chỉ ra rằng $\neg p \vee \neg \neg p$ có giá trị $1$ dưới mỗi phép gán ba giá trị. Phần 2 và phần 3 nói gì về phương pháp này?
:::

::: exercise exr:psc-finite-cover {level=2}
Cho $\Gamma$ là một tập công thức sao cho mỗi phép gán thỏa ít nhất một công thức của $\Gamma$. Chỉ ra rằng có hữu hạn công thức $\varphi_1, \dots, \varphi_k \in \Gamma$ sao cho $\varphi_1 \vee \dots \vee \varphi_k$ là một hằng đúng. Dùng @thm:psc-compactness cho tập $\{\neg \varphi : \varphi \in \Gamma\}$.
:::

::: exercise exr:psc-konig-from-compactness {level=3}
Chứng minh bổ đề König (@thm:psc-konig) từ định lý compact. Cho $T$ là một cây xâu nhị phân vô hạn, và lấy một biến $p_\sigma$ cho mỗi xâu nhị phân $\sigma$, đọc là “$\sigma$ là một đoạn đầu của đường đi”. Viết một tập công thức $\Gamma$ nói ba điều. Với mỗi $n$, đúng một xâu độ dài $n$ trong $T$ nằm trên đường đi. Không xâu nào ngoài $T$ nằm trên đường đi. Các đoạn đầu của một xâu nằm trên đường đi đều nằm trên đường đi. Chỉ ra rằng $\Gamma$ khả thỏa hữu hạn.
:::

::: exercise exr:psc-order-extension {level=3}
Hoàn thành @ex:psc-order.

1. Chỉ ra rằng một phép gán thỏa $\Gamma$ định nghĩa một thứ tự toàn phần $\preceq$ trên $X$, với $x \preceq y$ khi $p_{x, y}$ đúng, và rằng $x \leq y$ kéo theo $x \preceq y$.
2. Chỉ ra rằng một thứ tự bộ phận trên một tập hữu hạn $Y$ nằm trong một thứ tự toàn phần trên $Y$. Dùng quy nạp theo kích thước của $Y$ và một phần tử cực tiểu.
3. Chỉ ra rằng $\Gamma$ khả thỏa hữu hạn, và kết luận.
:::

::: exercise exr:psc-three-colors {level=3}
Ở đây một đồ thị là một tập đếm được $V$ các đỉnh cùng với một tập $E$ các cạnh, mỗi cạnh là một tập gồm hai đỉnh. Một phép tô $k$ màu cho mỗi đỉnh một trong $k$ màu, với các màu khác nhau ở hai đầu mút của mỗi cạnh. Cho $G$ là một đồ thị sao cho mỗi tập con hữu hạn $W$ của $V$, cùng với các cạnh của $E$ giữa các đỉnh của $W$, có một phép tô $3$ màu. Chỉ ra rằng $G$ có một phép tô $3$ màu. Viết tập công thức, và kiểm tra rằng một tập con hữu hạn của nó thỏa được.
:::

::: exercise exr:psc-interpolation {level=3}
Cho $\models \varphi \to \psi$, và cho $q_1, \dots, q_m$ là các biến xuất hiện trong cả $\varphi$ và $\psi$. Một công thức nội suy là một công thức $\chi$ có các biến nằm trong số $q_1, \dots, q_m$, với $\models \varphi \to \chi$ và $\models \chi \to \psi$. Viết $\top$ thay cho $\neg \bot$.

1. Giả sử biến $p$ xuất hiện trong $\varphi$ nhưng không xuất hiện trong $\psi$. Đặt $\varphi' = \varphi[\top/p] \vee \varphi[\bot/p]$, với phép thế của @sec:plf-substitution. Chỉ ra $\models \varphi \to \varphi'$ và $\models \varphi' \to \psi$.
2. Lặp lại bước của phần 1 cho mỗi biến của $\varphi$ không xuất hiện trong $\psi$, và kết luận rằng có một công thức nội suy.
3. Công thức nội suy là gì khi $\varphi$ và $\psi$ không có biến chung nào?
:::

::: exercise exr:psc-rows {level=3}
Bài tập này dựng một phép suy dẫn của mỗi hằng đúng, và như vậy nó cho một chứng minh thứ hai của tính đầy đủ yếu. Với một phép gán $v$ và một biến $p$, đặt $p^v = p$ nếu $v(p) = 1$ và $p^v = \neg p$ nếu $v(p) = 0$. Với một công thức $\varphi$ đặt $\varphi^v = \varphi$ nếu $\overline{v}(\varphi) = 1$ và $\varphi^v = \neg \varphi$ nếu ngược lại.

1. Cho các biến của $\varphi$ là $p_1, \dots, p_n$. Chỉ ra $p_1^v, \dots, p_n^v \vdash \varphi^v$ với mỗi $v$, bằng quy nạp theo $\varphi$.
2. Cho $\varphi$ là một hằng đúng. Chỉ ra $p_1^v, \dots, p_{n - 1}^v \vdash \varphi$ với mỗi $v$, bằng ${\vee}\mathrm{E}$ trên $p_n \vee \neg p_n$ (@prop:pnd-excluded-middle). Lặp lại, và kết luận $\vdash \varphi$.
3. Với $n$ biến, phần 2 dùng bao nhiêu phép suy dẫn của phần 1?
:::

::: exercise exr:psc-craig {level=4 source=craig1957}
W. Craig đã chứng minh một định lý nội suy cho logic bậc nhất, và ông dùng nó để đưa ra một chứng minh mới cho một định lý của E. W. Beth về các định nghĩa. Bài tập này chứng minh dạng mệnh đề của cách dùng đó. Cho $\Gamma(p, q_1, \dots, q_m)$ là một tập hữu hạn các công thức theo các biến được chỉ ra. Cho $\Gamma(p', q_1, \dots, q_m)$ là cùng tập đó với một biến mới $p'$ thay cho $p$. Giả sử
$$ \Gamma(p, q_1, \dots, q_m) \cup \Gamma(p', q_1, \dots, q_m) \models p \leftrightarrow p'. $$
Điều này nói rằng $\Gamma$ cố định giá trị của $p$ từ các giá trị của $q_1, \dots, q_m$.

1. Cho $\gamma$ và $\gamma'$ là các phép hội của hai tập. Chỉ ra $\models (\gamma \wedge p) \to (\gamma' \to p')$.
2. Dùng @exr:psc-interpolation để tìm một công thức $\chi$ có các biến nằm trong số $q_1, \dots, q_m$ và với $\Gamma(p, q_1, \dots, q_m) \models p \leftrightarrow \chi$.
3. Tìm $\chi$ với $\Gamma = \{p \to (q_1 \wedge q_2), \ (q_1 \wedge q_2) \to p\}$, và với $\Gamma = \{p \vee q_1, \ \neg p \vee \neg q_1\}$.
:::

::: exercise exr:psc-de-bruijn-erdos {level=4 source=debruijn1951}
N. G. de Bruijn và P. Erdős đã chứng minh rằng một đồ thị vô hạn có một phép tô $k$ màu khi mỗi đồ thị con hữu hạn của nó có một phép tô như thế. Dùng các định nghĩa của @exr:psc-three-colors, nhưng cho $V$ là một tập có kích thước bất kỳ.

1. Chứng minh định lý bằng @thm:psc-lindenbaum-zorn và định lý đầy đủ cho một tập biến bất kỳ của @sec:psc-zorn.
2. Chỉ ra rằng điều kiện về các đồ thị con hữu hạn không thể làm yếu thành điều sau: với mỗi đồ thị con hữu hạn có một $k$ nào đó, phụ thuộc vào đồ thị con, sao cho nó có một phép tô $k$ màu.
3. Nối hai điểm của mặt phẳng bằng một cạnh khi khoảng cách giữa chúng bằng $1$. Chỉ ra: nếu đồ thị này không có phép tô $k$ màu nào thì có một tập hữu hạn các điểm, cùng với các cạnh giữa chúng, không có phép tô như thế. Hãy đưa ra một tập như thế với $k = 2$.
:::

::: exercise exr:psc-post {level=4 source=post1921}
E. Post đã đưa ra một nghĩa thứ hai mà theo đó logic mệnh đề là đầy đủ [@post1921]: không công thức nào có thể được thêm vào nó như một luật mới mà không làm hệ sụp đổ. Cho $\varphi$ là một công thức không phải hằng đúng. Thêm vào các quy tắc của suy diễn tự nhiên lược đồ tiên đề cho phép mỗi thể hiện $\varphi[\psi_1/p_1, \dots, \psi_n/p_n]$ làm một lá không có giả thiết. Chỉ ra rằng hệ mới suy dẫn được $\bot$.

1. Chọn một phép gán $v$ với $\overline{v}(\varphi) = 0$. Thay mỗi biến $p_i$ bằng $\top = \neg \bot$ nếu $v(p_i) = 1$ và bằng $\bot$ nếu $v(p_i) = 0$. Chỉ ra rằng thể hiện $\varphi^\circ$ có giá trị $0$ dưới mỗi phép gán.
2. Chỉ ra $\vdash \neg \varphi^\circ$ trong hệ cũ, và kết luận.
:::

::: exercise exr:psc-compute-branch {level=2 compute=true}
Dùng hàm `Branch` của examples/F2/sat, hoặc tự viết một phép tìm kiếm qua cây các phép gán bộ phận.

1. Chạy nó trên $\Gamma = \{p \vee q, \neg p, q \to r\}$ theo thứ tự $r$, $q$, $p$. Báo cáo nhánh và số nút. So sánh với @fig:psc-partial-assignments.
2. Cho $\Gamma_n = \{p_n\} \cup \{p_n \to p_i : 1 \leq i < n\}$. Chạy phép tìm kiếm theo thứ tự $p_1, \dots, p_n$ và theo thứ tự $p_n, \dots, p_1$, với $n = 4, 8, 12, 16$. Báo cáo số nút, và giải thích chúng.
:::

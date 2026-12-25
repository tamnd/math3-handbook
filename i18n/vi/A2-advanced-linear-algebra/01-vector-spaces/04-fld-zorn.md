---
title: Mọi không gian đều có cơ sở
source: content/A2-advanced-linear-algebra/01-vector-spaces/04-fld-zorn.md
source_hash: "3f906c04"
translator: agent
reviewed_by: ""
---

Trong một không gian hữu hạn chiều, A1 đã xây dựng một cơ sở từng bước một (@thm:basis-exists). Bắt đầu với một danh sách độc lập tuyến tính, và thêm một vectơ nằm ngoài bao tuyến tính của nó chừng nào còn có vectơ như vậy. Bổ đề trao đổi buộc quá trình dừng lại sau hữu hạn bước. Trong $F^{\mathbb{N}}$ hay trong $\mathbb{R}$ trên $\mathbb{Q}$, quá trình này không nhất thiết dừng, và không có danh sách các bước nào, kể cả một danh sách vô hạn, chắc chắn đi tới một cơ sở. Ta cần một nguyên lý nhảy ngay tới đích. Nguyên lý đó là bổ đề Zorn.

## Xích và bổ đề Zorn

Nhắc lại từ F1, Chương 6 khái niệm [[partial-order>|thứ tự bộ phận]] $\le$ trên một tập $P$ (@def:partial-order) và [[upper-bound>|cận trên]] của một tập con (@def:upper-bound). Một [[maximal-element>|phần tử tối đại]] của $P$ là một phần tử $m$ sao cho không có $x$ nào trong $P$ với $m < x$ (@def:maximal-element). Các thứ tự bộ phận của ta sẽ là các tập gồm những tập con của $V$, được sắp thứ tự theo quan hệ bao hàm.

::: definition def:fld-chain (Xích)
Một **xích** trong một tập sắp thứ tự bộ phận $P$ là một tập con $C$ của $P$ trong đó hai phần tử bất kỳ đều so sánh được: với $x$, $y$ thuộc $C$, $x \le y$ hoặc $y \le x$.
:::

::: lean def:fld-chain
:::

Với các tập sắp thứ tự theo quan hệ bao hàm, một xích là một họ các tập mà hai tập bất kỳ lồng nhau, tập này nằm trong tập kia. Các tập $S_n = \{1, x, \dots, x^{n - 1}\}$ của $F[x]$ lập thành một xích, được vẽ ở @fig:fld-zorn-chain. Hợp của một xích các tập là một cận trên của xích, vì nó chứa mọi phần tử của xích.

::: figure fig:fld-zorn-chain {fig=a2-fld-zorn-chain width=0.95}
Một xích các tập độc lập tuyến tính $S_1 \subseteq S_2 \subseteq S_3 \subseteq \cdots$ trong $F[x]$, và hợp của nó. Tập hữu hạn $\{1, x^2, x^3\}$ của hợp, được khoanh tròn, đã nằm trọn trong một phần tử $S_4$ của xích. Vì $S_4$ độc lập tuyến tính nên tập hữu hạn đó cũng vậy. Đó là lý do hợp của một xích các tập độc lập tuyến tính là độc lập tuyến tính.
:::

::: theorem thm:fld-zorn (Bổ đề Zorn)
Cho $P$ là một tập sắp thứ tự bộ phận khác rỗng trong đó mọi xích đều có một cận trên trong $P$. Khi đó $P$ có một phần tử tối đại.
:::

::: lean thm:fld-zorn
:::

Ta không chứng minh **bổ đề Zorn**. Nó tương đương với tiên đề chọn, được phát biểu ở F1, Mục 10.8 (@rem:card-axiom-of-choice), và ta nhận nó như một tiên đề, như phần lớn toán học vẫn làm. Với $P$ hữu hạn, bổ đề là dễ: bắt đầu từ đâu cũng được và đi lên chừng nào còn đi được. Với $P$ vô hạn, việc leo lên có thể kéo dài mãi, và dù vậy bổ đề vẫn nói rằng có một phần tử không nằm dưới phần tử nào khác. Nó không cho cách nào để tìm phần tử đó.

## Mọi không gian đều có cơ sở

Một cơ sở là một tập độc lập tuyến tính tối đại. Nếu một tập độc lập tuyến tính $S$ không sinh ra $V$ thì ta có thể thêm vào một vectơ $v$ nằm ngoài bao tuyến tính của nó, và $S \cup \{v\}$ vẫn độc lập tuyến tính (A1, @prop:add-vector, mà chứng minh mỗi lần chỉ dùng một tổ hợp hữu hạn). Vậy một tập độc lập tuyến tính không nằm trong tập độc lập tuyến tính nào lớn hơn thì phải sinh ra cả không gian. Bổ đề Zorn cho một tập tối đại như vậy.

::: theorem thm:fld-basis-exists (Sự tồn tại của cơ sở)
Cho $V$ là một không gian vectơ.

1. Mỗi tập độc lập tuyến tính $S$ trong $V$ là một phần của một cơ sở của $V$.
2. Mỗi tập sinh $T$ của $V$ chứa một cơ sở của $V$.
3. Đặc biệt, $V$ có một cơ sở.
:::

::: proof
Với phần 1, gọi $P$ là tập các tập con độc lập tuyến tính của $V$ chứa $S$, sắp thứ tự theo quan hệ bao hàm. Nó khác rỗng, vì nó chứa $S$. Cho $C$ là một xích trong $P$, và gọi $U$ là hợp các phần tử của nó (nếu $C$ rỗng, lấy $U = S$). Ta chứng minh $U$ độc lập tuyến tính. Lấy một tập hữu hạn $u_1, \dots, u_k$ các vectơ phân biệt của $U$ và một tổ hợp $\sum c_j u_j = 0$. Mỗi $u_j$ nằm trong một phần tử $A_j$ nào đó của $C$. Hữu hạn tập $A_1, \dots, A_k$ này lồng nhau, nên tập lớn nhất trong số chúng chứa mọi $u_j$. Tập đó độc lập tuyến tính, nên mọi $c_j$ bằng không. Vậy $U$ thuộc $P$ và là một cận trên của $C$. Theo bổ đề Zorn, $P$ có một phần tử tối đại $B$. Nếu $B$ không sinh ra $V$ thì một vectơ $v$ nằm ngoài bao tuyến tính của nó sẽ cho tập độc lập tuyến tính lớn hơn $B \cup \{v\}$ trong $P$. Vậy $B$ sinh ra $V$, và nó là một cơ sở chứa $S$.

Với phần 2, ta chạy lại cùng chứng minh đó với $S$ rỗng và với $P$ là tập các tập con độc lập tuyến tính của $T$. Một phần tử tối đại $B$ trong $P$ này có mọi $t$ của $T$ nằm trong bao tuyến tính của nó, vì nếu không thì $B \cup \{t\}$ sẽ lớn hơn. Khi đó bao tuyến tính của $B$ chứa $T$ và do đó bằng $V$. Phần 3 là phần 1 với $S = \emptyset$.
:::

::: lean thm:fld-basis-exists
:::

::: example ex:fld-basis-r-over-q (Một cơ sở của các số thực trên các số hữu tỉ)
Theo @thm:fld-basis-exists, $\mathbb{R}$ có một cơ sở $(h_i)_{i \in I}$ khi xem như một không gian trên $\mathbb{Q}$, và ta có thể lấy $h_1 = 1$ và $h_2 = \sqrt{2}$, vì $1$ và $\sqrt{2}$ độc lập tuyến tính trên $\mathbb{Q}$. Khi đó mỗi số thực được viết theo đúng một cách thành một tổ hợp hữu hạn $q_1h_{i_1} + \dots + q_kh_{i_k}$ với các $q_j$ hữu tỉ. Một cơ sở như vậy là một **cơ sở Hamel**, theo tên Georg Hamel, người đã xây dựng một cơ sở như thế năm 1905 [@hamel1905]. Không ai có thể viết ra một cơ sở như vậy. Sự tồn tại của nó dựa vào tiên đề chọn: các nhà lý thuyết tập hợp đã chỉ ra rằng nếu không có tiên đề đó thì việc $\mathbb{R}$ hoàn toàn không có cơ sở trên $\mathbb{Q}$ là phi mâu thuẫn [@moore1982].
:::

::: remark rem:fld-hamel-additive (Các nghiệm lạ của f(x + y) = f(x) + f(y))
Cơ sở Hamel có một ứng dụng nổi tiếng. Định nghĩa một ánh xạ $\mathbb{Q}$-tuyến tính $f \colon \mathbb{R} \to \mathbb{R}$ bằng các giá trị của nó trên cơ sở, $f(h_1) = 1$ và $f(h_i) = 0$ với $i \neq 1$ (@thm:fld-free-on-basis làm điều này trở nên chặt chẽ). Khi đó $f(x + y) = f(x) + f(y)$ với mọi số thực $x$, $y$. Nhưng $f$ không có dạng $f(x) = cx$, vì $f(1) = 1$ và $f(\sqrt{2}) = 0$, và @exr:fld-hamel-cauchy chỉ ra rằng nó không liên tục tại bất kỳ điểm nào.
:::

## Phần bù

Một phần bù của một không gian con $U$ của $V$ là một không gian con $W$ với $V = U \oplus W$, một tổng trực tiếp như ở A1, Mục 4.6. Trong trường hợp hữu hạn chiều, phần bù tồn tại, và điều đó cũng đúng trong mọi không gian. Lấy một cơ sở $(u_j)$ của $U$, bổ sung nó thành một cơ sở của $V$ theo phần 1 của @thm:fld-basis-exists, và gọi $W$ là bao tuyến tính của các vectơ mới. @exr:fld-complements kiểm tra các chi tiết. Phần bù không duy nhất: trong $\mathbb{R}^2$, mỗi đường thẳng khác chính $U$ là một phần bù của đường thẳng $U$. Chương 2 tìm một thứ thay thế là duy nhất, đó là không gian thương $V/U$.

::: pitfall pit:fld-zorn-not-algorithm (Bổ đề Zorn không phải là một thuật toán)
Chứng minh của @thm:fld-basis-exists không xây dựng một cơ sở. Với $F[x]$, ta có thể chỉ ra một cơ sở, đó là các đơn thức. Với $F^{\mathbb{N}}$, với $\mathbb{R}$ trên $\mathbb{Q}$, và với các hàm liên tục trên $[0, 1]$, không ai có thể chỉ ra một cơ sở. Ở đó giải tích của các tập sách sau dùng những công cụ khác: giới hạn của các tổ hợp, cơ sở trực chuẩn và chuỗi Fourier.
:::

::: check chk:fld-zorn
1. Trong tập các tập con của $\{1, 2, 3\}$ sắp thứ tự theo quan hệ bao hàm, $\{\{1\}, \{1, 2\}, \{1, 2, 3\}\}$ có phải là một xích không? $\{\{1\}, \{2\}, \{1, 2\}\}$ thì sao?
2. Bổ sung tập độc lập tuyến tính $\{(1, 1, 0)\}$ thành một cơ sở của $\mathbb{R}^3$.
3. Vì sao chứng minh của @thm:fld-basis-exists cần các tập của một xích lồng nhau? Tìm hai tập độc lập tuyến tính trong $\mathbb{R}^2$ có hợp là phụ thuộc tuyến tính.
:::

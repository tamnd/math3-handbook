---
title: "Phủ tập hợp"
source: content/D14-computational-complexity/12-hardness-of-approximation/06-inap-set-cover.md
source_hash: "fc1a8930"
translator: agent
reviewed_by: ""
---

Một thể hiện của bài toán phủ tập hợp là một họ hữu hạn các tập có hợp là $\Omega$. Một nghiệm là một họ con có cùng hợp, và giá trị của nghiệm là số tập trong họ con đó. Quy tắc tham lam lặp đi lặp lại việc lấy một tập có nhiều điểm chưa được phủ nhất. Quy tắc này cần nhiều nhất $H_n$ lần số tập ít nhất có thể, với $n = |\Omega|$ và $H_n = 1 + \frac12 + \dots + \frac1n \leq 1 + \ln n$ (@sec:grd-failures). Ta chỉ ra rằng không thể đạt được tỉ số hằng số nào nếu $\mathrm{P} \neq \mathrm{NP}$.

## Một hệ tập hợp trừng phạt việc đoán

::: lemma lem:inap-set-system (Chỉ các cặp đối nhau mới có ích) {lean="none: chỉ dùng cho một phép quy dẫn không có trong thư viện này"}
Cho $k \geq 1$, đặt $B = \{0, 1\}^k$, và đặt $C_i = \{x \in B : x_i = 1\}$ với $1 \leq i \leq k$. Cho $\mathcal{F}$ là một họ gồm một số trong $2k$ tập $C_i$ và $B \setminus C_i$. Khi đó hợp của $\mathcal{F}$ là $B$ khi và chỉ khi $\mathcal{F}$ chứa $C_i$ và $B \setminus C_i$ với một $i$ nào đó.
:::

::: proof
Một cặp đối nhau phủ $B$. Nếu không có cặp nào như vậy, hãy định nghĩa $x$ bởi $x_i = 0$ nếu $C_i \in \mathcal{F}$, và $x_i = 1$ nếu không. Khi đó $x$ không thuộc tập nào của $\mathcal{F}$.
:::

Vậy hai tập khớp với nhau phủ được tất cả, còn ngay cả $k$ tập mà không có cặp đối nhau thì thất bại. Trong @fig:inap-set-system, ta có $k = 3$ và tám điểm. Các tập $C_1$, $B \setminus C_2$ và $C_3$ bỏ sót điểm $010$.

::: figure fig:inap-set-system {fig=d14-inap-set-system width=0.95}
Tám điểm của $\{0, 1\}^3$. Bên trái: cặp đối nhau $C_1$ và $B \setminus C_1$ phủ mọi điểm. Bên phải: ba tập $C_1$, $B \setminus C_2$ và $C_3$ bỏ sót điểm được đánh dấu $010$.
:::

## Từ nhãn tới tập

::: theorem thm:inap-set-cover (Phủ nhãn trở thành phủ tập hợp) {lean="none: chỉ dùng cho một khoảng cách không có trong thư viện này"}
Có một thuật toán biến mỗi thể hiện $\Gamma$ của bài toán phủ nhãn với tập cạnh $E$ thành một thể hiện của bài toán phủ tập hợp, trong thời gian đa thức theo $|\Gamma|$ và $2^{|\Sigma_V|}$, với các tính chất sau.

1. Nếu $\mathrm{val}(\Gamma) = 1$, thì có một phủ gồm $2|E|$ tập.
2. Cho $r > 0$ là một số thực. Nếu $\mathrm{val}(\Gamma) < 2/r^2$, thì mỗi phủ có nhiều hơn $\frac{r}{2} |E|$ tập.
:::

::: proof
*Kế hoạch.* Với mỗi cạnh, ta lấy một bản sao của hệ tập hợp với một tọa độ cho mỗi nhãn trong $\Sigma_V$. Một nhãn tại $u$ và một nhãn tại $v$ cho một cặp đối nhau trong bản sao này khi và chỉ khi hai nhãn thỏa mãn cạnh đó. Một phủ có ít tập là một danh sách ngắn các nhãn tại phần lớn các đỉnh. Một lựa chọn ngẫu nhiên từ các danh sách này thỏa mãn nhiều cạnh.

*Thể hiện.* Bỏ đi các đỉnh không có cạnh, và gọi $d_u$ và $d_v$ là các bậc. Ta lấy $d_u$ bản sao của mỗi đỉnh bên trái $u$ và $d_v$ bản sao của mỗi đỉnh bên phải $v$. Các điểm là tất cả các bộ $(e, i, j, x)$ với
$$
e = (u, v) \in E, \quad 1 \leq i \leq d_u, \quad 1 \leq j \leq d_v, \quad x \in \{0, 1\}^{\Sigma_V} .
$$
Các điểm có cùng $(e, i, j)$ tạo thành một *khối*. Có hai loại tập:
$$
S_{u, i, a} = \{(e, i, j, x) : e \text{ bắt đầu tại } u,\ x_{\pi_e(a)} = 0\}, \qquad T_{v, j, b} = \{(e, i, j, x) : e \text{ kết thúc tại } v,\ x_b = 1\}
$$
với $a \in \Sigma_U$ và $b \in \Sigma_V$. Họ này được đánh chỉ số bằng các tên đó: hai tập có tên khác nhau là hai phần tử của họ, ngay cả khi chúng có cùng các điểm. Điều này không làm thay đổi phủ nhỏ nhất nào. Có nhiều nhất $|E|^3 \cdot 2^{|\Sigma_V|}$ điểm.

Trong khối $(e, i, j)$ với $e = (u, v)$, tập $S_{u, i, a}$ là phần bù của tập $C_{\pi_e(a)}$ trong @lem:inap-set-system, và $T_{v, j, b}$ là tập $C_b$. Các tập khác không giao với khối này hoặc thuộc về các bản sao khác. Vậy một họ con phủ khối này khi và chỉ khi nó chứa $S_{u, i, a}$ và $T_{v, j, b}$ nào đó với $\pi_e(a) = b$. Tất cả các tập cùng nhau phủ mọi điểm.

*Phần 1.* Cho $\ell$ là một cách gán nhãn thỏa mãn mọi cạnh. Lấy $S_{u, i, \ell(u)}$ cho mọi bản sao của mọi $u$, và $T_{v, j, \ell(v)}$ cho mọi bản sao của mọi $v$. Khi đó mỗi khối được phủ. Số tập là $\sum_u d_u + \sum_v d_v = 2|E|$.

*Phần 2.* Cho $\mathcal{C}$ là một phủ gồm nhiều nhất $\frac r2 |E|$ tập. Ta chỉ ra rằng $\mathrm{val}(\Gamma) \geq 2/r^2$. Gọi $A_{u, i}$ là tập các nhãn $a$ có $S_{u, i, a} \in \mathcal{C}$, và gọi $B_{v, j}$ là tập các nhãn $b$ có $T_{v, j, b} \in \mathcal{C}$. Với mỗi $u$, chọn một bản sao ngẫu nhiên $i(u)$, và với mỗi $v$, chọn một bản sao ngẫu nhiên $j(v)$, độc lập và có phân phối đều. Sau đó chọn các nhãn, có phân phối đều và độc lập
$$
\ell(u) \in A_{u, i(u)}, \qquad \ell(v) \in B_{v, j(v)} .
$$
Các tập này không rỗng, vì mỗi đỉnh có một cạnh và mọi khối đều được phủ.

Bây giờ cho $e = (u, v)$ là một cạnh ngẫu nhiên, độc lập với tất cả những lựa chọn trên, và đặt $X = |A_{u, i(u)}| + |B_{v, j(v)}|$. Đỉnh $u$ là đầu mút của $e$ với xác suất $d_u/|E|$, và mỗi bản sao của $u$ được chọn với xác suất $1/d_u$. Vậy mỗi $A_{u, i}$ có xác suất $1/|E|$, và điều tương tự đúng với mỗi $B_{v, j}$. Do đó trung bình của $X$ là
$$
\frac{1}{|E|} \Bigl( \sum_{u, i} |A_{u, i}| + \sum_{v, j} |B_{v, j}| \Bigr) = \frac{|\mathcal{C}|}{|E|} \leq \frac r2 .
$$
Theo @thm:markov-inequality, bất đẳng thức $X \leq r$ đúng với xác suất ít nhất là $\frac12$. Trong trường hợp này, hai tập có nhiều nhất $\frac{r^2}{4}$ cặp nhãn, vì $pq \leq (p + q)^2/4$. Có ít nhất một cặp thỏa mãn $e$, vì khối $(e, i(u), j(v))$ được phủ. Vậy các nhãn ngẫu nhiên thỏa mãn $e$ với xác suất ít nhất là $4/r^2$. Kết hợp lại, cách gán nhãn ngẫu nhiên thỏa mãn cạnh ngẫu nhiên với xác suất ít nhất là $\frac12 \cdot \frac{4}{r^2} = \frac{2}{r^2}$. Vậy có một cách gán nhãn thỏa mãn ít nhất tỉ lệ này của các cạnh.
:::

::: example ex:inap-set-cover (Trò chơi có hai cạnh)
Với trò chơi thứ nhất của @ex:inap-label-cover, các bậc là $1$, $1$ và $2$, và $|\Sigma_V| = 2$. Mỗi cạnh có hai khối gồm bốn điểm, nên có $16$ điểm. Có $1 + 1 + 2 \cdot 2 = 6$ tập. Giá trị của trò chơi là $\frac12$. Một phép tìm kiếm trên mọi họ con cho thấy rằng phủ nhỏ nhất cần cả $6$ tập, nhiều hơn $2|E| = 4$. Nếu cả hai cạnh đòi hỏi cùng một nhãn, thì $4$ tập là đủ.
:::

::: corollary cor:inap-set-cover (Phủ tập hợp không có tỉ số hằng số) {lean="none: dựa trên một định lý của Raz, được phát biểu mà không chứng minh"}
Theo định lý Raz (@thm:inap-raz), khẳng định sau đúng. Nếu $\mathrm{P} \neq \mathrm{NP}$, thì không có hằng số $\rho \geq 1$ nào mà bài toán phủ tập hợp có một thuật toán xấp xỉ với tỉ số $\rho$.
:::

::: proof
Đặt $r = 4\rho$ và $\eta = 1/r^2$. Theo @cor:inap-label-cover, có các bảng chữ cái sao cho việc phân biệt $\mathrm{val}(\Gamma) = 1$ với $\mathrm{val}(\Gamma) \leq \eta < 2/r^2$ là $\mathrm{NP}$-khó. Các bảng chữ cái là cố định, nên thuật toán của định lý cần thời gian đa thức. Thuật toán này giữ được khoảng cách, với một phủ gồm $c = 2|E|$ tập ở một bên và nhiều hơn $s = \frac r2 |E| = \rho c$ tập ở bên kia. Dùng @lem:inap-gap.
:::

## Thừa số của quy tắc tham lam

Hệ tập hợp có $2^{|\Sigma_V|}$ điểm, nên phép quy dẫn có thời gian đa thức chỉ khi $|\Sigma_V|$ nhiều nhất là một hằng số nhân với $\log |\Gamma|$. Trong hệ quả, các bảng chữ cái có kích thước hằng số, và điều này cho ta mọi thừa số hằng số. Với các hệ tập hợp nhỏ hơn và một bài toán phủ nhãn tốt hơn, thừa số tăng theo $n$. Với mỗi $\varepsilon > 0$, việc xấp xỉ bài toán phủ tập hợp trên $n$ điểm với thừa số $(1 - \varepsilon) \ln n$ là $\mathrm{NP}$-khó. Feige chứng minh kết quả này dưới một giả thiết mạnh hơn $\mathrm{P} \neq \mathrm{NP}$ [@feige1998], và Dinur và Steurer chứng minh nó ở dạng nêu trên [@dinursteurer2014]. Ta phát biểu kết quả này mà không chứng minh.

Quy tắc tham lam có tỉ số $H_n \leq 1 + \ln n$, và $(1 + \ln n)/\ln n \to 1$. Vậy cận trên và cận dưới có cùng một số hạng chính. Nếu $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán xấp xỉ nào có tỉ số $(1 - \varepsilon) \ln n$ với một hằng số $\varepsilon > 0$. Chính quy tắc tham lam cũng cần khoảng $0.72 \ln n$ lần giá trị tối ưu trên một số đầu vào (@exr:inap-greedy-cover).

::: check chk:inap-set-cover
1. Với $k = 3$, ta có thể lấy bao nhiêu tập của hệ mà không phủ $B$? Một họ lớn nhất như vậy bỏ sót bao nhiêu điểm?
2. Phần 2 của chứng minh dùng các bản sao của các đỉnh ở đâu?
3. Thể hiện của bài toán phủ tập hợp có bao nhiêu điểm nếu $\Gamma$ là trò chơi thứ hai của @ex:inap-label-cover?
:::

---
title: "Clique"
source: content/D14-computational-complexity/12-hardness-of-approximation/04-inap-clique.md
source_hash: "314f8744"
translator: agent
reviewed_by: ""
---

Theo @thm:inap-apx-hard, không thể tìm được tập độc lập lớn nhất chính xác tới một thừa số hằng số gần $1$, nếu $\mathrm{P} \neq \mathrm{NP}$. Điều này cũng đúng với [[clique|clique]] lớn nhất, vì một clique là một tập độc lập của đồ thị bù (@prop:npc-independent-clique). Đối với clique, có thể làm cho khoảng cách rộng hơn nhiều. Ta không hỏi về một mệnh đề tuyển mà hỏi về nhiều mệnh đề tuyển cùng một lúc, và ta tiết kiệm bit ngẫu nhiên bằng một hành trình trên một [[expander-graph|đồ thị giãn nở]].

## Những hành trình không bao giờ rời một tập

Cho $S$ là một tập chiếm tỉ lệ $\mu$ của tất cả các đỉnh. Xác suất để $t + 1$ đỉnh độc lập đều thuộc $S$ là $\mu^{t+1}$. Bổ đề tiếp theo nói rằng các đỉnh của một bước ngẫu nhiên cũng gần như tốt bằng các đỉnh độc lập. Một hành trình như vậy trên một đồ thị $d$-chính quy chỉ tốn $\log_2 d$ bit ngẫu nhiên cho mỗi bước, trong khi một đỉnh mới tốn $\log_2 n$ bit. Số $\lambda(G)$ là số của @sec:bppr-walks.

::: lemma lem:inap-expander-walk (Một hành trình trong một tập) {lean="none: cận phổ cho một hành trình chưa có trong Mathlib"}
Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh, trong đó cho phép khuyên và cạnh song song, và cho $\lambda(G) \leq \lambda \leq d$. Cho $S$ là một tập gồm $\mu n$ đỉnh. Bắt đầu tại một đỉnh ngẫu nhiên $X_0$ có phân phối đều, và đi ngẫu nhiên $t \geq 0$ bước tới $X_1, \dots, X_t$. Khi đó
$$
\Pr[X_0, X_1, \dots, X_t \in S] \leq \mu \Bigl( \mu + \frac{\lambda}{d} (1 - \mu) \Bigr)^t .
$$
:::

Ý tưởng như sau: một hành trình phải ở lại trong $S$ ứng với một lũy thừa của ma trận của $G$, trong đó mọi hàng và mọi cột ngoài $S$ được thay bằng $0$. Các trị riêng của ma trận nhỏ hơn này bị chặn bởi thừa số trong bổ đề.

::: proof
Đặt $W = \frac1d A$ với ma trận kề $A$ của $G$, và gọi $P$ là ma trận đường chéo có $1$ tại các đỉnh của $S$ và $0$ tại các đỉnh khác. Gọi $\mathbf{1}$ là vectơ có mọi phần tử bằng $1$. Một hành trình từ $u$ tới $v$ gồm $t$ bước và ở lại trong $S$ có xác suất $\bigl( (PWP)^t \bigr)_{uv}$ nếu $u, v \in S$. Vậy với $z = P\mathbf{1}$ và $M = PWP$, xác suất trong bổ đề là
$$
\frac1n \langle M^t z, z \rangle \leq \frac1n c^t \|z\|^2 = c^t \mu ,
$$
trong đó $c$ là giá trị tuyệt đối lớn nhất của một trị riêng của ma trận đối xứng $M$. Theo @thm:rayleigh, ta có $c = |\langle Mf, f \rangle|$ với một $f$ nào đó có $\|f\| = 1$. Số $\langle Mf, f \rangle = \langle W P f, P f \rangle$ không thay đổi nếu ta thay $f$ bằng $Pf$, và $\|Pf\| \leq 1$. Vậy chỉ cần chặn $|\langle Wf, f \rangle|$ đối với các vectơ $f$ có độ dài $1$ và bằng $0$ ngoài $S$.

Viết $f = \frac{b}{\sqrt n} \mathbf{1} + h$ với $h$ trực giao với $\mathbf{1}$. Khi đó $b = \frac{1}{\sqrt n} \sum_{v \in S} f_v$ và $\|h\|^2 = 1 - b^2$. Theo @thm:orth-cauchy-schwarz
$$
b^2 \leq \frac1n |S| \sum_{v \in S} f_v^2 = \mu .
$$
Ta có $W\mathbf{1} = \mathbf{1}$, và $|\langle Wh, h \rangle| \leq \frac{\lambda}{d} \|h\|^2$. Do đó
$$
|\langle Wf, f \rangle| \leq b^2 + \frac{\lambda}{d}(1 - b^2) = \frac{\lambda}{d} + \Bigl(1 - \frac{\lambda}{d}\Bigr) b^2 \leq \frac{\lambda}{d} + \Bigl(1 - \frac{\lambda}{d}\Bigr) \mu .
$$
Vế phải là $\mu + \frac{\lambda}{d}(1 - \mu)$.
:::

::: example ex:inap-walk (Ba bước trên chín đỉnh)
Lấy đồ thị $G_3$ của @def:bppr-gabber-galil. Đồ thị này là $8$-chính quy trên chín cặp $(x, y)$ theo môđun $3$, và $\lambda(G_3) = 4.606$ (@sec:bppr-gabber-galil). Gọi $S$ là tập gồm bốn cặp có $x \neq 0$ và $y \neq 0$. Có $9 \cdot 8^3 = 4608$ hành trình gồm ba bước, và khi đếm, ta được $524$ hành trình ở lại trong $S$. Đó là tỉ lệ $0.1137$. Bổ đề cho cận $0.1984$. Với bốn đỉnh độc lập, xác suất là $(4/9)^4 = 0.0390$ (@fig:inap-walk).
:::

::: figure fig:inap-walk {fig=d14-inap-walk width=0.95}
Bên trái: chín đỉnh của $G_3$ và một hành trình gồm ba bước ở lại trong $S$. Bên phải: tỉ lệ các hành trình gồm $t$ bước ở lại trong $S$, cận của @lem:inap-expander-walk, và xác suất ứng với các đỉnh độc lập.
:::

## Một đồ thị của các hành trình

Trước hết hãy xét một đồ thị không có hành trình. Các đỉnh của đồ thị là các cặp gồm một mệnh đề tuyển và một phép gán các biến *của mệnh đề tuyển này* thỏa mãn mệnh đề tuyển đó. Nối hai đỉnh nếu hai mệnh đề tuyển khác nhau và hai phép gán bằng nhau trên mọi biến chung. Một clique có nhiều nhất một đỉnh cho mỗi mệnh đề tuyển, và các phép gán của clique ghép lại được thành một phép gán. Vậy số đỉnh của clique lớn nhất bằng số mệnh đề tuyển lớn nhất mà một phép gán thỏa mãn được.

::: example ex:inap-clique (Ba mệnh đề tuyển)
Với các mệnh đề tuyển $x \vee y$, $\bar y \vee z$ và $\bar x \vee z$, mỗi mệnh đề tuyển có ba phép gán thỏa mãn, nên đồ thị có chín đỉnh. Đồ thị có $13$ cạnh và ba tam giác. Các tam giác là ba phép gán thỏa mãn $xyz = 011$, $101$ và $111$. Một trong ba tam giác được vẽ trong @fig:inap-clique.
:::

::: figure fig:inap-clique {fig=d14-inap-clique width=0.8}
Đồ thị của @ex:inap-clique. Mỗi nhóm ba đỉnh ứng với một mệnh đề tuyển. Tam giác đậm là phép gán $x = 1$, $y = 0$, $z = 1$.
:::

Đồ thị này chỉ có khoảng cách giữa $1$ và $1 - \varepsilon_0$. Bây giờ hãy thay một mệnh đề tuyển bằng một hành trình qua $t + 1$ mệnh đề tuyển.

::: theorem thm:inap-clique (Một lũy thừa của số đỉnh) {lean="none: dựa trên định lý PCP, chưa có trong Mathlib"}
Có một hằng số $\delta > 0$ sao cho với mỗi $A \in \mathrm{NP}$ có một hàm, tính được trong thời gian đa thức, đưa $x$ tới một đồ thị $G$ có $N \geq 1$ đỉnh và một số $a$ với các tính chất sau. Nếu $x \in A$, thì $G$ có một clique gồm $a$ đỉnh. Nếu $x \notin A$, thì mỗi clique của $G$ có ít hơn $a/N^\delta$ đỉnh.

Vậy nếu $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán xấp xỉ nào tìm được clique với tỉ số $N^{-\delta}$ trong các đồ thị có $N$ đỉnh.
:::

::: proof
*Kế hoạch.* Các đỉnh là các hành trình gồm $t \approx \log_2 m$ bước trên một đồ thị giãn nở có các đỉnh là $m$ mệnh đề tuyển, mỗi hành trình đi cùng với một phép gán thỏa mãn mọi mệnh đề tuyển trên hành trình đó. Một clique có nhiều đỉnh cho ta một phép gán sao cho nhiều hành trình ở lại trong tập các mệnh đề tuyển mà phép gán đó thỏa mãn. Bổ đề chặn số các hành trình này.

*Đồ thị.* Gọi $\varphi_x$ là công thức của @cor:pcpg-max-three-sat với $m$ mệnh đề tuyển, và gọi $H_m$ là đồ thị giãn nở $32$-chính quy của @cor:bppr-expander-every-size trên các mệnh đề tuyển. Đánh số $32$ đầu cạnh tại mỗi mệnh đề tuyển. Đặt $t = \lceil \log_2 m \rceil$. Một hành trình được cho bởi mệnh đề tuyển đầu tiên của nó và $t$ số từ $1$ đến $32$, nên có $a = m \cdot 32^t$ hành trình. Các đỉnh của $G$ là các cặp $(w, \tau)$. Ở đây $w$ là một hành trình, và $\tau$ là một phép gán các biến có mặt trong các mệnh đề tuyển trên $w$, thỏa mãn mọi mệnh đề tuyển đó. Hai đỉnh $(w, \tau)$ và $(w', \tau')$ được nối với nhau nếu $w \neq w'$ và hai phép gán $\tau$, $\tau'$ bằng nhau trên mọi biến chung.

*Kích thước.* Mỗi mệnh đề tuyển có bảy phép gán của ba biến của mình thỏa mãn mệnh đề tuyển đó, và $\tau$ được xác định bởi các phần của nó trên $t + 1$ mệnh đề tuyển của $w$. Vì $m \leq 2^t$,
$$
N \leq m \cdot 32^t \cdot 7^{t+1} \leq 7 \cdot 448^t \leq 448^{t+1} .
$$
Số $448^t$ nhiều nhất là $448\, m^{8.81}$, nên đồ thị tính được trong thời gian đa thức.

*Clique và phép gán.* Cho $y$ là một phép gán của tất cả các biến, và gọi $S_y$ là tập các mệnh đề tuyển mà $y$ thỏa mãn. Các hành trình ở lại trong $S_y$, mỗi hành trình đi cùng với hạn chế của $y$, tạo thành một clique. Ngược lại, một clique có nhiều nhất một đỉnh cho mỗi hành trình, và các phép gán bộ phận của clique là các phần của một phép gán $y$ chung. Mọi hành trình của clique ở lại trong $S_y$. Vậy số đỉnh của clique lớn nhất bằng số lớn nhất, xét trên mọi $y$, của các hành trình ở lại trong $S_y$.

*Hai trường hợp.* Nếu $x \in A$, thì có một $y$ thỏa mãn mọi mệnh đề tuyển, và có một clique gồm $a$ đỉnh. Bây giờ cho $x \notin A$. Nếu $G$ không có đỉnh nào, hãy đưa ra thay vào đó một đồ thị gồm một đỉnh và $a = 2$. Trong trường hợp còn lại, $\mu = |S_y|/m \leq 1 - \varepsilon_0$ với mỗi $y$. Với $\lambda = 24 + 5\sqrt2$ và $d = 32$, bổ đề có thừa số
$$
\mu + \frac{\lambda}{d}(1 - \mu) = 1 - \frac{8 - 5\sqrt2}{32}(1 - \mu) \leq 1 - \frac{8 - 5\sqrt2}{32}\, \varepsilon_0 = \beta < 1 .
$$
Ta cũng có $\mu \leq 1 - \varepsilon_0 < \beta$. Vậy có ít hơn $a \beta^{t+1}$ hành trình ở lại trong $S_y$. Lấy $\delta > 0$ là một số hữu tỉ với $\delta \leq \ln(1/\beta)/\ln 448$. Khi đó $\beta^{t+1} \leq (448^{t+1})^{-\delta} \leq N^{-\delta}$.

Câu cuối của định lý là @lem:inap-gap với $c = a$, $s = a/N^\delta$ và $\rho = N^{-\delta}$. Với $\delta = p/q$, phép so sánh $K < a/N^\delta$ chính là phép so sánh $K^q N^p < a^q$ giữa các số nguyên.
:::

Số bước được chọn đúng ở chỗ mà cả hai yêu cầu gặp nhau. Với số bước là hằng số, khoảng cách vẫn là hằng số. Với nhiều hơn khoảng $\log m$ bước, đồ thị trở nên quá lớn. Nếu dùng các mệnh đề tuyển độc lập thay cho một hành trình, thì $\log_2 m$ mệnh đề tuyển sẽ cho $m^{\log_2 m}$ cách chọn, và số này không phải là một đa thức.

Hằng số $\delta$ rất nhỏ. Có thể thay hằng số này bằng mọi số nhỏ hơn $1$: với mỗi $\varepsilon > 0$, việc xấp xỉ clique lớn nhất với thừa số $N^{1 - \varepsilon}$ là $\mathrm{NP}$-khó. Håstad tìm ra kết quả này với một phép quy dẫn ngẫu nhiên hóa [@hastad1999], và Zuckerman loại bỏ các bit ngẫu nhiên [@zuckerman2007]. Ta phát biểu kết quả này mà không chứng minh. Một đỉnh đơn lẻ là một clique và có tỉ số $1/N$. Vậy nếu $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán xấp xỉ nào tốt hơn câu trả lời này với một thừa số $N^\varepsilon$ trên mọi đồ thị. Cũng có một con đường ngắn từ một tỉ số hằng số tới mọi tỉ số hằng số, nhờ các tích của một đồ thị với chính nó (@exr:inap-clique-product).

::: check chk:inap-clique
1. @lem:inap-expander-walk nói gì với $t = 0$, và với $\lambda = d$? Nêu một đồ thị và một tập $S$ sao cho đạt được cận với $\lambda = d$.
2. Trong đồ thị của @thm:inap-clique, vì sao hai đỉnh có cùng một hành trình không bao giờ được nối với nhau? Điều gì sẽ sai nếu có những cạnh như vậy?
3. Đối với tám mệnh đề tuyển của @ex:inap-eight-clauses, đồ thị không có hành trình có bao nhiêu đỉnh, và clique lớn nhất của đồ thị đó lớn đến mức nào?
:::

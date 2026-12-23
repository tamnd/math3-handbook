---
title: "Một tập có độ đo 0"
source: content/N13-harmonic-analysis/12-kakeya/03-hkk-besicovitch.md
source_hash: "02d668f3"
translator: agent
reviewed_by: ""
---

## Giới hạn của các cây

Cây có diện tích dương và chỉ có các đoạn thẳng theo các phương của một tam giác. Bây giờ ta lặp lại phép dựng bên trong những lân cận ngày càng nhỏ. Muốn vậy các tam giác không được dời đi xa.

::: lemma lem:hkk-refine (Các cây trong một lân cận) {lean="none: new; Mathlib has no such construction"}
Cho $T$ là một tam giác, $U \supset T$ là một tập mở và $\varepsilon > 0$. Có hữu hạn tam giác trong $U$ mà hợp của chúng có diện tích nhỏ hơn $\varepsilon$ và có tính chất sau. Mỗi đoạn thẳng từ đỉnh của $T$ đến một điểm của đáy có một bản tịnh tiến nối đỉnh của một trong các tam giác này với một điểm trên đáy của tam giác đó.
:::

::: proof
Cho $d > 0$ nhỏ hơn khoảng cách từ $T$ đến phần bù của $U$. Chia đáy của $T$ thành các phần có độ dài nhỏ hơn $d$, và nối các điểm chia với đỉnh. Với mỗi tam giác nhận được, áp dụng @thm:hkk-perron với $\alpha$ và $k$ sao cho thừa số trong @eq:hkk-perron nhỏ hơn $\varepsilon/|T|$. Khi đó tổng diện tích của các cây nhỏ hơn $\varepsilon$. Một tam giác mỏng dời song song với đáy, và đáy của nó luôn nằm trong một đoạn thẳng có độ dài nhỏ hơn $d$. Vậy nó dời đi một đoạn nhỏ hơn $d$ và vẫn ở trong $U$. Mỗi đoạn thẳng từ đỉnh của $T$ đến đáy nằm trong một trong các tam giác mỏng, và nó dời cùng với tam giác đó.
:::

::: theorem thm:hkk-besicovitch (Besicovitch) {lean="none: new; Mathlib has no Besicovitch sets"}
Có một tập compact có độ đo $0$ trong $\mathbb{R}^2$ chứa một đoạn thẳng đơn vị theo mọi phương.
:::

Tập cần tìm nên là một giới hạn của các cây. Nhưng giới hạn của các đoạn thẳng phải ở lại trong tập, nên ta lấy giao của các lân cận đóng co dần lại.

::: proof
Cho $T$ là tam giác có các đỉnh $(-1, 0)$, $(1, 0)$ và $(0, 1)$. Các đoạn thẳng từ $(0, 1)$ đến đáy có độ dài ít nhất là $1$. Phương của chúng là các phương tạo với trục thẳng đứng một góc không quá $\frac\pi4$.

Ta dựng các hợp hữu hạn $F_0, F_1, \dots$ của các tam giác và các tập mở bị chặn $U_0, U_1, \dots$ với
$$ F_i \subset U_i , \qquad \overline{U_{i+1}} \subset U_i , \qquad |\overline{U_i}| \le 2^{-i} \quad (i \ge 1) . $$ {#eq:hkk-nested}
Cho $F_0 = T$, và cho $U_0$ là một tập mở bị chặn chứa $T$. Nếu đã biết $F_i$ và $U_i$, ta áp dụng @lem:hkk-refine cho mỗi tam giác của $F_i$ trong $U_i$. Hợp $F_{i+1}$ của mọi tam giác mới có thể có diện tích nhỏ hơn $2^{-i-1}$. Nó là một tập con compact của $U_i$. Các $\eta$-lân cận đóng của $F_{i+1}$ giảm dần về $F_{i+1}$ khi $\eta \to 0$, và diện tích của chúng cũng vậy. Vậy với $\eta$ nhỏ, $\eta$-lân cận mở $U_{i+1}$ có các tính chất @eq:hkk-nested.

Cho $K_1 = \bigcap_i \overline{U_i}$. Tập này compact, và diện tích của nó là $0$. Cho $I$ là một đoạn thẳng từ đỉnh của $T$ đến đáy. Theo tính chất trong @lem:hkk-refine và quy nạp, $F_i$ chứa một bản tịnh tiến $I + v_i$. Các vectơ $v_i$ bị chặn, vì $U_0$ bị chặn. Vậy một dãy con hội tụ tới một vectơ $v$. Với mỗi $m$ và mọi $i \ge m$ ta có $I + v_i \subset U_i \subset \overline{U_m}$. Vì $\overline{U_m}$ đóng nên $I + v \subset \overline{U_m}$. Do đó $I + v \subset K_1$.

Vậy $K_1$ chứa một đoạn thẳng đơn vị theo mỗi phương tạo với trục thẳng đứng một góc không quá $\frac\pi4$. Hình có được khi quay $K_1$ một góc $\frac\pi2$ có các phương còn lại, và hợp của hai tập có mọi phương.
:::

Với tập $B$ này, tập $B \times [0, 1]$ là một tập Besicovitch trong $\mathbb{R}^3$ (@exr:hkk-product), và bằng cách đó ta có một tập như vậy trong mỗi $\mathbb{R}^n$ với $n \ge 2$.

::: pitfall
Chứng minh không nói rằng cây kim quay được trong $K_1$. Hai đoạn thẳng có phương gần nhau có thể ở xa nhau, vì các tam giác mỏng đã bị dời đi. Để quay cây kim ta cần những đường đi giữa chúng.
:::

## Cây kim quay

Trong tam giác mỏng $T_j$ cây kim quay được quanh đỉnh, từ cạnh này sang cạnh kia của $T_j$. Tam giác mỏng tiếp theo bắt đầu với cùng phương đó ở một chỗ khác. Vậy ta cần một đường đi giữa hai đoạn thẳng song song mà chỉ tốn ít diện tích.

::: lemma lem:hkk-pal (Phép nối Pál) {lean="none: new; Mathlib has no such construction"}
Cho $I$ và $I'$ là hai đoạn thẳng đơn vị song song trong mặt phẳng và $\eta > 0$. Có một tập compact có diện tích nhỏ hơn $\eta$ mà trong đó một cây kim có thể chuyển động liên tục từ $I$ đến $I'$.
:::

::: proof
Nếu $I$ và $I'$ nằm trên cùng một đường thẳng, cây kim đi dọc theo đường đó, và diện tích là $0$. Nếu không, cho $h$ là khoảng cách giữa hai đường thẳng song song, và cho $0 < \varphi < \min(\eta, \frac\pi2)$. Lấy một đường thẳng thứ ba cắt đường thứ nhất tại một điểm $A$ và cắt đường thứ hai tại một điểm $A'$, với góc $\varphi$. Cây kim đi trên đường thứ nhất cho đến khi một đầu ở $A$. Nó quay một góc $\varphi$ quanh $A$ và đi dọc theo đường thứ ba cho đến khi chính đầu đó ở $A'$. Nó quay ngược lại một góc $\varphi$ quanh $A'$, rồi đi trên đường thứ hai đến $I'$. Các đoạn thẳng có diện tích $0$. Mỗi hình quạt trong hai hình quạt bán kính $1$ có diện tích $\frac\varphi2$ (@fig:hkk-pal).
:::

::: figure fig:hkk-pal {fig=n13-hkk-pal width=0.9}
Một phép nối Pál với $\varphi = 12^\circ$ giữa hai cây kim trên hai đường thẳng song song. Diện tích của hai hình quạt là $\varphi = 0.209$. Một góc nhỏ hơn cần đường đi dài hơn giữa hai đường thẳng, nhưng tốn ít diện tích hơn.
:::

::: theorem thm:hkk-needle (Cây kim trong một diện tích nhỏ) {lean="none: new; Mathlib has no such construction"}
Với mỗi $\varepsilon > 0$ có một tập compact có diện tích nhỏ hơn $\varepsilon$ với tính chất sau. Một cây kim đơn vị có thể chuyển động liên tục trong tập đó sao cho cuối cùng hai đầu của nó đã đổi chỗ cho nhau.
:::

::: proof
Cho $T$ là tam giác trong chứng minh của @thm:hkk-besicovitch. Nó có chiều cao $1$ và có góc vuông tại đỉnh. Theo @thm:hkk-perron có một cây $T_1, \dots, T_N$ của $T$ với $N = 2^k$ và có diện tích nhỏ hơn $\frac\varepsilon4$. Hình quạt bán kính $1$ của $T_j$ tại đỉnh $V_j$ nằm trong $T_j$, vì chiều cao của $T_j$ là $1$. Vậy cây kim quay được trong $T_j$ từ cạnh trái sang cạnh phải, với một đầu ở $V_j$.

Cạnh phải của $T_j$ và cạnh trái của $T_{j+1}$ là các bản tịnh tiến của cùng một đoạn thẳng của $T$. Vậy theo @lem:hkk-pal một cây kim có thể đi từ cạnh phải của $T_j$ sang cạnh trái của $T_{j+1}$ trong một tập có diện tích nhỏ hơn $\frac{\varepsilon}{4N}$. Với $N - 1$ phép nối như vậy, cây kim quay một góc $\frac\pi2$ trong một tập $K_1$ có diện tích nhỏ hơn $\frac\varepsilon2$.

Cho $K_2$ là hình có được khi quay $K_1$ một góc $\frac\pi2$. Vị trí cuối trong $K_1$ song song với vị trí đầu trong $K_2$, và đầu kim ở đỉnh của $T_N$ ứng với đầu kim ở đỉnh thứ nhất. Vậy một phép nối dẫn từ $K_1$ sang $K_2$. Sau $K_2$ cây kim đã quay một góc $\pi$. Một phép nối cuối cùng đưa nó về đường thẳng của vị trí ban đầu, với hai đầu đã đổi chỗ. Cả hai phép nối này có thể có diện tích nhỏ đến mức tổng diện tích nhỏ hơn $\varepsilon$.
:::

Với chuyển động như vậy của cây kim, không có tập nào có độ đo $0$ (@exr:hkk-pal). Cây kim phải quét một diện tích dương nào đó khi nó quay, và chỉ có cận dưới đúng của các diện tích là $0$.

::: check chk:hkk-besicovitch
1. Chứng minh của @thm:hkk-besicovitch dùng ở đâu việc các $\overline{U_i}$ đóng và lồng nhau?
2. Vì sao @lem:hkk-refine trước hết chia $T$ thành các tam giác có đáy ngắn?
3. Đường đi dọc theo đường thẳng thứ ba dài bao nhiêu trong một phép nối với $h = 1$ và $\varphi = 0.001$?
4. Tập $K_1$ của chứng minh thứ nhất có liên thông không nếu mọi $F_i$ liên thông?
:::

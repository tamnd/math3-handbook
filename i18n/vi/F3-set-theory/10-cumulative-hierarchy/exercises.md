---
title: Bài tập
source: content/F3-set-theory/10-cumulative-hierarchy/exercises.md
source_hash: "64d9bbbb"
translator: agent
reviewed_by: ""
---

::: exercise exr:cum-list-stages {level=1}
Liệt kê các phần tử của $V_2$ và của $V_3$, và cho mã Ackermann của mỗi phần tử. Vẽ các phần tử của $V_3$ thành cây.
:::

::: exercise exr:cum-small-ranks {level=1}
Tìm hạng của mỗi tập.

1. $\{\{\{\emptyset\}\}\}$.
2. $\{\emptyset, \{\emptyset, \{\emptyset\}\}\}$.
3. $\{5, \{3\}\}$, trong đó $3$ và $5$ là các số von Neumann.
4. $\{\omega\}$ và $\omega + 1$.
5. $\omega \times \omega$.
:::

::: exercise exr:cum-v4-size {level=1}
$V_4$ có bao nhiêu phần tử? Bao nhiêu phần tử trong số đó có hạng đúng bằng $3$? Bao nhiêu phần tử của $V_5$ có đúng hai phần tử?
:::

::: exercise exr:cum-stage-transitive {level=2}
Chứng minh rằng một tập $x$ bắc cầu đúng khi $\mathcal{P}(x)$ bắc cầu. Dùng điều này để đưa ra một chứng minh thứ hai cho phần 1 của @prop:cum-stage-transitive.
:::

::: exercise exr:cum-rank-powerset {level=2}
Chứng minh rằng $\operatorname{rank}(\mathcal{P}(x)) = \operatorname{rank}(x) + 1$, rằng $\operatorname{rank}(\bigcup x) \le \operatorname{rank}(x)$, và rằng $\operatorname{rank}(\{x\}) = \operatorname{rank}(x) + 1$. Cho một tập $x$ với $\operatorname{rank}(\bigcup x) = \operatorname{rank}(x)$.
:::

::: exercise exr:cum-subset-rank {level=2}
Chứng minh rằng $x \subseteq V_\alpha$ đúng khi $\operatorname{rank}(x) \le \alpha$. Suy ra rằng $x \subseteq y$ kéo theo $\operatorname{rank}(x) \le \operatorname{rank}(y)$, và rằng $\operatorname{rank}(V_\alpha) = \alpha$.
:::

::: exercise exr:cum-v-omega-countable {level=2}
Chứng minh rằng $V_\omega$ đếm được, mà không dùng tiên đề chọn. Sau đó chứng minh rằng $|V_{\omega + \alpha}| = \beth_\alpha$ với mỗi số thứ tự $\alpha$. Ở bước nào bạn cần tiên đề chọn?
:::

::: exercise exr:cum-compute-sizes {level=2 compute=true}
Dùng @alg:cum-stage để tính $|V_n|$ với $n \le 5$. Với mỗi $n \le 5$, đếm các phần tử của $V_n$ theo từng hạng, và so sánh với $|V_{r+1}| - |V_r|$.
:::

::: exercise exr:cum-compute-rank {level=2 compute=true}
Dùng @alg:cum-rank để tính hạng của các tập có mã từ $0$ đến $20$, và của các mã $1000$, $65535$ và $2^{40}$. Với những mã $c$ nào thì $\operatorname{rank}(c)$ bằng độ dài bit của $c$?
:::

::: exercise exr:cum-compute-closure {level=2 compute=true}
Dùng @alg:cum-transitive-closure để tính $\operatorname{TC}(x)$ với các mã $x = 4, 16, 100, 1000$. Những mã nào nhỏ hơn $64$ là bắc cầu? So sánh chúng với mã của các số von Neumann $0, 1, 2, 3, 4$.
:::

::: exercise exr:cum-foundation-converse {level=3}
Làm việc trong ZF không có tiên đề chính quy, và đặt $\mathrm{WF} = \bigcup_\alpha V_\alpha$. Chứng minh rằng tiên đề chính quy đúng khi và chỉ khi mỗi tập thuộc $\mathrm{WF}$. Một chiều là @thm:cum-foundation-hierarchy; với chiều kia, hãy chỉ ra rằng mỗi tập khác rỗng gồm các phần tử của $\mathrm{WF}$ có một phần tử có hạng nhỏ nhất.
:::

::: exercise exr:cum-omega-one {level=3}
Chứng minh rằng $V_{\omega_1}$ không phải là một mô hình của tiên đề thay thế. Dùng các quan hệ trên $\omega$ sắp thứ tự tốt nó: mỗi quan hệ như thế là một phần tử của $V_{\omega + 2}$, và kiểu thứ tự của nó là một số thứ tự đếm được.
:::

::: exercise exr:cum-inaccessible-model {level=3}
Cho $\kappa$ không đạt tới được.

1. Viết ra chứng minh của tiên đề tập lũy thừa và của sơ đồ thay thế trong $V_\kappa$, và nói mỗi tính chất của $\kappa$ được dùng ở đâu.
2. Cho $\kappa$ là một bản số không đếm được sao cho $V_\kappa$ là một mô hình của ZFC. Chứng minh rằng $\kappa$ là một bản số giới hạn mạnh.
:::

::: exercise exr:cum-reflection-one {level=3}
Cho $\psi(x, y)$ là một công thức có mọi lượng từ đều bị chặn, và đặt $\varphi(x) = \exists y\, \psi(x, y)$. Chứng minh @thm:cum-reflection chỉ cho $\varphi$, bằng lập luận khép kín nhưng không quy nạp theo công thức. Sau đó chỉ ra rằng các số thứ tự giới hạn $\alpha$ có tính chất khép kín đối với $\varphi$ tạo thành một lớp đóng: một giới hạn của các số thứ tự như thế cũng có tính chất đó.
:::

::: exercise exr:cum-zermelo-paper {level=4 source=zermelo1930}
Bài báo năm 1930 của Zermelo dựng phân cấp tích lũy trên một tập các urelement, tức là các đối tượng không phải là tập, và tên bài báo nhắc đến “các số biên” (Grenzzahlen). Hãy đọc bài báo và giải thích các số biên của nó liên hệ thế nào với các bản số không đạt tới được của @def:cum-inaccessible và với @thm:cum-inaccessible-model.
:::

::: exercise exr:cum-levy-paper {level=4 source=levy1960}
Bài báo năm 1960 của Lévy nghiên cứu các nguyên lý phản chiếu và các sơ đồ tiên đề về tính vô hạn mạnh. Hãy phát biểu một trong các nguyên lý của nó, và so sánh với @thm:cum-reflection: cái nào trong hai cái là một định lý của ZF, và cái nào là một tiên đề mới?
:::

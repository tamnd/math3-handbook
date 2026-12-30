---
title: "Cận này chặt đến mức nào?"
source: content/D9-boolean-functions/07-influences-and-juntas/07-kkln-sharp.md
source_hash: "2165b379"
translator: agent
reviewed_by: ""
---

Định lý Friedgut đặt một cận $27^{I/\varepsilon}$ cho số bit. Một hàm mũ của $\mathbf{I}[f]$ có cần thiết không, hay một chứng minh tốt hơn sẽ cho một đa thức? Hàm bộ lạc trả lời câu hỏi này. Tổng độ ảnh hưởng của nó nhỏ hơn độ rộng $w$ của nó, nhưng mỗi hàm gần nó phải đọc gần như tất cả $m \ge 2^w$ bit của nó.

## Hàm bộ lạc cần gần như tất cả các bit của nó

::: proposition prop:kkln-sharp (Hàm bộ lạc ở xa các junta nhỏ) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $w \ge 2$, cho $s = s_w$ như trong @prop:infl-tribes, cho $m = ws$, và cho $f = \operatorname{Tribes}_{w,s}$ trên $m$ bit. Cho $\varepsilon > 0$, và cho $g \colon \{-1, 1\}^m \to \{-1, 1\}$ chỉ phụ thuộc vào các bit trong $J$, với $\Pr[f \ne g] \le \varepsilon$. Khi đó:

1. $|J| \ge (1 - 14 \varepsilon) \, m$;
2. $\mathbf{I}[f] < w$ và $m \ge 2^w$, nên với $\varepsilon \le \frac{1}{28}$ ta có $|J| \ge \frac{1}{2} m > 2^{\mathbf{I}[f] - 1}$.
:::

::: proof
Đặt $q = 1 - 2^{-w}$. Gọi một bộ lạc là *bị cắt* nếu nó có một bit bên ngoài $J$, cho $t$ là số bộ lạc bị cắt, và trong mỗi bộ lạc bị cắt $T$ chọn một bit $b_T \notin J$. Cho $P_T$ là biến cố mà $w - 1$ bit còn lại của $T$ bằng $-1$ và không có bộ lạc nào khác $T$ có tất cả các bit bằng $-1$. Khi đó $\Pr[P_T] = 2^{1 - w} q^{s - 1}$, vì các bộ lạc độc lập với nhau.

Biến cố $P_T$ không phụ thuộc vào $x_{b_T}$, và trên $P_T$ giá trị $f(x)$ là $x_{b_T}$. Hàm $g$ không phụ thuộc vào $x_{b_T}$. Vậy ánh xạ đổi $x_{b_T}$ ghép các điểm của $P_T$ thành từng cặp, và trong mỗi cặp $f$ khác $g$ tại đúng một điểm. Đặt $E = \{f \ne g\}$. Khi đó $\Pr[E \cap P_T] = \frac{1}{2} \Pr[P_T] = 2^{-w} q^{s - 1}$.

Với hai bộ lạc bị cắt $T \ne T'$, biến cố $P_T \cap P_{T'}$ cố định $w - 1$ bit của mỗi bộ lạc, buộc $x_{b_T} = x_{b_{T'}} = 1$, và đòi hỏi $s - 2$ bộ lạc còn lại không có tất cả các bit bằng $-1$. Vậy $\Pr[P_T \cap P_{T'}] = 4^{-w} q^{s - 2}$. Với $t \ge 2$, bất đẳng thức Bonferroni (@thm:bonferroni), lấy đến các cặp, cho biết rằng $\Pr[\bigcup_T E \cap P_T]$ ít nhất bằng tổng các xác suất trừ đi tổng theo các cặp. Với $t = 1$, đây là một đẳng thức. Do đó

$$ \begin{aligned} \Pr[f \ne g] &\ge t \, 2^{-w} q^{s - 1} - \tbinom{t}{2} 4^{-w} q^{s - 2} \\ &= t \, 2^{-w} q^{s - 2} \bigl( q - (t - 1) \, 2^{-w - 1} \bigr) . \end{aligned} $$ {#eq:kkln-sharp}

Phần 1. Nếu $t = 0$, thì cả $m$ bit đều nằm trong $J$. Cho $t \ge 1$. Theo @prop:infl-tribes, $t \le s \le 2^w \ln 2$, nên $(t - 1) 2^{-w - 1} < \frac{1}{2} \ln 2 < 0.3466$. Ngoài ra $q \ge \frac{3}{4}$, và theo cùng mệnh đề đó $q^{s - 2} \ge q^s = \Pr[f = 1] \ge \frac{1}{2}$. Vậy @eq:kkln-sharp cho $\Pr[f \ne g] > \frac{1}{2} \cdot 0.4034 \cdot t \, 2^{-w} > 0.2017 \, t \, 2^{-w}$. Cận dưới của $s$ trong @prop:infl-tribes cho $2^w < (s + 1 + \ln 2)/\ln 2$, và $s \ge 2$ vì $s > 3 \ln 2 - 1$. Vậy $2^{-w} > \ln 2/(1.8466 \, s) > 0.3753/s$, và

$$ \varepsilon \ge \Pr[f \ne g] > 0.075 \, t/s . $$

Vậy $t < 13.4 \, \varepsilon s$. Có $s - t$ bộ lạc không bị cắt, và chúng nằm trong $J$, nên $|J| \ge w (s - t) > (1 - 13.4 \, \varepsilon) \, m$.

Phần 2. Theo @prop:infl-tribes, $\operatorname{Inf}_i[f] < 2^{-w}/q^2$, nên $\mathbf{I}[f] < m \, 2^{-w}/q^2 \le w \ln 2/q^2$. Với $w \ge 3$, ta có $q \ge \frac{7}{8}$ và $\ln 2/q^2 < 0.906$. Với $w = 2$, ta có $s = 2$ và $\mathbf{I}[f] = 4 \cdot \frac{3}{8} = 1.5$. Trong cả hai trường hợp, $\mathbf{I}[f] < w$. Với $w = 2$, $m = 4 = 2^w$. Với $w \ge 3$, $m \ge 3s > 3 \ln 2 \, (2^w - 1) - 3 > 2^w$. Khi đó $\varepsilon \le \frac{1}{28}$ và phần 1 cho $|J| \ge \frac{1}{2} m \ge 2^{w - 1} > 2^{\mathbf{I}[f] - 1}$.
:::

Vậy với một $\varepsilon \le \frac{1}{28}$ cố định, mỗi junta $\varepsilon$-gần $\operatorname{Tribes}_{w,s}$ có nhiều hơn $2^{\mathbf{I}[f] - 1}$ bit, trong khi @thm:kkln-friedgut cho không quá $27^{\mathbf{I}[f]/\varepsilon}$. Với $\varepsilon$ cố định, số mũ phải tuyến tính theo $\mathbf{I}[f]$, và một chứng minh tốt hơn chỉ có thể thay đổi thừa số hằng của nó. Hằng số $14$ của phần 1 không phải là hằng số tốt nhất. Với $t = 1$, cận @eq:kkln-sharp đạt được: hàm tốt nhất của các bit trong $J$ chỉ khác $f$ trên $P_T$, và $2^{-w} q^{s - 1}$ gần $(\ln 2)/(2s)$.

## Một ví dụ chi tiết

Lấy $w = 4$. Khi đó $s = 10$, $m = 40$, $q = \frac{15}{16}$, $\Pr[f = 1] = q^{10} \approx 0.5245$, và $\mathbf{I}[f] = 40 \cdot 2^{-3} q^9 \approx 2.7972$. Bỏ đi các bit theo ba cách, mỗi cách trong hai cách đầu bỏ $10$ bit, và lấy hàm tốt nhất của các bit còn lại, như trong @prop:kkln-best-junta. Hàm Go `TribesCut` tính chính xác khoảng cách của nó.

| các bit bị bỏ | $t$ | khoảng cách của $g$ tốt nhất | cận @eq:kkln-sharp |
| --- | --- | --- | --- |
| một bit của mỗi bộ lạc | $10$ | $0.261385$ | $0.244748$ |
| $4$, $4$ và $2$ bit của ba bộ lạc | $3$ | $0.112040$ | $0.097899$ |
| cả một bộ lạc | $1$ | $0.034964$ | $0.034964$ |

Dòng cuối chỉ bỏ $4$ bit. Việc bỏ một phần tư số bit gây ra khoảng cách trên $0.26$ khi các bit này trải ra trên tất cả các bộ lạc. Cận gần giá trị thật ở cả ba dòng.

@fig:kkln-close cho thấy khoảng cách nhỏ nhất với mỗi kích thước của $J$ trên $15$ bit. Ba hàm là $\operatorname{Tribes}_{3,5}$, $\operatorname{Maj}_{15}$ và một công thức đọc một lần (read-once formula) $\varphi$ mà một chương trình đã chọn ngẫu nhiên. Với $\wedge$ là AND và $\vee$ là OR, và $-1$ là “đúng”, công thức đó là

$$ \begin{aligned} \varphi = x_{12} \wedge \bigl( & (x_2 \wedge (x_1 \vee (x_8 \wedge x_{10}))) \\ & \vee (x_3 \wedge x_6 \wedge x_{13} \wedge x_{15}) \vee (x_5 \wedge x_{14}) \\ & \vee (x_4 \wedge x_7) \vee (x_9 \wedge x_{11}) \bigr) . \end{aligned} $$

Ở đây $\operatorname{Inf}_{12}[\varphi] \approx 0.7281$ và $\mathbf{I}[\varphi] \approx 1.5916$. Hằng số tốt nhất có khoảng cách $0.364$, và hàm tốt nhất của một bit dùng $x_{12}$ và có khoảng cách $0.136$. Đường cong của hàm bộ lạc nằm ngang tại $2401/32768 = 2^{-3} (7/8)^4$ từ $k = 12$ đến $k = 14$: đây là trường hợp $t = 1$ của chứng minh. Hàm Go `BestBySize` thử cả $2^{15}$ tập $J$.

::: figure fig:kkln-close {fig=d9-kkln-close width=0.85}
Khoảng cách từ $f$ đến hàm tốt nhất của $k$ bit của nó, với $k = 0, \dots, 15$. Với hàm đa số, khoảng cách chỉ giảm tại các $k$ lẻ. Với hàm bộ lạc, khoảng cách giữ nguyên ở $0.073$ từ $k = 12$ đến $14$, khi chỉ có một bộ lạc bị cắt. Công thức $\varphi$ có khoảng cách không quá $0.136$ đến một hàm của một bit.
:::

## Một cận từ phần đuôi

Chứng minh của @thm:kkln-friedgut chỉ dùng tổng độ ảnh hưởng để làm cho trọng lượng ở các bậc lớn hơn $k$ nhỏ. Nếu bạn biết phần đuôi, bạn có thể bỏ qua bước đó.

::: proposition prop:kkln-tail (Junta từ một đuôi nhỏ) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ không phải hằng, cho $k \ge 1$ và $0 < \varepsilon \le 1$, và cho $W^{> k}[f] \le \varepsilon$. Đặt $I = \mathbf{I}[f]$, $\tau = \varepsilon^2 \, 9^{1 - k}/I^2$ và $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Khi đó $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ là $\varepsilon$-gần $f$, và $|J| \le I^3 \, 9^{k - 1}/\varepsilon^2$.
:::

::: proof
Hàm $f$ không phải hằng, nên $I > 0$ và $\tau$ xác định. Theo @lem:kkln-outside-weight, các tập $S \not\subseteq J$ với $|S| \le k$ mang trọng lượng không quá $3^{k - 1} \tau^{1/2} I = \varepsilon$, và $|J| \le I/\tau = I^3 \, 9^{k - 1}/\varepsilon^2$. Theo giả thiết, các tập với $|S| > k$ mang trọng lượng không quá $\varepsilon$. Vậy $\sum_{S \not\subseteq J} \hat{f}(S)^2 \le 2 \varepsilon$, và @eq:kkln-best-junta cho khoảng cách $\varepsilon$.
:::

Theo Bước 1 của chứng minh của @thm:kkln-friedgut, giả thiết đúng với $k = \lceil I/\varepsilon \rceil - 1$ khi $I > \varepsilon$. Vậy mệnh đề này chứa định lý đó. Nó cho nhiều hơn khi đuôi giảm nhanh hơn $I/(k + 1)$, chẳng hạn với một hàm có bậc thấp.

## Các giả thiết yếu hơn

Bourgain đã chứng minh rằng đuôi của một hàm Boole không thể nhỏ hơn nhiều so với $k^{-1/2}$, trừ khi $f$ gần một junta [@bourgain2002]. Ta chỉ nêu dạng không chính thức mà Dinur, Friedgut, Kindler và O'Donnell thuật lại: một hàm Boole $f$ phải thỏa mãn $W^{> k}[f] > k^{-1/2 - o(1)}$, trừ khi nó gần một junta [@dinurfriedgutkindlerodonnell2007, Section 1.1]. Bài báo đó cũng nhắc đến công trình của Kindler và Safra về cùng câu hỏi, và nó nêu hàm đa số là gần với trường hợp cực biên. Ta không chứng minh các kết quả này ở đây.

Với các hàm có giá trị trong $[-1, 1]$, đuôi có thể nhỏ hơn nhiều. Định lý sau không được chứng minh ở đây. Trong định lý, $f$ là một $(\varepsilon, j)$-junta nếu có một hàm thực $g$ phụ thuộc vào không quá $j$ tọa độ với $\mathbb{E}(f - g)^2 \le \varepsilon$.

::: theorem thm:kkln-dfko (Dinur, Friedgut, Kindler và O'Donnell) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Có một hằng số tuyệt đối $C$ với tính chất sau. Cho $f \colon \{-1, 1\}^n \to [-1, 1]$, $k \ge 2$ và $\varepsilon > 0$, và cho $\sum_{|S| > k} \hat{f}(S)^2 \le \exp(-C k^2 \ln k/\varepsilon)$. Khi đó $f$ là một $(\varepsilon, 2^{C k}/\varepsilon^2)$-junta.
:::

Đây là Định lý 1 của [@dinurfriedgutkindlerodonnell2007]. Bài báo viết $O(\cdot)$ thay cho $C$ và cho phép $k \ge 1$. Ta lấy $k \ge 2$, để $\ln k > 0$ và một hằng số dùng được cho cả hai chỗ. Theo Định lý 2 của họ, kết quả này là chặt, có thể trừ thừa số $\ln k$, như bài báo nói. Hãy so sánh đuôi $k^{-1/2}$ của các hàm Boole với $\exp(-C k^2 \ln k/\varepsilon)$ ở đây.

::: check chk:kkln-sharp

1. Với $\operatorname{Tribes}_{3,5}$, hàm tốt nhất của $12$ bit có khoảng cách $2401/32768$. Nó bỏ đi $3$ bit nào, và tại sao khoảng cách vẫn như vậy với $13$ và $14$ bit?
2. Trong chứng minh của @prop:kkln-sharp, tại sao $P_T$ đòi hỏi không có bộ lạc nào khác có tất cả các bit bằng $-1$?
3. Lấy $k = 1$ trong @prop:kkln-tail. Nó cho gì, và nó so với @thm:hypc-fkn như thế nào?
:::

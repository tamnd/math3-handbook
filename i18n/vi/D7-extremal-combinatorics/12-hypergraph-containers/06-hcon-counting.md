---
title: "Phép đếm và cấu trúc điển hình"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/06-hcon-counting.md
source_hash: "dce1fd14"
translator: agent
reviewed_by: ""
---

## Số đồ thị không chứa H

Bây giờ ta có thể trả lời câu hỏi của @sec:hcon-opening, và không chỉ cho tam giác. Một đồ thị $H$ không có cạnh thì không đáng quan tâm: với $n \ge v(H)$, mỗi đồ thị trên $[n]$ đều chứa nó.

::: theorem thm:hcon-count (Số đồ thị không chứa $H$)
Cho $H$ là một đồ thị có ít nhất một cạnh, và gọi $F_n(H)$ là số đồ thị trên $[n]$ không chứa $H$. Khi đó
$$ F_n(H) = 2^{\operatorname{ex}(n, H) + o(n^2)} \qquad (n \to \infty) . $$
:::

::: proof
*Cận dưới.* Lấy một đồ thị trên $[n]$ không chứa $H$ và có $\operatorname{ex}(n, H)$ cạnh. Tất cả $2^{\operatorname{ex}(n, H)}$ đồ thị con của nó trên $[n]$ đều không chứa $H$. Vậy $F_n(H) \ge 2^{\operatorname{ex}(n, H)}$ với mọi $n$.

*Cận trên, nếu $H$ có một đỉnh bậc ít nhất là 2.* Cho $\varepsilon > 0$. Ta dùng @cor:hcon-few-edges. Mỗi đồ thị trên $[n]$ không chứa $H$ là đồ thị con của một container $f(S)$ có không quá $(\pi(H) + \varepsilon) \binom n2$ cạnh, và $S$ có không quá $C n^{2 - 1/m}$ cạnh với $m = m_2(H)$. Như trong chứng minh của @cor:hcon-number, có không quá $n^{2C n^{2-1/m}}$ container. Theo @prop:esst-density-exists, ta có $\pi(H) \binom n2 \le \operatorname{ex}(n, H)$. Vậy với mọi $n$ đủ lớn
$$ \log_2 F_n(H) \le 2 C n^{2 - 1/m} \log_2 n + \operatorname{ex}(n, H) + \varepsilon \binom n2 \le \operatorname{ex}(n, H) + \varepsilon n^2 . $$
Ở đây $\varepsilon$ là một số dương bất kỳ, và từ đó suy ra khẳng định.

*Cận trên, nếu bậc lớn nhất của $H$ là 1.* Khi đó $H$ gồm $s \ge 1$ cạnh rời nhau và có thể có thêm các đỉnh cô lập. Cho $n \ge v(H)$ và cho $G$ là một đồ thị trên $[n]$ không chứa $H$. Khi đó $G$ không có $s$ cạnh rời nhau. Lấy một tập lớn nhất gồm các cạnh rời nhau trong $G$. Tập này có không quá $s - 1$ phần tử, và mỗi cạnh của $G$ có đỉnh chung với một trong các cạnh đó. Vậy có một tập $Q$ gồm không quá $2s - 2$ đỉnh giao với mọi cạnh của $G$. Có không quá $n^j$ tập gồm $j$ đỉnh, nên có không quá $(2s-1)\, n^{2s-2}$ cách chọn $Q$. Với một $Q$ cho trước, có không quá $(2s-2) n$ cặp giao với $Q$. Do đó
$$ F_n(H) \le (2s-1)\, n^{2s - 2}\, 2^{(2s-2) n} = 2^{o(n^2)} . $$
Số $\operatorname{ex}(n, H)$ không âm, nên từ đó suy ra cận trên.
:::

Với tam giác, ta có $\operatorname{ex}(n, K_3) = \lfloor n^2/4 \rfloor$. Vậy cả hai dãy trong @fig:hcon-counts đều tiến đến $\frac12$. P. Erdős, P. Frankl và V. Rödl chứng minh @thm:hcon-count năm 1986 bằng bổ đề chính quy [@erdosfranklrodl1986].

::: remark rem:hcon-bipartite
Cho $H$ là một đồ thị hai phía. Khi đó $\operatorname{ex}(n, H) = o(n^2)$, và định lý chỉ nói rằng $F_n(H) = 2^{o(n^2)}$. Số hạng sai số có thể lớn hơn nhiều so với $\operatorname{ex}(n, H)$. Với $H = C_4$, cận $2^{C n^{3/2}}$ trong @thm:hcon-c4-free tốt hơn hẳn. Để có một cận như vậy từ các container, ta cần một cận cho số bản sao phụ thuộc vào số cạnh của container [@morrissaxton2016].
:::

## Dạng điển hình của đồ thị không chứa tam giác

Một đồ thị điển hình trong số các đồ thị không chứa tam giác trông như thế nào? Với $n = 7$, khoảng 77 phần trăm số đồ thị này là đồ thị hai phía. Với $n$ lớn, ta chứng minh một tính chất yếu hơn cho gần như tất cả các đồ thị này. Một đồ thị là *$t$-gần đồ thị hai phía* nếu ta có thể xóa không quá $t$ cạnh của nó để còn lại một đồ thị hai phía. Mỗi đồ thị con của một đồ thị có tính chất này cũng có tính chất này.

::: theorem thm:hcon-typical (Hầu hết các đồ thị không chứa tam giác gần như là đồ thị hai phía)
Cho $\varepsilon > 0$. Trong số các đồ thị trên $[n]$ không chứa tam giác, tỉ lệ các đồ thị $\varepsilon n^2$-gần đồ thị hai phía tiến đến 1 khi $n \to \infty$.
:::

::: proof
Đặt $\eta = \frac{\varepsilon}{2}$ và $\varepsilon' = \frac{\varepsilon}{12}$. Ta có thể giả sử $\eta < \frac14$. Ta dùng @thm:hcon-containers cho $H = K_3$ với $\varepsilon'$ thay cho $\varepsilon$. Ở đây $m_2(K_3) = 2$. Vậy có không quá $n^{C' n^{3/2}}$ container sao cho mỗi đồ thị trên $[n]$ không chứa tam giác nằm trong một container, và mỗi container có ít hơn $\varepsilon' n^3$ tam giác.

Cho $W$ là một container có $m$ cạnh, và gọi $D$ là số nhỏ nhất các cạnh cần xóa để $W$ trở thành đồ thị hai phía. Theo @lem:tstb-far, đồ thị $W$ có ít nhất $\frac n6 \big( m + D - \frac{n^2}{4} \big)$ tam giác. Do đó
$$ D < \frac{n^2}{4} - m + 6 \varepsilon' n^2 . $$ {#eq:hcon-near}

*Các container có nhiều cạnh.* Nếu $m \ge \big( \frac14 - \eta \big) n^2$, thì $D < (\eta + 6 \varepsilon') n^2 = \varepsilon n^2$. Vậy $W$ là $\varepsilon n^2$-gần đồ thị hai phía, và mọi đồ thị con của $W$ cũng vậy.

*Các container có ít cạnh.* Tất cả các container với $m < \big( \frac14 - \eta \big) n^2$ cùng nhau chứa không quá
$$ n^{C' n^{3/2}} \cdot 2^{(1/4 - \eta) n^2} = 2^{(1/4 - \eta) n^2 + o(n^2)} $$
đồ thị. Có ít nhất $2^{\lfloor n^2/4 \rfloor}$ đồ thị trên $[n]$ không chứa tam giác. Vậy tỉ lệ các đồ thị trong số đó nằm trong các container có ít cạnh không vượt quá $2^{-\eta n^2 + o(n^2)}$, và tỉ lệ này tiến đến 0. Mọi đồ thị còn lại trong số đó đều là $\varepsilon n^2$-gần đồ thị hai phía.
:::

Chứng minh này dùng việc các container có ít tam giác, chứ không chỉ có ít cạnh. Một container có thể chứa tam giác, nên chỉ có định lý ổn định cho các đồ thị không chứa tam giác thì không đủ. @lem:tstb-far cho phép có một ít tam giác. Chứng minh của bổ đề ấy là một phép đếm, nên các số trong @eq:hcon-near là tường minh.

Còn có một kết quả mạnh hơn: hầu hết các đồ thị không chứa tam giác là đồ thị hai phía. P. Erdős, D. Kleitman và B. Rothschild chứng minh điều này năm 1976 (xem [@baloghmorris2018]). Trong bảng của @sec:hcon-opening, tỉ lệ các đồ thị hai phía giảm từ 1 xuống 0.77. Theo định lý của họ, cuối cùng tỉ lệ này tiến đến 1. Vậy các trường hợp nhỏ có thể đánh lừa ta.

::: check chk:hcon-counting
1. Cho $H = K_4$. @thm:hcon-count nói gì về $\log_2 F_n(K_4) / n^2$ khi $n \to \infty$?
2. Một container có $m = 0.24\, n^2$ cạnh và không quá $0.001\, n^3$ tam giác. Theo @eq:hcon-near, container này gần đồ thị hai phía đến mức nào?
3. Tại sao các container có ít cạnh không ảnh hưởng gì trong chứng minh của @thm:hcon-typical?
:::

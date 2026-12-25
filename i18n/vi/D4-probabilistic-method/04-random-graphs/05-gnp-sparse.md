---
title: Đồ thị ngẫu nhiên thưa
source: content/D4-probabilistic-method/04-random-graphs/05-gnp-sparse.md
source_hash: "0cb31d1c"
translator: agent
reviewed_by: ""
---

Bây giờ đặt $p = c/n$ với một hằng số $c > 0$, khi đó bậc của một đỉnh dần tới phân phối Poisson với trung bình $c$ theo @thm:poisson-limit. Mục này xét trường hợp $c < 1$, và các chu trình ngắn với mọi $c$.

## Thành phần nhỏ và ít chu trình

Một tập $S$ gồm $k$ đỉnh là một thành phần cây khi nó mang một trong $k^{k - 2}$ cây và không có cặp nào khác chạm $S$ là cạnh. Vậy với $k$ cố định, số trung bình các thành phần cây có $k$ đỉnh là
$$ \binom{n}{k} k^{k - 2} p^{k - 1} (1 - p)^{k(n - k) + \binom{k}{2} - k + 1} \sim n \, \frac{k^{k - 2} c^{k - 1} e^{-ck}}{k!} , $$ {#eq:gnp-tree-components}
và nhân nó với $k/n$ ta được các chấm của @fig:gnp-sparse.

::: figure fig:gnp-sparse {fig=d4-gnp-sparse width=1}
Một mẫu của $G(1000, 0.5/1000)$ (hạt giống 2026). (a) Tám thành phần lớn nhất, tất cả đều là cây. (b) Tỉ lệ các đỉnh nằm trong các thành phần có $k$ đỉnh (cột) so với giới hạn $k^{k - 1} c^{k - 1} e^{-ck} / k!$ (chấm).
:::

::: theorem thm:gnp-subcritical (Pha dưới tới hạn) {lean="none: exploration of components and branching estimates; the proof is long"}
Cho $0 < c < 1$, đặt $p = c/n$ và $\alpha = c - 1 - \ln c$. Khi đó $\alpha > 0$, và với mọi hằng số $K > 1/\alpha$, whp

1. mọi thành phần của $G(n, p)$ có nhiều nhất một chu trình, và
2. mọi thành phần của $G(n, p)$ có nhiều nhất $K \ln n$ đỉnh.
:::

Chứng minh trước hết loại bỏ các thành phần có hai chu trình, rồi chỉ ra rằng không có thành phần nào có nhiều nhất một chu trình mà lại lớn. Với $c$ gần 1, bước thứ hai cần các cặp bên trong tập đều vắng mặt, và bước thứ nhất làm điều này khả thi.

Một đồ thị theta là hai đỉnh được nối bởi ba đường đi rời trong. Một hình số tám là hai chu trình có một đỉnh chung. Một quả tạ là hai chu trình rời nhau cùng một đường đi nối chúng.

::: lemma lem:gnp-two-cycles (Hai chu trình trong một thành phần) {lean="none: a structural lemma on connected graphs with long case analysis"}
Cho $F$ là một đồ thị liên thông với $e_F \ge v_F + 1$. Khi đó $F$ chứa một đồ thị theta, một hình số tám hoặc một quả tạ. Mỗi hình như vậy có $k$ đỉnh thì có $k + 1$ cạnh, và các đỉnh của nó có thể liệt kê thành $v_1, \dots, v_k$ sao cho $v_1 v_2, \dots, v_{k - 1} v_k$ là các cạnh và hai cạnh còn lại là $v_1 v_a$ và $v_k v_b$ với $a, b$ nào đó.
:::

::: proof
Một cây khung $T$ của $F$ bỏ sót hai cạnh $f_1, f_2$ của $F$. Gọi $C_i$ là chu trình của $T + f_i$; $f_2$ nằm trên $C_2$ nhưng không nằm trên $C_1$. Nếu $C_1$ và $C_2$ rời nhau, một đường đi ngắn nhất giữa chúng cho một quả tạ. Nếu chúng có đúng một đỉnh chung thì chúng tạo thành một hình số tám. Trong trường hợp còn lại, ta đi theo $C_2$ từ $f_2$ về cả hai phía cho đến khi gặp $C_1$; đường đi này cùng với $C_1$ tạo thành một đồ thị theta.

Một hình số tám gồm hai chu trình có độ dài $a$ và $b$ thì có $a + b - 1$ đỉnh và $a + b$ cạnh. Một quả tạ hoặc một đồ thị theta thêm một đường đi có $l$ cạnh và $l - 1$ đỉnh mới vào hai chu trình hoặc vào một chu trình. Vậy mỗi hình có số cạnh nhiều hơn số đỉnh đúng một. Để liệt kê một hình số tám với đỉnh chung $x$, ta bắt đầu ở đỉnh kề $x$ trên chu trình thứ nhất, đi vòng quanh nó đến $x$, rồi đi vòng quanh chu trình thứ hai. Các cạnh còn lại là $v_1 x$ và $v_k x$. Với một quả tạ, ta bắt đầu ở đỉnh kề đầu mút $x$ của đường đi trên chu trình thứ nhất, đi vòng đến $x$, dọc theo đường đi, rồi vòng quanh chu trình thứ hai. Cho một đồ thị theta có hai đầu mút $x, y$ và các đường đi $P_1, P_2, P_3$, trong đó chỉ $P_3$ có thể là một cạnh đơn. Ta liệt kê phần trong của $P_3$ bắt đầu từ $y$, rồi $x$, phần trong của $P_1$, $y$ và phần trong của $P_2$. Các cạnh còn lại là $v_1 y$ và $v_k x$.
:::

::: proof
Chứng minh của @thm:gnp-subcritical. Hàm $g(c) = c - 1 - \ln c$ có $g(1) = 0$ và $g' < 0$ trên $(0, 1)$, nên $\alpha > 0$.

Bước 1. Theo @lem:gnp-two-cycles, một thành phần có hai chu trình chứa một hình có $k$ đỉnh và $k + 1$ cạnh, được cho bởi một danh sách $k$ đỉnh và $a, b \in [k]$. Vậy xác suất này nhiều nhất là
$$ \sum_{k \ge 3} n^k k^2 \Big( \frac{c}{n} \Big)^{k + 1} = \frac{c}{n} \sum_{k \ge 3} k^2 c^k = O\Big( \frac{1}{n} \Big) , $$
vì $c < 1$.

Bước 2. Gọi $E_k$ là số trung bình các thành phần có $k$ đỉnh và nhiều nhất một chu trình. Có nhiều nhất $k^{k - 2} \binom{k}{2} \le k^k / 2$ đồ thị liên thông trên $k$ đỉnh có một chu trình, và một thành phần có $j \le k$ cạnh đòi hỏi các cặp khác chạm nó đều vắng mặt. Do đó
$$ E_k \le \binom{n}{k} \Big( k^{k - 2} p^{k - 1} + \frac{k^k p^k}{2} \Big) (1 - p)^{kn - k^2/2 - 3k/2} . $$
Ta có $\binom{n}{k} \le n^k e^{-k(k - 1)/(2n)} (e/k)^k$, và thừa số cuối nhiều nhất là $e^{-ck} e^{c k^2 / (2n) + 3ck/(2n)}$. Các số hạng chứa $k^2/(2n)$ cộng lại thành $-(1 - c) k^2/(2n) \le 0$, và các số hạng còn lại cộng lại nhiều nhất là 2. Thừa số ở giữa nhiều nhất là $k^k c^k n^{-k} (n/c + n)$. Gộp lại,
$$ E_k \le e^2 \Big( \frac{1}{c} + 1 \Big) n \, \big( c e^{1 - c} \big)^k = A \, n \, e^{-\alpha k} , \qquad A = e^2 \Big( \frac{1}{c} + 1 \Big) , $$
vì $c e^{1 - c} = e^{\ln c + 1 - c} = e^{-\alpha}$. Lấy tổng trên $k \ge K \ln n$:
$$ \sum_{k \ge K \ln n} E_k \le \frac{A \, n \, e^{-\alpha K \ln n}}{1 - e^{-\alpha}} = \frac{A}{1 - e^{-\alpha}} \, n^{1 - \alpha K} \to 0 , $$
vì $\alpha K > 1$. Cùng với bước 1, điều này chứng minh phần 2.
:::

Hằng số $1/\alpha$ là đúng: whp thành phần lớn nhất có $(1 + o(1)) \ln n / \alpha$ đỉnh [@erdosrenyi1960]. Với $n = 1000$, một số hạng hiệu chỉnh cỡ $\ln \ln n / \alpha$ vẫn còn lớn, nên thành phần lớn nhất trong @fig:gnp-sparse có 11 đỉnh chứ không phải $\ln n / \alpha = 35.8$.

::: pitfall pit:gnp-not-forest (Các thành phần nhỏ không phải đều là cây)
@thm:gnp-subcritical không nói rằng $G(n, c/n)$ là một rừng. Số trung bình các chu trình dần tới $\sum_{k \ge 3} c^k/(2k) > 0$, và xác suất để đồ thị là một rừng dần tới một giới hạn nhỏ hơn 1.
:::

## Chu trình ngắn

::: proposition prop:gnp-cycles-poisson (Các chu trình ngắn có phân phối Poisson) {lean="none: rests on the method of moments"}
Cho $c > 0$, $p = c/n$, và gọi $Y_k$ là số chu trình độ dài $k$ trong $G(n, p)$, với một $k \ge 3$ cố định. Khi đó $Y_k$ hội tụ theo phân phối tới phân phối Poisson với trung bình $\lambda_k = c^k / (2k)$. Đặc biệt $\mathbb{P}(G(n, c/n) \text{ không có tam giác}) \to e^{-c^3/6}$.
:::

::: proof
Cố định $r \ge 1$. $Y_k^{\underline{r}}$ đếm các bộ $r$ phần tử có thứ tự gồm các chu trình độ dài $k$ phân biệt có mặt. Một bộ có hợp là $F$ có mặt với xác suất $p^{e_F}$.

Các bộ gồm các chu trình rời nhau có $e_F = kr$, và số các bộ như vậy nằm giữa $n^{\underline{kr}}/(2k)^r$ và $(n^{\underline{k}}/(2k))^r$, nên chúng đóng góp $\lambda_k^r + o(1)$, như trong @prop:altr-short-cycles.

Trong mọi bộ khác, có hai chu trình chung một đỉnh, và thành phần của $F$ chứa chúng có số cạnh nhiều hơn số đỉnh, còn mọi thành phần khác có số cạnh ít nhất bằng số đỉnh. Vậy $e_F \ge v_F + 1$. Với $n^v$ cách chọn các đỉnh và một số hằng $D_v$ các bộ trên các đỉnh đó, các bộ này đóng góp nhiều nhất
$$ \sum_{v \le kr} D_v \, n^v \Big( \frac{c}{n} \Big)^{v + 1} = O\Big( \frac{1}{n} \Big) . $$
Vậy @prop:gnp-factorial-moments áp dụng được.
:::

Vậy tính chất “chứa một tam giác” có ngưỡng thô $1/n$. Cùng chứng minh đó cho thấy $Y_3, \dots, Y_L$ đồng thời hội tụ tới các biến Poisson độc lập, và với $c < 1$, xác suất để đồ thị là một rừng dần tới $\sqrt{1 - c}\, e^{c/2 + c^2/4}$ [@erdosrenyi1960].

::: check chk:gnp-sparse
1. Tính $\alpha = c - 1 - \ln c$ với $c = 1/2$ và $c = 0.9$. Theo @thm:gnp-subcritical, các thành phần của $G(10^6, c/10^6)$ có thể lớn đến mức nào?
2. Từ @eq:gnp-tree-components, hãy tìm giới hạn của số trung bình các thành phần cây có 2 đỉnh trong $G(n, c/n)$, và đối chiếu nó với số trung bình các cạnh cô lập, $\binom{n}{2} p (1 - p)^{2n - 4}$.
3. Giới hạn của xác suất để $G(n, 2/n)$ không có chu trình độ dài 4 là bao nhiêu?
:::

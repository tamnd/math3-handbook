---
title: Định lý Sharkovskii
source: content/N10-dynamical-systems/07-logistic-family/03-logi-sharkovskii.md
source_hash: "61c5c4ad"
translator: agent
reviewed_by: ""
---

Họ logistic gặp các chu kỳ của nó theo một thứ tự lạ. Các chu kỳ $1, 2, 4, 8, \ldots$ đến trước, trong thác, và chỉ sau $\mu_\infty$ các chu kỳ khác mới xuất hiện, chu kỳ $3$ đến sau cùng tại $1 + \sqrt8$. Năm 1964 Sharkovskii phát hiện rằng điều này không phải là một sự ngẫu nhiên của họ này. Với mọi ánh xạ liên tục của một khoảng, một số chu kỳ kéo theo các chu kỳ khác, và sự kéo theo này tuân theo một thứ tự cố định của các số nguyên dương [@sharkovskii1964]. Công cụ của chứng minh là định lý giá trị trung gian, áp dụng cho các khoảng phủ lẫn nhau.

## Thứ tự Sharkovskii

::: definition def:logi-sharkovskii-order (Thứ tự Sharkovskii)
**Thứ tự Sharkovskii** $\triangleright$ của các số nguyên dương liệt kê các số lẻ từ $3$ trở lên, rồi các số gấp đôi chúng, rồi các số gấp $4$ lần chúng, và cứ thế, và sau cùng là các lũy thừa của $2$ theo thứ tự giảm dần:
$$ 3 \triangleright 5 \triangleright 7 \triangleright \cdots \triangleright 2 \cdot 3 \triangleright 2 \cdot 5 \triangleright \cdots \triangleright 2^2 \cdot 3 \triangleright 2^2 \cdot 5 \triangleright \cdots \triangleright 2^3 \triangleright 2^2 \triangleright 2 \triangleright 1 . $$ {#eq:logi-sharkovskii}
:::

Mỗi số nguyên dương có dạng $n = 2^a m$ với $m$ lẻ, và nó xuất hiện đúng một lần: trong hàng $a$ nếu $m > 1$, và trong hàng cuối gồm các lũy thừa của $2$ nếu $m = 1$. Trong thứ tự này, $3$ là số đầu tiên và $1$ là số cuối cùng. Không có lũy thừa đầu tiên của $2$: mỗi lũy thừa của $2$ đứng sau một lũy thừa lớn hơn. @fig:logi-sharkovskii vẽ thứ tự này.

::: figure fig:logi-sharkovskii {fig=n10-logi-sharkovskii panels=1 width=0.9}
Thứ tự Sharkovskii @eq:logi-sharkovskii, đọc theo từng hàng: các số lẻ từ $3$ trở lên, các số gấp đôi chúng, các số gấp $4$ lần các số lẻ, và cứ thế, và sau cùng là các lũy thừa của $2$, theo thứ tự giảm dần. Một chu kỳ của một ánh xạ liên tục của một khoảng kéo theo mọi chu kỳ đứng sau nó.
:::

::: theorem thm:logi-sharkovskii (Định lý Sharkovskii)
Cho $f$ là một ánh xạ liên tục từ một khoảng $I$ vào chính nó. Nếu $f$ có một điểm chu kỳ nguyên tố $n$ và $n \triangleright k$, thì $f$ có một điểm chu kỳ nguyên tố $k$.
:::

Do đó các chu kỳ của $f$ tạo thành một đuôi của thứ tự: cùng với mỗi chu kỳ là mọi chu kỳ đứng sau. Một ánh xạ có một chu trình $2$ điểm thì có một điểm bất động, một ánh xạ có một chu trình $4$ điểm thì có một chu trình $2$ điểm, và một ánh xạ có một chu trình $3$ điểm thì có các chu trình với mọi chu kỳ. Một ánh xạ có một chu trình với chu kỳ không phải là lũy thừa của $2$ thì có các chu trình với vô hạn chu kỳ. Các ánh xạ logistic trước $\mu_\infty$ chỉ có các chu kỳ $1, 2, \ldots, 2^n$, đuôi của $2^n$.

## Các khoảng phủ lẫn nhau

Cho $f$ liên tục. Với các khoảng đóng bị chặn $K$ và $L$, ta nói rằng $K$ *phủ* $L$, và viết $K \to L$, nếu $f(K) \supseteq L$. Một điểm được tính là một khoảng đóng.

::: proposition prop:logi-covering (Các khoảng phủ)
Cho $f$ là một ánh xạ liên tục từ một khoảng vào chính nó, và cho $K$ và $L$ là các khoảng đóng bị chặn nằm trong khoảng đó.

1. Nếu $K \to K$, thì $f$ có một điểm bất động trong $K$.
2. Nếu $K \to L$, thì có một khoảng đóng $K' \subseteq K$ với $f(K') = L$.
3. Nếu $K_0 \to K_1 \to \cdots \to K_{n-1} \to K_0$, thì có một điểm $x \in K_0$ với $f^n(x) = x$ và $f^j(x) \in K_j$ với $0 \le j < n$.
:::

::: proof
1. Cho $K = [a, b]$. Vì $f(K) \supseteq K$, có $u, v \in K$ với $f(u) = a \le u$ và $f(v) = b \ge v$. Hàm $f(x) - x$ có giá trị $\le 0$ tại $u$ và $\ge 0$ tại $v$, nên theo @thm:intermediate-value nó triệt tiêu ở giữa hai điểm đó.

2. Cho $L = [c, d]$, với $c < d$; với một điểm thì khẳng định là hiển nhiên. Chọn $u, v \in K$ với $f(u) = c$ và $f(v) = d$, và giả sử $u < v$; trường hợp $u > v$ là ảnh gương. Cho $v'$ là $x \in [u, v]$ nhỏ nhất với $f(x) = d$, và $u'$ là $x \in [u, v']$ lớn nhất với $f(x) = c$. Cả hai đều tồn tại, vì các tập này đóng và khác rỗng. Nếu một $x \in (u', v')$ nào đó có $f(x) > d$, thì $f$ sẽ nhận giá trị $d$ giữa $u'$ và $x$, trước $v'$. Nếu một $x$ nào đó có $f(x) < c$, thì $f$ sẽ nhận giá trị $c$ giữa $x$ và $v'$, sau $u'$. Vậy $f([u', v']) \subseteq [c, d]$, và đẳng thức xảy ra theo @thm:intermediate-value. Lấy $K' = [u', v']$.

3. Làm ngược lại. Theo phần 2 có một khoảng đóng $L_{n-1} \subseteq K_{n-1}$ với $f(L_{n-1}) = K_0$. Vì $K_{n-2} \to K_{n-1} \supseteq L_{n-1}$, có $L_{n-2} \subseteq K_{n-2}$ với $f(L_{n-2}) = L_{n-1}$. Tiếp tục như vậy, ta được các khoảng đóng $L_j \subseteq K_j$ với $f(L_j) = L_{j+1}$ với $j < n - 1$. Khi đó $f^j(L_0) = L_j \subseteq K_j$ và $f^n(L_0) = K_0 \supseteq L_0$. Phần 1, áp dụng cho $f^n$ và $L_0$, cho điểm $x$.
:::

Một tập hữu hạn các khoảng cùng các mũi tên $K \to L$ giữa chúng tạo thành một đồ thị có hướng, đồ thị phủ, và phần 3 biến mỗi vòng kín trong đồ thị thành một điểm tuần hoàn. Việc cần làm là chứng tỏ rằng chu kỳ nguyên tố của nó là độ dài của vòng.

## Chu kỳ ba kéo theo mọi chu kỳ

Trường hợp đầu tiên của @thm:logi-sharkovskii cho thấy phương pháp ở dạng đơn giản nhất.

::: theorem thm:logi-period-three (Chu kỳ ba kéo theo mọi chu kỳ)
Cho $f$ là một ánh xạ liên tục từ một khoảng vào chính nó có một điểm chu kỳ nguyên tố $3$. Khi đó $f$ có một điểm chu kỳ nguyên tố $n$ với mọi $n \ge 1$.
:::

::: proof
Cho $a < b < c$ là các điểm của chu trình $3$ điểm. Hoặc $f(a) = b$, $f(b) = c$ và $f(c) = a$, hoặc $f(a) = c$, $f(c) = b$ và $f(b) = a$. Trường hợp thứ hai trở thành trường hợp thứ nhất qua phép đổi biến $x \mapsto -x$, nên ta giả sử trường hợp thứ nhất. Cho $I = [a, b]$ và $J = [b, c]$. Theo @thm:intermediate-value, $f(I)$ chứa $[b, c] = J$, và $f(J)$ chứa $[a, c] = I \cup J$. Vậy
$$ I \to J , \qquad J \to I , \qquad J \to J , $$
là đồ thị phủ của @fig:logi-covering. Vòng $J \to J$ cho một điểm bất động. Cho $n \ge 2$ và xét vòng
$$ I \to J \to J \to \cdots \to J \to I $$
với $n - 1$ bản sao của $J$. Theo @prop:logi-covering có một $x \in I$ với $f^n(x) = x$ và $f^j(x) \in J$ với $1 \le j \le n - 1$. Giả sử $x$ có chu kỳ nguyên tố $k < n$. Khi đó $x = f^k(x)$ nằm trong $J$, nên $x \in I \cap J = \{ b \}$, và $k = 3$ là chu kỳ nguyên tố của $b$. Khi đó $n \ge 6$, và $f^2(x) = a$ phải nằm trong $J$, nhưng nó không nằm trong đó. Vậy $x$ có chu kỳ nguyên tố $n$.
:::

::: figure fig:logi-covering {fig=n10-logi-covering panels=2 width=1.0}
Đồ thị phủ của một chu trình $3$ điểm. (a) Ánh xạ logistic tại $\mu = 3.8319$, nơi $\frac12$ nằm trên một chu trình $3$ điểm $a < b = \frac12 < c$ với $f(a) = b$, $f(b) = c$ và $f(c) = a$, cùng đường chéo (nét đứt). Các dấu ngoặc nhọn đánh dấu $I = [a, b]$ và $J = [b, c]$. (b) Đồ thị phủ: $I \to J$, $J \to I$ và $J \to J$. Các vòng của nó cho các điểm với mọi chu kỳ.
:::

Ánh xạ logistic $f_4$ có một chu trình $3$ điểm. Ánh xạ lều $T$ của Chương 1 có chu trình $3$ điểm $\frac27 \mapsto \frac47 \mapsto \frac67 \mapsto \frac27$, và phép liên hợp của @prop:orb-tent-logistic chuyển nó thành chu trình $3$ điểm $\sin^2 \frac{\pi}{7} = 0.1883$, $\sin^2 \frac{2\pi}{7} = 0.6113$, $\sin^2 \frac{3\pi}{7} = 0.9505$ của $f_4$. Vậy $f_4$ có mọi chu kỳ, như ta đã biết từ Chương 1.

## Chứng minh định lý Sharkovskii

Định lý tổng quát cần nhiều việc ghi chép hơn, và ta chỉ phác thảo nó. Bước đầu tiên là một phép tính với các bước lặp của $f$.

::: lemma lem:logi-iterate-period (Chu kỳ của một bước lặp)
Cho $x$ có chu kỳ nguyên tố $r$ dưới $f$, và cho $s \ge 1$. Khi đó $x$ có chu kỳ nguyên tố $r / \gcd(r, s)$ dưới $f^s$.
:::

::: proof
Theo @lem:orb-prime-period, $(f^s)^j(x) = x$ đúng khi $r$ chia hết $sj$, tức là khi $r / \gcd(r, s)$ chia hết $j$.
:::

Mọi chu trình kéo theo một điểm bất động: nếu $x_1 < \cdots < x_n$ là một chu trình, khoảng $K = [x_1, x_n]$ thỏa mãn $f(K) \supseteq K$, và @prop:logi-covering áp dụng được. Phần còn lại của chứng minh làm việc với các khoảng giữa các điểm liên tiếp của một chu trình.

::: proof (Phác thảo chứng minh @thm:logi-sharkovskii)
*Trường hợp lẻ.* Cho $m \ge 3$ lẻ và cho $f$ có một điểm chu kỳ nguyên tố $m$. Ta có thể giả sử $m$ là chu kỳ nguyên tố lẻ nhỏ nhất lớn hơn $1$, vì một chu kỳ nhỏ hơn đứng trước trong thứ tự. Cho $x_1 < \cdots < x_m$ là chu trình, và xét đồ thị phủ của $m - 1$ khoảng $[x_i, x_{i+1}]$. Cho $j$ là chỉ số lớn nhất với $f(x_j) > x_j$. Khi đó $f(x_j) \ge x_{j+1}$ và $f(x_{j+1}) \le x_j$, nên khoảng $I_1 = [x_j, x_{j+1}]$ phủ chính nó. Ta chứng tỏ được rằng đồ thị chứa một vòng $I_1 \to I_2 \to \cdots \to I_{m-1} \to I_1$ đi qua mọi khoảng, và rằng $I_{m-1}$ phủ mọi $I_j$ với $j$ lẻ; một vòng ngắn hơn sẽ cho một chu kỳ lẻ nhỏ hơn $m$. Với $k > m$, vòng đi $k - m + 1$ lần quanh vòng $I_1 \to I_1$ rồi qua $I_2, \ldots, I_{m-1}$ cho chu kỳ nguyên tố $k$. Với $k < m$ chẵn, vòng $I_{m-1} \to I_{m-k} \to I_{m-k+1} \to \cdots \to I_{m-1}$ cho chu kỳ nguyên tố $k$. Như trong chứng minh của @thm:logi-period-three, điểm mấu chốt là chứng tỏ rằng điểm tuần hoàn mà một vòng cho có chu kỳ nguyên tố là độ dài của vòng.

*Các lũy thừa của $2$.* Một lập luận tương tự với đồ thị phủ chứng tỏ rằng một chu trình chu kỳ nguyên tố $n \ge 2$ kéo theo một chu trình chu kỳ nguyên tố $2$. Cho $f$ có một điểm chu kỳ nguyên tố $n$, và cho $n \triangleright 2^b$ với $b \ge 1$. Theo @lem:logi-iterate-period điểm đó có chu kỳ nguyên tố lớn hơn $1$ dưới $g = f^{2^{b-1}}$, nên $g$ có một điểm chu kỳ nguyên tố $2$. Lại theo @lem:logi-iterate-period, điểm này có chu kỳ nguyên tố $2^b$ dưới $f$.

*Trường hợp tổng quát.* Cho $n = 2^a m$ với $m > 1$ lẻ, và cho $k = 2^b m'$ với $n \triangleright k$ và $m' > 1$ lẻ, sao cho $b > a$, hoặc $b = a$ và $m' > m$. Dưới $f^{2^a}$ điểm đó có chu kỳ nguyên tố lẻ $m$, và trường hợp lẻ cho một điểm chu kỳ nguyên tố $2^{b-a} m'$ dưới $f^{2^a}$. @lem:logi-iterate-period chứng tỏ rằng chu kỳ nguyên tố của nó dưới $f$ là $2^b m'$ khi $b > a$. Khi $b = a$ chu kỳ dưới $f$ là $2^c m'$ với một $c \le a$ nào đó, và một phép quy nạp theo $a$, chuyển từ $f$ sang $f^2$, giải quyết trường hợp này. @exr:logi-sharkovskii-full điền vào các chi tiết.
:::

## Mọi đuôi đều xảy ra

Sharkovskii cũng chứng minh điều ngược lại: với mọi $n$ có một ánh xạ mà các chu kỳ của nó đúng là $n$ và các số đứng sau nó. Cách dựng nhân đôi các chu kỳ của một ánh xạ cho trước. Với một ánh xạ liên tục $g \colon [0, 1] \to [0, 1]$, cho $D g$ là ánh xạ của $[0, 1]$ với
$$ D g(x) = \frac23 + \frac{g(3x)}{3} \quad \left( 0 \le x \le \frac13 \right) , \qquad D g(x) = x - \frac23 \quad \left( \frac23 \le x \le 1 \right) , $$ {#eq:logi-doubling}
và tuyến tính trên $[\frac13, \frac23]$.

::: proposition prop:logi-tails (Nhân đôi các chu kỳ)
Cho $g \colon [0, 1] \to [0, 1]$ liên tục với tập các chu kỳ nguyên tố $S$. Khi đó $D g$ có tập các chu kỳ nguyên tố $\{ 1 \} \cup 2S$. Đặc biệt ánh xạ $D^a(\mathrm{id})$ có các chu kỳ nguyên tố $1, 2, \ldots, 2^a$. Nếu $g$ có các chu kỳ nguyên tố đúng là đuôi của một số lẻ $m$, thì $D^a g$ có các chu kỳ nguyên tố đúng là đuôi của $2^a m$.
:::

::: proof
Viết $F = D g$. Nó ánh xạ $[0, \frac13]$ vào $[\frac23, 1]$ và $[\frac23, 1]$ lên $[0, \frac13]$, và với $x \in [0, \frac13]$
$$ F^2(x) = \frac{g(3x)}{3} . $$
Vậy ánh xạ $h(x) = 3x$ liên hợp $F^2$ trên $[0, \frac13]$ với $g$ trên $[0, 1]$. Trên một phần ba ở giữa, $F$ giảm tuyến tính từ $F(\frac13) \ge \frac23$ xuống $F(\frac23) = 0$, với độ dốc nhiều nhất là $-2$. Nó có một điểm bất động $z$ ở đó, và mọi điểm khác của một phần ba ở giữa đều rời khỏi nó, vì khoảng cách tới $z$ ít nhất tăng gấp đôi sau mỗi bước. Một quỹ đạo đi vào hai phần ba ở ngoài thì ở lại trong chúng và luân phiên giữa chúng. Vậy mọi điểm tuần hoàn khác $z$ nằm trong hai phần ba ở ngoài và có chu kỳ nguyên tố chẵn $2k$. Một điểm $x \in [0, \frac13]$ có chu kỳ nguyên tố $2k$ dưới $F$ đúng khi $3x$ có chu kỳ nguyên tố $k$ dưới $g$. Các điểm của $[\frac23, 1]$ là ảnh của các điểm của $[0, \frac13]$. Điều này chứng minh khẳng định thứ nhất.

Ánh xạ đồng nhất có các chu kỳ nguyên tố $\{ 1 \}$, và quy nạp cho $1, 2, \ldots, 2^a$ với $D^a(\mathrm{id})$. Cho các chu kỳ nguyên tố của $g$ là đuôi của số lẻ $m$: các số lẻ $m' \ge m$, mọi số $2^b m'$ với $b \ge 1$ và $m' > 1$ lẻ, và mọi lũy thừa của $2$. Khi đó $D^a g$ có các chu kỳ nguyên tố $1, 2, \ldots, 2^{a-1}$ cùng với $2^a$ lần các số này, tức là đuôi của $2^a m$.
:::

Trường hợp lẻ cần một ánh xạ có các chu kỳ đúng là đuôi của $m$. Với $m = 3$ mọi ánh xạ có một chu trình $3$ điểm đều được, chẳng hạn $f_4$. Với $m \ge 5$ lẻ, một ánh xạ tuyến tính từng khúc đi qua một chu trình có hình dạng của trường hợp lẻ là đủ; @exr:logi-period-five dựng nó với $m = 5$. Ánh xạ logistic $f_{\mu_\infty}$ có các chu kỳ đúng là các lũy thừa của $2$. Vậy mọi đuôi của thứ tự đều xảy ra.

::: check chk:logi-sharkovskii
1. Xếp $12$, $10$, $24$, $7$, $1$, $64$ và $96$ theo thứ tự Sharkovskii.
2. Một ánh xạ liên tục của một khoảng có một điểm chu kỳ nguyên tố $20$. Nó phải có những chu kỳ nào trong các chu kỳ $3$, $5$, $40$, $28$ và $16$?
3. Một ánh xạ liên tục của một khoảng có thể có các điểm chu kỳ nguyên tố $6$ nhưng không có điểm chu kỳ nguyên tố $10$ không?
:::

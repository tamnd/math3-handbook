---
title: "Một danh mục các hàm"
source: content/D9-boolean-functions/01-fourier-expansion/06-wcub-catalogue.md
source_hash: "7b44edd9"
translator: agent
reviewed_by: ""
---

Mục này tính khai triển của những hàm xuất hiện lặp đi lặp lại trong cuốn sách này. Mỗi phép tính dùng một trong ba công cụ: công thức @eq:wcub-point cho một điểm, một tích trên các khối tọa độ rời nhau, hoặc một tính đối xứng của hàm.

## Hàm độc tài, hàm chẵn lẻ và AND

**Hàm độc tài** $x \mapsto x_i$ chép lại một tọa độ. Nó là đặc trưng $\chi_{\{i\}}$, nên nó có một hệ số khác không, $\hat{f}(\{i\}) = 1$, và toàn bộ trọng lượng của nó nằm ở mức 1. Hàm đối của nó, $-x_i$, là một hàm phản độc tài. Hàm chẵn lẻ $\chi_S$ có hệ số duy nhất khác không là 1 tại $S$, và toàn bộ trọng lượng của nó nằm ở mức $|S|$.

Hàm $\mathrm{AND}_n$ chỉ bằng $-1$ tại điểm $(-1, \dots, -1)$. Theo @eq:wcub-point, hàm chỉ thị của điểm này là $\prod_i \frac{1 - x_i}{2} = 2^{-n} \sum_S (-1)^{|S|} \chi_S$. Vậy

$$ \mathrm{AND}_n = 1 - 2 \cdot 2^{-n} \sum_{S \subseteq [n]} (-1)^{|S|} \chi_S = \big( 1 - 2^{1-n} \big) + \sum_{S \ne \emptyset} (-1)^{|S|+1} \, 2^{1-n} \, \chi_S . $$ {#eq:wcub-and}

Với $n \ge 2$, tất cả $2^n$ hệ số đều khác không: hệ số tại $\emptyset$ là $1 - 2^{1-n} > 0$, và các hệ số khác có giá trị tuyệt đối $2^{1-n}$. Với $n = 1$, công thức cho $\mathrm{AND}_1 = x_1$, với hệ số $0$ tại $\emptyset$. Với $n = 3$, hệ số tại $\emptyset$ là $\frac{3}{4}$, mỗi tập có một hoặc ba phần tử có hệ số $\frac{1}{4}$, và mỗi cặp có hệ số $-\frac{1}{4}$.

Khi $n$ lớn, trọng lượng của $\mathrm{AND}_n$ gần như nằm hết ở mức 0: $W^0[\mathrm{AND}_n] = (1 - 2^{1-n})^2$. Phần còn lại, $1 - (1 - 2^{1-n})^2 = 2^{2-n} - 2^{2-2n}$, trải ra trên mọi tập khác, với cùng một lượng $2^{2-2n}$ trên mỗi tập.

## Tích trên các khối rời nhau

Nhiều hàm là tích của các hàm nhỏ hơn, mỗi hàm nhìn vào những tọa độ khác nhau. Các hệ số của chúng cũng là các tích.

::: lemma lem:wcub-product (Tích trên các khối rời nhau) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $[n] = A \cup B$ với $A \cap B = \emptyset$. Cho $f$ chỉ phụ thuộc vào các tọa độ trong $A$, và cho $g$ chỉ phụ thuộc vào các tọa độ trong $B$. Khi đó với mỗi $S \subseteq [n]$,

$$ \widehat{f g}(S) = \hat{f}(S \cap A) \, \hat{g}(S \cap B) . $$
:::

::: proof
Vì $f$ không phụ thuộc vào các tọa độ trong $B$, ta có $f = \mathbb{E}_B f$. Theo @prop:wcub-averaging, $\hat{f}(S) = 0$ với mỗi $S$ giao với $B$. Tương tự, $\hat{g}(T) = 0$ với mỗi $T$ giao với $A$. Vậy

$$ f g = \sum_{S \subseteq A} \sum_{T \subseteq B} \hat{f}(S) \, \hat{g}(T) \, \chi_S \chi_T = \sum_{S \subseteq A} \sum_{T \subseteq B} \hat{f}(S) \, \hat{g}(T) \, \chi_{S \cup T} , $$

vì $\chi_S \chi_T = \chi_{S \triangle T}$ và $S \triangle T = S \cup T$ với hai tập rời nhau. Mỗi $U \subseteq [n]$ là $S \cup T$ với đúng một cặp, đó là $S = U \cap A$ và $T = U \cap B$. Theo tính duy nhất trong @thm:wcub-expansion, hệ số của $fg$ tại $U$ là $\hat{f}(U \cap A) \, \hat{g}(U \cap B)$.
:::

## Tích trong modulo 2 và các hàm bent

Viết một điểm của $\{-1, 1\}^{2k}$ thành $(x, y)$ với $x, y \in \{-1, 1\}^k$. Theo các bit, tích trong modulo 2 của hai từ $a, b$ là $a_1 b_1 + \dots + a_k b_k$ modulo 2. Theo các dấu, hàm $\mathrm{IP}_{2k}(x, y)$ bằng $-1$ khi số các chỉ số $i$ có $x_i = y_i = -1$ là lẻ, và bằng $1$ trong trường hợp ngược lại. Vậy

$$ \mathrm{IP}_{2k}(x, y) = \prod_{i=1}^{k} \mathrm{AND}_2(x_i, y_i) , $$

vì tích này bằng $-1$ khi có một số lẻ thừa số bằng $-1$, và thừa số thứ $i$ chỉ bằng $-1$ khi $x_i = y_i = -1$.

::: definition def:wcub-bent (Hàm bent) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Một hàm Boole $f \colon \{-1, 1\}^n \to \{-1, 1\}$ là một **hàm bent** (bent function) nếu $|\hat{f}(S)| = 2^{-n/2}$ với mọi $S \subseteq [n]$.
:::

Theo @thm:wcub-parseval, $2^n$ bình phương $\hat{f}(S)^2$ của một hàm Boole có tổng bằng $1$. Vậy giá trị lớn nhất của chúng ít nhất là $2^{-n}$, và một hàm bent là một hàm Boole mà hệ số lớn nhất, tính theo giá trị tuyệt đối, nhỏ hết mức mà đẳng thức Parseval cho phép. Rothaus đã đặt tên và nghiên cứu các hàm này [@rothaus1976].

::: proposition prop:wcub-bent (Tích trong modulo 2 là hàm bent) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với $k \ge 1$, mỗi hệ số của $\mathrm{IP}_{2k}$ là $2^{-k}$ hoặc $-2^{-k}$. Chính xác hơn, cho $S$ là một tập các chỉ số của các tọa độ $x$ và $T$ là một tập các chỉ số của các tọa độ $y$, cả hai nằm trong $[k]$. Khi đó hệ số của $\mathrm{IP}_{2k}$ tại tập gồm các tọa độ $x_i$ với $i \in S$ và $y_i$ với $i \in T$ là $2^{-k} (-1)^{|S \cap T|}$. Vậy $\mathrm{IP}_{2k}$ là một hàm bent trên $2k$ bit.
:::

::: proof
Các thừa số $\mathrm{AND}_2(x_i, y_i)$ nhìn vào các khối rời nhau $\{x_i, y_i\}$. Áp dụng @lem:wcub-product $k - 1$ lần. Khi đó hệ số của tích tại một tập $U$ là tích theo $i$ của các hệ số của $\mathrm{AND}_2(x_i, y_i)$ tại phần của $U$ trong khối thứ $i$. Theo @ex:wcub-and-two, hệ số này là $\frac{1}{2}$ tại $\emptyset$, $\{x_i\}$ và $\{y_i\}$, và là $-\frac{1}{2}$ tại $\{x_i, y_i\}$. Vậy mỗi thừa số trong $k$ thừa số là $\pm \frac{1}{2}$, và thừa số thứ $i$ là $-\frac{1}{2}$ đúng khi $i \in S \cap T$. Tích là $2^{-k} (-1)^{|S \cap T|}$.
:::

Vậy mười sáu hệ số của $\mathrm{IP}_4$ đều là $\pm \frac{1}{4}$, trải ra đều hết mức mà đẳng thức Parseval cho phép.

## Hàm đa số

Cho $n$ lẻ, và cho $\mathrm{Maj}_n(x)$ là dấu của $x_1 + \dots + x_n$. Hai tính đối xứng làm giảm khối lượng tính toán. Hàm đa số là hàm lẻ: $\mathrm{Maj}_n(-x) = -\mathrm{Maj}_n(x)$. Nó cũng là hàm đối xứng: một hoán vị các tọa độ không làm thay đổi giá trị của nó.

::: proposition prop:wcub-majority (Các hệ số của hàm đa số) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $n = 2m + 1$ lẻ, và cho $S \subseteq [n]$ có $k$ phần tử. Nếu $k$ chẵn, thì $\widehat{\mathrm{Maj}_n}(S) = 0$. Nếu $k = 2j + 1$ lẻ, thì

$$ \widehat{\mathrm{Maj}_n}(S) = (-1)^{j} \, \frac{\binom{m}{j}}{\binom{n-1}{k-1}} \cdot \frac{\binom{n-1}{m}}{2^{n-1}} . $$ {#eq:wcub-majority}
:::

::: proof
Kế hoạch: tính lẻ làm mất các mức chẵn, và tính đối xứng đưa mỗi mức lẻ về một tập. Một hiệu theo tọa độ thứ nhất biến hàm đa số thành hàm chỉ thị của trường hợp $2m$ tọa độ còn lại hòa phiếu. Sau đó một hàm sinh cho các hệ số của hàm chỉ thị này.

Viết $f = \mathrm{Maj}_n$. Vì $\chi_S(-x) = (-1)^{|S|} \chi_S(x)$ và $-x$ có phân phối đều khi $x$ có phân phối đều,

$$ \hat{f}(S) = \mathbb{E}\big[ f(-x) \chi_S(-x) \big] = (-1)^{|S| + 1} \, \mathbb{E}\big[ f(x) \chi_S(x) \big] = (-1)^{|S|+1} \hat{f}(S) . $$

Với $|S|$ chẵn, điều này nói rằng $\hat{f}(S) = -\hat{f}(S)$, nên $\hat{f}(S) = 0$.

Tiếp theo, cho $\pi$ là một hoán vị của $[n]$, và cho $x^\pi$ là điểm có các tọa độ $(x^\pi)_i = x_{\pi(i)}$. Khi đó $f(x^\pi) = f(x)$, và $\chi_S(x^\pi) = \chi_{\pi(S)}(x)$. Vì $x^\pi$ có phân phối đều khi $x$ có phân phối đều, $\hat{f}(S) = \mathbb{E}[f(x^\pi) \chi_S(x^\pi)] = \hat{f}(\pi(S))$. Vậy $\hat{f}(S)$ chỉ phụ thuộc vào $|S|$, và chỉ cần xét $S = [k]$ với $k \ge 1$ lẻ.

Viết $x = (x_1, x')$ với $x' = (x_2, \dots, x_n)$. Trước hết lấy trung bình theo $x_1$:

$$ \hat{f}([k]) = \mathbb{E}_{x'}\Big[ \frac{f(1, x') - f(-1, x')}{2} \, \chi_{\{2, \dots, k\}}(x') \Big] . $$

Hiệu $\frac{1}{2}(f(1, x') - f(-1, x'))$ bằng $1$ khi $x_2 + \dots + x_n = 0$, vì khi đó $x_1$ quyết định cuộc bỏ phiếu. Trong mọi trường hợp khác, tổng của $2m$ tọa độ còn lại có giá trị tuyệt đối ít nhất là $2$, $x_1$ không làm đổi dấu, và hiệu bằng $0$. Cho $h$ là hàm chỉ thị của tập $B$ gồm các điểm $y \in \{-1, 1\}^{2m}$ có $y_1 + \dots + y_{2m} = 0$. Khi đó $\hat{f}([k]) = \hat{h}(T)$ với một tập $T$ gồm $k - 1 = 2j$ tọa độ. Hàm $h$ cũng đối xứng, nên $\hat{h}(T)$ chỉ phụ thuộc vào $|T|$. Gọi $c_i$ là giá trị của nó khi $|T| = i$.

Bây giờ lấy một số thực $t$. Khai triển tích $\prod_{i=1}^{2m} (1 + t y_i) = \sum_{T} t^{|T|} \chi_T(y)$, và lấy tổng theo $y \in B$. Ở vế trái, mỗi $y \in B$ có $m$ tọa độ $1$ và $m$ tọa độ $-1$, nên mỗi số hạng là $(1 + t)^m (1 - t)^m = (1 - t^2)^m$. Ở vế phải, $\sum_{y \in B} \chi_T(y) = 2^{2m} \, \mathbb{E}[h \chi_T] = 2^{2m} c_{|T|}$. Vậy

$$ \binom{2m}{m} (1 - t^2)^m = 2^{2m} \sum_{i=0}^{2m} \binom{2m}{i} c_i \, t^i . $$

Cả hai vế là các đa thức của $t$, nên các hệ số của chúng bằng nhau. Hệ số của $t^{2j}$ ở vế trái là $\binom{2m}{m} (-1)^j \binom{m}{j}$, theo định lý nhị thức. Vậy

$$ c_{2j} = (-1)^j \, \frac{\binom{m}{j}}{\binom{2m}{2j}} \cdot \frac{\binom{2m}{m}}{2^{2m}} . $$

Với $2m = n - 1$ và $2j = k - 1$, đây là @eq:wcub-majority.
:::

Với $n = 3$, công thức cho $\frac{1}{2}$ ở mức 1 và $-\frac{1}{2}$ ở mức 3, như trong @eq:wcub-maj3. Với $n = 5$, nó cho $\frac{3}{8}$, $-\frac{1}{8}$ và $\frac{3}{8}$, như @ex:wcub-majority-five đã tìm được từ các giá trị. Bảng sau cho hệ số tại một tập với mỗi kích thước lẻ $k$. Trọng lượng của một mức lẻ $k$ là $W^k = \binom{n}{k} \widehat{\mathrm{Maj}_n}([k])^2$.

| $n$ | $k = 1$ | $k = 3$ | $k = 5$ | $k = 7$ | $k = 9$ |
|---|---|---|---|---|---|
| $3$ | $\frac{1}{2}$ | $-\frac{1}{2}$ | | | |
| $5$ | $\frac{3}{8}$ | $-\frac{1}{8}$ | $\frac{3}{8}$ | | |
| $7$ | $\frac{5}{16}$ | $-\frac{1}{16}$ | $\frac{1}{16}$ | $-\frac{5}{16}$ | |
| $9$ | $\frac{35}{128}$ | $-\frac{5}{128}$ | $\frac{3}{128}$ | $-\frac{5}{128}$ | $\frac{35}{128}$ |

Trọng lượng ở mức 1 là $0.75$, $0.703$, $0.684$ và $0.673$ với $n = 3, 5, 7, 9$. Với $n = 2m + 1$, @eq:wcub-majority cho $W^1[\mathrm{Maj}_n] = n \binom{2m}{m}^2 / 2^{4m} = \prod_{j=1}^{m} \frac{(2j-1)(2j+1)}{(2j)^2}$. Mỗi thừa số nhỏ hơn $1$, nên trọng lượng này giảm, và theo tích Wallis (@thm:wallis-product) nó tiến tới $2 / \pi \approx 0.6366$. Vậy hơn $63$ phần trăm trọng lượng của mỗi hàm đa số nằm trên các hàm độc tài.

Chương trình trong examples/D9/walsh tính @eq:wcub-majority bằng các phân số chính xác, và các phép thử của nó so sánh kết quả với biến đổi nhanh của các giá trị với mỗi $n \le 13$ lẻ. Ở đây `m` và `j` là $(n-1)/2$ và $(k-1)/2$, và `binom` là hệ số nhị thức.

```go file=examples/D9/walsh/walsh.go region=majority
m, j := (n-1)/2, (k-1)/2
c := new(big.Rat).SetFrac(binom(m, j), binom(n-1, k-1))
c.Mul(c, new(big.Rat).SetFrac(binom(n-1, m), new(big.Int).Lsh(big.NewInt(1), uint(n-1))))
if j%2 == 1 {
    c.Neg(c)
}
```

@fig:wcub-weights đặt bốn hàm trên năm bit cạnh nhau. Trọng lượng của $\mathrm{AND}_5$ là $\frac{225}{256}$ ở mức 0, và phần còn lại trải ra trên các mức khác theo tỉ lệ $5 : 10 : 10 : 5 : 1$.

::: figure fig:wcub-weights {fig=d9-wcub-weights width=0.95}
Các trọng lượng $W^0, \dots, W^5$ của bốn hàm trên năm bit, vẽ thành các cột: hàm độc tài $x_1$, hàm chẵn lẻ $\chi_{[5]}$, $\mathrm{AND}_5$ và $\mathrm{Maj}_5$. Mỗi nhóm cột có tổng bằng $1$.
:::

::: check chk:wcub-catalogue

1. Cho biết các trọng lượng $W^0, \dots, W^n$ của hàm phản độc tài $-x_2$ và của hàm chẵn lẻ $\chi_{[n]}$.
2. Dùng @eq:wcub-majority để tìm $\widehat{\mathrm{Maj}_7}(\{1\})$, và so sánh nó với bảng.
3. $\mathrm{AND}_2$ có phải là một hàm bent không?
:::

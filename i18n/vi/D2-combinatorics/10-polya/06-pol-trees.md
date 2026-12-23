---
title: Cây và phân tử
source: content/D2-combinatorics/10-polya/06-pol-trees.md
source_hash: "ba4b0c03"
translator: agent
reviewed_by: ""
---

Pólya viết định lý của ông để đếm các hợp chất hóa học, và các ví dụ chính của ông là các cây. Mục này chỉ ra rằng phép dựng đa tập của Chương 7 thực chất là chỉ số chu trình của nhóm đối xứng dưới một dạng khác. Sau đó mục này đếm các ankan và các ancol, vốn cần các đa tập có cỡ cố định.

## Chỉ số chu trình của nhóm đối xứng

Đặt $Z(S_0) = 1$.

::: theorem thm:pol-symmetric-cycle-index (Các nhóm đối xứng gộp lại) {lean="none: needs `exp` of power series over polynomials and the cycle type count"}
Trong các chuỗi lũy thừa theo $t$ với hệ số là các đa thức theo $p_1, p_2, \dots$,
$$ \sum_{n \ge 0} Z(S_n) \, t^n = \exp \Bigl( \sum_{k \ge 1} \frac{p_k \, t^k}{k} \Bigr) . $$ {#eq:pol-symmetric-gf}
:::

::: proof
Hàm mũ của một tổng là tích các hàm mũ, nên vế phải là
$$ \prod_{k \ge 1} \exp \Bigl( \frac{p_k t^k}{k} \Bigr) = \prod_{k \ge 1} \sum_{m_k \ge 0} \frac{p_k^{m_k} t^{k m_k}}{k^{m_k} \, m_k!} . $$
Một số hạng của tích khai triển chọn một $m_k$ cho mỗi $k$, với chỉ hữu hạn $m_k \ne 0$. Lũy thừa của $t$ trong nó là $\sum_k k \, m_k$, và hệ số của nó là $p_1^{m_1} p_2^{m_2} \cdots / z_m$. Theo @eq:pol-symmetric, các số hạng có $\sum_k k \, m_k = n$ cộng lại thành $Z(S_n)$.
:::

Công thức mũ của Chương 8 cho cùng đẳng thức này từ một phía khác. Một hoán vị của $[n]$ là một tập các chu trình. Gán cho một chu trình độ dài $k$ trọng số $p_k$. Có $(k - 1)!$ chu trình trên $k$ nhãn, nên các chu trình có hàm sinh mũ $\sum_k (k - 1)! \, p_k t^k / k! = \sum_k p_k t^k / k$. Theo @thm:lbl-exponential-formula, hàm mũ của nó là $\sum_n \bigl( \sum_{\sigma \in S_n} p^{m(\sigma)} \bigr) t^n / n!$, và tổng bên trong chia cho $n!$ là $Z(S_n)$.

## Đa tập từ chỉ số chu trình

Cho $\mathcal{B}$ là một lớp của Chương 7, với $b_n$ đối tượng cỡ $n$ và chuỗi $B(x)$. Một đa tập gồm $j$ đối tượng của $\mathcal{B}$ là một cách tô các vị trí $1, \dots, j$ với các đối tượng của $\mathcal{B}$ làm màu, sai khác mọi hoán vị của các vị trí. Gán cho màu $\beta$ trọng số $x^{\lvert \beta \rvert}$. Có vô hạn màu, nhưng chỉ hữu hạn màu của mỗi cỡ. Vậy các số hạng đến $x^N$ của bảng kê chỉ liên quan đến hữu hạn màu có cỡ nhiều nhất $N$, và @thm:pol-polya áp dụng được cho chúng. Tổng lũy thừa @eq:pol-power-sum trở thành
$$ p_k = \sum_{\beta \in \mathcal{B}} x^{k \lvert \beta \rvert} = B(x^k) . $$
Vậy các đa tập gồm đúng $j$ đối tượng của $\mathcal{B}$, đếm theo cỡ, có chuỗi
$$ \operatorname{MSET}_j(\mathcal{B})(x) = Z(S_j) \bigl( B(x), B(x^2), \dots, B(x^j) \bigr) . $$ {#eq:pol-mset-j}
Lấy tổng theo $j$ với @eq:pol-symmetric-gf tại $t = 1$. Kết quả là $\exp \bigl( \sum_k B(x^k)/k \bigr)$, chuỗi của @thm:smb-multiset. Theo cùng cách, $Z(C_j)$ tại $p_k = B(x^k)$ đếm các vòng gồm $j$ đối tượng, và tổng theo $j$ là @eq:smb-cycle. Các phép dựng của Chương 7 là các trường hợp $G = S_j$ và $G = C_j$ của định lý Pólya.

Với $j = 2$, @eq:pol-mset-j cho $\frac{1}{2} \bigl( B(x)^2 + B(x^2) \bigr)$. Số hạng $B(x)^2$ đếm các cặp có thứ tự, và $B(x^2)$ bù lại các cặp gồm hai đối tượng bằng nhau, mà $B(x)^2$ đếm một lần chứ không phải hai lần. Với các cây có gốc, một gốc mang một đa tập gồm một số bất kỳ cây con, và
$$ H(x) = x \sum_{j \ge 0} Z(S_j) \bigl( H(x), H(x^2), \dots \bigr) $$
lại chính là @eq:smb-rooted-trees.

## Ankan và ancol

Một ankan $\mathrm{C}_n \mathrm{H}_{2n+2}$ là một cây gồm $n$ nguyên tử cacbon, mỗi nguyên tử có nhiều nhất 4 láng giềng, như ở Chương 7. Bỏ đi một nguyên tử hiđrô khỏi một ankan. Kết quả là một [gốc ankyl]{.idx} $\mathrm{C}_n \mathrm{H}_{2n+1}$, với một liên kết tự do tại một nguyên tử cacbon. Gắn một nhóm $\mathrm{OH}$ vào liên kết tự do, và kết quả là một [ancol]{.idx} $\mathrm{C}_n \mathrm{H}_{2n+1} \mathrm{OH}$. Vậy các ancol có $n$ nguyên tử cacbon chính là các gốc có $n$ nguyên tử cacbon.

Một gốc là một cây có gốc: gốc của cây là nguyên tử cacbon có liên kết tự do. Gốc của cây có ba liên kết khác, và mỗi liên kết giữ một nguyên tử hiđrô hoặc một gốc nhỏ hơn. Cho $\mathcal{R}$ là lớp các gốc cùng với một đối tượng cỡ 0, nguyên tử hiđrô. Khi đó một gốc cỡ $n \ge 1$ là một gốc cây cùng một đa tập gồm đúng 3 đối tượng của $\mathcal{R}$ có tổng cỡ $n - 1$. Theo @eq:pol-mset-j với $j = 3$ và @eq:pol-s3-s4,
$$ R(x) = 1 + \frac{x}{6} \bigl( R(x)^3 + 3 R(x) R(x^2) + 2 R(x^3) \bigr) . $$ {#eq:pol-radicals}
Hệ số của $x^n$ ở vế phải chỉ phụ thuộc vào $r_0, \dots, r_{n-1}$, nên phương trình tìm lần lượt từng $r_n$:
$$ r_n = 1, 1, 1, 2, 4, 8, 17, 39, 89, 211, 507 \qquad (n = 0, \dots, 10) . $$
Có 2 propanol và 4 butanol, và 8 pentanol.

Một ankan có một nguyên tử cacbon được đánh dấu là một gốc cây cùng một đa tập gồm đúng 4 đối tượng của $\mathcal{R}$, với chuỗi $x \, Z(S_4) \bigl( R(x), \dots, R(x^4) \bigr)$. Để bỏ dấu, ta dùng ý tưởng của công thức Otter @eq:smb-otter. Mỗi liên kết giữa hai nguyên tử cacbon cắt cây thành hai gốc, và một cặp không thứ tự gồm hai gốc có chuỗi $\frac{1}{2} \bigl( (R(x) - 1)^2 + (R(x^2) - 1) \bigr)$. Các liên kết mà hai phía là cùng một gốc có chuỗi $R(x^2) - 1$. Như với công thức Otter, trong mỗi cây, số loại nguyên tử cacbon nhiều hơn số loại liên kết có hai phía khác nhau đúng 1. Vậy các ankan có chuỗi
$$ A(x) = x \, Z(S_4) \bigl( R(x), \dots, R(x^4) \bigr) - \frac{1}{2} \Bigl( \bigl( R(x) - 1 \bigr)^2 - \bigl( R(x^2) - 1 \bigr) \Bigr) . $$ {#eq:pol-alkanes}
Các hệ số của nó là
$$ a_n = 1, 1, 1, 2, 3, 5, 9, 18, 35, 75, 159, 355, 802 \qquad (n = 1, \dots, 13) . $$
@fig:pol-alkanes vẽ các ankan có đến 6 nguyên tử cacbon.

::: figure fig:pol-alkanes {fig=d2-pol-alkanes width=1.0}
Các cây cacbon của các ankan có từ 1 đến 6 nguyên tử cacbon, bỏ qua các nguyên tử hiđrô. Các hàng chứa 1, 1, 1, 2, 3 và 5 cây. Mỗi nguyên tử cacbon có 4 láng giềng cacbon được tô màu: nguyên tử thứ nhất nằm trong neopentan, $\mathrm{C}_5 \mathrm{H}_{12}$, và nguyên tử thứ hai trong 2,2-đimetylbutan, $\mathrm{C}_6 \mathrm{H}_{14}$.
:::

`Alkyl` và `Alkanes` trong `examples/D2/polya` tính các chuỗi này bằng @eq:pol-radicals và @eq:pol-alkanes, và các phép kiểm thử so sánh chúng với các dãy A000598 và A000602 của OEIS. A. Cayley đã đếm các ankan đến $n = 13$ năm 1875 bằng một phương pháp khác, dùng tâm của các cây [@cayley1875]. Các tổng của ông với $n = 12$ và $n = 13$ là 357 và 799, và các giá trị đúng 355 và 802 được tìm ra về sau [@rains1999]. G. Pólya đã rút ra các phương trình như @eq:pol-radicals và @eq:pol-alkanes năm 1937, như ứng dụng chính của định lý của ông [@polya1937].

::: check chk:pol-trees
1. Khai triển @eq:pol-symmetric-gf đến $t^3$, và so sánh với $Z(S_3)$.
2. Dùng @eq:pol-radicals để tìm $r_4 = 4$, và vẽ 4 gốc butyl.
3. Tìm $a_4$ từ @eq:pol-alkanes.
:::

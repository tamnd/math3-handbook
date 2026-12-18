---
title: Tính chính quy
source: content/N6-measure/03-lebesgue-measure/04-omeas-regularity.md
source_hash: "2549509b"
translator: agent
reviewed_by: ""
---

Một tập đo được Lebesgue có thể rất phức tạp, nhưng nếu bỏ qua một sai số nhỏ thì nó dễ nắm bắt. Trong @fig:omeas-regularity tập $E$ nằm giữa một tập compact $K$ và một tập mở $U$, và vành $U \setminus K$ có độ đo nhỏ. Mục này chứng minh rằng mọi tập đo được đều có thể kẹp lại như vậy.

::: figure fig:omeas-regularity {fig=n6-omeas-regularity width=0.5}
Một tập $E$ (nhạt, biên liền) giữa một tập compact $K$ (đậm) và một tập mở $U$ (biên nét đứt). Ở đây $E$ là miền bên trong $r = 1 + 0.25\cos 3t + 0.1\sin 5t$, còn $K$ và $U$ là các miền bên trong $r - 0.12$ và $r + 0.12$. Vành $U \setminus K$ có diện tích $0.24 \cdot 2\pi \approx 1.51$, và đưa hai đường cong lại gần $E$ hơn sẽ làm nó nhỏ tùy ý.
:::

Hình vẽ nằm trong mặt phẳng, nơi @sec:omeas-rn định nghĩa độ đo Lebesgue. Các chứng minh dưới đây làm trên đường thẳng, và chúng dùng được trong $\mathbb{R}^n$ với các hộp thay cho các khoảng.

::: definition def:omeas-regular (Độ đo chính quy)
Cho $\mu$ là một độ đo trên một $\sigma$-đại số các tập con của $\mathbb{R}^n$ chứa các tập Borel, và cho $E$ thuộc $\sigma$-đại số đó. Độ đo $\mu$ là **chính quy ngoài** trên $E$ nếu
$$ \mu(E) = \inf \{ \mu(U) : U \supseteq E, \ U \text{ mở} \}, $$
và **chính quy trong** trên $E$ nếu
$$ \mu(E) = \sup \{ \mu(K) : K \subseteq E, \ K \text{ compact} \}. $$
Độ đo là chính quy ngoài hay chính quy trong nếu nó như vậy trên mọi tập của $\sigma$-đại số của nó.
:::

## Tính chính quy ngoài

Tính chính quy ngoài gần như là định nghĩa của $m^*$, vì một phủ của $E$ bằng các khoảng mở có hợp là một tập mở $U \supseteq E$.

::: example ex:omeas-regular-rationals
Cho $E = \mathbb{Q} \cap [0, 1]$. Tập mở $U \supseteq E$ của @ex:omeas-first-measures có $m(U) \le \varepsilon$, nên $m$ chính quy ngoài trên $E$. Các tập compact nằm trong $E$ có độ đo $0$, nên $m$ cũng chính quy trong trên $E$.
:::

::: lemma lem:omeas-outer-regular
Với mọi tập $E \subseteq \mathbb{R}$, đo được hay không,
$$ m^*(E) = \inf \{ m(U) : U \supseteq E, \ U \text{ mở} \}. $$ {#eq:omeas-outer-regular}
:::

::: proof
Nếu $U \supseteq E$ mở thì $m^*(E) \le m(U)$ theo tính đơn điệu. Với bất đẳng thức kia, ta có thể giả sử $m^*(E) < \infty$. Cho $\varepsilon > 0$, lấy một phủ của $E$ bằng các khoảng mở $I_k$ với $\sum_k \ell(I_k) \le m^*(E) + \varepsilon$. Khi đó $U = \bigcup_k I_k$ mở, chứa $E$, và $m(U) \le \sum_k m(I_k) \le m^*(E) + \varepsilon$.
:::

## Định lý chính

Với các tập đo được, ta có nhiều hơn: tập mở gần $E$ về độ đo, chứ không chỉ về kích thước.

::: theorem thm:omeas-regularity (Tính chính quy của độ đo Lebesgue)
Với một tập $E \subseteq \mathbb{R}$, các mệnh đề sau tương đương.

1. $E$ đo được Lebesgue.
2. Với mọi $\varepsilon > 0$ có một tập mở $U \supseteq E$ với $m^*(U \setminus E) < \varepsilon$.
3. Có một tập $G_\delta$ $G \supseteq E$ với $m^*(G \setminus E) = 0$.
4. Với mọi $\varepsilon > 0$ có một tập đóng $F \subseteq E$ với $m^*(E \setminus F) < \varepsilon$.
5. Có một tập $F_\sigma$ $H \subseteq E$ với $m^*(E \setminus H) = 0$.

Nếu $E$ đo được thì $m(E) = \sup \{ m(K) : K \subseteq E \text{ compact} \}$. Vậy độ đo Lebesgue là chính quy ngoài và chính quy trong.
:::

::: proof
*1 suy ra 2.* Trước hết cho $m(E) < \infty$. Theo @lem:omeas-outer-regular có một tập mở $U \supseteq E$ với $m(U) < m(E) + \varepsilon$. Cả hai tập đều đo được và $m(E)$ hữu hạn, nên $m(U \setminus E) = m(U) - m(E) < \varepsilon$. Nếu $m(E) = \infty$, cắt $E$ thành các mảnh $E_k$ nằm trong các khoảng $[j, j + 1)$, $j \in \mathbb{Z}$, đánh số $k = 1, 2, \dots$. Chọn các tập mở $U_k \supseteq E_k$ với $m(U_k \setminus E_k) < \varepsilon 2^{-k}$. Khi đó $U = \bigcup_k U_k$ mở và $m(U \setminus E) < \sum_k \varepsilon 2^{-k} = \varepsilon$.

*2 suy ra 3.* Chọn các tập mở $U_k \supseteq E$ với $m^*(U_k \setminus E) < \frac1k$ và đặt $G = \bigcap_k U_k$, một tập $G_\delta$. Khi đó $G \setminus E \subseteq U_k \setminus E$ với mỗi $k$, nên $m^*(G \setminus E) < \frac1k$ với mọi $k$, và nó bằng $0$.

*3 suy ra 1.* $E = G \setminus (G \setminus E)$. Tập $G$ là tập Borel, nên đo được, và $G \setminus E$ có độ đo ngoài $0$, nên nó đo được theo @prop:omeas-null-measurable. Do đó $E$ đo được.

*1 suy ra 4 và 5.* Nếu $E$ đo được thì phần bù của nó cũng vậy. Áp dụng 2 cho $\mathbb{R} \setminus E$: có một tập mở $U \supseteq \mathbb{R} \setminus E$ với $m(U \setminus (\mathbb{R} \setminus E)) < \varepsilon$. Khi đó $F = \mathbb{R} \setminus U$ đóng, nằm trong $E$, và $E \setminus F = U \cap E = U \setminus (\mathbb{R} \setminus E)$. Đó là 4. Tương tự, 3 cho phần bù cho ta 5.

*5 suy ra 1.* $E = H \cup (E \setminus H)$, một tập Borel cùng với một tập có độ đo ngoài $0$. Và 4 suy ra 5 như 2 suy ra 3.

*Tính chính quy trong.* Cho $E$ đo được và $t < m(E)$. Các tập $E \cap [-n, n]$ tăng tới $E$, nên theo tính liên tục từ dưới của độ đo, $m(E \cap [-n, n]) > t$ với một $n$ nào đó. Tập $E' = E \cap [-n, n]$ đo được với độ đo hữu hạn, và theo 4 có một tập đóng $F \subseteq E'$ với $m(E' \setminus F) < m(E') - t$, nên $m(F) > t$. Tập $F$ đóng và bị chặn, nên nó compact.
:::

Các mệnh đề 3 và 5 nói rằng một tập đo được Lebesgue sai khác một tập Borel bởi một tập có độ đo $0$. Đó là lời hứa của @rem:omeas-l-not-all.

::: corollary cor:omeas-borel-modulo-null
Một tập $E \subseteq \mathbb{R}$ đo được Lebesgue khi và chỉ khi $E = B \cup N$ với $B$ là tập Borel và $N$ nằm trong một tập Borel có độ đo $0$.
:::

::: proof
Nếu $E$ đo được, lấy $B = H$ từ mệnh đề 5 và $N = E \setminus H$. Theo mệnh đề 3 cho $N$, tập có độ đo ngoài $0$, có một tập $G_\delta$ $G \supseteq N$ với $m(G) = 0$. Chiều ngược lại đúng vì $\mathcal{L}$ chứa các tập Borel và các tập con của các tập không.
:::

## Gần như một hợp hữu hạn các khoảng

Một tập mở có độ đo hữu hạn là một hợp rời đếm được các khoảng mở, và phần đuôi của tổng độ dài của chúng nhỏ. Vậy một tập có độ đo hữu hạn gần như là một hợp hữu hạn các khoảng, nguyên lý đầu tiên trong ba nguyên lý của J. E. Littlewood.

::: example ex:omeas-fat-cantor-intervals
Tập Cantor béo $S$ có độ đo $\frac12$. Bước $S_k$ là hợp của $2^k$ khoảng đóng có tổng độ dài $\frac12 + 2^{-k-1}$, và $S \subseteq S_k$. Vậy $m(S_k \triangle S) = m(S_k \setminus S) = 2^{-k-1}$, và $S$ cách một hợp của $2^k$ khoảng không quá $2^{-k-1}$. Để sai số dưới $0.001$ ta cần $k = 9$, tức là $512$ khoảng.
:::

Phát biểu tổng quát là @exr:omeas-finite-union. Trong Chương 8, cùng ý tưởng ấy chỉ ra rằng các hàm bậc thang trù mật trong các hàm khả tích.

Tính chính quy trong cần các tập compact, không phải các tập mở: tập Cantor béo $S$ có $m(S) = \frac12$, nhưng nó không chứa khoảng nào, nên tập mở duy nhất nằm trong nó là tập rỗng.

::: check chk:omeas-regularity
1. Cho một tập mở $U \supseteq [0, 1]$ với $m(U \setminus [0, 1]) < 0.01$, và một tập compact $K \subseteq (0, 1)$ với $m((0, 1) \setminus K) < 0.01$.
2. Cho $E$ là tập các số vô tỉ trong $[0, 1]$. Tìm một tập đóng $F \subseteq E$ với $m(F) > 0.99$.
3. Chứng minh của *1 suy ra 2* dùng việc $m(E)$ hữu hạn ở đâu?
:::

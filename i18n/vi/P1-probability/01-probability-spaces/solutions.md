---
title: Lời giải
source: content/P1-probability/01-probability-spaces/solutions.md
source_hash: "5e0eee02"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ps-outcomes-events
1. Một kết cục là một cặp có thứ tự $(c_1, c_2)$ gồm hai lá bài khác nhau. Có $52 \cdot 51 = 2652$ kết cục.
2. Biến cố là $\{(1, 5), (1, 6), (2, 6), (5, 1), (6, 1), (6, 2)\}$, gồm 6 kết cục, nên xác suất của nó là $\frac{6}{36} = \frac16$.
3. Đúng một trong hai biến cố $A$ và $B$: $(A \cap B^c) \cup (A^c \cap B)$. Ít nhất hai trong ba biến cố $A$, $B$, $C$: $(A \cap B) \cup (A \cap C) \cup (B \cap C)$.
:::

::: answer chk:ps-beyond-finite
1. Mặt ngửa đầu tiên xuất hiện sau lần tung thứ 3 khi ba lần tung đầu đều ra mặt sấp, với xác suất $\frac18$. Tính bằng tổng: $1 - \frac12 - \frac14 - \frac18 = \frac18$.
2. Mỗi điểm có xác suất 0, nên phép lấy tổng sẽ cho 0 với mọi tập, kể cả toàn bộ hình vuông, trong khi hình vuông phải có xác suất 1. Hơn nữa, một tổng các số hạng dương trên một tập không đếm được không có nghĩa như một số.
3. Chia $[0, 1]$ thành $n$ đoạn có độ dài $\frac1n$. Đường chéo nằm trong hợp của $n$ hình vuông nhỏ có cạnh $\frac1n$, với tổng diện tích $n \cdot \frac{1}{n^2} = \frac1n$. Vậy xác suất của nó không vượt quá $\frac1n$ với mọi $n$, nên bằng 0.
:::

::: answer chk:ps-axioms
1. Các nguyên tử là $\{1\}$, $\{2\}$ và $\{3, 4\}$, nên σ-đại số có $2^3 = 8$ phần tử:

   $$ \{\varnothing, \{1\}, \{2\}, \{3, 4\}, \{1, 2\}, \{1, 3, 4\}, \{2, 3, 4\}, \Omega\} . $$
2. Không. Bản thân tập $\mathbb{N}$ không hữu hạn, nên quy tắc 1 bị vi phạm. Quy tắc 2 cũng bị vi phạm: phần bù của một tập hữu hạn là tập vô hạn.
3. Không. Phép mở rộng bằng tổng cho $\mathbb{P}(\Omega) = 0.5 + 0.3 + 0.3 = 1.1$, chứ không phải 1.
:::

::: answer chk:ps-rules
1. $\mathbb{P}(A \cap B) = 0.6 + 0.5 - 0.8 = 0.3$, và $\mathbb{P}(A \setminus B) = \mathbb{P}(A) - \mathbb{P}(A \cap B) = 0.3$.
2. Không. Công thức bao hàm và loại trừ sẽ cho $\mathbb{P}(A \cup B) = 0.7 + 0.6 - 0.2 = 1.1 > 1$.
3. Theo công thức bao hàm và loại trừ và $\mathbb{P}(A \cup B) \le 1$: $\mathbb{P}(A \cap B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cup B) \ge \mathbb{P}(A) + \mathbb{P}(B) - 1$.
:::

::: answer chk:ps-continuity
1. Hợp là $(0, 1]$. Tính liên tục từ dưới cho $\mathbb{P}((0, 1]) = \lim (1 - \frac1n) = 1$.
2. $\mathbb{P}(D_n) = 2^{-n}$. Các biến cố giảm dần, và giao của chúng là biến cố toàn bộ dãy có dạng $HTHT\ldots$, chỉ gồm một kết cục. Xác suất của nó là $\lim 2^{-n} = 0$.
3. Các biến cố không đơn điệu: $A_1 = [0, \frac12]$ không là tập con của $A_2 = [\frac12, 1]$, và $A_2$ không là tập con của $A_1$. Ở đây $\mathbb{P}(A_n) = \frac12$ với mọi $n$, nhưng các tập không tiến đến một tập giới hạn nào.
:::

::: answer chk:ps-discrete
1. $\sum_{k=1}^{\infty} 2^{-3k} = \frac{1/8}{1 - 1/8} = \frac17$.
2. $\sum_{n=0}^{\infty} 3^{-n} = \frac{1}{1 - 1/3} = \frac32$, nên $c = \frac23$.
3. Không gian mẫu $\{H, T\}^{\mathbb{N}}$ không đếm được, và mỗi kết cục có xác suất 0. Các trọng số bằng 0 cộng lại bằng 0, chứ không bằng 1.
:::

::: answer chk:ps-uniform-interval
1. $\frac13 + \frac14 = \frac{7}{12}$. Chữ số đầu tiên là số lẻ trên $[0.1, 0.2)$, $[0.3, 0.4)$, $[0.5, 0.6)$, $[0.7, 0.8)$ và $[0.9, 1)$, nên xác suất là $5 \cdot 0.1 = 0.5$.
2. Khoảng $[3, 3.5]$ có xác suất $\frac{0.5}{4} = \frac18$, và điểm 5 có xác suất 0. Tổng cộng là $\frac18$.
3. $\frac{2\ell}{\pi d} = \frac{2}{\pi} \approx 0.637$, lớn hơn $\frac12$.
:::

::: answer chk:ps-vitali
1. Có: $\frac56 - \frac13 = \frac12$ là số hữu tỉ. Có: $(\sqrt2 - 1) - (\sqrt2 - \frac54) = \frac14$ là số hữu tỉ.
2. “Nhiều nhất một” cho $v = w$ trong phần chứng minh rằng các tập $V_r$ rời nhau. “Ít nhất một” cho điểm $v$ trong lớp của $y$ trong phần chứng minh rằng hợp là $[0, 1)$.
3. Các điểm của $[0.7, 0.75)$ đi tới $[0.95, 1)$, và các điểm của $[0.75, 0.9)$ đi tới $[0, 0.15)$. Tập sau khi quay là $[0, 0.15) \cup [0.95, 1)$, có độ dài $0.15 + 0.05 = 0.2$, bằng độ dài ban đầu.
:::

## Bài tập

::: solution exr:ps-axioms-compute
1. $\mathbb{P}(A \cup B) = 0.5 + 0.4 - 0.1 = 0.8$.
2. Theo các luật De Morgan, $A^c \cap B^c = (A \cup B)^c$, nên xác suất của nó là $1 - 0.8 = 0.2$.
3. $\mathbb{P}(A \setminus B) = \mathbb{P}(A) - \mathbb{P}(A \cap B) = 0.4$, theo quy tắc hiệu với $A \cap B \subseteq A$.
4. Đúng một biến cố xảy ra trên $(A \cup B) \setminus (A \cap B)$, nên xác suất là $0.8 - 0.1 = 0.7$.
:::

::: solution exr:ps-sigma-check
1. Có. Các phần bù đi thành cặp: $\{1, 2\}$ với $\{3, 4\}$, và $\varnothing$ với $\Omega$. Mỗi hợp của các phần tử của họ đều thuộc họ.
2. Không. Quy tắc 2 bị vi phạm: thiếu phần bù $\{3, 4\}$ của $\{1, 2\}$.
3. Có. Các phần tử của họ là tất cả các hợp của ba nguyên tử $\{1\}$, $\{2\}$ và $\{3, 4\}$, và có $2^3 = 8$ hợp như vậy. Phần bù của một hợp các nguyên tử là hợp của các nguyên tử còn lại.
4. Không. Quy tắc 2 bị vi phạm: thiếu $\varnothing = \Omega^c$.
:::

::: solution exr:ps-impossible-values
1. Công thức bao hàm và loại trừ sẽ cho $\mathbb{P}(A \cup B) = 0.6 + 0.7 - 0.2 = 1.1$, nhưng một xác suất không vượt quá 1.
2. $A \cap B \subseteq A$, nên tính đơn điệu cho $\mathbb{P}(A \cap B) \le \mathbb{P}(A) = 0.3$, chứ không thể bằng $0.4$.
3. $A \subseteq A \cup B$, nên $\mathbb{P}(A \cup B) \ge \mathbb{P}(A) = 0.5$, chứ không thể bằng $0.4$.
:::

::: solution exr:ps-dice-events
1. Số lớn hơn không vượt quá 4 với $4 \cdot 4 = 16$ cặp, và không vượt quá 3 với $9$ cặp. Vậy nó bằng đúng 4 với $16 - 9 = 7$ cặp, và xác suất là $\frac{7}{36}$.
2. Tích là số lẻ chỉ khi cả hai số đều lẻ, tức là với $3 \cdot 3 = 9$ cặp. Theo quy tắc phần bù, xác suất để tích là số chẵn là $1 - \frac{9}{36} = \frac34$.
3. Tổng bằng 10 với 3 cặp, bằng 11 với 2 cặp và bằng 12 với 1 cặp. Xác suất là $\frac{6}{36} = \frac16$.
4. Các cặp $(i, i + 1)$ với $i = 1, \ldots, 5$ và các cặp đảo ngược của chúng: 10 cặp, với xác suất $\frac{10}{36} = \frac{5}{18}$.
:::

::: solution exr:ps-discrete-weights
1. $\sum_{n=1}^{\infty} 4^{-n} = \frac{1/4}{1 - 1/4} = \frac13$, nên $c = 3$.
2. $\sum_{k=0}^{\infty} 3 \cdot 4^{-(2k+1)} = \frac34 \cdot \frac{1}{1 - 1/16} = \frac34 \cdot \frac{16}{15} = \frac45$.
3. $\sum_{n=3}^{\infty} 3 \cdot 4^{-n} = 3 \cdot \frac{4^{-3}}{1 - 1/4} = \frac{1}{16}$. Để kiểm tra: $1 - \frac34 - \frac{3}{16} = \frac{1}{16}$.
:::

::: solution exr:ps-union-bound-use
1. Cho $F_k$ là biến cố “phép thử $k$ báo động giả”. Theo @thm:union-bound, $\mathbb{P}(F_1 \cup \cdots \cup F_{20}) \le 20 \cdot 0.002 = 0.04$.
2. Theo các luật De Morgan, $(A_1 \cap \cdots \cap A_n)^c = A_1^c \cup \cdots \cup A_n^c$. Quy tắc phần bù và cận hợp cho
$$ \mathbb{P}(A_1 \cap \cdots \cap A_n) = 1 - \mathbb{P}(A_1^c \cup \cdots \cup A_n^c) \ge 1 - \sum_{k=1}^{n} \mathbb{P}(A_k^c) . $$
3. Với $A_k = F_k^c$, mọi phép thử đều đạt với xác suất ít nhất là $1 - 0.04 = 0.96$.
:::

::: solution exr:ps-first-head-even
1. Biến cố này là hợp rời nhau của các biến cố $\{2k\}$, $k \ge 1$. Theo tính cộng tính đếm được và chuỗi hình học,
$$ \sum_{k=1}^{\infty} (1 - p)^{2k - 1} p = \frac{p(1 - p)}{1 - (1 - p)^2} = \frac{p(1 - p)}{p(2 - p)} = \frac{1 - p}{2 - p} . $$
2. Với $p = \frac12$: $\frac{1/2}{3/2} = \frac13$. Ngoài ra, $\frac{1 - p}{2 - p} < \frac12$ có nghĩa là $2 - 2p < 2 - p$, tức là $p > 0$, và điều này đúng. Bằng lời: nhóm các lần tung thành từng cặp $(1, 2)$, $(3, 4)$, và cứ thế tiếp tục. Trong mỗi cặp, mặt ngửa đầu tiên rơi vào lần tung lẻ có khả năng cao hơn rơi vào lần tung chẵn, vì $(1 - p)^{2k-2} p > (1 - p)^{2k-1} p$.
3. $\sum_{k=1}^{\infty} (1 - p)^{3k - 1} p = \frac{p (1 - p)^2}{1 - (1 - p)^3}$. Với $p = \frac12$, giá trị này là $\frac{1/8}{7/8} = \frac17$, như ở @chk:ps-discrete.
:::

::: solution exr:ps-two-sided-bound
Bất đẳng thức bên phải là cận hợp cho ba biến cố. Với bất đẳng thức bên trái, công thức cho ba biến cố cho
$$ \mathbb{P}(A \cup B \cup C) = S_1 - S_2 + \mathbb{P}(A \cap B \cap C) \ge S_1 - S_2 , $$
vì một xác suất luôn không âm. Hai cận chênh nhau $S_2$, nên chúng gần nhau khi các giao từng đôi có xác suất nhỏ. Khi đó tổng $S_1$ là một ước lượng tốt cho xác suất của hợp.
:::

::: solution exr:ps-uniform-events
1. Với $x \ge 0$, $x^2 < \frac12$ có nghĩa là $x < \frac{1}{\sqrt2}$. Biến cố là $[0, \frac{1}{\sqrt2})$, với xác suất $\frac{1}{\sqrt2} \approx 0.707$.
2. Biến cố là hợp của 10 khoảng rời nhau $[0.00, 0.01)$, $[0.11, 0.12)$, và cứ thế cho đến $[0.99, 1)$, mỗi khoảng có độ dài $0.01$. Xác suất là $0.1$.
3. Với $x \in [0, 1]$, $\sin(\pi x) > \frac12$ có nghĩa là $\frac{\pi}{6} < \pi x < \frac{5\pi}{6}$, nên biến cố là $(\frac16, \frac56)$, với xác suất $\frac23$.
4. Các khoảng $[\frac13, \frac12]$, $[\frac15, \frac14]$, và cứ thế tiếp tục, đôi một rời nhau. Tính cộng tính đếm được cho
$$ \sum_{k=1}^{\infty} \left(\frac{1}{2k} - \frac{1}{2k + 1}\right) = \frac12 - \frac13 + \frac14 - \frac15 + \cdots = 1 - \ln 2 \approx 0.307 . $$
Chuỗi ở giữa có các tổng riêng $1 - (1 - \frac12 + \frac13 - \cdots + \frac{1}{2N + 1})$, và chúng dần tới $1 - \ln 2$.
:::

::: solution exr:ps-inclusion-exclusion-three
1. Áp dụng quy tắc cho hai biến cố với $A \cup B$ và $C$:
$$ \mathbb{P}(A \cup B \cup C) = \mathbb{P}(A \cup B) + \mathbb{P}(C) - \mathbb{P}((A \cup B) \cap C) . $$
Ở đây $(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$, và quy tắc cho hai biến cố cho xác suất của tập này là $\mathbb{P}(A \cap C) + \mathbb{P}(B \cap C) - \mathbb{P}(A \cap B \cap C)$. Khai triển cả $\mathbb{P}(A \cup B)$, rồi gom các số hạng lại.
2. Cho $D_k$ là biến cố “chia hết cho $k$”. Khi đó $\mathbb{P}(D_k) = \lfloor 1000/k \rfloor / 1000$, và $D_2 \cap D_3 = D_6$, và tương tự cho các giao khác. Số lượng các số cần đếm là
$$ 500 + 333 + 200 - 166 - 100 - 66 + 33 = 734 , $$
nên xác suất là $0.734$.
:::

::: solution exr:ps-lean-union-bound
Định lý của Mathlib áp dụng trực tiếp:

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (A : ℕ → Set Ω) : P (⋃ n, A n) ≤ ∑' n, P (A n) :=
  measure_iUnion_le A
```

Phát biểu Lean không đòi hỏi các tập `A n` đo được, tức là không đòi hỏi chúng là biến cố. Một độ đo trong Mathlib gán một giá trị cho mọi tập con, thông qua độ đo ngoài của nó, và cận hợp đúng cho mọi tập con. Các giá trị nằm trong $[0, \infty]$, nên tổng luôn tồn tại. Instance `IsProbabilityMeasure P` cũng không cần đến.
:::

::: solution exr:ps-buffon-simulation
1. Với $\pi \approx 3.14159$, các sai số là $0.510$, $0.157$, $0.017$, $0.008$ và $0.004$. Chúng không giảm 10 lần sau mỗi bước. Qua bốn bước, chúng giảm khoảng 120 lần, gần với $\sqrt{10}^4 = 100$, nên sai số có dáng điệu như $1/\sqrt{n}$, kèm theo những dao động ngẫu nhiên.
2. Các tỉ lệ nằm gần $\frac{2}{\pi} \approx 0.6366$, và với $n = 10^6$, chúng lệch khỏi giá trị đó khoảng $0.0005$ từ hạt giống này sang hạt giống khác.
3. Thay dòng `s := Direction(rng)` bằng `s := rng.Float64()`. Với $\ell = d = 1$, tỉ lệ tiến đến $\frac{\ell}{2d} = 0.5$, chứ không phải $\frac{2}{\pi}$.
:::

::: hint exr:ps-continuity-full
1. Cho các biến cố rời nhau $A_1, A_2, \ldots$, đặt $B_n = A_1 \cup \cdots \cup A_n$. Các biến cố $B_n$ tăng dần đến $\bigcup_k A_k$, và tính cộng tính hữu hạn cho $\mathbb{P}(B_n) = \sum_{k \le n} \mathbb{P}(A_k)$.
2. Đặt $C_n = \bigcup_{k > n} A_k$. Các biến cố $C_n$ giảm dần về $\varnothing$, và $\mathbb{P}(\bigcup_k A_k) = \sum_{k \le n} \mathbb{P}(A_k) + \mathbb{P}(C_n)$.
:::

::: hint exr:ps-generated-partition
1. Chứng minh rằng họ tất cả các hợp của các nguyên tử là một σ-đại số, và mỗi σ-đại số chứa các nguyên tử đều chứa tất cả các hợp này. Các cách chọn nguyên tử khác nhau cho các hợp khác nhau, vì các nguyên tử rời nhau và khác rỗng.
2. Với một σ-đại số hữu hạn $\mathcal{F}$ và $\omega \in \Omega$, cho $C(\omega)$ là giao của tất cả các phần tử của $\mathcal{F}$ chứa $\omega$. Chứng minh rằng các tập phân biệt $C(\omega)$ tạo thành một phân hoạch và sinh ra $\mathcal{F}$.
:::

::: hint exr:ps-countable-null
1. Các khoảng có tổng độ dài không vượt quá $\sum_k \varepsilon 2^{-k} = \varepsilon$.
2. Sau $n$ bước, còn lại $2^n$ khoảng đóng có độ dài $3^{-n}$; gọi hợp của chúng là $K_n$. Mỗi $K_n$ là một hợp hữu hạn các khoảng, nên là một tập Borel, và $K = \bigcap_n K_n$. Hãy dùng tính liên tục từ trên.
3. Viết các điểm trong cơ số 3. Các điểm của $K$ là những điểm có một khai triển trong cơ số 3 chỉ dùng các chữ số 0 và 2. Hãy so sánh với các dãy tung đồng xu của @sec:ps-beyond-finite.
:::

::: hint exr:ps-atoms-countable
Với mỗi $n \ge 1$, có nhiều nhất $n$ kết cục với $\mathbb{P}(\{\omega\}) > \frac1n$, vì nếu không thì có $n + 1$ kết cục trong số đó với tổng xác suất lớn hơn 1. Tập các kết cục có xác suất dương là hợp theo $n$ của các tập hữu hạn này.
:::

::: hint exr:ps-buffon
1. Vẽ tam giác vuông có cạnh huyền là nửa cây kim và có một cạnh góc vuông nằm trên đường vuông góc với các đường thẳng. Một cây kim với $\ell \le d$ cắt hai đường thẳng chỉ khi nó nằm vuông góc với các đường thẳng, với $\theta = \frac{\pi}{2}$ và $x = \frac{d}{2} = \frac{\ell}{2}$, một tập có diện tích 0.
2. Tính diện tích của miền $x \le \frac{\ell}{2} \sin\theta$ trong hình chữ nhật, như ở @sec:ps-uniform-interval, rồi chia cho $\frac{\pi d}{4}$.
3. Giải $\frac{h}{n} \approx \frac{2\ell}{\pi d}$ theo $\pi$.
4. Cây kim cắt một đường thẳng khi $x \le \min(\frac{\ell}{2} \sin\theta, \frac{d}{2})$. Tách tích phân tại $\theta_0 = \arcsin(d/\ell)$. Đáp số là
$$ \frac{2\ell}{\pi d}\left(1 - \sqrt{1 - d^2/\ell^2}\right) + 1 - \frac{2}{\pi} \arcsin\frac{d}{\ell} . $$
:::

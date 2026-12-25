---
title: σ-đại số và các tiên đề của Kolmogorov
source: content/P1-probability/01-probability-spaces/03-ps-axioms.md
source_hash: "05539d4d"
translator: agent
reviewed_by: ""
---

Giả sử ta biết xác suất của biến cố $A$ “phi tiêu rơi vào nửa bên trái”. Khi đó ta cũng muốn biết xác suất của “phi tiêu không rơi vào nửa bên trái”, tức là phần bù $A^c$. Nếu ta biết xác suất của các biến cố “mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$” với mọi $n$, thì ta muốn biết xác suất của hợp của chúng, “mặt ngửa xuất hiện ở một lần tung nào đó”. Vậy họ các biến cố phải chứa phần bù của mỗi biến cố và hợp của mỗi dãy biến cố. Đó chính là định nghĩa sau.

::: definition def:sigma-algebra (σ-đại số)
Cho $\Omega$ là một tập. Một họ $\mathcal{F}$ các tập con của $\Omega$ là một **σ-đại số** trên $\Omega$ nếu

1. $\Omega \in \mathcal{F}$;
2. nếu $A \in \mathcal{F}$ thì $A^c \in \mathcal{F}$;
3. nếu $A_1, A_2, A_3, \ldots \in \mathcal{F}$ thì $\bigcup_{n=1}^{\infty} A_n \in \mathcal{F}$.

Khi đó cặp $(\Omega, \mathcal{F})$ là một **không gian đo được**.
:::

::: lean def:sigma-algebra
:::

Chữ σ (sigma) là viết tắt của “sum” (tổng), một từ cũ chỉ phép hợp, và nó nhắc ta rằng quy tắc 3 nói về một họ đếm được các tập. Một σ-đại số đóng với các phép toán khác mà ta cần, như mệnh đề sau cho thấy.

::: proposition prop:ps-sigma-closed (Một σ-đại số chứa những gì)
Cho $\mathcal{F}$ là một σ-đại số trên $\Omega$, và cho $A, B, A_1, A_2, \ldots \in \mathcal{F}$. Khi đó

1. $\varnothing \in \mathcal{F}$;
2. $A \cup B \in \mathcal{F}$, và $A_1 \cup \cdots \cup A_n \in \mathcal{F}$ với mọi $n$;
3. $\bigcap_{n=1}^{\infty} A_n \in \mathcal{F}$, và $A \cap B \in \mathcal{F}$;
4. $A \setminus B \in \mathcal{F}$.
:::

::: proof
1. $\varnothing = \Omega^c$, và $\Omega \in \mathcal{F}$ theo quy tắc 1, nên $\varnothing \in \mathcal{F}$ theo quy tắc 2.
2. Đặt $A_1 = A$, $A_2 = B$ và $A_k = \varnothing$ với $k \ge 3$. Mọi tập này đều thuộc $\mathcal{F}$, và hợp của chúng là $A \cup B$, nên $A \cup B \in \mathcal{F}$ theo quy tắc 3. Với $n$ tập, ta đặt $A_k = \varnothing$ với $k > n$ theo cùng cách đó.
3. Theo các luật De Morgan cho họ tập (@prop:sets-de-morgan-families), $\bigcap_n A_n = \left(\bigcup_n A_n^c\right)^c$. Mỗi $A_n^c$ thuộc $\mathcal{F}$ theo quy tắc 2, hợp của chúng cũng vậy theo quy tắc 3, và phần bù của hợp đó cũng vậy theo quy tắc 2. Với hai tập, ta dùng dãy $A, B, \Omega, \Omega, \ldots$.
4. $A \setminus B = A \cap B^c$, tập này thuộc $\mathcal{F}$ theo quy tắc 2 và phần 3.
:::

::: lean prop:ps-sigma-closed
:::

Vậy bên trong một σ-đại số, ta có thể lấy phần bù, hợp hữu hạn và hợp đếm được, giao hữu hạn và giao đếm được, và hiệu, bao nhiêu lần tùy ý, mà không bao giờ ra khỏi họ đó.

::: example ex:ps-sigma-examples (Các σ-đại số)
1. Họ $\{\varnothing, \Omega\}$ là một σ-đại số, σ-đại số nhỏ nhất trên $\Omega$. Nó chỉ biết “có điều gì đó xảy ra”.
2. $\mathcal{P}(\Omega)$, [[power-set]], tức là họ mọi tập con, là một σ-đại số, σ-đại số lớn nhất trên $\Omega$.
3. Với mỗi $A \subseteq \Omega$, họ $\{\varnothing, A, A^c, \Omega\}$ là một σ-đại số. Phần bù của mỗi phần tử của họ vẫn thuộc họ, và mỗi hợp các phần tử của họ là một trong bốn tập đó.
4. Trên $\Omega = \mathbb{N}$, họ các tập $A$ sao cho $A$ hoặc $A^c$ hữu hạn đóng với phép lấy phần bù và hợp hữu hạn. Họ này không phải là một σ-đại số: nó chứa mọi tập $\{2n\}$, nhưng không chứa hợp $\{0, 2, 4, \ldots\}$ của các tập đó, vì tập này và phần bù của nó đều vô hạn.
:::

Một phản ví dụ trên một tập nhỏ: trên $\Omega = \{1, 2, 3\}$, họ $\{\varnothing, \{1\}, \{2\}, \Omega\}$ không phải là một σ-đại số. Phần bù của $\{1\}$ là $\{2, 3\}$, và tập này không có trong họ. Nếu thêm vào các phần bù và các hợp còn thiếu, ta được $\{\varnothing, \{1\}, \{2\}, \{3\}, \{1, 2\}, \{1, 3\}, \{2, 3\}, \Omega\}$, tức là toàn bộ $\mathcal{P}(\Omega)$.

## σ-đại số sinh bởi một họ tập

Ví dụ vừa rồi cho thấy một phương pháp. Ta bắt đầu với một số tập mà ta muốn là biến cố, rồi thêm vào mọi tập mà các quy tắc buộc phải có. Kết quả là σ-đại số nhỏ nhất chứa các tập đã cho.

::: proposition prop:ps-generated (σ-đại số sinh bởi một họ)
Cho $\mathcal{C}$ là một họ các tập con của $\Omega$. Giao của mọi σ-đại số trên $\Omega$ chứa $\mathcal{C}$ là một σ-đại số. Ta ký hiệu nó là $\sigma(\mathcal{C})$ và gọi nó là σ-đại số sinh bởi $\mathcal{C}$. Nó chứa $\mathcal{C}$, và nó nằm trong mọi σ-đại số chứa $\mathcal{C}$.
:::

::: proof
Có ít nhất một σ-đại số chứa $\mathcal{C}$, đó là $\mathcal{P}(\Omega)$, nên phép giao được lấy trên một họ khác rỗng. Gọi giao đó là $\mathcal{G}$: một tập thuộc $\mathcal{G}$ khi nó thuộc mọi σ-đại số $\mathcal{F}$ với $\mathcal{C} \subseteq \mathcal{F}$. Mỗi $\mathcal{F}$ như vậy chứa $\Omega$, nên $\Omega \in \mathcal{G}$. Nếu $A \in \mathcal{G}$ thì $A$ thuộc mọi $\mathcal{F}$ như vậy, nên $A^c$ cũng thuộc tất cả các σ-đại số đó, và $A^c \in \mathcal{G}$. Hợp đếm được cũng làm như vậy. Do đó $\mathcal{G}$ là một σ-đại số. Mỗi $\mathcal{F}$ như vậy chứa $\mathcal{C}$, nên $\mathcal{G}$ chứa $\mathcal{C}$. Cuối cùng, $\mathcal{G} \subseteq \mathcal{F}$ với mọi $\mathcal{F}$ như vậy, theo định nghĩa của phép giao.
:::

::: lean prop:ps-generated
:::

::: example ex:ps-generated-two (σ-đại số của hai biến cố)
Cho $A$ và $B$ là hai tập con của $\Omega$ ở vị trí tổng quát. Chúng cắt $\Omega$ thành bốn mảnh, gọi là các nguyên tử $A \cap B$, $A \cap B^c$, $A^c \cap B$ và $A^c \cap B^c$, như ở @fig:ps-sigma-algebra (a). Theo @prop:ps-sigma-closed, mỗi nguyên tử thuộc $\sigma(\{A, B\})$. Mỗi hợp các nguyên tử cũng thuộc σ-đại số này. Có $2^4 = 16$ hợp như vậy, mỗi cách chọn các nguyên tử cho một hợp, và hình (b) vẽ tất cả các hợp đó. 16 tập này đóng với phép lấy phần bù và phép hợp: phần bù của một hợp các nguyên tử là hợp của các nguyên tử còn lại. Vậy $\sigma(\{A, B\})$ có đúng 16 phần tử. @exr:ps-generated-partition xét $k$ nguyên tử theo cùng cách này.
:::

::: figure fig:ps-sigma-algebra {fig=p1-sigma-algebra width=1.0}
σ-đại số sinh bởi hai biến cố. (a) Các biến cố $A$ (bên trái) và $B$ (bên phải) cắt $\Omega$ thành bốn nguyên tử. (b) 16 phần tử của $\sigma(\{A, B\})$: mỗi phần tử là một hợp các nguyên tử, được tô đậm. Phần tử đầu tiên là $\varnothing$ và phần tử cuối cùng là $\Omega$.
:::

Trên $\mathbb{R}$, σ-đại số được dùng nhiều nhất là σ-đại số sinh bởi các khoảng. Đó là σ-đại số các tập Borel, $\mathcal{B}(\mathbb{R})$, và trên một khoảng $[a, b]$ nó được sinh bởi các khoảng con của $[a, b]$. Nó chứa mọi khoảng, mọi tập mở, mọi tập đóng, mọi tập đếm được, và mọi tập mà bạn gặp trong cuốn sách này. @sec:ps-vitali cho thấy nó không chứa mọi tập con.

## Biến cố và xác suất

::: definition def:event-general (Biến cố)
Cho $(\Omega, \mathcal{F})$ là một không gian đo được. Một **biến cố** là một phần tử của $\mathcal{F}$.
:::

::: lean def:event-general
:::

Vậy một biến cố không phải là một tập con tùy ý của $\Omega$. Nó là một tập con mà mô hình đo được. Trong một mô hình hữu hạn, ta lấy $\mathcal{F} = \mathcal{P}(\Omega)$ và mọi tập con đều là biến cố, như trong môn toán rời rạc.

::: definition def:probability-space (Không gian xác suất)
Cho $(\Omega, \mathcal{F})$ là một không gian đo được. Một **độ đo xác suất** trên $(\Omega, \mathcal{F})$ là một hàm $\mathbb{P} : \mathcal{F} \to [0, 1]$ sao cho

1. $\mathbb{P}(\Omega) = 1$;
2. (tính cộng tính đếm được) nếu $A_1, A_2, A_3, \ldots \in \mathcal{F}$ đôi một rời nhau thì
$$ \mathbb{P}\left(\bigcup_{n=1}^{\infty} A_n\right) = \sum_{n=1}^{\infty} \mathbb{P}(A_n) . $$

Khi đó bộ ba $(\Omega, \mathcal{F}, \mathbb{P})$ là một **không gian xác suất**.
:::

::: lean def:probability-space
:::

Đôi một rời nhau nghĩa là $A_i \cap A_j = \varnothing$ với mọi $i \ne j$. Các giá trị của $\mathbb{P}$ nằm trong $[0, 1]$, nên [[series]] ở vế phải có các số hạng không âm. Các tổng riêng của nó bị chặn bởi 1, như ta sẽ thấy dưới đây, nên theo @prop:ser-nonneg-bounded chuỗi hội tụ. Theo @prop:ser-rearrange-absolute, tổng của chuỗi không phụ thuộc vào thứ tự của các tập, khớp với sự kiện rằng một hợp không phụ thuộc vào thứ tự.

Đó là các tiên đề của Kolmogorov, từ năm 1933 [@kolmogorov1933]. Chúng không nói gì về việc xác suất “là” gì: một tần suất trong nhiều lần thử, một mức độ tin tưởng, hay một tính đối xứng của phép thử. Chúng chỉ cố định các quy tắc. Mọi cách diễn giải đều phải tuân theo chúng, và mọi định lý của cuốn sách này đều suy ra từ chúng.

::: proposition prop:ps-finite-additivity (Tập rỗng và tính cộng tính hữu hạn)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất. Khi đó $\mathbb{P}(\varnothing) = 0$. Nếu $A_1, \ldots, A_n \in \mathcal{F}$ đôi một rời nhau thì $\mathbb{P}(A_1 \cup \cdots \cup A_n) = \mathbb{P}(A_1) + \cdots + \mathbb{P}(A_n)$.
:::

::: proof
Đặt $c = \mathbb{P}(\varnothing)$. Các tập $\varnothing, \varnothing, \varnothing, \ldots$ đôi một rời nhau, vì $\varnothing \cap \varnothing = \varnothing$, và hợp của chúng là $\varnothing$. Tính cộng tính đếm được cho $c = c + c + c + \cdots$. Các tổng riêng $nc$ của vế phải hội tụ về $c$. Chúng chỉ hội tụ khi $c = 0$, nên $\mathbb{P}(\varnothing) = 0$.

Với hữu hạn tập, ta đặt $A_k = \varnothing$ với $k > n$. Dãy $A_1, A_2, \ldots$ đôi một rời nhau, và hợp của nó là $A_1 \cup \cdots \cup A_n$. Tính cộng tính đếm được cho tổng $\mathbb{P}(A_1) + \cdots + \mathbb{P}(A_n) + 0 + 0 + \cdots$, tức là tổng hữu hạn.
:::

::: lean prop:ps-finite-additivity
:::

Bây giờ ta có thể kiểm tra rằng mô hình hữu hạn của môn toán rời rạc khớp với khung mới.

::: proposition prop:finite-space-is-probability-space (Không gian hữu hạn là không gian xác suất)
Cho $\Omega$ là một tập hữu hạn và cho $p : \Omega \to [0, \infty)$ là các trọng số với $\sum_{\omega \in \Omega} p(\omega) = 1$. Với $A \subseteq \Omega$, đặt $\mathbb{P}(A) = \sum_{\omega \in A} p(\omega)$. Khi đó $(\Omega, \mathcal{P}(\Omega), \mathbb{P})$ là một không gian xác suất.
:::

::: proof
Theo @ex:ps-sigma-examples, $\mathcal{P}(\Omega)$ là một σ-đại số. Với mỗi $A$, ta có $0 \le \mathbb{P}(A) \le \sum_{\omega \in \Omega} p(\omega) = 1$, vì các trọng số không âm. Ngoài ra $\mathbb{P}(\Omega) = 1$.

Để chứng minh tính cộng tính đếm được, cho $A_1, A_2, \ldots$ là các tập con đôi một rời nhau của $\Omega$, với hợp là $A$. Vì $\Omega$ hữu hạn và các tập rời nhau, chỉ có hữu hạn tập trong số đó khác rỗng. Giả sử các tập khác rỗng nằm trong số $A_1, \ldots, A_m$. Khi đó $A = A_1 \cup \cdots \cup A_m$, và mỗi kết cục của $A$ nằm trong đúng một tập $A_k$. Vậy tổng trên $A$ tách ra:
$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) = \sum_{k=1}^{m} \sum_{\omega \in A_k} p(\omega) = \sum_{k=1}^{m} \mathbb{P}(A_k) . $$
Các số hạng với $k > m$ bằng $\mathbb{P}(\varnothing) = 0$, nên tổng đếm được bằng chính tổng hữu hạn đó.
:::

::: lean prop:finite-space-is-probability-space
:::

::: example ex:ps-two-dice-space (Hai con xúc xắc như một không gian xác suất)
Với hai con xúc xắc, $\Omega = \{1, \ldots, 6\}^2$, $\mathcal{F} = \mathcal{P}(\Omega)$ có $2^{36}$ phần tử, và $p(\omega) = \frac{1}{36}$ với mỗi $\omega$. Theo @prop:finite-space-is-probability-space, đây là một không gian xác suất. Nếu ta chỉ quan tâm tổng có bằng 7 hay không, ta cũng có thể dùng σ-đại số $\{\varnothing, A, A^c, \Omega\}$ với $\mathbb{P}(A) = \frac16$ và $\mathbb{P}(A^c) = \frac56$. Đây là một không gian xác suất nhỏ hơn trên cùng $\Omega$: nó không trả lời được câu hỏi “con xúc xắc đỏ có ra mặt 6 không?”, vì $B$ không phải là một biến cố của nó.
:::

::: pitfall pit:ps-finite-additivity-not-enough (Hai tập là chưa đủ)
Một hàm có $\mathbb{P}(\Omega) = 1$ và $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$ với mọi $A$ và $B$ rời nhau không phải lúc nào cũng là một độ đo xác suất. Trên $\mathbb{N}$ với họ tập của @ex:ps-sigma-examples (4), đặt $\mathbb{P}(A) = 0$ khi $A$ hữu hạn và $\mathbb{P}(A) = 1$ khi $A^c$ hữu hạn. Hàm này cộng tính hữu hạn. Nhưng $\mathbb{N}$ là hợp của các tập rời nhau $\{n\}$, nên tính cộng tính đếm được sẽ cho $1 = 0 + 0 + \cdots = 0$. Quy tắc cho một họ đếm được các tập thực sự là một điều kiện bổ sung.
:::

::: check chk:ps-axioms
1. Trên $\Omega = \{1, 2, 3, 4\}$, tìm σ-đại số nhỏ nhất chứa $\{1\}$ và $\{2\}$. Nó có bao nhiêu phần tử?
2. Họ các tập con hữu hạn của $\mathbb{N}$ có phải là một σ-đại số trên $\mathbb{N}$ không? Hãy giải thích.
3. Trên $\Omega = \{a, b, c\}$, hàm với $\mathbb{P}(\{a\}) = 0.5$, $\mathbb{P}(\{b\}) = 0.3$ và $\mathbb{P}(\{c\}) = 0.3$, mở rộng bằng cách lấy tổng, có phải là một độ đo xác suất không?
:::

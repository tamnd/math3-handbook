---
title: Kiểm tra tính độc lập trên các họ sinh
source: content/P3-probability-theory/03-independence-zero-one/01-indep-generators.md
source_hash: "bd04e5a1"
translator: agent
reviewed_by: ""
---

Trong P1, hai biến ngẫu nhiên là độc lập khi mỗi biến cố về biến thứ nhất độc lập với mỗi biến cố về biến thứ hai. Trên một không gian hữu hạn, ta có thể kiểm tra điều này bằng cách đếm. Trên một không gian tổng quát, có quá nhiều biến cố để kiểm tra, và mục này chứng tỏ rằng chỉ cần một họ nhỏ các biến cố là đủ.

::: example ex:indep-two-dice (Hai con xúc xắc, mọi cặp biến cố)
Gieo hai con xúc xắc cân đối, với các giá trị $X$ và $Y$, trên $36$ kết cục đồng khả năng $(x, y)$. Một biến cố về $X$ có dạng $\{X \in a\}$ với $a$ là một tập con của $\{1, \ldots, 6\}$, nên có $2^6 = 64$ biến cố như thế. Tương tự, có $64$ biến cố về $Y$. Chương trình đếm các cặp $(A, B)$ gồm một biến cố về $X$ và một biến cố về $Y$ thỏa mãn $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$. Nó thấy rằng cả $4096$ cặp đều đạt.

Tổng $X + Y$ nhận các giá trị từ $2$ đến $12$, nên có $2^{11} = 2048$ biến cố về nó. Trong $64 \cdot 2048 = 131072$ cặp gồm một biến cố về $X$ và một biến cố về $X + Y$, chỉ có 26320 cặp đạt. Trong số đó có các cặp mà một biến cố là $\varnothing$ hoặc $\Omega$, vì các cặp này luôn đạt. Hai họ này không độc lập: $\mathbb{P}(X = 6, X + Y = 2) = 0$, còn $\mathbb{P}(X = 6) \, \mathbb{P}(X + Y = 2) = \frac16 \cdot \frac1{36}$.

Bây giờ chỉ lấy $6$ biến cố $\{X \le i\}$ với $i = 1, \ldots, 6$ và $6$ biến cố $\{Y \le j\}$. Với $36$ cặp này, việc kiểm tra chỉ mất một dòng: $\mathbb{P}(X \le i, Y \le j) = \frac{ij}{36} = \frac{i}{6} \cdot \frac{j}{6}$. Định lý của mục này nói rằng $36$ cặp này đã cho cả $4096$ cặp.
:::

```go file=examples/P3/zeroone/zeroone.go region=dice
for a := 0; a < 64; a++ {
    for b := 0; b < 64; b++ {
        na, nb, nab := 0, 0, 0 // counts out of 36
        for x := range 6 {
            for y := range 6 {
                inA, inB := a>>x&1 == 1, b>>y&1 == 1
                if inA {
                    na++
                }
                if inB {
                    nb++
                }
                if inA && inB {
                    nab++
                }
            }
        }
        total++
        if 36*nab == na*nb { // P(A ∩ B) = P(A) P(B), times 36^2
            indep++
        }
    }
}
```

@fig:indep-generators vẽ một biến cố của quy tắc tích trên $36$ kết cục, và các hình chữ nhật $\{X \le i\} \cap \{Y \le j\}$, chúng tạo thành một π-hệ.

::: figure fig:indep-generators {fig=p3-indep-generators width=1.0 panels=2}
$36$ kết cục của hai con xúc xắc. (a) Biến cố $\{X \in \{2, 5\}\} \cap \{Y \in \{1, 3, 4\}\}$ có $6$ ô, và $\frac{6}{36} = \frac26 \cdot \frac36$. (b) Các hình chữ nhật $\{X \le i\} \cap \{Y \le j\}$ với $(i, j) = (2, 2)$, $(4, 3)$ và $(6, 5)$. Giao của hai hình chữ nhật như thế lại là một hình như thế, nên chúng tạo thành một π-hệ, và xác suất của chúng là $\frac{i}{6} \cdot \frac{j}{6}$.
:::

## Các σ-đại số độc lập

Chương 1 gắn với mỗi phần tử ngẫu nhiên $X$ σ-đại số $\sigma(X)$ gồm các biến cố về $X$ (@def:pspace-generated). Tính độc lập là một tính chất của các σ-đại số này, và định nghĩa chính là định nghĩa của P1 cho các biến cố, với một biến cố lấy từ mỗi σ-đại số.

::: definition def:indep-sigma-algebras (Các σ-đại số độc lập)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất và cho $(\mathcal{F}_i)_{i \in I}$ là một họ các σ-đại số con của $\mathcal{F}$. Họ này là một họ **các σ-đại số độc lập** khi với mỗi tập hữu hạn $J \subseteq I$ và mỗi cách chọn các biến cố $A_j \in \mathcal{F}_j$ với $j \in J$,
$$ \mathbb{P}\Big( \bigcap_{j \in J} A_j \Big) = \prod_{j \in J} \mathbb{P}(A_j) . $$ {#eq:indep-product-rule}
Các phần tử ngẫu nhiên $(X_i)_{i \in I}$ là độc lập khi các σ-đại số $\sigma(X_i)$ độc lập. Các lớp biến cố $(\mathcal{C}_i)_{i \in I}$, mỗi lớp là một tập con của $\mathcal{F}$, là độc lập khi @eq:indep-product-rule đúng với mỗi $J$ hữu hạn và mỗi cách chọn $A_j \in \mathcal{C}_j$.
:::

Với các biến ngẫu nhiên, đây là định nghĩa [[independent-random-variables]] trong P1, @def:independent-random-variables, vì $\sigma(X)$ là họ các biến cố $\{X \in B\}$ với $B$ là tập Borel. Với các biến cố, $A_1, A_2, \ldots$ độc lập toàn phần theo nghĩa của @def:mutually-independent khi và chỉ khi các σ-đại số $\{\varnothing, A_i, A_i^c, \Omega\}$ độc lập, theo @prop:cp-independent-complements. Tập chỉ số $I$ có thể vô hạn, nhưng mỗi điều kiện chỉ liên quan đến hữu hạn biến cố.

## Một π-hệ là đủ

Các hình chữ nhật của @ex:indep-two-dice tạo thành một π-hệ: giao của hai hình chữ nhật như thế lại là một hình như thế. Chương 1 đã chứng tỏ rằng một xác suất được xác định bởi các giá trị của nó trên một π-hệ sinh ra σ-đại số (@thm:pspace-law-unique). Cùng lập luận đó, với định lý π-λ của N6 (@thm:salg-pi-lambda), chứng minh rằng tính độc lập được xác định trên một π-hệ.

::: theorem thm:indep-pi-system (Tính độc lập được kiểm tra trên các π-hệ)
Cho $(\mathcal{P}_i)_{i \in I}$ là các lớp biến cố, mỗi lớp là một π-hệ. Nếu các lớp $\mathcal{P}_i$ độc lập thì các σ-đại số $\sigma(\mathcal{P}_i)$ độc lập.
:::

::: proof
Cố định một tập hữu hạn $J \subseteq I$. Ta chứng minh @eq:indep-product-rule với $A_j \in \sigma(\mathcal{P}_j)$, $j \in J$, và ta lần lượt thay từng lớp $\mathcal{P}_j$ bằng σ-đại số của nó.

Cố định $j_0 \in J$ và các biến cố $A_j \in \mathcal{P}_j$ với $j \in J \setminus \{j_0\}$, và đặt $C = \bigcap_{j \ne j_0} A_j$. Gọi $\mathcal{D}$ là lớp các biến cố $A$ thỏa mãn $\mathbb{P}(A \cap C) = \mathbb{P}(A) \prod_{j \ne j_0} \mathbb{P}(A_j)$. Khi đó:

1. $\Omega \in \mathcal{D}$, vì các lớp $\mathcal{P}_j$ với $j \in J \setminus \{j_0\}$ thỏa mãn @eq:indep-product-rule, như một họ hữu hạn nhỏ hơn;
2. nếu $A \in \mathcal{D}$ thì $\mathbb{P}(A^c \cap C) = \mathbb{P}(C) - \mathbb{P}(A \cap C)$, và bước 1 cho $\mathbb{P}(C) = \prod_{j \ne j_0} \mathbb{P}(A_j)$, nên $A^c \in \mathcal{D}$;
3. nếu $A_1, A_2, \ldots$ rời nhau và thuộc $\mathcal{D}$ thì $A = \bigcup_n A_n \in \mathcal{D}$, nhờ tính cộng tính đếm được ở cả hai vế.

Vậy $\mathcal{D}$ là một hệ Dynkin, hay λ-hệ (@def:salg-dynkin). Theo giả thiết, nó chứa π-hệ $\mathcal{P}_{j_0}$. Theo định lý π-λ, $\mathcal{D}$ chứa $\sigma(\mathcal{P}_{j_0})$.

Vậy các lớp $\sigma(\mathcal{P}_{j_0})$ và $\mathcal{P}_j$ với $j \ne j_0$ là độc lập. Mỗi lớp vẫn là một π-hệ, nên cùng bước đó áp dụng được cho chỉ số tiếp theo của $J$. Sau $|J|$ bước, mỗi $\mathcal{P}_j$ được thay bằng $\sigma(\mathcal{P}_j)$.
:::

Giả thiết cần cho mỗi họ con hữu hạn, chứ không chỉ cho cả họ $J$. Ở bước 1 của chứng minh, họ nhỏ hơn cho $\Omega \in \mathcal{D}$. Nếu $\Omega$ thuộc mỗi $\mathcal{P}_i$, như với các hình chữ nhật, thì điều kiện cho cả họ đã chứa các điều kiện cho các họ nhỏ hơn.

Các biến cố $\{X \le x\}$, $x \in \mathbb{R}$, tạo thành một π-hệ sinh ra $\sigma(X)$. Vậy định lý cho tiêu chuẩn độc lập của P1 theo các hàm phân phối, @exr:indep-joint-cdf: các biến ngẫu nhiên thực $X_1, \ldots, X_n$ độc lập khi và chỉ khi
$$ \mathbb{P}(X_1 \le x_1, \ldots, X_n \le x_n) = \prod_{k=1}^{n} \mathbb{P}(X_k \le x_k) \quad \text{với mọi } x_1, \ldots, x_n \in \mathbb{R} . $$
Với các lần tung đồng xu của Chương 1, các tập trụ $\{X_1 = b_1, \ldots, X_n = b_n\}$ có xác suất $2^{-n}$, nên $\mathbb{P}(X_1 = b_1, \ldots, X_n = b_n) = \prod_{i \le n} \mathbb{P}(X_i = b_i)$. Với một họ con $J \subseteq \{1, \ldots, n\}$, ta lấy tổng theo các giá trị của các tọa độ nằm ngoài $J$, và quy tắc tích cũng đúng cho $J$. Mỗi lớp $\{\varnothing, \{X_i = 0\}, \{X_i = 1\}, \Omega\}$ là một π-hệ sinh ra $\sigma(X_i)$. Vậy theo định lý, các lần tung trong ba mô hình của @prop:pspace-three-models là độc lập.

## Các khối của một họ độc lập

Một dãy độc lập có thể được cắt thành các khối, như trong ví dụ con khỉ của P1 (@ex:cp-monkey). Mỗi khối cho một σ-đại số. Định lý tiếp theo nói rằng các σ-đại số này lại độc lập. Nó được dùng trong hầu hết các chứng minh của chương này.

@fig:indep-grouping cho thấy các khối như thế với mười hai biến.

::: figure fig:indep-grouping {fig=p3-indep-grouping width=1.0}
Các biến $X_1, \ldots, X_{12}$ của một dãy độc lập, được cắt thành các khối $\{1, 2, 3\}$, $\{4, 5\}$, $\{6, \ldots, 9\}$ và $\{10, 11, 12\}$. Mỗi khối sinh ra một σ-đại số. Theo @thm:indep-grouping, bốn σ-đại số này độc lập.
:::

::: theorem thm:indep-grouping (Bổ đề nhóm)
Cho $(\mathcal{F}_i)_{i \in I}$ là các σ-đại số độc lập, và cho $(I_k)_{k \in K}$ là các tập con rời nhau của $I$. Đặt $\mathcal{G}_k = \sigma\big(\bigcup_{i \in I_k} \mathcal{F}_i\big)$. Khi đó các σ-đại số $(\mathcal{G}_k)_{k \in K}$ độc lập.
:::

::: proof
Gọi $\mathcal{P}_k$ là lớp các giao hữu hạn $A_{i_1} \cap \cdots \cap A_{i_m}$ với các chỉ số phân biệt $i_1, \ldots, i_m$ trong $I_k$ và $A_{i_l} \in \mathcal{F}_{i_l}$. Giao của hai tập như thế lại là một tập như thế, sau khi gộp các tập có cùng chỉ số, vì mỗi $\mathcal{F}_i$ đóng với phép giao. Vậy $\mathcal{P}_k$ là một π-hệ, và nó sinh ra $\mathcal{G}_k$, vì nó chứa mỗi $\mathcal{F}_i$ với $i \in I_k$.

Lấy một tập hữu hạn $L \subseteq K$ và một tập $B_k \in \mathcal{P}_k$ với mỗi $k \in L$. Mỗi $B_k$ là giao của các biến cố lấy từ các $\mathcal{F}_i$ phân biệt với $i \in I_k$, và các khối $I_k$ rời nhau. Vậy mọi biến cố này đến từ các σ-đại số phân biệt, và @eq:indep-product-rule cho các $\mathcal{F}_i$ cho
$$ \mathbb{P}\Big( \bigcap_{k \in L} B_k \Big) = \prod_{k \in L} \prod_{l} \mathbb{P}(A_{i_l}) = \prod_{k \in L} \mathbb{P}(B_k) . $$
Vậy các lớp $\mathcal{P}_k$ độc lập, và @thm:indep-pi-system hoàn tất chứng minh.
:::

Một hàm của một khối là đo được đối với σ-đại số của khối đó. Vậy với một dãy độc lập $X_1, X_2, \ldots$, các biến $X_1 + X_2 + X_3$, $\max(X_4, X_5)$ và $\limsup_n X_n$ độc lập, vì chúng dùng các khối rời nhau $\{1, 2, 3\}$, $\{4, 5\}$ và $\{6, 7, \ldots\}$. Biến cuối cùng cần khối vô hạn: $\limsup_n X_n$ không phụ thuộc vào $X_1, \ldots, X_5$, và nó đo được đối với $\sigma(X_6, X_7, \ldots)$.

::: pitfall pit:indep-overlap (Các khối phải rời nhau)
Các khối $\{1, 2\}$ và $\{2, 3\}$ có chung vị trí $2$, và bổ đề nhóm không nói gì về chúng. Với các bit cân đối $B_1, B_2, B_3$, các tổng $B_1 + B_2$ và $B_2 + B_3$ không độc lập: $\mathbb{P}(B_1 + B_2 = 2, B_2 + B_3 = 0) = 0$, còn mỗi thừa số bằng $\frac14$. Các biến cố chuỗi liên tiếp của @sec:indep-borel-cantelli chồng lên nhau theo cách này, và chứng minh cho chúng phải xử lý các phần chồng nhau.
:::

::: check chk:indep-generators
1. Với hai con xúc xắc, các biến cố $\{X \text{ chẵn}\}$ và $\{X + Y = 7\}$ có độc lập không? Các σ-đại số $\sigma(X)$ và $\sigma(\mathbf{1}\{X + Y = 7\})$ có độc lập không?
2. Vì sao @thm:indep-pi-system cần mỗi $\mathcal{P}_i$ là một π-hệ? Hãy nêu hai lớp độc lập mà các σ-đại số của chúng không độc lập. Gợi ý: dùng ba biến cố của ví dụ XOR trong P1.
3. Với một dãy độc lập $X_1, X_2, \ldots$, các tổng $\sum_{n \ge 1} X_{2n}$ và $\sum_{n \ge 1} X_{2n - 1}$ có độc lập không, khi cả hai chuỗi đều hội tụ?
:::

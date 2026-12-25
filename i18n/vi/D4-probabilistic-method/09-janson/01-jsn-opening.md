---
title: Xác suất không có tam giác
source: content/D4-probabilistic-method/09-janson/01-jsn-opening.md
source_hash: "0fb07a05"
translator: agent
reviewed_by: ""
---

Gọi $X$ là số tam giác của $G(n, p)$. Mỗi bộ ba trong $\binom{n}{3}$ bộ ba đỉnh sinh ra một tam giác với xác suất $p^3$, nên $\mathbb{E} X = \binom{n}{3} p^3$. Tại $p = c/n$, số đếm này hội tụ theo phân phối tới phân phối Poisson với trung bình $c^3/6$, và $\mathbb{P}(X = 0) \to e^{-c^3/6}$ (@prop:gnp-cycles-poisson). Chương này đặt cùng câu hỏi đó cho mọi $p$, với các cận đúng cho từng $n$.

## Các biến cố dạng $B_i \subseteq R$

Các tam giác là một ví dụ của một khung cảnh tổng quát. Một tập ngẫu nhiên $R$ lấy mỗi điểm của một tập hữu hạn một cách độc lập, và mỗi biến cố đòi hỏi một tập cố định nằm trong $R$.

::: definition def:jsn-setting (Khung cảnh Janson)
Cho $\Omega$ là một tập hữu hạn, và với mỗi $x \in \Omega$ cho $p_x \in [0, 1]$. Gọi $R$ là tập con ngẫu nhiên của $\Omega$ chứa mỗi $x$ với xác suất $p_x$, một cách độc lập. Cho $B_1, \dots, B_m$ là các tập con của $\Omega$, với $m \ge 0$, và gọi $A_i$ là biến cố $B_i \subseteq R$. Với $i \ne j$, ta viết $i \sim j$ khi $B_i \cap B_j \ne \emptyset$. Đặt
$$ \mu = \sum_{i=1}^{m} \mathbb{P}(A_i) , \qquad \Delta = \sum_{(i, j) : \, i \sim j} \mathbb{P}(A_i \cap A_j) , $$ {#eq:jsn-mu-delta}
trong đó $\Delta$ là tổng trên các cặp có thứ tự.
:::

::: lean def:jsn-setting
:::

Ở đây $\mathbb{P}(A_i) = \prod_{x \in B_i} p_x$ và $\mathbb{P}(A_i \cap A_j) = \prod_{x \in B_i \cup B_j} p_x$. Các tập $B_i$ không nhất thiết đôi một khác nhau, và $B_i = \emptyset$ cho một biến cố có xác suất $1$. Nếu $i \ne j$ và $i \not\sim j$ thì $A_i$ và $A_j$ phụ thuộc vào hai tập điểm rời nhau, nên chúng độc lập. Vì vậy quan hệ $\sim$ thỏa mãn yêu cầu của @def:smm-delta, và $\mu$, $\Delta$ chính là các tổng của Chương 3. Số biến cố xảy ra, $X = \sum_i \mathbf{1}_{A_i}$, có trung bình $\mu$.

Mỗi $A_i$ là một biến cố tăng: nếu $R$ chứa $B_i$ thì mọi tập lớn hơn cũng chứa $B_i$. Theo ngôn ngữ của Chương 8, $A_i$ là tập trên gồm các tập con của $\Omega$ chứa $B_i$ (@def:corr-up-set). Biến cố không có $A_i$ nào xảy ra là $\bigcap_i A_i^c$, tức là biến cố $X = 0$.

::: example ex:jsn-triangles (Các tam giác của G(n, p))
Cho $\Omega$ là tập gồm $\binom{n}{2}$ cặp đỉnh của $K_n$, với $n \ge 3$, và cho mọi $p_x = p$, để $R$ là tập cạnh của $G(n, p)$. Với mỗi bộ ba đỉnh $T$, gọi $B_T$ là tập gồm ba cặp đỉnh của nó. Khi đó $A_T$ là biến cố $T$ sinh ra một tam giác, và $\mu = \binom{n}{3} p^3$. Hai bộ ba thỏa mãn $T \sim T'$ khi chúng có chung một cặp, tức là khi $|T \cap T'| = 2$. Mỗi bộ ba có chung một cặp với $3(n - 3)$ bộ ba khác, và hợp của hai tam giác có $5$ cạnh. Do đó
$$ \Delta = 3 (n - 3) \binom{n}{3} p^5 = 3 (n - 3) p^2 \mu . $$ {#eq:jsn-triangle-delta}
:::

Hai bộ ba có chung đúng một đỉnh cho hai biến cố độc lập, vì chúng không có cặp chung nào. @fig:jsn-pairs cho thấy hai loại cặp này. Với $n = 6$ có $20$ bộ ba và $380$ cặp có thứ tự gồm hai bộ ba khác nhau: $180$ cặp có chung một cạnh, $180$ cặp có chung một đỉnh, và $20$ cặp rời nhau.

::: figure fig:jsn-pairs {fig=d4-jsn-pairs width=1}
Hai loại cặp tam giác trong $K_n$. (a) Các tam giác $123$ và $234$ có chung cạnh $23$. Cả hai cùng có mặt với xác suất $p^5$, và cặp này được tính trong $\Delta$. (b) Các tam giác $123$ và $345$ có chung đỉnh $3$ nhưng không có cạnh chung. Chúng độc lập, cả hai cùng có mặt với xác suất $p^6$, và cặp này không được tính trong $\Delta$.
:::

## Một cận dưới từ bất đẳng thức Harris

Các biến cố $A_i^c$ là biến cố giảm, nên bất đẳng thức Harris chặn dưới xác suất của giao của chúng bằng tích các xác suất (@cor:corr-harris-product). Giả sử $\mathbb{P}(A_i) \le \varepsilon < 1$ với mọi $i$. Với $0 \le x < 1$ ta có $\ln(1 - x) \ge -x/(1 - x)$, nên $1 - \mathbb{P}(A_i) \ge \exp(-\mathbb{P}(A_i)/(1 - \varepsilon))$. Do đó
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \ge \prod_{i=1}^{m} \big( 1 - \mathbb{P}(A_i) \big) \ge e^{-\mu / (1 - \varepsilon)} . $$ {#eq:jsn-harris}
Khi mọi $\mathbb{P}(A_i)$ đều nhỏ, cận dưới này gần với $e^{-\mu}$, giá trị ứng với các biến cố độc lập. Với $G(100, 0.03)$, tích bằng $(1 - 0.03^3)^{161700} = 0.0127$, và nó trùng với $e^{-\mu}$ đến bốn chữ số.

Bất đẳng thức @eq:jsn-harris không cần điều kiện nào về sự phụ thuộc. Phần còn lại của chương cần một cận trên. Nói chung cận đó không thể là $e^{-\mu}$: trong $G(6, 1/2)$, tích bằng $(7/8)^{20} \approx 0.0692$, trong khi xác suất chính xác để không có tam giác là $5789/32768 \approx 0.177$ (@ex:corr-no-triangle). Cận trên phải dùng đến $\Delta$.

## Ước lượng bằng chương trình

Một chương trình có thể ước lượng $\mathbb{P}(X = 0)$ bằng cách lấy mẫu. Nó rút nhiều đồ thị $G(n, p)$ với một hạt giống cố định và đếm các đồ thị không có tam giác.

::: algorithm alg:jsn-triangle-free (Xác suất không có tam giác bằng cách lấy mẫu)
1. cố định hạt giống của bộ sinh ngẫu nhiên, và đặt số đếm bằng $0$
2. lặp lại $T$ lần: rút $G(n, p)$, chỉ đi qua các cặp là cạnh; số cặp từ một cạnh đến cạnh tiếp theo có phân phối hình học với tham số $p$
3. kiểm tra có tam giác không: với mỗi cặp $u < v$ là cạnh, so sánh các hàng bit biểu diễn tập đỉnh kề của $u$ và của $v$. Nếu không cạnh nào có đỉnh kề chung, cộng $1$ vào số đếm
4. trả về số đếm chia cho $T$
:::

Việc rút một mẫu tốn khoảng $p n^2 / 2$ bước, và phép kiểm tra đi qua cả $\binom{n}{2}$ cặp. Ước lượng $q$ có sai số chuẩn $\sqrt{q (1 - q)/T}$. Với $T = 20000$, sai số này không quá $0.0036$.

```go file=examples/D4/janson/janson.go region=triangle-free
free := 0
for t := 0; t < trials; t++ {
    if !Random(n, p, rng).HasTriangle() {
        free++
    }
}
return float64(free) / float64(trials), nil
```

@fig:jsn-opening cho thấy các ước lượng với $n = 100$. Với $pn$ nhỏ, chúng khớp với $e^{-\mu}$. Với $pn$ lớn hơn, chúng nằm trên $e^{-\mu}$, gấp khoảng $1.5$ lần tại $pn = 3$. Tại đó $\mu = 4.37$, và $\Delta = 3 \cdot 97 \cdot 0.03^2 \cdot \mu = 1.14$ không còn nhỏ nữa.

::: check chk:jsn-opening
1. Trong @ex:jsn-triangles, hãy tìm $\mu$ và $\Delta$ với $n = 6$ và $p = 1/2$.
2. Với những $n$ và $p$ nào thì họ các tam giác có $\Delta \ge \mu$?
3. Cho $\Omega = \{1, 2, 3\}$, mọi $p_x = 1/2$, $B_1 = \{1, 2\}$ và $B_2 = \{2, 3\}$. Hãy tìm $\mu$, $\Delta$ và $\mathbb{P}(A_1^c \cap A_2^c)$.
:::

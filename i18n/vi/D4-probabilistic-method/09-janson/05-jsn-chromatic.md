---
title: Sắc số của G(n, 1/2)
source: content/D4-probabilistic-method/09-janson/05-jsn-chromatic.md
source_hash: "00b3301a"
translator: agent
reviewed_by: ""
---

Một cách tô màu đúng của một đồ thị chia tập đỉnh của nó thành các tập độc lập (@def:chromatic-number). Vậy với một đồ thị $G$ có $n$ đỉnh, $\chi(G) \ge n / \alpha(G)$, và trong $G(n, 1/2)$ điều này cho khoảng $n / (2 \log_2 n)$ màu. Bollobás [@bollobas1988] đã chứng minh rằng cận dưới này là giá trị đúng. Chứng minh dưới đây dùng cận cho đuôi của @thm:jsn-clique-tail trong mọi tập gồm $n / \log_2^2 n$ đỉnh.

## Định lý Bollobás

::: theorem thm:jsn-chromatic (Sắc số của G(n, 1/2)) {lean="none: rests on thm:jsn-clique-tail; the proof is long"}
Với mọi $\varepsilon > 0$,
$$ \mathbb{P}\Big( (1 - \varepsilon) \frac{n}{2 \log_2 n} \le \chi(G(n, 1/2)) \le (1 + \varepsilon) \frac{n}{2 \log_2 n} \Big) \to 1 . $$
:::

::: proof
Đặt $G = G(n, 1/2)$ và $L = \log_2 n$.

Cận dưới. Theo @cor:jsn-independence-number, whp $\alpha(G) < 2L + 2$. Khi đó $\chi(G) \ge n / \alpha(G) > n / (2L + 2)$, và với $n$ lớn, số này ít nhất bằng $(1 - \varepsilon) \, n / (2L)$.

Cận trên. Đặt $m = \lfloor n / L^2 \rfloor$, để với $n$ lớn ta có $m \ge n / (2L^2)$. Đặt $k = k_0(m) - 3$, trong đó $k_0(m)$ là giá trị $k_0$ của $G(m, 1/2)$. Với một tập $W$ gồm $m$ đỉnh, đồ thị con cảm sinh $G[W]$ có phân phối của $G(m, 1/2)$. Theo @thm:jsn-clique-tail áp dụng cho đồ thị bù của nó, với $n$ lớn,
$$ \mathbb{P}\big( \alpha(G[W]) < k \big) \le \exp\Big( -\frac{m^2}{6 (2 \log_2 m + 1)^8} \Big) \le \exp\Big( -\frac{n^2}{24 L^4 (2L + 1)^8} \Big) , $$
vì $m^2 \ge n^2 / (4L^4)$ và $\log_2 m \le L$. Có không quá $2^n$ tập $W$. Theo @thm:union-bound, xác suất để có một tập $W$ gồm $m$ đỉnh với $\alpha(G[W]) < k$ không quá $2^n \exp\big( -n^2 / (24 L^4 (2L + 1)^8) \big)$, và đại lượng này dần tới $0$.

Bây giờ giả sử mọi tập gồm $m$ đỉnh đều có một tập độc lập có $k$ phần tử. Khi đó mọi tập có ít nhất $m$ đỉnh cũng vậy. Ta tô màu $G$ như sau. Chừng nào còn ít nhất $m$ đỉnh chưa có màu, ta chọn trong chúng một tập độc lập gồm $k$ đỉnh và tô nó bằng một màu mới. Mỗi bước tô $k$ đỉnh, nên có không quá $n/k$ bước. Tô mỗi đỉnh trong số ít hơn $m$ đỉnh còn lại bằng một màu riêng. Đây là một cách tô màu đúng với không quá $n/k + m$ màu.

Còn phải chặn dưới $k$. Theo @prop:smm-clique-k0, $k_0(m) > 2 \log_2 m - 2 \log_2 \log_2 m - 2$. Ở đây $\log_2 m \ge L - 1 - 2 \log_2 L$ và $\log_2 \log_2 m \le \log_2 L$. Vậy $k > 2L - 6 \log_2 L - 7$, và whp
$$ \chi(G) \le \frac{n}{2L - 6 \log_2 L - 7} + \frac{n}{L^2} \le (1 + \varepsilon) \frac{n}{2L} $$
với $n$ lớn.
:::

Cận hợp chạy trên $2^n$ tập, nên chứng minh cần một cận cho đuôi nhỏ hơn $2^{-n}$ rất nhiều. Cận của Chương 3 là một lũy thừa của $n$, và nó quá yếu cho việc này. Bollobás chứng minh cận cho đuôi bằng martingale phơi bày của $Y$, số lớn nhất các clique có $k$ đỉnh rời nhau theo cạnh. Đại lượng $Y$ thay đổi không quá $1$ khi một cạnh thay đổi, nên @cor:expo-graph-lipschitz áp dụng được, và một cận dưới cho $\mathbb{E} Y$ cho một cận dạng $e^{-n^{2 - o(1)}}$. Chương 7 cho kiến thức nền (@thm:expo-bounded-differences, @prop:expo-independence).

## Tô màu bằng các tập độc lập lớn

Chứng minh gợi ý một thuật toán tô màu: bỏ đi một tập độc lập lớn, tô nó bằng một màu, rồi lặp lại. Chương trình lấy một tập độc lập lớn nhất ở mỗi bước. Nó tìm tập đó dưới dạng một clique lớn nhất của đồ thị bù, bằng phép tìm kiếm của @alg:smm-clique-number.

::: algorithm alg:jsn-greedy-coloring (Tô màu bằng cách lặp lại việc lấy các tập độc lập lớn)
1. gọi $U$ là tập mọi đỉnh, và đặt $c = 0$
2. chừng nào $U$ còn khác rỗng, tìm một tập độc lập lớn nhất $I \subseteq U$
3. tô các đỉnh của $I$ bằng màu $c$, bỏ $I$ khỏi $U$, và cộng $1$ vào $c$
4. trả về các màu và số màu $c$
:::

```go file=examples/D4/janson/janson.go region=greedy-coloring
k := 0
for count(left) > 0 {
    for _, v := range h.MaxClique(left) {
        color[v] = k
        left[v/64] &^= 1 << (v % 64)
    }
    k++
}
```

Ở đây `h` là đồ thị bù của đồ thị đã cho, và `left` lưu các đỉnh của $U$ dưới dạng các bit. Cách tô màu là đúng, vì mỗi lớp màu là tập độc lập. Lớp đầu tiên có kích thước $\alpha(G)$, nên số màu ít nhất bằng $n / \alpha(G)$. Phép kiểm thử kiểm tra cả hai điều này, và kiểm tra rằng kích thước các lớp không tăng. Mỗi bước giải một bài toán khó, nên chương trình chạy chậm với $n$ lớn. Grimmett và McDiarmid [@grimmettmcdiarmid1975] đã chứng minh rằng whp cách tô tham lam dùng khoảng $n / \log_2 n$ màu; cách tô này lần lượt gán cho mỗi đỉnh màu nhỏ nhất chưa được các đỉnh kề của nó dùng. @fig:jsn-coloring cho thấy các lớp mà chương trình tìm được cho một mẫu.

::: figure fig:jsn-coloring {fig=d4-jsn-coloring width=1}
Kích thước của $28$ lớp màu mà @alg:jsn-greedy-coloring tìm được cho một mẫu của $G(200, 1/2)$ (hạt giống 3), theo thứ tự: $11, 11, 11, 10, 10, 10$, sau đó là bảy lớp có kích thước $9$, và cứ thế giảm dần đến $3, 2, 1, 1$. Các chấm cho $k_0(m)$ với $m$ là số đỉnh còn lại trước mỗi bước, và mỗi chấm cách cột của nó không quá $1$. Gộp lại, $16$ lớp đầu tiên phủ $150$ đỉnh. Vì $\alpha = 11$, cần ít nhất $\lceil 200/11 \rceil = 19$ màu.
:::

Kích thước các lớp bám theo $k_0$ của số đỉnh còn lại, như trong chứng minh. Có $12$ lớp cuối cùng tô $50$ đỉnh cuối, và chúng nhỏ vì còn lại ít đỉnh. Chứng minh tô mỗi đỉnh còn lại bằng một màu riêng, và cái giá $m = n / \log_2^2 n$ chỉ nhỏ khi $n$ lớn. @fig:jsn-chromatic so sánh số màu với các cận khi $n \le 200$.

::: figure fig:jsn-chromatic {fig=d4-jsn-chromatic width=1}
Các cận cho $\chi(G(n, 1/2))$ với $n = 25, 50, \dots, 200$, trong đó mỗi đồ thị là đồ thị con của mẫu trong @fig:jsn-coloring (hạt giống 3) trên $n$ đỉnh đầu tiên của nó. Các chấm đặc là số màu của @alg:jsn-greedy-coloring, từ $8$ đến $28$. Các chấm rỗng là các cận dưới $\lceil n/\alpha \rceil$, từ $4$ đến $19$. Đường cong xanh lam $n/(2 \log_2 n)$ kết thúc tại $13.08$, dưới mọi chấm, và đường cong nét đứt $n/\log_2 n$ kết thúc tại $26.16$.
:::

Ở các kích thước này, hai phía của @thm:jsn-chromatic cách xa nhau. Cận dưới $n/\alpha$ nằm trên $n/(2 \log_2 n)$, vì $\alpha$ gần $k_0$, một số nhỏ hơn $2 \log_2 n$ một lượng $2 \log_2 \log_2 n + O(1)$. Sự hội tụ trong định lý là chậm.

::: check chk:jsn-chromatic
1. Tại sao mọi tập có ít nhất $m$ đỉnh đều có một tập độc lập có $k$ phần tử khi mọi tập gồm $m$ đỉnh đều có?
2. Với $n = 2^{20}$, hãy tìm $m = \lfloor n / \log_2^2 n \rfloor$ và cận $n/k + m$ với $k = 2L - 6 \log_2 L - 7$ làm tròn xuống.
3. Kết quả của @alg:jsn-greedy-coloring có luôn là một cách tô màu tối ưu không?
:::

---
title: "Chu trình rẻ nhất cho mỗi bước"
source: content/C7-combinatorial-optimization/03-paths-trees/04-spst-mean-cycle.md
source_hash: "1d2fed56"
translator: agent
reviewed_by: ""
---

Một chiếc máy chạy theo từng bước. Các trạng thái của nó là các đỉnh của một đồ thị có hướng, mỗi bước là một cung, và chi phí của cung được trả ở bước đó. Máy chạy trong nhiều năm. Về lâu dài, một bước tốn bao nhiêu, nếu ta chọn các bước cho khéo? Một hành trình dài buộc phải đi vòng theo các chu trình. Vậy câu hỏi là chu trình nào rẻ nhất *tính cho mỗi bước*. @fig:spst-karp cho một ví dụ mà ta tính bằng tay.

::: figure fig:spst-karp {fig=c7-spst-karp width=0.95}
Công thức Karp trên một đồ thị có hướng nhỏ. Bên trái: các cung với chi phí của chúng. Hai cung của chu trình tốt nhất được vẽ đậm. Bên phải: hàng $k$ có chi phí nhỏ nhất $d_k(v)$ của một hành trình có đúng $k$ cung từ $s$ đến $v$, và $\infty$ nghĩa là không có hành trình nào như vậy. Hàng cuối có thương lớn nhất cho mỗi đỉnh trừ $s$, đỉnh mà không hành trình nào có 5 cung tới được. Số nhỏ nhất trong các số này là $3/2$.
:::

## Một bảng các hành trình

Lấy đồ thị có hướng ở bên trái của hình. Các cung từ $s$ là $s \to a$ với chi phí 1 và $s \to c$ với chi phí 4. Các cung khác là $a \to b$ với chi phí 2, $b \to c$ với chi phí 1, $c \to a$ với chi phí 2, $c \to d$ với chi phí 1 và $d \to c$ với chi phí 2. Có hai chu trình. Chu trình $a, b, c$ tốn 5 và có 3 cung, nên trung bình của nó là $5/3$. Chu trình $c, d$ tốn 3 và có 2 cung, nên trung bình của nó là $3/2$. Chu trình thứ hai tốt hơn.

::: definition def:spst-mean-cycle (Trung bình nhỏ nhất)
Cho $D$ là một đồ thị có hướng với các chi phí thực $c$. *Trung bình* của một chu trình $C$ có $\lvert C \rvert$ cung là $c(C) / \lvert C \rvert$. Nếu $D$ có chu trình, thì $\mu^*$ là trung bình nhỏ nhất của một chu trình. Một chu trình có trung bình $\mu^*$ là một **chu trình có trung bình nhỏ nhất**.
:::

Một đồ thị có hướng có thể có rất nhiều chu trình. Nhưng có một chứng chỉ. Hãy giảm chi phí của mỗi cung đi một số $\mu$. Khi đó một chu trình $C$ có chi phí $c(C) - \mu \lvert C \rvert$, và số này âm đúng khi trung bình của chu trình nhỏ hơn $\mu$. Theo @sec:spst-potentials, ta được
$$ \mu^* = \max \{ \mu : \text{các chi phí } c - \mu \text{ có một thế chấp nhận được} \} . $$ {#eq:spst-mean-dual}
Với $\mu = 3/2$ trong ví dụ, thế $\pi(s) = 0$, $\pi(a) = -\tfrac12$, $\pi(b) = 0$, $\pi(c) = -\tfrac12$, $\pi(d) = -1$ chấp nhận được cho các chi phí $c - \tfrac32$. Điều này chứng minh rằng không chu trình nào có trung bình dưới $\tfrac32$. Vế phải là một bài toán quy hoạch tuyến tính với các ẩn $\mu$ và $\pi(v)$.

Tìm kiếm nhị phân theo $\mu$ cũng được, với một lần chạy Bellman-Ford cho mỗi giá trị. Karp đã tìm ra một công thức chỉ cần một bảng [@karp1978]. Với $k \ge 0$, cho $d_k(v)$ là chi phí nhỏ nhất của một hành trình có *đúng* $k$ cung từ $s$ đến $v$, và là $\infty$ nếu không có hành trình nào như vậy. Các hàng của bảng được tính từ
$$ d_0(s) = 0, \quad d_0(v) = \infty \ (v \ne s), \quad d_k(w) = \min_{a = (v, w)} \bigl( d_{k-1}(v) + c(a) \bigr) . $$ {#eq:spst-karp-rows}

::: theorem thm:spst-karp (Karp) {lean="none: Mathlib không có chu trình có trung bình nhỏ nhất; được các phép thử Go kiểm tra"}
Cho $D$ có $n$ đỉnh và $m$ cung, cho mọi đỉnh đều tới được từ $s$, và cho $D$ có chu trình. Khi đó
$$ \mu^* = \min_{v : \, d_n(v) < \infty} \ \max_{0 \le k < n, \ d_k(v) < \infty} \ \frac{d_n(v) - d_k(v)}{n - k} . $$ {#eq:spst-karp}
Cho giá trị nhỏ nhất đạt được tại $v$, và cho $W$ là một hành trình có $n$ cung và chi phí $d_n(v)$ từ $s$ đến $v$. Khi đó $W$ chứa một chu trình, và *mỗi* chu trình trên $W$, tức là mỗi đoạn của $W$ khép kín mà không có đỉnh nào khác lặp lại, đều có trung bình $\mu^*$. Bảng và giá trị nhỏ nhất cần $O(nm)$ bước.
:::

::: proof
Thay $c$ bằng $c - \mu^*$. Khi đó $d_k(v)$ giảm $k \mu^*$, nên mỗi thương giảm $\mu^*$, và trung bình của các chu trình cũng giảm $\mu^*$. Vậy ta có thể giả thiết $\mu^* = 0$. Bây giờ không có chu trình âm, và có một chu trình $C$ có chi phí 0. Ta viết $M(v)$ cho giá trị lớn nhất trong @eq:spst-karp.

*$M(v) \ge 0$ với mỗi $v$ có $d_n(v) < \infty$.* Vì không có chu trình âm, có một đường đi ngắn nhất từ $s$ đến $v$ không lặp lại đỉnh nào. Nó có $k \le n - 1$ cung, nên $d_k(v) = \delta(s, v)$. Một hành trình có $n$ cung không rẻ hơn, nên $d_n(v) - d_k(v) \ge 0$.

*$M(v) = 0$ với một $v$ nào đó.* Cho $u$ là một đỉnh trên $C$. Đi từ $s$ đến $u$ theo một đường đi ngắn nhất, rồi đi vòng quanh $C$ mãi mãi. Mỗi đoạn đầu của hành trình vô hạn này là một đường đi ngắn nhất từ $s$ đến đỉnh mà nó kết thúc. Thật vậy, giả sử đoạn đầu đến $x$ trên $C$ tốn nhiều hơn $\delta(s, x)$. Khi đó một hành trình rẻ nhất đến $x$, đi tiếp trên $C$ đến lần gặp $u$ kế tiếp, rẻ hơn đoạn đầu đến đó. Nhưng đoạn đầu ấy tốn $\delta(s, u) + 0$, mâu thuẫn. Trước $u$, hành trình là một đường đi ngắn nhất, và các đoạn của nó xuất phát từ $s$ cũng ngắn nhất. Cho $v$ là đỉnh sau $n$ cung. Khi đó $d_n(v) = \delta(s, v)$. Mọi $d_k(v)$ đều ít nhất bằng $\delta(s, v)$, nên $M(v) \le 0$.

*Chu trình.* Cho $M(v) = 0$, và cho $W$ là một hành trình có $n$ cung và chi phí $d_n(v)$. Vì $M(v) \le 0$, ta có $d_n(v) \le d_k(v)$ với mỗi $k \le n - 1$, và một trong các số này là $\delta(s, v)$. Vậy $W$ tốn $\delta(s, v)$. Nó ghé $n + 1$ đỉnh, tính cả lặp lại, nên nó chứa một chu trình. Bỏ một chu trình $C'$ khỏi $W$. Phần còn lại là một hành trình từ $s$ đến $v$ và tốn ít nhất $\delta(s, v)$. Vậy $c(C') \le 0$, và do đó $c(C') = 0$.

*Thời gian.* Mỗi hàng của bảng xét mỗi cung một lần. Có $n$ hàng sau hàng đầu tiên. Các thương cần $O(n^2)$ bước, và $n - 1 \le m$ vì mọi đỉnh đều tới được.
:::

Trong ví dụ, $n = 5$, và hàng 5 có các phần tử hữu hạn tại $a$, $b$, $c$ và $d$. Với $c$, ta có $d_5(c) = 7$, và các phần tử hữu hạn trước đó là $d_1 = 4$, $d_3 = 4$, $d_4 = 9$. Các thương là
$$ \frac{7 - 4}{5 - 1} = \frac34, \quad \frac{7 - 4}{5 - 3} = \frac32, \quad \frac{7 - 9}{5 - 4} = -2 . $$
Thương lớn nhất là $3/2$. Các đỉnh khác có 5, $5/3$ và 5. Giá trị nhỏ nhất là $3/2$, tại $c$. Hành trình có 5 cung và chi phí 7 là $s, a, b, c, d, c$, và nó chứa chu trình $c, d$.

::: pitfall pit:spst-karp-infinite (Những phần tử không có mặt)
Giá trị lớn nhất chỉ lấy trên các phần tử hữu hạn $d_k(v)$, và giá trị nhỏ nhất chỉ lấy trên các đỉnh có $d_n(v)$ hữu hạn. Nếu một chương trình lưu một số lớn thay cho $\infty$, thì một thương có thể trở thành một số âm hoặc dương rất lớn, và câu trả lời sai. Nếu $d_n(v) = \infty$ với mọi $v$, thì không hành trình nào có $n$ cung, và đồ thị có hướng không có chu trình.
:::

Nếu không có đỉnh nào mà từ đó tới được mọi đỉnh thì sao? Khi đó hãy thêm một đỉnh mới $q$ và một cung có chi phí 0 từ $q$ đến mỗi đỉnh. Việc này không tạo ra chu trình nào. Trong đồ thị có hướng mới, với $n + 1$ đỉnh, các hành trình từ $q$ có $k + 1$ cung là các hành trình của $D$ có $k$ cung xuất phát từ bất cứ đâu. Với $v \ne q$, ta có $d_0(v) = \infty$ trong bảng mới. Vậy @eq:spst-karp lại đúng cho $D$, với $d_0(v) = 0$ cho *mỗi* đỉnh $v$. Chương trình làm theo cách này, và nó so sánh các thương mà không dùng phân số.

```go file=examples/C7/paths/karp.go region=karp
end, num, den := -1, 0, 1 // the best quotient so far is num/den, at the vertex end
for v := range n {
    if cost[n][v] == None {
        continue
    }
    p, q := cost[n][v]-cost[0][v], n // the largest quotient at v, over k from 0 to n−1
    for k := 1; k < n; k++ {
        if cost[k][v] != None && (cost[n][v]-cost[k][v])*q > p*(n-k) {
            p, q = cost[n][v]-cost[k][v], n-k
        }
    }
    if end < 0 || p*den < num*q {
        end, num, den = v, p, q
    }
}
```

::: check chk:spst-mean-cycle
1. Trong ví dụ, cung $c \to d$ có chi phí 2 thay cho 1. Bây giờ $\mu^*$ bằng bao nhiêu?
2. Thay mỗi cạnh của một đồ thị bằng hai cung có chi phí của cạnh đó. $\mu^*$ bằng bao nhiêu?
3. Làm thế nào để tìm một chu trình có trung bình *lớn nhất*?
:::

---
title: "Giải mã bằng cách lật bit"
source: content/D5-coding-theory/12-expander-codes/05-expc-flipping.md
source_hash: "6ad856ed"
translator: agent
reviewed_by: ""
---

Một từ nhị phân $y$ đến nơi. Một phép kiểm tra là không thỏa nếu các chữ cái ở các vị trí của nó có tổng bằng 1, và là thỏa nếu tổng bằng 0. Một chữ cái sai làm hỏng các phép kiểm tra của nó, nên một vị trí có nhiều phép kiểm tra không thỏa trông đáng ngờ.

::: definition def:expc-flipping (Thuật toán lật bit)
Cho $G$ là một đồ thị Tanner và $y$ là một từ nhị phân. **Thuật toán lật bit** lặp lại một bước: chọn một vị trí có số phép kiểm tra không thỏa nhiều hơn số phép kiểm tra thỏa, và đổi chữ cái của nó trong $y$. Thuật toán dừng khi không còn vị trí nào có tính chất này.
:::

::: lean def:expc-flipping
:::

Ta gọi một vị trí có số phép kiểm tra không thỏa nhiều hơn số phép kiểm tra thỏa là sẵn sàng. Định nghĩa không nói phải chọn vị trí sẵn sàng nào. Chương trình dùng một hàng đợi.

::: algorithm alg:expc-flip (Lật bit với một hàng đợi)
1. đầu vào: một đồ thị Tanner và một từ $y$
2. với mỗi phép kiểm tra, xác định xem nó có được thỏa không, và với mỗi vị trí, đếm các phép kiểm tra không thỏa của nó
3. đưa mọi vị trí sẵn sàng vào một hàng đợi
4. chừng nào hàng đợi còn khác rỗng: lấy ra vị trí đầu tiên $i$ của nó, và nếu $i$ sẵn sàng thì:
5. | lật $y_i$, đổi trạng thái của mỗi phép kiểm tra của $i$, và sửa lại số đếm của các vị trí của những phép kiểm tra này
6. | đưa vào hàng đợi mỗi vị trí đã trở nên sẵn sàng, nếu số đếm của nó đã tăng ở bước 5
7. đầu ra: $y$
:::

Trong chương trình, `odd[j]` cho biết phép kiểm tra $j$ không thỏa, và `bad[i]` là số đếm của vị trí $i$.

```go file=examples/D5/expander/expander.go region=flip
ready := func(i int) bool { return 2*bad[i] > len(g.Left[i]) }
var queue []int
for i := range y {
    if ready(i) {
        queue = append(queue, i)
    }
}
for ; len(queue) > 0; queue = queue[1:] {
    i := queue[0]
    if !ready(i) {
        continue // an earlier flip has changed its checks
    }
    y[i] = !y[i]
    for _, j := range g.Left[i] {
        odd[j] = !odd[j]
        change := -1
        if odd[j] {
            change = 1
        }
        u += change
        for _, k := range g.Right[j] {
            bad[k] += change
            if change == 1 && ready(k) {
                queue = append(queue, k)
            }
        }
    }
    trace = append(trace, u)
}
```

::: theorem thm:expc-flipping (Lật bit sửa được một tỉ lệ lỗi cố định) {lean="none: chứng minh cần một bất biến cho số phép kiểm tra không thỏa mãn, đúng với mọi thứ tự lật; chứng minh dài"}
Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ với $\alpha \ge 3/4$. Cho $y$ khác một từ mã $x \in C(G)$ ở nhiều nhất $\gamma n/2$ vị trí. Khi đó thuật toán lật bit kết thúc tại $x$, với mọi cách chọn các vị trí sẵn sàng.
:::

::: proof
Gọi $u$ là số phép kiểm tra không thỏa. Một lần lật tại một vị trí sẵn sàng biến hơn một nửa số phép kiểm tra của nó từ không thỏa thành thỏa, và các phép kiểm tra còn lại theo chiều ngược lại. Vậy $u$ giảm sau mỗi lần lật, và thuật toán dừng.

Gọi $V$ là tập các vị trí sai tại một thời điểm nào đó, và $v = |V|$. Các phép kiểm tra đều được $x$ thỏa. Vì vậy một phép kiểm tra không thỏa khi và chỉ khi nó có một số lẻ cạnh tới $V$. Mọi láng giềng duy nhất của $V$ đều không thỏa. Theo @thm:expc-unique với $2\alpha - 1 \ge 1/2$,
$$ u > \frac{cv}{2} \quad \text{nếu } 0 < v \le \gamma n . $$ {#eq:expc-unsatisfied}

*Thuật toán không dừng quá sớm.* Cho $0 < v \le \gamma n$. Mỗi phép kiểm tra không thỏa có một cạnh tới $V$. Vậy có ít nhất $u > cv/2$ cạnh như vậy, và một vị trí nào đó của $V$ có nhiều hơn $c/2$ cạnh trong số đó. Vị trí này sẵn sàng.

*Không bao giờ có quá nhiều lỗi.* Một lần lật có thể chọn một vị trí đúng và làm nó sai. Vì vậy $v$ có thể tăng, nhưng mỗi bước chỉ tăng nhiều nhất 1. Đặt $k = \lfloor \gamma n \rfloor$, và gọi $v_0$ và $u_0$ là các giá trị lúc bắt đầu. Nếu $v_0 = 0$ thì $y = x$ và không vị trí nào sẵn sàng. Cho $v_0 \ge 1$. Số nguyên $2v_0$ nhiều nhất là $\gamma n$, nên $v_0 \le k/2$. Giả sử tại một thời điểm nào đó có $v > k$. Khi đó tại một thời điểm sớm hơn có $v = k$, và ở đó $u > ck/2$ theo @eq:expc-unsatisfied. Nhưng lúc bắt đầu, mỗi vị trí sai có $c$ phép kiểm tra, nên $u_0 \le cv_0 \le ck/2$, và $u$ không bao giờ tăng. Đây là một mâu thuẫn.

Vậy $v \le \gamma n$ tại mọi thời điểm, và lúc kết thúc thì $v = 0$.
:::

Như vậy đồ thị của @ex:expc-lines sửa được mọi mẫu gồm 3 lỗi, vì $\gamma n = 6$. Chương trình thử cả $\binom{169}{3} = 790{,}244$ mẫu gồm 3 lỗi, cùng các mẫu gồm 1 và 2 lỗi. Với $\alpha > 3/4$, ta với tới được một phần lớn hơn của khoảng cách (@exr:expc-larger-radius).

## Thời gian tuyến tính

::: proposition prop:expc-linear-time (Chi phí của việc lật bit) {lean="none: phát biểu đếm số phép toán của thuật toán; môđun không có mô hình chi phí của nó"}
Cho $G$ là một đồ thị Tanner với $n$ vị trí bậc $c \ge 1$ và $m$ phép kiểm tra bậc nhiều nhất là $d$. Với mọi từ $y$, @alg:expc-flip thực hiện nhiều nhất $m$ lần lật. Nó cần $O(cn + cdm)$ phép toán. Với $c$ và $d$ cố định và $m \le cn$, số này là $O(n)$.
:::

::: proof
Mỗi phép toán đọc, ghi, cộng hoặc so sánh các số không vượt quá $cn$, là những số có $O(\log n)$ bit. Các bước 2 và 3 dùng mỗi cạnh một số cố định lần, nên chúng cần $O(cn + m)$ phép toán.

Mỗi lần lật làm giảm số phép kiểm tra không thỏa, nên có nhiều nhất $u_0 \le m$ lần lật. Một lần lật đổi $c$ phép kiểm tra, và mỗi phép kiểm tra đó có nhiều nhất $d$ vị trí. Vì vậy nó đổi nhiều nhất $cd$ số đếm và đưa nhiều nhất $cd$ vị trí vào hàng đợi. Tổng cộng có nhiều nhất $n + cdm$ vị trí vào hàng đợi, và mỗi vị trí được lấy ra một lần.

Không vị trí sẵn sàng nào bị bỏ sót. Một vị trí chỉ trở nên sẵn sàng khi số đếm của nó tăng, và khi đó bước 6 đưa nó vào hàng đợi. Sau lần lật của chính nó, nó không còn sẵn sàng. Vì vậy khi hàng đợi rỗng thì không vị trí nào sẵn sàng, đúng như @def:expc-flipping đòi hỏi.
:::

Nếu mỗi phép kiểm tra có ít nhất một vị trí thì $m \le cn$. Vậy các mã của @prop:expc-good trả lời câu hỏi của Mục 12.1. Chúng có tốc độ ít nhất là $R$, và một bộ giải mã sửa được mọi mẫu gồm nhiều nhất $\gamma n/2$ lỗi bằng $O(n)$ phép toán.

## Chương trình cho thấy gì

Ta thử bộ giải mã với các lỗi ngẫu nhiên: hai lần chạy trong @fig:expc-flip, và nhiều lần chạy trong @fig:expc-success. Lần chạy với 25 lỗi bắt đầu với 87 phép kiểm tra không thỏa. Số này giảm về 0 sau 51 lần lật. Vậy 13 lần lật đã làm một chữ cái đúng thành sai, và 38 lần lật đã sửa một chữ cái sai.

::: figure fig:expc-flip {fig=d5-expc-flip width=0.85}
Số phép kiểm tra không thỏa sau mỗi lần lật, trong hai lần chạy trên $G_{1000}$. Với 25 lỗi, lần chạy kết thúc tại từ mã đã được gửi. Với 50 lỗi, nó dừng với 50 phép kiểm tra không thỏa và 82 chữ cái sai.
:::

::: figure fig:expc-success {fig=d5-expc-success width=0.9}
Một thí nghiệm trên một đồ thị duy nhất $G_{1000}$. Với mỗi số lỗi, chương trình giải mã 1000 từ có các vị trí lỗi ngẫu nhiên, với hạt giống 1. Đường cong cho tỉ lệ các từ được sửa đúng.
:::

Thí nghiệm sửa đúng 978 trong 1000 từ có 20 lỗi, 527 từ có 30 lỗi, và 22 từ có 40 lỗi. Nó đo các lỗi ngẫu nhiên trên một đồ thị. Nó không chặn trường hợp xấu nhất. Với trường hợp xấu nhất, định lý không cho gì ở đây: $G_{1000}$ không phải là đồ thị giãn nở với $\alpha = 3/4$ và $\gamma n \ge 2$, nên $\gamma n/2 < 1$.

::: pitfall pit:expc-single (Một lỗi có thể đã là quá nhiều)
Trong $G_{1000}$, các vị trí 710 và 862 có ba phép kiểm tra chung. Nếu chỉ vị trí 862 sai thì cả hai vị trí đều sẵn sàng. Hàng đợi lấy 710 trước và lật nó. Khi đó 4 phép kiểm tra không thỏa, không vị trí nào sẵn sàng, và thuật toán dừng với hai chữ cái sai. Mọi lỗi đơn khác đều được sửa. Trong một đồ thị giãn nở với $\alpha \ge 3/4$ và $\gamma n \ge 2$, hai vị trí có ít hơn $c/2$ phép kiểm tra chung.
:::

::: check chk:expc-flipping
1. Một đồ thị là một đồ thị giãn nở hai phía $(5, 1/50, 3/4)$ với 1000 vị trí. Trong trường hợp xấu nhất, @thm:expc-flipping, vốn cần $\alpha \ge 3/4$, sửa được bao nhiêu lỗi?
2. Mọi vị trí đều có bậc 4, và một vị trí có hai phép kiểm tra không thỏa. Nó có sẵn sàng không?
3. Thuật toán dừng, và còn một số phép kiểm tra không thỏa. Đồ thị thỏa giả thiết của @thm:expc-flipping với $\alpha \ge 3/4$. Bạn biết gì về số lỗi?
:::

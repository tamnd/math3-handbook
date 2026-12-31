---
title: "Phân hoạch phẳng ngược"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/05-ptab-hillman-grassl.md
source_hash: "82cf61ce"
translator: agent
reviewed_by: ""
---

Các bảng Young chuẩn khó dựng: đổi một số trong một ô buộc ta phải đổi các số ở chỗ khác. Bây giờ ta nới lỏng các quy tắc. Các số có thể là số nguyên $\geq 0$ bất kỳ, và các số bằng nhau có thể đứng cạnh nhau và đứng trên dưới nhau. Với các cách điền này có một công thức dạng tích, và một chứng minh cho thấy các thừa số của công thức đó.

## Hàm sinh

::: definition def:ptab-reverse-plane-partition (Phân hoạch phẳng ngược) {lean="none: Mathlib không có phân hoạch phẳng"}
Một **phân hoạch phẳng ngược** có hình dạng $\lambda$ là một cách điền $\pi$ các ô của $\lambda$ bằng các số nguyên $\geq 0$, không giảm dọc theo mỗi hàng và không giảm xuống dưới theo mỗi cột. Cỡ $\lvert \pi \rvert$ của nó là tổng các số trong nó.
:::

Các số của một [[plane-partition|phân hoạch phẳng]] trong D2 không tăng theo cả hai hướng; ở đây chúng không giảm, và vì thế có chữ “ngược”. Với hình dạng $(n)$, một phân hoạch phẳng ngược là một hàng $0 \leq a_1 \leq \cdots \leq a_n$. Bỏ các số 0 đi, ta được một phân hoạch có nhiều nhất $n$ phần, viết từ phần nhỏ nhất đến phần lớn nhất. Vậy [[ordinary-generating-function|hàm sinh]] của các cỡ là $\prod_{i=1}^n \frac{1}{1 - q^i}$. Các số $n, n - 1, \dots, 1$ là các độ dài móc của hình dạng $(n)$. Đây là trường hợp đầu tiên của định lý.

::: theorem thm:ptab-hillman-grassl (Hillman và Grassl) {lean="none: Mathlib không có phân hoạch phẳng; chứng minh là một song ánh dài"}
Cho $\lambda$ là một phân hoạch. Trong vành chuỗi lũy thừa $\mathbb{Z}[\![q]\!]$

$$
\sum_{\pi} q^{\lvert \pi \rvert} = \prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}} ,
$$ {#eq:ptab-hillman-grassl}

trong đó tổng chạy trên mọi phân hoạch phẳng ngược $\pi$ có hình dạng $\lambda$, và $h(c)$ là độ dài móc của ô $c$.
:::

Vế phải là một tích các chuỗi hình học. Hệ số của $q^m$ trong vế phải là số cách chọn một số nguyên $m(c) \geq 0$ cho mỗi ô $c$ sao cho $\sum_c h(c)\, m(c) = m$. Vậy ta cần một song ánh từ các phân hoạch phẳng ngược đến các bảng gồm các số $m(c)$ tự do, với $\lvert \pi \rvert = \sum_c h(c)\, m(c)$. Kế hoạch có bốn bước:

1. Tìm trong $\pi$ một đường đi có số ô bằng số ô của một móc nào đó của $\lambda$, và trừ 1 ở mỗi số trên đường đi đó.
2. Lặp lại việc này cho đến khi mọi số đều là 0, và ghi lại các móc xuất hiện.
3. Đảo ngược một bước: từ một móc, tìm đường đi và cộng 1 dọc theo nó.
4. Chỉ ra rằng các móc xuất hiện theo một thứ tự cố định, nên các số lần $m(c)$ cho biết toàn bộ quá trình.

## Lấy đi một đường đi

Cho $\pi \neq 0$ là một phân hoạch phẳng ngược có hình dạng $\lambda$. Gọi $s$ là cột đầu tiên không phải toàn số 0. Đường đi $p(\pi)$ bắt đầu tại ô thấp nhất $(\lambda'_s, s)$ của cột này. Từ một ô $(i, j)$, đường đi tiếp tục theo quy tắc sau:

- nếu $i > 1$ và $\pi(i - 1, j) = \pi(i, j)$, đi lên đến $(i - 1, j)$;
- nếu không, đi sang phải đến $(i, j + 1)$ nếu ô này nằm trong $\lambda$, và dừng nếu ô này không nằm trong $\lambda$.

Đường đi kết thúc tại ô cuối $(r, \lambda_r)$ của một hàng $r$ nào đó. Ta ghi lại ô $(r, s)$, nằm trong hàng của điểm cuối và cột của điểm đầu. Vì $r \leq \lambda'_s$, đây là một ô của $\lambda$. Mỗi bước đi lên 1 hoặc sang phải 1, nên số ô trên đường đi là $(\lambda'_s - r) + (\lambda_r - s) + 1$. Theo @eq:ptab-hook, đây là độ dài móc $h(r, s)$. Đường đi bắt đầu và kết thúc tại hai đầu của móc của $(r, s)$, nhưng ở giữa nó đi theo một lối khác.

::: example ex:ptab-paths (Ba đường đi trong một cách điền) {lean="none: một ví dụ tính cụ thể"}
Cho $\lambda = (3, 2)$, với các độ dài móc $4, 3, 1$ và $2, 1$. Cho $\pi$ có các hàng $0\,1\,2$ và $1\,2$, nên $\lvert \pi \rvert = 6$. @fig:ptab-paths cho thấy ba bước.

1. Cột đầu tiên không phải toàn số 0 là $s = 1$. Đường đi là $(2, 1), (2, 2)$ và kết thúc ở hàng 2. Ta ghi lại $(2, 1)$, với $h(2, 1) = 2$. Còn lại các hàng $0\,1\,2$ và $0\,1$.
2. Bây giờ $s = 2$. Đường đi bắt đầu tại $(2, 2)$, đi lên đến số bằng nó ở $(1, 2)$, rồi sang phải đến $(1, 3)$. Ta ghi lại $(1, 2)$, với $h(1, 2) = 3$. Còn lại các hàng $0\,0\,1$ và $0\,0$.
3. Đường đi cuối cùng là ô $(1, 3)$. Ta ghi lại $(1, 3)$, với $h(1, 3) = 1$.

Bảng các số tự do có các hàng $0\,1\,1$ và $1\,0$, và $6 = 2 + 3 + 1$.
:::

::: figure fig:ptab-paths {fig=d6-ptab-paths width=1.0}
Song ánh của Hillman và Grassl trên cách điền với các hàng $0\,1\,2$ và $1\,2$. Trong mỗi bước, đường đi tô màu mất 1 ở mỗi ô, và vòng tròn đánh dấu ô được ghi. Bảng bên phải đếm số lần mỗi ô được ghi.
:::

::: lemma lem:ptab-remove (Lấy đi một đường đi) {lean="none: Mathlib không có phân hoạch phẳng"}
Mọi số của $\pi$ trên đường đi $p(\pi)$ đều dương. Nếu mỗi số này giảm đi 1, kết quả lại là một phân hoạch phẳng ngược. Mọi cột của nó đứng trước $s$ đều là 0.
:::

::: proof
Số thấp nhất của một cột là số lớn nhất của cột đó, nên đường đi bắt đầu tại một số dương. Dọc theo đường đi, các số giữ nguyên hoặc tăng. Vậy mọi số trên đường đi đều dương. Các cột đứng trước $s$ không thay đổi.

Giả sử cách điền mới vi phạm một quy tắc. Khi đó có hai ô kề nhau $x$ và $y$ với $\pi(x) = \pi(y)$, trong đó $x$ nằm bên trái $y$ hoặc nằm trên $y$. Đường đi chứa $y$ và không chứa $x$. Nếu $x$ nằm trên $y$ thì theo quy tắc, đường đi đi từ $y$ lên $x$, mâu thuẫn. Vậy $y = (i, j)$ và $x = (i, j - 1)$. Đặt $v = \pi(x) = \pi(y)$, và gọi $(t, j)$ với $t \geq i$ là ô đầu tiên của đường đi trong cột $j$. Đường đi đi lên từ $(t, j)$ đến $(i, j)$, nên mọi số của cột $j$ từ hàng $i$ đến hàng $t$ đều là $v$. Các số trong cột $j - 1$ ở các hàng này ít nhất bằng $\pi(x) = v$, và không quá các số bên phải chúng. Vậy chúng cũng là $v$.

Nếu $(t, j)$ là điểm đầu của đường đi thì $j = s$, và cột $j - 1$ là 0. Nhưng $v > 0$, mâu thuẫn. Nếu không, đường đi đến từ $(t, j - 1)$. Ô này nằm trên đường đi còn $x$ thì không, nên $t > i$. Khi đó số ở ô phía trên $(t, j - 1)$ cũng là $v$, và đường đi sẽ đi lên từ $(t, j - 1)$ chứ không sang phải. Lại là một mâu thuẫn.
:::

Vậy ta có thể lặp lại bước này. Mỗi lần cỡ giảm đi $h(r, s)$, và sau hữu hạn bước cách điền là 0.

```go file=examples/D6/tableaux/tableaux.go region=remove
s := 0
for a[conj[s]-1][s] == 0 { // the first column that is not all 0
    s++
}
i, j := conj[s]-1, s // its lowest cell
for {
    v := a[i][j]
    a[i][j]--
    if i > 0 && a[i-1][j] == v {
        i-- // up to an equal entry
    } else if j+1 < shape[i] {
        j++ // right
    } else {
        break // the end of row i
    }
}
return Cell{i, s}
```

## Đặt lại một đường đi

Bây giờ cho $\rho$ là một phân hoạch phẳng ngược có hình dạng $\lambda$ và $(r, s)$ là một ô của $\lambda$, sao cho mọi cột của $\rho$ đứng trước $s$ đều là 0. Đường đi ngược $p^*(\rho; r, s)$ bắt đầu tại ô cuối $(r, \lambda_r)$ của hàng $r$. Từ một ô $(i, j)$, nó đi xuống đến $(i + 1, j)$ nếu ô này nằm trong $\lambda$ và $\rho(i + 1, j) = \rho(i, j)$. Nếu không, nó đi sang trái đến $(i, j - 1)$ nếu $j > s$, và dừng nếu $j = s$. Ta nói rằng $(r, s)$ là được phép đối với $\rho$ nếu đường đi ngược dừng tại ô thấp nhất của cột $s$.

::: lemma lem:ptab-insert (Hai bước là ngược nhau) {lean="none: Mathlib không có phân hoạch phẳng"}

1. Cho $(r, s)$ là được phép đối với $\rho$, và giả sử $\pi$ nhận được từ $\rho$ bằng cách cộng 1 vào mỗi số trên $p^*(\rho; r, s)$. Khi đó $\pi$ là một phân hoạch phẳng ngược, và bước lấy đi đối với $\pi$ lấy đi cùng đường đi đó và ghi lại $(r, s)$.
2. Giả sử bước lấy đi biến $\pi$ thành $\rho$ và ghi lại $(r, s)$. Khi đó $(r, s)$ là được phép đối với $\rho$, và $p^*(\rho; r, s)$ là đường đi $p(\pi)$.
:::

::: proof
*Phần 1, cách điền.* Giả sử $\pi$ vi phạm một quy tắc. Khi đó có hai ô kề nhau $x$ và $y$ với $\rho(x) = \rho(y)$, trong đó $x$ nằm bên trái $y$ hoặc nằm trên $y$. Đường đi ngược chứa $x$ và không chứa $y$. Nếu $y$ nằm dưới $x$ thì đường đi ngược đi từ $x$ xuống $y$, mâu thuẫn. Vậy $x = (i, j)$ và $y = (i, j + 1)$. Gọi $(t, j)$ với $t \leq i$ là ô đầu tiên của đường đi ngược trong cột $j$. Các số của cột $j$ từ hàng $t$ đến hàng $i$ đều bằng $\rho(x)$.

Nếu $(t, j)$ là điểm đầu của đường đi ngược thì $j = \lambda_t \geq \lambda_i$, nên $y$ không phải là một ô của $\lambda$. Nếu không, đường đi ngược đến từ $(t, j + 1)$ bằng một bước sang trái, và $t < i$ vì $y$ không nằm trên đường đi ngược. Ô $(t + 1, j + 1)$ nằm trong $\lambda$, vì $y$ nằm trong $\lambda$. Vậy theo quy tắc, $\rho(t + 1, j + 1) > \rho(t, j + 1)$. Điều này cho

$$ \rho(y) \geq \rho(t + 1, j + 1) > \rho(t, j + 1) \geq \rho(t, j) = \rho(x) , $$

mâu thuẫn.

*Phần 1, đường đi.* Cột $s$ là cột đầu tiên của $\pi$ không phải toàn số 0, nên $p(\pi)$ bắt đầu tại ô thấp nhất của cột $s$. Đường đi ngược dừng tại ô đó. Đi theo đường đi ngược theo chiều ngược lại từ ô này. Giả sử đường đi ngược đến một ô $x$ từ ô phía trên. Khi đó hai số bằng nhau trong $\rho$ và trong $\pi$, và $p(\pi)$ đi lên. Giả sử đường đi ngược đến $x$ từ bên phải, hoặc $x$ là ô đầu tiên của nó. Khi đó ô phía trên $x$, nếu có, không nằm trên đường đi ngược. Số trong ô đó không quá $\rho(x) = \pi(x) - 1$, nên $p(\pi)$ không đi lên. Nó đi sang phải, hoặc dừng ở cuối hàng $r$. Vậy hai đường đi có cùng các ô, và bước lấy đi ghi lại $(r, s)$.

*Phần 2.* Đi theo $p(\pi)$ theo chiều ngược lại từ điểm cuối $(r, \lambda_r)$ của nó. Giả sử $p(\pi)$ đến một ô $x$ từ ô phía dưới. Khi đó hai số bằng nhau trong $\pi$ và trong $\rho$, và đường đi ngược đi xuống. Giả sử $p(\pi)$ đến $x$ từ bên trái, hoặc $x$ là điểm đầu của nó. Khi đó ô phía dưới $x$, nếu có, không nằm trên $p(\pi)$. Số trong ô đó, trong $\rho$, ít nhất bằng $\pi(x) = \rho(x) + 1$, nên đường đi ngược không đi xuống. Nó đi sang trái, hoặc dừng tại điểm đầu của $p(\pi)$. Đó là ô thấp nhất của cột $s$.
:::

## Thứ tự của các móc

Còn lại một câu hỏi. Một bảng các số $m(c)$ cho biết mỗi ô được dùng bao nhiêu lần, nhưng không cho biết theo thứ tự nào. Bổ đề sau chỉ ra rằng chỉ có một thứ tự có thể, và thứ tự đó luôn dùng được. Bổ đề so sánh hai đường đi liên tiếp. @fig:ptab-paths cho thấy quy luật: các ô được ghi dịch sang phải, và trong cùng một cột chúng dịch lên trên.

::: lemma lem:ptab-order (Hai đường đi liên tiếp) {lean="none: Mathlib không có phân hoạch phẳng"}

1. Giả sử hai bước lấy đi liên tiếp ghi lại $(r, s)$ rồi đến $(r', s')$. Khi đó $s' > s$, hoặc $s' = s$ và $r' \leq r$.
2. Cho $(r, s)$ là được phép đối với $\rho$, và giả sử $\pi$ nhận được từ $\rho$ bằng cách cộng 1 dọc theo đường đi ngược. Nếu $r' \geq r$ và $(r', s)$ là một ô của $\lambda$, thì $(r', s)$ là được phép đối với $\pi$.
:::

::: proof
*Phần 1.* Các cột đứng trước $s$ vẫn là 0, nên $s' \geq s$. Giả sử $s' = s$. Ta viết $p$ và $p'$ cho hai đường đi và so sánh chúng theo từng cột. Trong một cột $j$ của $p$, gọi $b(j)$ là hàng của ô thấp nhất và $a(j)$ là hàng của ô cao nhất của $p$ trong cột đó. Ta dùng $b'(j)$ và $a'(j)$ cho $p'$. Ta khẳng định rằng $p'$ gặp mỗi cột $j$ của $p$, với $b'(j) \leq b(j)$ và $a'(j) \leq a(j)$.

Với $j = s$, cả hai đường đi bắt đầu tại ô thấp nhất, nên $b'(s) = b(s)$. Bây giờ giả sử $b'(j) \leq b(j)$. Sau bước thứ nhất, các số của cột $j$ trong các hàng $a(j), \dots, b(j)$ vẫn bằng nhau. Nếu $b'(j) > a(j)$ thì $p'$ đi lên qua các số bằng nhau này, ít nhất đến hàng $a(j)$. Nếu $b'(j) \leq a(j)$ thì không có gì phải chứng minh. Vậy trong cả hai trường hợp $a'(j) \leq a(j)$. Nếu $p$ đi tiếp sang cột $j + 1$ thì $\lambda_{a'(j)} \geq \lambda_{a(j)} \geq j + 1$. Vậy $p'$ cũng đi tiếp, và $b'(j + 1) = a'(j) \leq a(j) = b(j + 1)$. Điều này chứng minh khẳng định. Trong cột cuối cùng của $p$, khẳng định cho $r' \leq a'(\lambda_r) \leq a(\lambda_r) = r$.

*Phần 2.* Gọi $p$ là đường đi ngược của $(r, s)$ trong $\rho$, và $p'$ là đường đi ngược của $(r', s)$ trong $\pi$. Lại gọi $a(j)$ và $b(j)$ là hàng cao nhất và hàng thấp nhất của $p$ trong cột $j$. Ta khẳng định rằng $b'(j) \geq b(j)$ trong mỗi cột $j$ của $p'$. Khi đó $b'(s) \geq b(s) = \lambda'_s$, nên $p'$ dừng tại ô thấp nhất của cột $s$.

Trước hết ta chỉ ra $a'(j) \geq a(j)$ với cột đầu tiên $j = \lambda_{r'}$ của $p'$, nơi $a'(j) = r'$. Vì $r' \geq r$, ta có $j \leq \lambda_r$, và $p$ gặp cột $j$. Nếu $j = \lambda_r$ thì $a(j) = r \leq r'$. Nếu $j < \lambda_r$ thì $p$ đến $(a(j), j)$ từ bên phải. Vậy hàng $a(j)$ có nhiều hơn $j = \lambda_{r'}$ ô, và $a(j) < r'$.

Bây giờ giả sử $a'(j) \geq a(j)$ trong một cột $j$ của $p'$. Các số của $\pi$ trong cột $j$ ở các hàng $a(j), \dots, b(j)$ bằng nhau. Nếu $a'(j) < b(j)$ thì $p'$ đi xuống qua các số này, ít nhất đến hàng $b(j)$. Vậy trong mọi trường hợp $b'(j) \geq b(j)$. Nếu $j > s$ thì $a'(j - 1) = b'(j) \geq b(j) = a(j - 1)$, và ta tiếp tục với cột $j - 1$.
:::

Bây giờ ta có thể chứng minh @thm:ptab-hillman-grassl.

::: proof
Với một phân hoạch phẳng ngược $\pi$, gọi $m_\pi(c)$ là số các bước lấy đi ghi lại ô $c$. Mỗi bước làm cỡ giảm đi độ dài móc của ô của bước đó, nên $\lvert \pi \rvert = \sum_c h(c)\, m_\pi(c)$. Ta chỉ ra rằng $\pi \mapsto m_\pi$ là một song ánh lên tập mọi bảng $m$ gồm các số nguyên $m(c) \geq 0$, mỗi số cho một ô của $\lambda$.

Sắp thứ tự các ô theo cột từ trái sang phải, và trong một cột từ dưới lên trên. Theo phần 1 của @lem:ptab-order, các bước ghi lại các ô theo thứ tự này, các lần lặp lại đứng liền nhau. Vậy bảng $m_\pi$ cho toàn bộ danh sách các ô được ghi.

*Đơn ánh.* Từ danh sách ta lấy lại được $\pi$. Bắt đầu với cách điền 0 và đi qua danh sách từ cuối về đầu. Theo phần 2 của @lem:ptab-insert, mỗi bước lấy đi được đảo ngược bằng cách cộng 1 dọc theo đường đi ngược của ô của bước đó. Vậy $\pi$ được xác định bởi $m_\pi$.

*Toàn ánh.* Cho một bảng $m$. Liệt kê các ô theo thứ tự trên, mỗi ô $c$ lặp lại $m(c)$ lần. Bắt đầu với 0, đi qua danh sách từ cuối về đầu, và mỗi lần cộng 1 dọc theo đường đi ngược. Ta phải chỉ ra rằng mỗi ô $(r, s)$ là được phép khi đến lượt nó. Các ô trước nó có cột $\geq s$, nên các cột đứng trước $s$ là 0. Nếu $(r, s)$ là ô đầu tiên của cột $s$ trong quá trình này thì cột $s$ cũng là 0. Khi đó đường đi ngược, một khi đã vào cột $s$, đi xuống đến ô thấp nhất. Nếu không, ô đứng ngay trước nó trong quá trình là $(r_0, s)$ với $r_0 \leq r$, và ô này là được phép. Theo phần 2 của @lem:ptab-order, ô $(r, s)$ cũng là được phép. Theo phần 1 của @lem:ptab-insert, các bước lấy đi của cách điền cuối cùng $\pi$ ghi lại các ô của danh sách theo đúng thứ tự của danh sách. Vậy $m_\pi = m$.

Song ánh cho

$$ \sum_\pi q^{\lvert \pi \rvert} = \sum_m q^{\sum_c h(c)\, m(c)} = \prod_{c \in \lambda} \sum_{k \geq 0} q^{h(c)\, k} = \prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}} . $$
:::

Song ánh này là **tương ứng Hillman-Grassl**. Với hình dạng $(3, 2)$, định lý nói rằng

$$ \sum_\pi q^{\lvert \pi \rvert} = \frac{1}{(1 - q)^2 (1 - q^2)(1 - q^3)(1 - q^4)} = 1 + 2q + 4q^2 + \cdots . $$

Hai cách điền có cỡ 1 có số 1 của chúng ở một trong hai góc $(1, 3)$ và $(2, 2)$.

::: check chk:ptab-hillman-grassl
1. Thực hiện song ánh cho hình dạng $(2, 2)$ và cách điền với các hàng $0\,1$ và $1\,1$.
2. Liệt kê bốn phân hoạch phẳng ngược có hình dạng $(3, 2)$ và cỡ 2.
3. Trong chứng minh của @lem:ptab-remove, việc đường đi bắt đầu ở cột đầu tiên không phải toàn số 0 quan trọng ở bước nào?
:::

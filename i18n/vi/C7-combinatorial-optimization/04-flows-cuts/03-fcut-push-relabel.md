---
title: "Đẩy và gán nhãn lại"
source: content/C7-combinatorial-optimization/04-flows-cuts/03-fcut-push-relabel.md
source_hash: "a7f3e193"
translator: agent
reviewed_by: ""
---

Các thuật toán của D12 tìm cả một đường đi từ $s$ đến $t$ rồi gửi luồng dọc theo nó. Đây là một hình ảnh khác. Hãy đổ nhiều nước nhất có thể vào mạng tại $s$. Mỗi đỉnh đứng ở một độ cao, và nước chỉ chảy xuống dốc dọc theo các cung. Nếu một đỉnh đang giữ nước mà không có lối xuống, hãy nâng nó lên một chút. Cuối cùng, nước đã tới $t$ hoặc đã chảy ngược về $s$. Không bước nào phải nhìn xa hơn từ một đỉnh đến các đỉnh kề của nó.

## Tiền luồng và độ cao

::: definition def:fcut-preflow (Tiền luồng và hàm độ cao)
Cho $s \ne t$ là hai đỉnh của một đồ thị có hướng $D$ với các khả năng thông qua hữu hạn $u \ge 0$. Một *tiền luồng* (preflow) là một hàm $f$ trên các cung, có $0 \le f \le u$ và $\operatorname{ex}_f(v) \ge 0$ với mỗi $v \ne s$. Một đỉnh $v \ne s, t$ có $\operatorname{ex}_f(v) > 0$ được gọi là *hoạt động* (active). Một *hàm độ cao* cho $f$ là một hàm $h$ từ $V$ đến các số nguyên không âm, có $h(s) = n$, $h(t) = 0$ và
$$ h(v) \le h(w) + 1 \quad \text{với mỗi cung } (v, w) \text{ của mạng thặng dư } D_f . $$ {#eq:fcut-valid}
:::

Vậy một tiền luồng có thể mang vào một đỉnh nhiều hơn phần nó lấy ra. Một tiền luồng không có đỉnh hoạt động nào là một luồng. Điều kiện @eq:fcut-valid nói rằng một cung thặng dư đi xuống nhiều nhất một bậc. Nó có thể đi lên cao bao nhiêu cũng được.

*Nếu có một hàm độ cao, thì $D_f$ không có đường đi nào từ $s$ đến $t$.* Một đường đi như thế có nhiều nhất $n - 1$ cung và phải đi xuống từ $n$ đến 0. Việc đó cần ít nhất $n$ cung. Vậy thuật toán giữ chứng chỉ ngay từ đầu, và làm việc để biến tiền luồng thành một luồng. Thuật toán Ford-Fulkerson làm ngược lại. Lúc nào nó cũng có một luồng, và đến cuối mới có chứng chỉ.

::: algorithm alg:fcut-push-relabel (Đẩy và gán nhãn lại) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị có hướng $D = (V, A)$ không có khuyên, với các khả năng thông qua hữu hạn $u \ge 0$, và hai đỉnh $s \ne t$.

1. Đặt $f(a) = u(a)$ với mỗi cung $a$ đi ra khỏi $s$, và $f(a) = 0$ với mọi cung khác. Đặt $h(s) = n$ và $h(v) = 0$ với $v \ne s$.
2. Chừng nào còn đỉnh hoạt động, chọn một đỉnh như vậy, gọi là $v$, và làm một trong hai việc sau.
   - *Đẩy.* Nếu có một cung thặng dư $e = (v, w)$ với $h(v) = h(w) + 1$, gửi $\min(\operatorname{ex}_f(v), \text{phần còn trống của } e)$ đơn vị dọc theo $e$.
   - *Gán nhãn lại.* Nếu không có cung nào như vậy, đặt $h(v) = 1 + \min h(w)$, lấy trên mọi cung thặng dư $(v, w)$.
3. Trả về $f$.
:::

Đây là **thuật toán đẩy và gán nhãn lại** (push-relabel). Các khuyên không bao giờ có ích, nên ta bỏ chúng đi. Một phép đẩy là *làm đầy* (saturating) nếu nó dùng hết phần còn trống của cung.

::: example ex:fcut-push-run (Chín bước)
Lấy mạng ở đầu @sec:fcut-program, với $u(sa) = 4$, $u(sb) = 2$, $u(ab) = 2$, $u(at) = 1$ và $u(bt) = 3$. Ở đây $n = 4$. Lúc bắt đầu, $sa$ và $sb$ được làm đầy. Ta luôn lấy đỉnh đã hoạt động lâu nhất.

| bước | việc xảy ra | lượng dư của $a$, $b$, $t$ | độ cao của $a$, $b$ |
| --- | --- | --- | --- |
| bắt đầu | $h(s) = 4$ | 4, 2, 0 | 0, 0 |
| 1 | gán nhãn lại $a$ | 4, 2, 0 | 1, 0 |
| 2 | đẩy 2 từ $a$ đến $b$ | 2, 4, 0 | 1, 0 |
| 3 | đẩy 1 từ $a$ đến $t$ | 1, 4, 1 | 1, 0 |
| 4 | gán nhãn lại $a$ | 1, 4, 1 | 5, 0 |
| 5 | đẩy 1 từ $a$ đến $s$ | 0, 4, 1 | 5, 0 |
| 6 | gán nhãn lại $b$ | 0, 4, 1 | 5, 1 |
| 7 | đẩy 3 từ $b$ đến $t$ | 0, 1, 4 | 5, 1 |
| 8 | gán nhãn lại $b$ | 0, 1, 4 | 5, 5 |
| 9 | đẩy 1 từ $b$ đến $s$ | 0, 0, 4 | 5, 5 |

Sau bước 3, các cung $ab$ và $at$ đều đầy. Cung thặng dư duy nhất đi ra khỏi $a$ là cung ngược đến $s$, ở độ cao 4. Vậy $a$ nhảy lên 5, và nước chảy ngược về. @fig:fcut-preflow cho thấy thời điểm này. Luồng ở cuối có giá trị 4. Các đỉnh ở độ cao 4 và 5 tạo thành tập $\{s, a, b\}$, và đó là lát cắt nhỏ nhất.
:::

::: figure fig:fcut-preflow {fig=c7-fcut-preflow width=0.95}
Lần chạy của @ex:fcut-push-run trước và sau bước 4. Vị trí theo chiều dọc của một đỉnh là độ cao của nó, và con số trong vòng tròn ở một đỉnh là lượng dư của đỉnh đó. Các mũi tên là các cung thặng dư với phần còn trống của chúng. Bên trái: không mũi tên nào đi xuống từ $a$. Bên phải: $a$ có độ cao 5, và một đơn vị có thể chảy xuống $s$. Không mũi tên nào đi xuống quá một bậc.
:::

## Vì sao nó dừng, và nhanh đến đâu

::: theorem thm:fcut-push-relabel (Goldberg và Tarjan) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Cho $D$ có $n$ đỉnh và $m \ge 1$ cung. Với mọi khả năng thông qua thực hữu hạn và với mọi cách chọn các đỉnh hoạt động, @alg:fcut-push-relabel dừng với một luồng lớn nhất. Nó thực hiện ít hơn $2n^2$ phép gán nhãn lại, nhiều nhất $2nm$ phép đẩy làm đầy, và nhiều nhất $2n^2 + 4n^2m$ phép đẩy khác. Với các danh sách cung thặng dư, nó cần $O(n^2 m)$ bước, trong đó một bước là một phép tính số học, một phép so sánh, hoặc một lần xem một mục của một danh sách.
:::

::: proof
*Các bất biến.* Lúc nào $f$ cũng là một tiền luồng và $h$ cũng là một hàm độ cao cho $f$. Lúc bắt đầu điều này đúng: không cung thặng dư nào đi ra khỏi $s$, vì các cung ra khỏi $s$ đều đầy và các cung vào $s$ đều rỗng. Mọi đỉnh khác có độ cao 0. Một phép đẩy dọc theo $(v, w)$ gửi nhiều nhất là lượng dư của $v$, nên lượng dư vẫn không âm. Phép đẩy này có thể tạo ra cung thặng dư $(w, v)$, và cung này đi lên. Một phép gán nhãn lại chỉ xảy ra nếu $h(v) \le h(w)$ với mọi cung thặng dư $(v, w)$. Vậy $h(v)$ tăng ít nhất 1. Độ cao mới thỏa @eq:fcut-valid với các cung ra khỏi $v$, còn với các cung vào $v$ thì nó chỉ có lợi. Độ cao của $s$ và $t$ không bao giờ thay đổi.

*Nước luôn có thể quay về.* Cho $\operatorname{ex}_f(v) > 0$ với $v \ne s$, và cho $R$ là tập các đỉnh tới được từ $v$ trong $D_f$. Ta khẳng định $s \in R$. Giả sử không phải như vậy. Không cung thặng dư nào đi ra khỏi $R$, nên $f(a) = 0$ với mỗi cung $a$ đi vào $R$. Hãy cộng các lượng dư trên $R$. Các cung bên trong $R$ triệt tiêu nhau, và
$$ \sum_{w \in R} \operatorname{ex}_f(w) = f(\delta^-(R)) - f(\delta^+(R)) \le 0 . $$
Nhưng mọi đỉnh của $R$ có lượng dư không âm, và $v$ có lượng dư dương. Mâu thuẫn. Vậy có một đường đi trong $D_f$ từ $v$ đến $s$. Đặc biệt, một đỉnh hoạt động có một cung thặng dư đi ra khỏi nó, nên giá trị nhỏ nhất trong bước gán nhãn lại tồn tại.

*Các phép gán nhãn lại.* Khi $v$ được gán nhãn lại, nó đang hoạt động. Đường đi từ $v$ đến $s$ có nhiều nhất $n - 1$ cung, và mỗi cung đi xuống nhiều nhất 1. Vậy $h(v) \le h(s) + n - 1 = 2n - 1$. Các độ cao chỉ tăng. Mỗi đỉnh trong $n - 2$ đỉnh trong được gán nhãn lại nhiều nhất $2n - 1$ lần, tổng cộng ít hơn $2n^2$ lần.

*Các phép đẩy làm đầy.* Cho $e = (v, w)$ là một cung thuận hoặc một cung ngược. Sau một phép đẩy làm đầy dọc theo $e$, cung này không còn chỗ trống, cho đến khi có một phép đẩy theo chiều ngược lại. Phép đẩy đó cần $h(w) = h(v) + 1$. Để đẩy dọc theo $e$ lần tiếp theo, ta lại cần $h(v) = h(w) + 1$. Vậy giữa hai phép đẩy làm đầy dọc theo $e$, độ cao của $v$ tăng ít nhất 2. Ở mỗi phép đẩy từ $v$, độ cao này nằm giữa 1 và $2n - 1$, nên có nhiều nhất $n$ phép đẩy làm đầy dọc theo $e$. Có $2m$ cung thuận và cung ngược, nên tổng cộng có nhiều nhất $2nm$ phép đẩy như vậy.

*Các phép đẩy khác.* Cho $\Phi$ là tổng độ cao của mọi đỉnh hoạt động. Lúc bắt đầu $\Phi = 0$, và luôn luôn $\Phi \ge 0$. Một phép đẩy từ $v$ đến $w$ không làm đầy cung thì lấy đi toàn bộ lượng dư của $v$. Vậy $v$ thôi hoạt động, và có thể $w$, với độ cao $h(v) - 1$, trở thành hoạt động. Do đó $\Phi$ giảm ít nhất 1. Một phép đẩy làm đầy làm $\Phi$ tăng nhiều nhất $2n - 1$, vì có nhiều nhất một đỉnh mới trở thành hoạt động. Tất cả các phép gán nhãn lại cộng lại làm $\Phi$ tăng nhiều nhất $(n - 2)(2n - 1) \le 2n^2$. Phần giảm xuống phải là phần đã tăng lên trước đó. Vậy có nhiều nhất $2n^2 + (2n - 1) \cdot 2nm \le 2n^2 + 4n^2m$ phép đẩy khác.

*Kết quả.* Cả ba số đếm đều hữu hạn, nên thuật toán dừng. Khi đó không đỉnh nào hoạt động, và $f$ là một luồng. Vì có một hàm độ cao, $D_f$ không có đường đi nào từ $s$ đến $t$, và $f$ là một luồng lớn nhất theo @thm:flw-max-flow-min-cut.

*Số bước.* Với mỗi đỉnh $v$, giữ một danh sách các cung thuận và cung ngược có đuôi $v$, với một dấu đặt ở một trong các cung đó. Để xử lý $v$, hãy xem cung có dấu. Nếu cung này cho phép đẩy, thì đẩy. Nếu không, chuyển dấu sang cung tiếp theo. Khi hết danh sách, gán nhãn lại $v$ và đưa dấu về cung đầu tiên. Một cung mà dấu đã đi qua không dùng được nữa cho đến lần gán nhãn lại tiếp theo của $v$. Một cung như thế đã không còn chỗ trống, hoặc đã không đi xuống. Chỗ trống chỉ trở lại nhờ một phép đẩy từ $w$ đến $v$, và khi đó $w$ ở cao hơn $v$. Còn chừng nào $v$ đứng yên, một cung không đi xuống không thể bắt đầu đi xuống, vì các độ cao chỉ tăng. Vậy dấu tìm ra mọi phép đẩy có thể làm. Dấu chạy qua mỗi danh sách nhiều nhất $2n$ lần, và mỗi phép gán nhãn lại đọc danh sách thêm một lần. Tất cả các danh sách cộng lại có $2m$ mục. Như vậy là $O(nm)$, và mỗi phép đẩy tốn $O(1)$. Các phép đẩy không làm đầy chiếm phần lớn nhất: $O(n^2 m)$.
:::

Đây là vòng lặp trong Go cho một đỉnh hoạt động $v$. Số `next[v]` là dấu nói trên.

```go file=examples/C7/flows/pushrelabel.go region=discharge
for excess[v] > 0 {
    if next[v] == len(r.Out[v]) { // no residual arc of v leads down: relabel
        old := height[v]
        height[v] = 2 * d.N
        for _, e := range r.Out[v] {
            if _, w := r.Ends(e); r.Room[e] > 0 {
                height[v] = min(height[v], height[w]+1)
            }
        }
        next[v] = 0
        r.relabeled(v, old, rule)
        continue
    }
    e := r.Out[v][next[v]]
    r.Seen++
    if _, w := r.Ends(e); r.Room[e] > 0 && height[v] == height[w]+1 {
        x := min(excess[v], r.Room[e])
        r.pushed(v, w, x, x == r.Room[e])
        push(e, x)
    } else {
        next[v]++ // this arc is of no use before the next relabel of v
    }
}
```

## Những quy tắc tốt hơn

Định lý cho phép mọi thứ tự của các đỉnh hoạt động. Cận sẽ tốt hơn nếu ta chọn khéo.

- *Vào trước, ra trước.* Giữ các đỉnh hoạt động trong một hàng đợi, và luôn làm cạn đỉnh đầu tiên đến mức có thể. Khi đó có $O(n^3)$ bước. Đây là @exr:fcut-fifo.
- *Đỉnh cao nhất.* Luôn lấy một đỉnh hoạt động có độ cao lớn nhất. Khi đó có $O(n^2 \sqrt m)$ bước, và cận này không thể cải thiện. Đây là một kết quả của Cheriyan và Maheshwari [@cheriyan1989], ta phát biểu mà không chứng minh.

Với $m$ gần $n^2$, cả hai cận là $O(n^3)$, còn cận $O(n^2 m)$ của @alg:flw-dinitz là $O(n^4)$.

Trong thực tế, một ý tưởng thứ ba quan trọng hơn. Một lần chạy có hai phần. Trước hết nước chảy xuống $t$. Khi $t$ không nhận thêm được nữa, phần nước còn lại phải leo lên trên độ cao $n$ để chảy ngược về $s$. Các độ cao có thể leo từng bậc một, và như thế thì chậm. Nhưng giả sử ở một thời điểm nào đó, không đỉnh nào có độ cao $k$, với $0 < k < n$. Đó là một *khoảng trống* (gap). Một cung thặng dư đi xuống nhiều nhất 1, nên nước ở phía trên khoảng trống không còn cách nào tới $t$ nữa. Hãy nâng cùng một lúc mọi đỉnh có $k < h(v) < n$ lên độ cao $n + 1$. Điều kiện @eq:fcut-valid vẫn đúng: một cung thặng dư đi ra từ một đỉnh được nâng cũng có đầu nằm phía trên khoảng trống, nên đầu ấy bây giờ có độ cao ít nhất là $n$. Trong @sec:fcut-computing, quy tắc này tiết kiệm hơn chín phần mười số bước trên một số mạng.

::: pitfall pit:fcut-preflow-value (Giá trị ở giữa một lần chạy)
Trong lần chạy, lượng dư của $t$ tăng dần, nhưng nó không phải là giá trị của một luồng. Tiền luồng còn phải trả lượng dư của nó về $s$. Nếu bạn chỉ cần lát cắt nhỏ nhất, bạn có thể dừng sớm hơn. Ngay khi $t$ không còn tới được từ đỉnh hoạt động nào trong $D_f$, các đỉnh mà từ đó không tới được $t$ tạo thành một lát cắt nhỏ nhất (@exr:fcut-preflow-not-flow có một trường hợp nhỏ).
:::

::: check chk:fcut-push-relabel
1. Trong @ex:fcut-push-run, hãy tăng khả năng thông qua của $at$ từ 1 lên 2. Những bước nào thay đổi, và giá trị của luồng là bao nhiêu?
2. Vì sao thuật toán đặt $h(s) = n$ mà không phải $h(s) = n - 1$?
3. Khi cho cận của các độ cao, chứng minh dùng ở đâu việc đỉnh hoạt động có lượng dư dương?
:::

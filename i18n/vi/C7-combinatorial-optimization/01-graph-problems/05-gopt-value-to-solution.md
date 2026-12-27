---
title: "Từ giá trị đến nghiệm"
source: content/C7-combinatorial-optimization/01-graph-problems/05-gopt-value-to-solution.md
source_hash: "54c51355"
translator: agent
reviewed_by: ""
---

## Một thủ tục chỉ cho một con số

Giả sử một công ty bán một thủ tục cho câu hỏi ghép cặp của @sec:gopt-opening. Bạn gửi cho nó 28 chi phí, và nó trả lời bằng tổng nhỏ nhất: 18. Nó không cho biết các cặp. Bạn có thể tìm ra chúng bằng cách gọi thêm vài lần không?

Hãy thử với bốn thị trấn của @sec:gopt-instance, với các chi phí AB 5, AC 6, AH 5, BC 5, BH 4 và CH 9. Thủ tục trả lời 10. Bây giờ hãy tăng chi phí của một phần tử thêm 1 và hỏi lại. Có một nghiệm tối ưu tránh được phần tử đó khi và chỉ khi giá trị vẫn là 10. Trong trường hợp ấy, hãy giữ chi phí cao hơn: phần tử đó không còn cần nữa. Trong trường hợp kia, hãy rút lại lần tăng.

| Phần tử | Các chi phí trong lần gọi (AB, AC, AH, BC, BH, CH) | Trả lời | Quyết định |
| --- | --- | --- | --- |
| AB | 6, 6, 5, 5, 4, 9 | 10 | giữ |
| AC | 6, 7, 5, 5, 4, 9 | 10 | giữ |
| AH | 6, 7, 6, 5, 4, 9 | 11 | rút lại |
| BC | 6, 7, 5, 6, 4, 9 | 11 | rút lại |
| BH | 6, 7, 5, 5, 5, 9 | 10 | giữ |
| CH | 6, 7, 5, 5, 5, 10 | 10 | giữ |

Các phần tử có lần tăng bị rút lại là AH và BC, và $\{AH, BC\}$ là một nghiệm tối ưu. Lúc đầu có hai nghiệm tối ưu. Lần tăng của AC đã loại nghiệm kia, $\{AC, BH\}$, khỏi cuộc đua.

Tăng thêm 1 trông có vẻ ít. Vậy mà nó vẫn đủ khi có chi phí âm, và cả khi một tập chấp nhận được chứa một tập khác.

::: algorithm alg:gopt-self-reduction (Từ giá trị đến nghiệm)
Đầu vào: một tập nền $E = \{e_1, \dots, e_m\}$, các chi phí $c$ và một thủ tục $V$. Với mỗi hàm chi phí $c'$ trên $E$, $V(c')$ là chi phí nhỏ nhất $c'(F)$ của một tập chấp nhận được $F$, hoặc thông báo rằng không có tập nào chấp nhận được.

1. gọi $V(c)$; nếu không có tập nào chấp nhận được, nói như vậy và dừng; nếu không, gọi $v$ là câu trả lời
2. đặt $c' = c$ và $S = \emptyset$
3. với $i = 1, \dots, m$:
   1. tăng $c'(e_i)$ thêm 1 và gọi $V(c')$
   2. nếu câu trả lời khác $v$, giảm $c'(e_i)$ đi 1 và đưa $e_i$ vào $S$
4. trả về $S$
:::

::: theorem thm:gopt-self-reduction (Tìm nghiệm từ giá trị) {lean="none: Math3/C7/Ch01GraphProblems.lean sẽ phát biểu nó cho một họ các tập hữu hạn"}
@alg:gopt-self-reduction gọi thủ tục nhiều nhất $\lvert E \rvert + 1$ lần. Nếu họ không rỗng, thì tập $S$ là một nghiệm tối ưu với các chi phí $c$. Trong mọi lần gọi, các chi phí nằm giữa $c(e)$ và $c(e) + 1$, và các chi phí nguyên vẫn nguyên.
:::

::: proof
Số lần gọi và các cận cho chi phí thấy được ngay từ các bước: vòng lặp chạy một lần cho mỗi phần tử, và nó tăng mỗi chi phí nhiều nhất một lần. Vậy thuật toán dừng.

Gọi $c_i$ là các chi phí $c'$ sau vòng $i$, với $c_0 = c$, và gọi $K$ là tập các phần tử mà lần tăng được giữ đến cuối. Sau mỗi vòng, giá trị lại là $v$: một lần tăng làm thay đổi giá trị thì bị rút lại. Vậy có một tập chấp nhận được $F$ với $c_m(F) = v$. Ta có
$$
v = c_m(F) = c(F) + \lvert F \cap K \rvert \ge v + \lvert F \cap K \rvert ,
$$
vì không tập chấp nhận được nào có chi phí nhỏ hơn $v$ khi tính theo $c$. Do đó $F \cap K = \emptyset$ và $c(F) = v$. Vậy $F$ là một nghiệm tối ưu với $c$ và không dùng phần tử nào của $K$.

Ta chứng minh rằng $F$ chứa mỗi phần tử nằm ngoài $K$. Cho $e_i \notin K$, và giả sử $e_i \notin F$. Ở vòng $i$, thủ tục được gọi với các chi phí $c_{i-1}$ mà riêng $e_i$ được tăng lên. Tập $F$ không chứa $e_i$ và không chứa phần tử nào của $K$, nên chi phí của nó trong lần gọi này là $c(F) = v$. Một lần tăng không làm tập chấp nhận được nào rẻ đi, nên câu trả lời đúng bằng $v$. Khi đó lần tăng được giữ, trái với $e_i \notin K$.

Vậy $F = E \setminus K = S$, và $S$ là một nghiệm tối ưu.
:::

Chứng minh không dùng tính chất nào của họ các tập chấp nhận được. Nó cũng đúng với mọi mức tăng dương khác, và với các mức tăng khác nhau cho từng phần tử. Với bài toán cực đại hóa, hãy giảm chi phí của một phần tử thay cho việc tăng, hoặc đổi dấu tất cả các chi phí.

Trong chương trình, vòng lặp chép lại đúng thuật toán.

```go file=examples/C7/bruteforce/selfreduction.go region=self-reduction
opt, ok := value(c)
if !ok {
    return nil, nil, false // the family is empty
}
answers = append(answers, opt)
for e := range c {
    c[e]++ // raise the cost of e
    v, _ := value(c)
    answers = append(answers, v)
    if v != opt { // each optimal solution that is left contains e
        c[e]--
        solution = append(solution, e)
    }
}
```

@fig:gopt-self-reduction cho thấy lần chạy với tám thị trấn. Lần gọi đầu tiên và 28 lần gọi của vòng lặp cho tổng cộng 29 lần gọi. Các cặp tốt nhất AB, CF, DG và EH bị loại ngay ở lần tăng đầu tiên, và còn lại AH, BE, CF và DG.

::: figure fig:gopt-self-reduction {fig=c7-gopt-self-reduction width=0.95}
Phép tự quy dẫn cho câu hỏi ghép cặp của tám thị trấn. Mỗi cột là một lần gọi, theo thứ tự bảng chữ cái từ AB đến GH. Một chấm ở mức 18 nghĩa là lần tăng được giữ. Một hình vuông ở mức 19 nghĩa là lần tăng bị rút lại. Điều này xảy ra với các cặp AH, BE, CF và DG, và chúng chính là nghiệm.
:::

## Định lý cho ta điều gì

Nếu một bài toán có một thuật toán đa thức để tìm giá trị, thì nó có một thuật toán đa thức để tìm nghiệm. Trong $\lvert E \rvert + 1$ lần gọi, các chi phí tăng nhiều nhất 1. Kích thước của một chi phí nguyên tăng nhiều nhất một bit, còn kích thước của một phân số nhiều nhất tăng khoảng gấp đôi. Trong thực tế, một thuật toán trực tiếp thì tốt hơn, vì nó không cần 29 lần chạy.

Ta có thể lùi thêm một bước nữa. Giả sử một thủ tục chỉ trả lời câu hỏi “Có tập chấp nhận được nào với chi phí nhiều nhất $t$ không?”, và các chi phí là số nguyên. Đặt $C = \sum_{e} \lvert c(e) \rvert$. Mỗi tập chấp nhận được có chi phí nằm giữa $-C$ và $C$. Trước hết hãy hỏi với $t = C$. Nếu câu trả lời là “không”, thì họ rỗng. Nếu không, phép tìm kiếm nhị phân tìm ra giá trị trong $2C + 1$ số nguyên từ $-C$ đến $C$, với nhiều nhất $\log_2(2C + 1) + 1$ lần gọi nữa. Số này không vượt quá một đa thức theo kích thước của đầu vào, nhưng nó tăng theo độ dài của các chi phí. Vậy con đường đi qua “có” và “không” cho một thuật toán đa thức, chứ không phải một thuật toán đa thức mạnh.

D12 có cùng ý tưởng này cho các clique (@thm:npc-search-decision). Ở đó, một đỉnh bị bỏ khỏi đồ thị, còn ở đây, một chi phí tăng lên. Việc xóa một phần tử có thể làm thay đổi loại của thể hiện. Chẳng hạn, thủ tục cho câu hỏi ghép cặp có thể đòi hỏi một đồ thị đầy đủ. Việc tăng chi phí thì để nguyên đồ thị.

::: pitfall pit:gopt-special-costs (Thủ tục phải nhận được các chi phí đã tăng)
Một thủ tục cho lộ trình có thể chỉ đúng với các khoảng cách thỏa mãn bất đẳng thức tam giác, hoặc chỉ đúng với khoảng cách giữa các điểm trong mặt phẳng. Các chi phí đã tăng có thể vi phạm một điều kiện như vậy. Khi đó @thm:gopt-self-reduction không cho biết gì. Hãy lấy ba thị trấn với các khoảng cách 1, 1 và 2. Sau khi tăng khoảng cách cuối, đường đi qua thị trấn thứ ba ngắn hơn khoảng cách trực tiếp.
:::

::: check chk:gopt-value-to-solution
1. Hãy chạy @alg:gopt-self-reduction cho bốn thị trấn theo thứ tự AH, BC, AC, BH, AB, CH. Bạn được nghiệm nào?
2. Các tập chấp nhận được là $\emptyset$, $\{e\}$ và $\{e, f\}$, với $c(e) = 0$ và $c(f) = 0$. Thuật toán trả về gì?
3. Vì sao chứng minh cần các câu trả lời của thủ tục cho các chi phí đã tăng, chứ không chỉ cho $c$?
:::

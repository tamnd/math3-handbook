---
title: "Các lộ trình khác"
source: content/C7-combinatorial-optimization/12-travelling-salesman/08-trsp-variants.md
source_hash: "0db324da"
translator: agent
reviewed_by: ""
---

## Một đường đi thay cho một chuyến đi vòng

Người lái xe không muốn về nhà. Cô xuất phát ở A và có một cuộc hẹn ở G vào buổi tối. Đường đi nào qua cả tám thị trấn là ngắn? Hai đầu đã cho trước, và ta tìm một đường đi.

Cây vẫn là cây trước đây. Nhưng bây giờ các bậc đúng thì khác. Điểm đầu và điểm cuối của một hành trình cần bậc lẻ, còn mọi thị trấn khác cần bậc chẵn. Trong cây của bản đồ, các thị trấn A, F, G, H có bậc lẻ. Với A và G, đó là điều ta muốn. Chỉ có F và H là *sai*. Vậy ta thêm cạnh FH với 14 km, và có một đường đi Euler từ A đến G:
$$ A, B, H, F, C, B, E, D, G \qquad \text{với } 31 + 14 = 45 \text{ km}. $$
Lối tắt bỏ lần ghé B thứ hai. Đường đi A, B, H, F, C, E, D, G vẫn dài 45 km, vì đường từ C đến E đằng nào cũng qua B. Đường đi tốt nhất dài 33 km. Nếu kết thúc ở H thay cho G, các thị trấn sai là F và G. Hành trình tốn $31 + 6 = 37$, và đường đi tốt nhất lại tốn 33.

Đây là thuật toán của Hoogeveen [@hoogeveen1991]. Tỉ số của nó kém hơn $\frac32$. Nguyên nhân là cặp ghép. Các đỉnh của $W$ cắt một chuyến đi vòng thành hai cặp ghép, nhưng chúng cắt một đường đi thành một cặp ghép và một phần còn lại không chạm đến hết các đỉnh của $W$.

::: theorem thm:trsp-path (Hoogeveen 1991) {lean="none: Mathlib không có cây khung nhỏ nhất hay cặp ghép với chi phí; được kiểm tra bằng các phép thử Go"}
Cho $c$ là các chi phí của một thể hiện mêtric trên $V$, và cho $s \neq t$ là hai đỉnh. Tìm một cây khung rẻ nhất $T$. Gọi $W$ là tập các đỉnh mà bậc trong $T$ có tính chẵn lẻ sai: bậc chẵn đối với $s$ và $t$, bậc lẻ đối với các đỉnh khác. Thêm một cặp ghép hoàn hảo rẻ nhất $M$ trên $W$, đi theo một đường đi Euler từ $s$ đến $t$, và dùng các lối tắt. Kết quả là một đường đi từ $s$ đến $t$ qua mọi đỉnh. Chi phí của nó nhiều nhất bằng $\frac53$ lần chi phí nhỏ nhất của một đường đi như vậy.
:::

::: proof
*Câu trả lời là một đường đi.* Gọi $S$ là tập các đỉnh có bậc lẻ trong $T$. Tập $W$ là hiệu đối xứng của $S$ và $\{s, t\}$, nên $\lvert W \rvert$ chẵn và $M$ tồn tại. Nếu $W$ rỗng, thì $M$ rỗng. Trong $T$ cùng với $M$, chỉ $s$ và $t$ có bậc lẻ, và đồ thị liên thông. Theo phần 2 của @thm:euler-trail, có một đường đi Euler từ $s$ đến $t$. Bỏ các phần tử khỏi danh sách của nó như trong chứng minh của @lem:trsp-shortcut, nhưng giữ nguyên chỗ lần ghé đầu tiên của $s$ và lần ghé cuối cùng của $t$, và giữ một lần ghé của mỗi đỉnh khác. Không bước nào làm hành trình đắt hơn.

*Hai hành trình từ s đến t.* Cho $P$ là một đường đi tốt nhất từ $s$ đến $t$ qua mọi đỉnh, với chi phí $\operatorname{opt}$. Nó là một cây khung, nên $c(T) \le \operatorname{opt}$. Ta chứng minh rằng các cạnh của $T$ và $P$ cùng nhau chứa ba $W$-nối không có cạnh chung. Một cạnh nằm trong cả $T$ và $P$ có mặt ở đó hai lần.

Cho $Q$ là đường đi từ $s$ đến $t$ trong $T$. Các đỉnh lẻ của $T$ là $S$ và các đỉnh lẻ của $Q$ là $s$ và $t$. Vậy các cạnh của $T$ ở ngoài $Q$ cho bậc lẻ đúng tại các đỉnh của $W$ (@eq:wmat-join-sum). Đây là $W$-nối thứ nhất, $T \setminus Q$.

Gọi $w_1, w_2, \dots, w_{2q}$ là các đỉnh của $W$ theo thứ tự của chúng trên $P$. Gọi $J$ là tập các cạnh của $P$ nằm giữa $w_1$ và $w_2$, giữa $w_3$ và $w_4$, và cứ như thế. Đây là $W$-nối thứ hai. Các cạnh còn lại $P \setminus J$ cho bậc lẻ tại hiệu đối xứng của $\{s, t\}$ và $W$. Thêm các cạnh của $Q$, chúng đổi tính chẵn lẻ tại $s$ và $t$. Vậy $Q$ và $P \setminus J$ cùng nhau cho bậc lẻ đúng tại $W$. Đây là $W$-nối thứ ba.

*Cặp ghép.* Một $W$-nối chứa $\lvert W \rvert / 2$ đường đi không có cạnh chung, chúng nối các đỉnh của $W$ thành từng cặp (@lem:wmat-join-paths). Theo bất đẳng thức tam giác, các cặp đầu của chúng lập thành một cặp ghép hoàn hảo trên $W$ có chi phí nhiều nhất bằng tập nối này. Vậy mỗi tập nối trong ba tập nối có chi phí ít nhất $c(M)$, và
$$ 3 c(M) \le c(T) + c(P) \le 2 \operatorname{opt} . $$
Hành trình có chi phí $c(T) + c(M) \le \operatorname{opt} + \frac23 \operatorname{opt}$.
:::

Nếu chỉ cho trước một đầu, hoặc không cho đầu nào, thì tỉ số lại là $\frac32$ (@exr:trsp-one-end). Với hai đầu, một thuật toán có tỉ số $\frac32$ chỉ xuất hiện vào năm 2019, của Zenklusen [@zenklusen2019]. Năm 2020, Traub, Vygen và Zenklusen chứng minh rằng bài toán đường đi không hề khó hơn bài toán lộ trình. Từ một thuật toán cho các lộ trình với tỉ số $\rho$, họ có được một thuật toán cho các đường đi với tỉ số $\rho + \varepsilon$, với mọi $\varepsilon > 0$ cố định [@traubvygenzenklusen2020]. Ta phát biểu hai kết quả này mà không chứng minh.

## Đường một chiều

Bây giờ các chi phí phụ thuộc vào chiều đi, vì có những con đường dốc hoặc chỉ có một làn xe. Trong **bài toán người du lịch không đối xứng**, mỗi cặp có thứ tự $(u, v)$ các đỉnh khác nhau có một chi phí $c(u, v) \ge 0$, với
$$ c(u, w) \le c(u, v) + c(v, w) . $$ {#eq:trsp-directed-triangle}
Một lộ trình là một chu trình có hướng qua mọi đỉnh, hoặc khi $n = 2$ là đường đi đến đỉnh kia rồi trở về. Đây là năm thị trấn. Hàng là nơi bắt đầu, và cột là nơi kết thúc của đường đi.

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 2 | 7 | 9 | 7 |
| 2 | 2 | 0 | 5 | 7 | 9 |
| 3 | 6 | 8 | 0 | 2 | 4 |
| 4 | 4 | 6 | 4 | 0 | 2 |
| 5 | 8 | 10 | 2 | 4 | 0 |

Bây giờ một cây không giúp được gì, vì ta không thể quay lại với cùng chi phí. Còn thứ gì khác dễ tìm? Mỗi thị trấn cần một thị trấn đến ngay sau nó. Vậy với mỗi hàng, hãy chọn một cột, các hàng khác nhau có các cột khác nhau, và không bao giờ chọn phần tử trên đường chéo. Đây là một bài toán phân công, và phương pháp Hungary giải nó (@alg:wmat-hungarian). Câu trả lời là một tập các chu trình có hướng chứa mỗi thị trấn một lần, gọi là một *phủ chu trình*. Trong một phủ, một chu trình có thể chỉ có hai thị trấn.

::: example ex:trsp-five-directed (Hai vòng)
Phủ rẻ nhất của năm thị trấn có các chu trình 1, 2, 1 và 3, 4, 5, 3. Nó có chi phí $4 + 6 = 10$. Giữ lại một thị trấn của mỗi chu trình, 1 và 3, và tạm quên các thị trấn khác. Phủ rẻ nhất của hai thị trấn này là chu trình 1, 3, 1 với $7 + 6 = 13$. Đặt mọi cung cùng nhau. Thị trấn 1 nằm trên cả hai chu trình 1, 2, 1 và 1, 3, 1, và thị trấn 3 nối phần còn lại. Chu trình Euler là 1, 2, 1, 3, 4, 5, 3, 1 với chi phí 23. Các lối tắt cho lộ trình 1, 2, 3, 4, 5, 1 với $2 + 5 + 2 + 2 + 8 = 19$. Đây là một lộ trình tốt nhất.
:::

Phương pháp tổng quát là của Frieze, Galbiati và Maffioli [@friezegalbiatimaffioli1982]. Nó lặp lại việc này cho đến khi còn một thị trấn.

::: theorem thm:trsp-asymmetric (Frieze, Galbiati và Maffioli 1982) {lean="none: Mathlib không có bài toán phân công với chi phí; được kiểm tra bằng các phép thử Go"}
Cho $n \ge 2$, và cho $c$ thỏa mãn @eq:trsp-directed-triangle. Bắt đầu với $V_1 = V$. Chừng nào $\lvert V_i \rvert \ge 2$, tìm một phủ chu trình rẻ nhất của $V_i$, và cho $V_{i+1}$ chứa một đỉnh của mỗi chu trình của phủ đó. Lấy một chu trình Euler của tất cả các cung của mọi phủ, và dùng các lối tắt. Cách này cho một lộ trình có chi phí nhiều nhất là $\lfloor \log_2 n \rfloor \cdot \operatorname{opt}$ với $O(n^3)$ bước.
:::

::: proof
*Số vòng.* Mỗi chu trình của một phủ có ít nhất hai đỉnh, nên $\lvert V_{i+1} \rvert \le \frac12 \lvert V_i \rvert$. Gọi vòng cuối là vòng $r$. Khi đó $2 \le \lvert V_r \rvert \le n / 2^{r-1}$, nên $2^r \le n$ và $r \le \lfloor \log_2 n \rfloor$.

*Chi phí của một vòng.* Lấy một lộ trình tốt nhất và bỏ mọi đỉnh không nằm trong $V_i$. Như trong @lem:trsp-shortcut, mỗi bước loại này thay hai bước $u, w, v$ bằng một bước $u, v$ và không đắt hơn, theo @eq:trsp-directed-triangle. Kết quả là một chu trình có hướng qua $V_i$, hoặc hai cung nếu $\lvert V_i \rvert = 2$. Vậy nó là một phủ chu trình của $V_i$ với chi phí nhiều nhất là $\operatorname{opt}$, và phủ rẻ nhất có chi phí nhiều nhất bằng nó.

*Chu trình Euler.* Trong mỗi phủ, mỗi đỉnh của $V_i$ có một cung đi vào và một cung đi ra. Vậy trong hợp của mọi phủ, hai số này bằng nhau tại mỗi đỉnh. Hợp này liên thông: một đỉnh bị bỏ trong vòng $i$ nằm trên một chu trình cùng với một đỉnh của $V_{i+1}$, và sau vòng cuối chỉ còn một đỉnh. Theo @thm:dig-euler-directed, có một chu trình Euler. Nó có chi phí nhiều nhất là $r \cdot \operatorname{opt}$, và các lối tắt không làm nó đắt hơn.

*Thời gian.* Phương pháp Hungary cần $O(m^3)$ bước cho $m$ đỉnh (@thm:wmat-egervary). Các cỡ nhiều nhất là $n, \frac n2, \frac n4, \dots$, và tổng các lập phương nhiều nhất là $\frac87 n^3$.
:::

Tìm một phủ không dùng các phần tử trên đường chéo chỉ cần thêm một dòng trong chương trình.

```go file=examples/C7/tour/directed.go region=cover
c := make([][]int, len(towns))
for i, u := range towns {
    for _, v := range towns {
        c[i] = append(c[i], d[u][v])
    }
    c[i][i] = matching.None // no town is its own successor
}
next, _, _, _, _ := matching.Hungarian(c)
```

Nếu mọi chi phí của một thể hiện là đối xứng, phương pháp vẫn dùng được, nhưng nó có thể kém hơn nhiều so với Mục 12.3. Trên bản đồ, phủ rẻ nhất có chi phí 36. Nó có các chu trình A, B, E, H và C, F và D, G. Trong @exr:trsp-assignment, bạn nghiên cứu những phủ như vậy.

## Những gì đã biết

Tỉ số $\log_2 n$ tăng chậm nhưng không có giới hạn. Trong gần bốn mươi năm, không ai biết liệu có thể có một tỉ số không đổi cho các chi phí có chiều hay không. Svensson, Tarnawski và Végh chứng minh rằng có [@svenssontarnawskivegh2020]. Ta phát biểu kết quả này và các kết quả khác trong bảng mà không chứng minh. Cột đầu nêu bài toán, luôn có bất đẳng thức tam giác.

| Bài toán | Tỉ số | Nguồn |
| --- | --- | --- |
| đường đi với hai đầu cho trước | $\frac32$ | [@zenklusen2019] |
| chi phí có chiều | một hằng số, 506 | [@svenssontarnawskivegh2020] |
| chi phí có chiều | $22 + \varepsilon$ | [@traubvygen2022] |
| chi phí có chiều | $17 + \varepsilon$ | [@traubvygen2024] |
| các điểm trong mặt phẳng với khoảng cách theo đường thẳng | $1 + \varepsilon$ | [@arora1998] |

Hàng cuối là một định lý của Arora. Với mỗi $\varepsilon > 0$ cố định, có một thuật toán đa thức cho các điểm trong mặt phẳng, nhưng thời gian của nó tăng nhanh khi $\varepsilon$ nhỏ dần. Hai bản thảo năm 2026 tuyên bố các hằng số nhỏ hơn cho chi phí có chiều: một tỉ số dưới 15 [@vygen2026] và một tỉ số khoảng 12.26 [@hajiaghayiyun2026]. Chúng tôi đã xem lại chúng ngày 27 tháng 12 năm 2026. Khi đó chúng chưa qua người phản biện nào, và không có gì trong chương này dùng chúng.

::: check chk:trsp-variants
1. Một người lái xe xuất phát ở A và kết thúc ở F. Những thị trấn nào của bản đồ là sai đối với cây dài 31 km?
2. Trong định lý của Hoogeveen, cho $T$ là một đường đi từ $s$ đến $t$. $W$ là gì, và thuật toán trả về gì?
3. Với 100 thị trấn và chi phí có chiều, có thể có nhiều nhất bao nhiêu vòng?
4. Tính chi phí của lộ trình 5, 4, 3, 2, 1, 5 cho năm thị trấn.
:::

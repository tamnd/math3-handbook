---
title: "Hai phía"
source: content/C7-combinatorial-optimization/05-weighted-matchings/02-wmat-hungarian.md
source_hash: "410b610e"
translator: agent
reviewed_by: ""
---

Bốn người chia nhau bốn việc. Mỗi người nhận một việc, và bảng cho biết mỗi người cần bao nhiêu giờ cho mỗi việc.

| | a | b | c | d |
| --- | --- | --- | --- | --- |
| 1 | 3 | 1 | 4 | 2 |
| 2 | 3 | 3 | 1 | 4 |
| 3 | 7 | 2 | 3 | 1 |
| 4 | 7 | 1 | 5 | 3 |

Hãy thử tìm một phép phân công có tổng số giờ nhỏ. Nếu bốn người lần lượt chọn, thì 1 lấy b, 2 lấy c, 3 lấy d, và 4 phải lấy a. Cách này tốn $1 + 1 + 1 + 7 = 10$ giờ. Người 1 và người 4 đều muốn việc b, và chưa rõ ai nên nhận nó.

Đây là bài toán tìm một cặp ghép hoàn hảo rẻ nhất trong một [[bipartite-graph|đồ thị hai phía]]: người ở một phía và việc ở phía kia. Nó cũng là một [[transportation-problem|bài toán vận tải]] trong đó mỗi lượng cung cấp và mỗi nhu cầu đều bằng 1.

## Các giá

Hãy tưởng tượng một công ty môi giới nhận làm toàn bộ công việc. Công ty đòi giá $u_i$ cho thời gian của người $i$ và giá $v_j$ cho việc $j$, cả hai giá đều tính bằng giờ. Người $i$ và việc $j$ sẽ rời công ty nếu tự làm với nhau thì có lợi hơn. Vậy công ty cần có
$$ u_i + v_j \le c_{ij} \qquad \text{với mỗi cặp được phép } ij . $$ {#eq:wmat-prices}
Hãy cộng bất đẳng thức này trên các cặp của một phép phân công. Mỗi người và mỗi việc có mặt đúng một lần. Vậy mỗi phép phân công tốn ít nhất $\sum_i u_i + \sum_j v_j$. Đây lại là lập luận với các hình tròn, với hai loại điểm. @fig:wmat-prices cho một ví dụ.

::: figure fig:wmat-prices {fig=c7-wmat-prices width=0.75}
Bảng số giờ với một giá ở mỗi hàng và ở mỗi cột. Một ô có khung khi tổng hai giá đúng bằng con số trong ô. Các ô được tô tạo thành một phép phân công.
:::

Các giá trong hình có tổng $3 + 1 + 2 + 3 + 0 - 2 + 0 - 1 = 6$. Chẳng hạn, cặp 3b có $2 - 2 = 0 \le 2$. Các ô được tô là 1a, 2c, 3d và 4b, với chi phí $3 + 1 + 1 + 1 = 6$. Vậy 6 giờ là chi phí nhỏ nhất.

Ta lại gọi một cặp là *chặt* nếu @eq:wmat-prices là một đẳng thức cho cặp đó. Số $c_{ij} - u_i - v_j$ là *độ hở* (slack) của cặp. Một phép phân công gồm các cặp chặt có chi phí bằng tổng của mọi giá, nên nó là rẻ nhất. Từ đó ta có một kế hoạch: giữ các giá thỏa @eq:wmat-prices, giữ một cặp ghép gồm các cặp chặt, và làm cho cặp ghép lớn dần lên. Nếu các cặp chặt không đủ, hãy thay đổi các giá để có một cặp mới trở nên chặt.

## Một pha làm bằng tay

Ta bắt đầu với các giá $v_j = 0$ và $u_i = \min_j c_{ij}$. Trong bảng, đó là $u = (1, 1, 1, 1)$, và các cặp chặt là 1b, 2c, 3d và 4b. Ba người đầu nhận 1b, 2c và 3d. Người 4 vẫn còn tự do. @fig:wmat-hungarian cho thấy chuyện gì xảy ra bây giờ.

::: figure fig:wmat-hungarian {fig=c7-wmat-hungarian width=1.0}
Pha của người 4. Các cặp đã ghép vẽ đậm, các cặp chặt khác vẽ mảnh, và cặp sắp trở nên chặt vẽ nét đứt. Những người và những việc nằm trong cây được tô, và các con số là các giá. Khung cuối cho thấy cặp ghép sau khi đổi dọc theo đường đi 4, b, 1, a.
:::

1. Người 4 chỉ có một cặp chặt là 4b, và b đang thuộc về người 1. Vậy cây có những người $P = \{4, 1\}$ và việc $J = \{b\}$. Ngoài ra không có cặp nào ở 4 hoặc ở 1 là chặt.
2. Những người trong $P$ tăng giá của mình lên cùng một lượng $\varepsilon$, và việc trong $J$ giảm giá đi $\varepsilon$. Các cặp chặt 4b và 1b vẫn chặt. Độ hở nhỏ nhất của một cặp giữa $P$ và các việc khác là $2 - 1 - 0 = 1$, ở cặp 1d. Với $\varepsilon = 1$ ta được $u = (2, 1, 1, 2)$ và $v = (0, -1, 0, 0)$, và 1d trở nên chặt.
3. Việc d thuộc về người 3. Bây giờ $P = \{4, 1, 3\}$ và $J = \{b, d\}$. Độ hở nhỏ nhất là $3 - 2 - 0 = 1$, ở cặp 1a. Lại lấy $\varepsilon = 1$, ta được $u = (3, 1, 2, 3)$ và $v = (0, -2, 0, -1)$.
4. Việc a còn tự do. Ta tới a từ người 1, người đang giữ b, và ta tới b từ người 4. Vậy người 1 chuyển sang việc a, và người 4 nhận b.

Đó là các giá của @fig:wmat-prices. Đường đi 4, b, 1, a là một [[augmenting-path|đường tăng]] gồm các cặp chặt.

## Phương pháp

Bây giờ ta viết điều này cho $n$ người, $n$ việc và các chi phí thực. Một số cặp có thể bị cấm. Nếu đồ thị có các cạnh song song, hãy giữ cạnh rẻ nhất trong số đó.

::: algorithm alg:wmat-hungarian (Phương pháp Hungary) {lean="none: được các phép thử Go kiểm tra"}
1. đặt $v_j = 0$ và $u_i = \min_j c_{ij}$, và bắt đầu với cặp ghép rỗng; nếu người $i$ không có cặp nào được phép, trả về $P = \{i\}$
2. khi còn một người $s$ tự do, bắt đầu một pha với $P = \{s\}$ và $J = \emptyset$
3. $\quad$ gọi $\varepsilon$ là độ hở nhỏ nhất của một cặp được phép $ij$ với $i \in P$ và $j \notin J$; nếu không có cặp nào như thế, trả về $P$
4. $\quad$ cộng $\varepsilon$ vào $u_i$ với $i \in P$, và trừ $\varepsilon$ khỏi $v_j$ với $j \in J$
5. $\quad$ lấy một cặp $ij$ với $i \in P$, $j \notin J$ mà bây giờ có độ hở 0; ghi $i$ ở $j$ và đưa $j$ vào $J$
6. $\quad$ nếu $j$ thuộc về một người, đưa người này vào $P$ và quay về bước 3
7. $\quad$ ngược lại, đi ngược từ $j$ về $s$: giao $j$ cho người được ghi ở nó, rồi làm như thế với việc mà người này đã có, cho đến khi $s$ có một việc
8. trả về cặp ghép và các giá
:::

Đây là **phương pháp Hungary**. Harold Kuhn chọn tên này, vì ý tưởng của chứng minh đến từ công trình của Kőnig và Egerváry.

::: theorem thm:wmat-egervary (Định lý Egerváry cùng với thuật toán) {lean="none: mệnh đề nói về một thuật toán và số bước của nó"}
Cho $n$ người và $n$ việc, với một chi phí thực $c_{ij}$ cho mỗi cặp được phép. @alg:wmat-hungarian dừng sau nhiều nhất $n$ pha với một trong hai câu trả lời.

1. Một phép phân công và các giá thỏa @eq:wmat-prices, với đẳng thức cho mỗi cặp của phép phân công. Khi đó phép phân công là rẻ nhất, và
$$ \min_M \sum_{ij \in M} c_{ij} = \max \Bigl\{ \sum_i u_i + \sum_j v_j : u_i + v_j \le c_{ij} \text{ với mỗi cặp được phép } ij \Bigr\} . $$ {#eq:wmat-egervary}
2. Một tập $P$ gồm những người mà các cặp được phép của họ chứa ít hơn $\lvert P \rvert$ việc. Khi đó không có phép phân công nào.

Nếu mọi chi phí đều nguyên thì mọi giá đều nguyên ở mỗi bước. Phương pháp cần $O(n^3)$ bước, trong đó một bước là một phép cộng, một phép so sánh hoặc một phép gán một số.
:::

::: proof
*Các bất biến.* Ta khẳng định rằng sau mỗi bước có ba điều sau: các giá thỏa @eq:wmat-prices, mỗi cặp của cặp ghép là chặt, và mỗi cặp $ij$ mà $i$ được ghi ở $j \in J$ cũng chặt. Lúc bắt đầu, ba điều này đúng. Mỗi người trong $P$ khác $s$ được đưa vào cùng với việc của mình trong $J$. Vậy một cặp của cặp ghép có cả hai đầu trong cây hoặc không có đầu nào trong cây. Một cặp được ghi có cả hai đầu trong cây. Trong bước 4, một cặp có cả hai đầu trong cây giữ nguyên độ hở, vì $+\varepsilon$ và $-\varepsilon$ khử nhau. Một cặp không có đầu nào trong cây thì không thay đổi. Nếu chỉ có việc nằm trong $J$ thì độ hở tăng thêm $\varepsilon$. Nếu chỉ có người nằm trong $P$ thì độ hở giảm đi $\varepsilon$, và theo cách chọn $\varepsilon$ nó không trở thành âm.

*Một pha kết thúc.* Bước 5 tìm được một cặp, vì một cặp có độ hở nhỏ nhất sẽ có độ hở 0 sau bước 4. Mỗi vòng đưa một việc mới vào $J$, nên có nhiều nhất $n$ vòng.

*Một việc tự do.* Trong bước 7, đường đi từ $j$ về $s$ dùng xen kẽ các cặp được ghi và các cặp của cặp ghép. Tất cả đều chặt. Sau khi đổi, mọi người trước đó đã có việc vẫn có một việc, và $s$ cũng có một việc. Vậy cặp ghép có thêm một cặp, và có nhiều nhất $n$ pha. Lúc kết thúc, phép phân công có chi phí $\sum_i u_i + \sum_j v_j$. Bằng cách cộng @eq:wmat-prices, ta thấy không có phép phân công nào rẻ hơn và không có các giá nào khác có tổng lớn hơn. Đó là phần 1.

*Không có cặp nào trong bước 3.* Tập $P$ gồm người $s$ và những người giữ các việc trong $J$. Vậy $\lvert P \rvert = \lvert J \rvert + 1$. Nếu không có cặp nào giữa $P$ và các việc khác thì những người trong $P$ chỉ có cặp được phép với các việc trong $J$. Số việc này quá ít, nên theo nửa dễ của @thm:hall, không có phép phân công nào.

*Các số nguyên.* Các giá ban đầu là số nguyên, mỗi độ hở là số nguyên, nên mỗi $\varepsilon$ cũng là số nguyên.

*Thời gian.* Với mỗi việc $j \notin J$, ta giữ độ hở nhỏ nhất của một cặp giữa $P$ và $j$, cùng với người có độ hở đó. Khi một người vào $P$, ta so sánh $n$ độ hở mới với các độ hở đã lưu. Ta tìm $\varepsilon$ trong nhiều nhất $n$ số. Sau khi thay đổi giá, ta trừ $\varepsilon$ khỏi các số đã lưu. Vậy mỗi vòng cần $O(n)$ bước, một pha cần $O(n^2)$ bước, và mọi pha cần $O(n^3)$ bước.
:::

Các giá nói gì khi không có phép phân công nào? Trong trường hợp đó, bước 4 làm được với *mọi* $\varepsilon > 0$. Tổng các giá tăng thêm $\varepsilon \lvert P \rvert - \varepsilon \lvert J \rvert = \varepsilon$. Vậy các giá không có tổng lớn nhất. Đó là cách một bài toán đối ngẫu cho biết rằng bài toán kia không có nghiệm.

## Bài toán quy hoạch tuyến tính

Đặt $x_{ij}$ bằng 1 nếu người $i$ nhận việc $j$, và bằng 0 nếu không. Bài toán nới lỏng là cực tiểu hóa $\sum c_{ij} x_{ij}$ với điều kiện
$$ \sum_j x_{ij} = 1 \ \text{ với mỗi } i, \qquad \sum_i x_{ij} = 1 \ \text{ với mỗi } j, \qquad x_{ij} \ge 0 . $$
Theo @prop:pldy-duality, đối ngẫu của nó có một biến tự do cho mỗi phương trình. Bài toán đối ngẫu là cực đại hóa $\sum_i u_i + \sum_j v_j$ với điều kiện @eq:wmat-prices. Trong @prop:lpsx-transport-dual, các chữ $w_i = -u_i$ ký hiệu cùng các giá này. Định lý trên nói nhiều hơn tính đối ngẫu: bài toán nới lỏng có một nghiệm tối ưu gồm toàn số 0 và 1. Vậy trong đồ thị hai phía, bài toán nới lỏng không có khe. Khi chi phí nguyên, bài toán đối ngẫu còn có một nghiệm tối ưu nguyên. Chương 7 tìm ra lý do tổng quát của điều này trong ma trận của bài toán.

::: pitfall pit:wmat-prices (Các giá nhỏ hơn không)
Trong ví dụ, việc b có giá $-2$. Đây không phải là một lỗi, vì các biến là tự do. Hãy cộng một số $t$ vào mọi $v_j$ và trừ nó khỏi mọi $u_i$: không có gì thay đổi trong @eq:wmat-prices hay trong tổng. Vậy bạn có thể làm cho mọi $v_j$ không âm. Nhưng không phải lúc nào bạn cũng có thể làm cho mọi giá không âm. Cho người 1 cần 0 giờ cho a và cho b, người 2 và người 3 cần 0 giờ cho c, và mọi cặp khác có chi phí 1. Nếu không có giá nào âm thì mọi giá đều bằng 0. Nhưng mỗi phép phân công tốn ít nhất 1, vì 2 và 3 không thể cùng nhận c.
:::

::: check chk:wmat-hungarian
1. Trong ví dụ, những cặp nào chặt lúc kết thúc? Có phép phân công thứ hai nào tốn 6 giờ không?
2. Hãy tìm các giá có tổng 1 cho bảng trong cảnh báo ở trên.
3. Mọi chi phí của người 2 tăng thêm 5. Các giá và phép phân công tốt nhất thay đổi thế nào?
4. Trong ví dụ, ở những vòng nào $\varepsilon = 0$? Phương pháp được lợi gì trong một vòng như thế?
:::

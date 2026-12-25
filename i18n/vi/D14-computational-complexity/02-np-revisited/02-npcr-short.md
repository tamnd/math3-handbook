---
title: "Định lý Cook-Levin dạng ngắn"
source: content/D14-computational-complexity/02-np-revisited/02-npcr-short.md
source_hash: "357a596e"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:ckl-cook-levin viết ra một bảng cấu hình: nội dung của mỗi ô có thể tới được, ở mỗi bước trong $T$ bước. Việc này cần khoảng $T^2$ biến. Nhưng trong một bước, chỉ các ô dưới các đầu đọc thay đổi, và công thức phải trả giá cho mỗi bản sao của các ô còn lại.

Vì vậy, với mỗi bước ta chỉ ghi lại những gì máy nhìn thấy. Một ký hiệu mà máy đọc đã được viết vào lần gần nhất đầu đọc ở trên ô đó. Ta phải biết lần ấy là lúc nào, và với một máy lãng quên thì ta biết trước điều đó. Năm 1988 S. A. Cook dùng ý này để viết các công thức có độ dài gần với $T \log T$ [@cook1988]. @fig:npcr-sizes so sánh hai kích thước.

::: figure fig:npcr-sizes {fig=d14-npcr-sizes width=0.8}
Các số $T^2$ và $T \log T$ với $T$ từ $10^2$ tới $10^8$, trên các trục có thang lôgarit.
:::

## Thế nào là một nhánh chấp nhận?

Cho $N$ là một máy không tất định với các hàm chuyển $\delta_0$ và $\delta_1$ (@sec:tihi-ntime). Một bước là một *bước đoán* nếu $\delta_0$ và $\delta_1$ làm hai việc khác nhau với trạng thái và các ký hiệu hiện tại. Ở các bước khác, lựa chọn không có tác dụng gì. Từ đây về sau, một *nhánh* của $N$ trên $x$ có lựa chọn $0$ ở mỗi bước không phải là bước đoán, và nhánh kết thúc khi $N$ dừng. Vậy một máy tất định có đúng một nhánh, và một máy đoán một từ $y$ có độ dài cố định rồi kiểm tra từ này thì có đúng một nhánh chấp nhận cho mỗi $y$ qua được phép kiểm tra.

::: lemma lem:npcr-timetable (Một máy không tất định có thời gian biểu) {lean="none: Mathlib chưa có những máy như vậy"}
Với mỗi máy không tất định $N$ có một máy không tất định $Z$ có hai băng làm việc, chạy theo các vòng $1, 2, 3, \dots$ không bao giờ kết thúc và có các tính chất sau.

1. Sau vòng $r$, trạng thái của $Z$ giữ trạng thái của $N$ sau $r$ bước, hoặc câu trả lời của $N$ nếu $N$ đã dừng. Lựa chọn ở một bước cố định của vòng $r$ là lựa chọn của $N$ ở bước $r$, và chỉ bước này có thể là bước đoán của $Z$. Vậy các nhánh của $N$ tương ứng một một với các nhánh của $Z$.
2. Tổng thời gian của $r$ vòng đầu tiên là $L(r) = O(r (1 + \log r))$ bước. Vị trí của các đầu đọc sau $s$ bước chỉ phụ thuộc vào $n$ và $s$.
3. Từ cách viết nhị phân của $n$, $r$ và $s$, ta tính được $L(r)$ và các vị trí trước bước $s$. Với mỗi băng làm việc, ta cũng tính được bước cuối cùng trước $s$ mà đầu đọc của băng này ở trên cùng ô như ở bước $s$. Tất cả mất thời gian đa thức theo $\log(n + 2) + \log(r + s + 1)$.
:::

::: proof
*1 và 2.* Cho $Z$ thực hiện phép mô phỏng với các vùng của @lem:tihi-zones cho $N$. Vòng $1$ bắt đầu bằng một số không đổi các bước để dựng ô $0$ và các vùng $0$. Ở bước tiếp theo, và ở bước đầu tiên của mỗi vòng $r \geq 2$, máy $Z$ đọc các ký hiệu của $N$ trong ô $0$ và làm điều mà $\delta_0$ hoặc $\delta_1$ của $N$ quy định, theo lựa chọn của chính $Z$. Máy ghi trạng thái mới và các bước dịch của các đầu đọc vào trạng thái của nó. Vậy hai hàm chuyển của $Z$ khác nhau ở bước này khi và chỉ khi đó là một bước đoán của $N$. Mọi bước khác dựng các vùng hoặc dời các khối, và cách chuyển ở các bước này là như nhau với cả hai lựa chọn. Việc các đầu đọc không phụ thuộc đầu vào và cận cho thời gian được chứng minh trong @lem:tihi-zones, và chứng minh ấy không dùng việc bước tiếp theo của $N$ là duy nhất.

*3.* Loại của một vòng $t$ cho biết lũy thừa lớn nhất $2^\nu$ chia hết $t$, và cho biết $t$ có là một lũy thừa của $2$ hay không. Các vòng cùng loại dịch các đầu đọc của băng làm việc theo cùng một cách, bắt đầu từ ô $0$. Một vòng như vậy gồm $O(1 + \nu)$ lượt chạy, và trong một lượt chạy mỗi đầu đọc đứng yên hoặc đi mỗi bước một ô theo một hướng. Các đầu mút của các lượt chạy là những số tường minh. Vậy $L(r)$ và các vị trí là các tổng tường minh có $O(\log r)$ và $O(\log s)$ số hạng, như trong @cor:tihi-timetable.

Giả sử bước $s$ nằm trong vòng $t$, và có một đầu đọc của băng làm việc ở trên ô $q$. Lần tới ô $q$ gần nhất trước đó nằm trong vòng $t$ hoặc trong một vòng trước. Mọi vòng cùng loại đều tới cùng các ô, nên với mỗi loại chỉ cần xét vòng cuối cùng trước $t$. Có $O(\log t)$ loại, mỗi loại có $O(\log t)$ lượt chạy, và với mỗi lượt chạy, một phép so sánh và một phép trừ cho biết lượt ấy có tới $q$ hay không và tới lúc nào. Thời điểm muộn nhất trong các thời điểm này là câu trả lời.
:::

::: example ex:npcr-snapshots (Một máy chạy đi rồi chạy về)
Một máy lãng quên nhỏ thì không cần các vùng. Máy $N_{3,5}$ chấp nhận cách viết nhị phân của các bội của $3$ hoặc của $5$, và cho phép có các chữ số không ở đầu. Cả hai đầu đọc sang phải qua $n$ chữ cái của $x$, và trong khi đó $N_{3,5}$ đoán một từ $y$ có $n$ chữ cái và viết từ này lên băng làm việc. Ở ô trống đứng sau $x$, máy đoán một thừa số $d$, trong đó lựa chọn $0$ nghĩa là $3$ và lựa chọn $1$ nghĩa là $5$. Sau đó các đầu đọc quay về, và trạng thái giữ số nhớ của phép nhân $d \cdot y$, tính từng chữ số một. Nếu một chữ số của $d \cdot y$ không phải là chữ số tương ứng của $x$, hoặc nếu ở cuối còn số nhớ, thì $N_{3,5}$ bác bỏ.

Việc này mất $2n + 2$ bước. Với $x = 110$, tức là số $6 = 3 \cdot 2$, nhánh chấp nhận duy nhất đoán $y = 010$ và $d = 3$.

| Bước | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Trạng thái | đoán | đoán | đoán | đoán | $3$, nhớ $0$ | $3$, nhớ $0$ | $3$, nhớ $1$ | $3$, nhớ $0$ |
| Đầu vào | $1$ | $1$ | $0$ | trống | $0$ | $1$ | $1$ | trống |
| Băng làm việc | trống | trống | trống | trống | $0$ | $1$ | $0$ | trống |
| Lựa chọn | $0$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Các ký hiệu trên băng làm việc ở các bước $5$, $6$ và $7$ đã được viết ở các bước $3$, $2$ và $1$. Ở mọi bước khác, đầu đọc gặp một ô mới. @fig:npcr-snapshots cho thấy điều này. Các mũi tên là như nhau với mọi $x$ có độ dài $3$. Với $x = 1111$, tức là số $15$, có hai nhánh chấp nhận, còn với $x = 111$ thì không có nhánh nào.
:::

::: figure fig:npcr-snapshots {fig=d14-npcr-snapshots width=0.95}
Phía trên là vị trí của hai đầu đọc của $N_{3,5}$ trước mỗi bước trong tám bước, với $n = 3$. Phía dưới là tám ảnh tức thời với $x = 110$. Một mũi tên đi từ một ảnh tức thời tới bước cuối cùng trước đó mà đầu đọc của băng làm việc cũng ở trên ô ấy.
:::

Một *ảnh tức thời* là một cột của bảng này: trạng thái, các ký hiệu dưới mọi đầu đọc, và lựa chọn. Với một máy cố định, một ảnh tức thời là một từ gồm $w$ bit, trong đó $w$ là một hằng số.

## Các điều kiện có số biến bị chặn

Công thức sẽ là một danh sách các điều kiện, và số bit trong mỗi điều kiện bị chặn. Ta cần viết mỗi điều kiện thành các mệnh đề tuyển có ba literal mà không làm mất tính duy nhất.

::: lemma lem:npcr-determined (Một điều kiện viết ở dạng 3-CNF) {lean="none: đã được kiểm thử trong chương trình"}
Cho $g$ là một hàm Boole của $m \geq 1$ biến. Có $3 \cdot 2^m - 3$ mệnh đề tuyển có không quá ba literal, trên các biến này và trên $2^m - 1$ biến mới, với tính chất sau. Nếu $g(v) = 1$, thì có đúng một cách chọn giá trị cho các biến mới làm cho mọi mệnh đề tuyển đều đúng. Nếu $g(v) = 0$, thì không có cách chọn nào như vậy.
:::

::: proof
Lấy *cây quyết định* của $g$: một cây nhị phân đầy đủ có chiều cao $m$, hỏi giá trị của $v_1$ ở gốc, hỏi $v_2$ ở mức bên dưới, và cứ như thế. Một lá giữ giá trị của $g$. Mỗi nút trong $2^m - 1$ nút trong nhận một biến mới $u$, biến này phải bằng giá trị mà ta tới được từ nút đó. Nếu nút hỏi $v$ và các nút bên dưới có các giá trị $a$ (khi $v = 1$) và $b$ (khi $v = 0$), thì ta viết bốn mệnh đề tuyển:
$$ \neg v \vee \neg a \vee u, \qquad \neg v \vee a \vee \neg u, \qquad v \vee \neg b \vee u, \qquad v \vee b \vee \neg u . $$ {#eq:npcr-choose}
Các mệnh đề tuyển này nói rằng $u = a$ nếu $v = 1$, và $u = b$ nếu $v = 0$. Thêm một mệnh đề tuyển nữa chỉ gồm biến của gốc. Vậy $v_1, \dots, v_m$ xác định mọi $u$, và gốc có giá trị $g(v)$.

Ở $2^{m-1}$ nút trong thấp nhất, $a$ và $b$ là hằng số, nên hai trong bốn mệnh đề tuyển luôn đúng và có thể bỏ đi. Mỗi nút trong $2^{m-1} - 1$ nút trong còn lại có bốn mệnh đề tuyển. Tổng cộng có $4 (2^{m-1} - 1) + 2 \cdot 2^{m-1} + 1 = 3 \cdot 2^m - 3$ mệnh đề tuyển.
:::

Trong chương trình, `node(i)` trả về nút ứng với các giá trị của `i` biến đầu tiên, và `choose` viết hai trong các mệnh đề tuyển của @eq:npcr-choose. Với `merge`, các nút bằng nhau chỉ được dùng một lần.

```go file=examples/D14/npsets/formula.go region=condition
// Condition adds clauses that say "g is true on the variables vars". It builds the decision tree
// of g from the leaves to the root. An inner node has a new variable u, and the clauses say
// u = a if v is true, and u = b if v is false, for the next variable v and the nodes a, b below.
// If merge is true, equal nodes are shared, and a node with a = b is left out.
func (f *CNF) Condition(vars []int, g func([]bool) bool, merge bool) {
    seen := map[[3]int]int{}
    x := make([]bool, len(vars))
    var node func(i int) int
    node = func(i int) int {
        if i == len(vars) {
            if g(x) {
                return yes
            }
            return no
        }
        x[i] = true
        a := node(i + 1)
        x[i] = false
        b := node(i + 1)
        key := [3]int{vars[i], a, b}
        if merge && a == b {
            return a
        }
        if u, ok := seen[key]; merge && ok {
            return u
        }
        u := f.fresh()
        seen[key] = u
        f.choose(vars[i], u, a)
        f.choose(-vars[i], u, b)
        return u
    }
    switch root := node(0); root {
    case yes:
    case no:
        f.clause() // the empty clause: g is never true
    default:
        f.clause(root)
    }
}
```

## Công thức

::: theorem thm:npcr-short-cook-levin (Định lý Cook-Levin dạng ngắn) {lean="none: Mathlib chưa có những máy như vậy"}
Cho $T$ là một hàm dựng được theo thời gian, và cho $N$ là một máy không tất định quyết định $A$ trong thời gian $c \, T$. Với mỗi $n$ có một công thức $\Phi_n$ với các biến $z_1, \dots, z_n$ và các biến khác. Công thức này gồm $O(T(n) \log T(n))$ mệnh đề tuyển có không quá ba literal. Với một từ $x$ có độ dài $n$, gọi $\varphi_x$ là $\Phi_n$ cùng với $n$ mệnh đề tuyển một literal cố định $z_1 \dots z_n = x$.

1. Các phép gán thỏa mãn $\varphi_x$ tương ứng một một với các nhánh chấp nhận của $N$ trên $x$. Vậy $\varphi_x$ thỏa được khi và chỉ khi $x \in A$.
2. Có một máy tính $\varphi_x$ từ $x$ trong thời gian đa thức theo $T(n)$.
3. Giả sử tính được $\operatorname{bin}(T(n))$ từ $\operatorname{bin}(n)$ trong thời gian đa thức theo $\log T(n)$. Khi đó, từ $\operatorname{bin}(n)$ và $\operatorname{bin}(j)$, tính được mệnh đề tuyển thứ $j$ của $\Phi_n$, hoặc câu trả lời rằng không có mệnh đề tuyển nào như vậy, trong thời gian đa thức theo $\log T(n)$.
:::

Công thức đoán các ảnh tức thời của máy $Z$ trong @lem:npcr-timetable. Mỗi ảnh tức thời được xác định bởi ảnh ngay trước nó, bởi các ảnh ở những lần tới gần nhất, và bởi bit lựa chọn của nó.

::: proof
*Các biến.* Đặt $R = c \, T(n)$ và $L = L(R) = O(T(n) \log T(n))$. Với mỗi bước $s = 1, \dots, L$ của $Z$ có $w$ biến $K_s$ cho ảnh tức thời trước bước này. Các biến này mã hóa trạng thái, ký hiệu trên băng đầu vào, hai ký hiệu trên các băng làm việc và lựa chọn. Với $i = 1, 2$, gọi $p_i(s) < s$ là bước cuối cùng trước $s$ mà đầu đọc của băng làm việc $i$ ở trên cùng ô như ở bước $s$, hoặc là $0$ nếu không có bước nào như vậy (@lem:npcr-timetable).

*Các điều kiện.* Một điều kiện là sai nếu một từ mà điều kiện này dùng không phải là mã của một trạng thái hay của một ký hiệu.

1. Ảnh $K_1$ có trạng thái bắt đầu.
2. Với $s > 1$, trạng thái trong $K_s$ là trạng thái mà bước ở $K_{s-1}$ dẫn tới.
3. Với $i = 1, 2$, ký hiệu làm việc thứ $i$ trong $K_s$ là ký hiệu mà bước ở $K_{p_i(s)}$ viết lên băng $i$. Nếu $p_i(s) = 0$, đó là ký hiệu trống.
4. Nếu đầu đọc trên băng đầu vào ở ô $j$ với $1 \leq j \leq n$, thì ký hiệu đầu vào trong $K_s$ là $z_j$. Nếu $j = 0$ hoặc $j = n + 1$, đó là ký hiệu trống.
5. Bit lựa chọn trong $K_s$ bằng $0$, hoặc bước này là một bước đoán.
6. Bước ở $K_L$ dẫn tới một trạng thái giữ câu trả lời “có”.

Mỗi điều kiện là một hàm Boole của không quá $2w$ biến. Ta viết điều kiện đó bằng @lem:npcr-determined, mỗi lần với các biến mới của riêng nó. Tất cả các mệnh đề tuyển này hợp lại là $\Phi_n$. Các Điều kiện từ 2 tới 5 cho không quá $5$ điều kiện ở mỗi bước, còn Điều kiện 1 và Điều kiện 6 xuất hiện một lần. Vậy có $O(L)$ mệnh đề tuyển.

*Tương ứng một một.* Cố định $z = x$. Lấy một nhánh chấp nhận của $N$ trên $x$ và nhánh tương ứng của $Z$. Cả $L$ ảnh tức thời đầu tiên của nhánh này thỏa mãn mọi điều kiện, vì sau $R$ vòng $N$ đã dừng, và chúng xác định các biến còn lại. Ngược lại, giả sử một phép gán thỏa mãn $\varphi_x$. Ta chỉ ra bằng quy nạp theo $s$ rằng $K_1, \dots, K_s$ là $s$ ảnh tức thời đầu tiên của $Z$ trên $x$ ứng với các lựa chọn mà chúng chứa. Trạng thái trong $K_s$ là đúng theo Điều kiện 1 hoặc 2, và ký hiệu đầu vào là đúng theo Điều kiện 4. Điều kiện 3 cho ký hiệu làm việc đúng, vì $K_{p_i(s)}$ là đúng theo giả thiết quy nạp. Theo Điều kiện 5, các lựa chọn tạo thành một nhánh theo nghĩa ta đã định nghĩa, và theo Điều kiện 6 nhánh này chấp nhận. Nhánh xác định mọi ảnh tức thời, các ảnh này xác định các biến còn lại, và các nhánh khác nhau có các bit lựa chọn khác nhau.

*Thời gian.* Một máy tính $T(n)$ trong $O(T(n))$ bước và viết các điều kiện nhờ thời gian biểu. Điều này chứng minh Phần 2.

Với Phần 3, ta phải biết trước số thứ tự của các mệnh đề tuyển và của các biến. Điều kiện 1 thuộc về bước $1$ và Điều kiện 6 thuộc về bước $L$. Có các hằng số $C$ và $D$ sao cho các điều kiện của một bước có không quá $C$ mệnh đề tuyển và không quá $D - w$ biến mới. Trước hết đánh số $z_1, \dots, z_n$. Sau đó dành $D$ số liên tiếp cho mỗi bước $s$, dùng cho $K_s$ và cho các biến mới trong các điều kiện của bước ấy. Có những số không xuất hiện trong công thức. Một phép gán chỉ gán giá trị cho các biến xuất hiện, nên Phần 1 vẫn đúng.

Lặp lại các mệnh đề tuyển sao cho mỗi bước có đúng $C$ mệnh đề tuyển. Khi đó $\Phi_n$ có $CL$ mệnh đề tuyển. Cho $n$ và $j$, ta tính $R$ và $L$. Nếu $j > CL$, thì không có mệnh đề tuyển nào như vậy. Trong trường hợp còn lại, mệnh đề tuyển thứ $j$ thuộc về bước $s = \lceil j / C \rceil$. Ta tính các vị trí và các số $p_1(s), p_2(s)$, rồi viết $C$ mệnh đề tuyển của bước này. Mọi số đều có $O(\log T(n))$ chữ số, vì $n < T(n)$. Theo @lem:npcr-timetable, thời gian là đa thức theo $\log T(n)$.
:::

Giả thiết $T$ dựng được theo thời gian chỉ được dùng để tìm $R$. Máy $Z$ không cần đồng hồ, vì công thức nói về đúng $L$ bước. Giả thiết của Phần 3 đúng với các cận thường dùng, chẳng hạn với các cận trong Phần 2 của @prop:tihi-constructible.

::: example ex:npcr-sizes (Một triệu bước)
Với $T = 10^6$, một bảng cấu hình có ít nhất $T^2 = 10^{12}$ ô. Số $T \log T = 10^6 \cdot 19.93 \approx 2 \cdot 10^7$ nhỏ hơn $50\,000$ lần.

Chương trình viết công thức cho $N_{3,5}$ với $w = 9$ bit trong một ảnh tức thời và với $L = 2n + 2$. Với các cây quyết định đầy đủ, $\varphi_x$ có $58\,405 n + 29\,253$ mệnh đề tuyển (@exr:npcr-clause-count). Nếu các nút bằng nhau chỉ được dùng một lần, thì còn lại $878 n + 509$ mệnh đề tuyển. Với $n = 3$, đó là $3143$ mệnh đề tuyển có $962$ biến. Với mọi từ $x$ có không quá sáu chữ cái, phép kiểm thử tìm thấy số phép gán thỏa mãn $\varphi_x$ đúng bằng số nhánh chấp nhận.
:::

::: remark rem:npcr-three-sat (Ba literal trong mỗi mệnh đề tuyển)
Bài toán $\mathrm{3SAT}$ của D12 đòi hỏi mỗi mệnh đề tuyển có đúng ba literal trên các biến khác nhau. Lấy ba biến mới $a, b, c$ và bảy mệnh đề tuyển trên các biến này có ít nhất một literal dương. Chúng buộc $a = b = c = 1$. Sau đó thêm $\neg a$ vào mỗi mệnh đề tuyển có hai literal, và thêm $\neg a$ và $\neg b$ vào mỗi mệnh đề tuyển có một literal. Số phép gán thỏa mãn không thay đổi.
:::

Chỉ $n$ mệnh đề tuyển cuối cùng phụ thuộc vào $x$, và mỗi mệnh đề tuyển của $\Phi_n$ tính được mà không cần các mệnh đề tuyển khác. Các chương sau dùng dạng đều này. Ở dạng này, chứng minh không tương đối hóa được: với một máy có lời sấm, không điều kiện nào có số bit bị chặn lại kiểm tra được câu trả lời cho một câu hỏi dài.

::: check chk:npcr-short
1. Những bước nào của $N_{3,5}$ là bước đoán? Máy $N_{3,5}$ có bao nhiêu nhánh trên một từ có độ dài $3$?
2. Tìm $p(s)$ cho $N_{3,5}$ và mọi $s = 1, \dots, 2n + 2$.
3. Điều kiện nào sẽ sai với một bảng cấu hình trong đó một ô thay đổi mặc dù không có đầu đọc nào ở trên ô đó? Vì sao công thức của ta không cần một điều kiện như vậy?
:::

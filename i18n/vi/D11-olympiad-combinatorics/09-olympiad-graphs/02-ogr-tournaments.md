---
title: "Giải đấu và vua"
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/02-ogr-tournaments.md
source_hash: "394470b3"
translator: agent
reviewed_by: ""
---

Trong một giải đấu vòng tròn, hai người chơi bất kỳ gặp nhau một lần và một trong hai người thắng. Vẽ các người chơi thành các điểm, và với mỗi ván vẽ một mũi tên từ người thắng đến người thua. Kết quả là một giải đấu: một tập người chơi với đúng một mũi tên giữa hai người bất kỳ. Ta viết $u \to v$ khi $u$ thắng $v$. Điểm số $s(v)$ của một người chơi $v$ là số người chơi mà $v$ thắng. Mỗi ván cho một trận thắng, nên tổng các điểm số của một giải đấu có $n$ người chơi bằng $\binom{n}{2}$.

Thứ tự của các người chơi có ý nghĩa đối với một mũi tên, nên một giải đấu không phải là một đồ thị theo nghĩa của D1. Nhưng các ý tưởng vẫn dùng được. Trong mục này, một đường đi trong một giải đấu là một danh sách $v_1, v_2, \dots, v_k$ các người chơi khác nhau với $v_1 \to v_2 \to \dots \to v_k$. Nó đi theo các mũi tên. Một đường đi chứa mọi người chơi là một bảng xếp hạng: mỗi người chơi trong đó thắng người kế tiếp.

## Mọi giải đấu đều có một bảng xếp hạng

Nếu $u \to v$, $v \to w$ và $w \to u$, ba người chơi tạo thành một chu trình, và không có thứ tự nào của họ phù hợp với cả ba ván. Một giải đấu không có chu trình như vậy là bắc cầu. Trong một giải đấu bắc cầu, các người chơi có thể được liệt kê sao cho mỗi người thắng mọi người đứng sau (@exr:ogr-transitive). Trong một giải đấu tổng quát, ta không thể đòi hỏi nhiều như vậy. Ta vẫn có thể đòi hỏi một danh sách trong đó mỗi người chơi thắng người kế tiếp.

::: theorem thm:ogr-redei (Rédei)
Mọi giải đấu đều có một đường đi qua mọi người chơi của nó.
:::

::: proof
Ta quy nạp theo số người chơi $n$. Một giải đấu có một người chơi là một đường đi. Cho $n \ge 2$, và lấy một người chơi $v$. Theo giả thiết quy nạp, $n - 1$ người chơi còn lại nằm trên một đường đi $p_1 \to p_2 \to \dots \to p_{n-1}$. Ta chèn $v$ vào đường đi này.

Nếu $v \to p_1$, thì $v, p_1, \dots, p_{n-1}$ là một đường đi. Nếu $p_{n-1} \to v$, thì $p_1, \dots, p_{n-1}, v$ là một đường đi. Trong trường hợp còn lại, $p_1 \to v$ và $v \to p_{n-1}$. Gọi $i$ là chỉ số lớn nhất với $p_i \to v$. Khi đó $i < n - 1$, và $v$ thắng $p_{i+1}$ theo cách chọn $i$. Vậy $p_1, \dots, p_i, v, p_{i+1}, \dots, p_{n-1}$ là một đường đi qua cả $n$ người chơi.
:::

::: lean thm:ogr-redei
:::

Chứng minh chỉ dùng một chỗ mà các mũi tên đổi chiều: một người chơi $p_i$ thắng $v$, theo sau là một người chơi $p_{i+1}$ thua $v$. Bất kỳ chỗ nào như vậy cũng được, và @fig:ogr-insert tìm một chỗ bằng cách chia đôi.

::: figure fig:ogr-insert {fig=d11-ogr-insert}
Trái: một đường đi $p_0 \to \dots \to p_5$ và một người chơi mới $v$. Phép tìm kiếm giữ hai chỉ số, một người chơi thắng $v$ và một người chơi đứng sau thua $v$, và hỏi về người chơi ở giữa hai người đó. Các mũi tên tô màu là các ván mà nó xem xét. Phải: $v$ được chèn vào giữa $p_1$, người thắng nó, và $p_2$, người nó thắng.
:::

Phép tìm kiếm bắt đầu với $p_1 \to v$ ở đầu và $v \to p_k$ ở cuối đường đi. Rồi nó xem xét người chơi ở giữa. Nếu người chơi đó thắng $v$, người đó trở thành đầu mới; nếu người đó thua $v$, người đó trở thành cuối mới. Khi đầu và cuối đứng cạnh nhau trên đường đi, $v$ được chèn vào giữa chúng. Việc này cần khoảng $\log_2 k$ câu hỏi cho một đường đi gồm $k$ người chơi, thay vì có thể đến $k$ câu hỏi.

::: algorithm alg:ogr-insertion (Một bảng xếp hạng bằng phép chèn)
1. bắt đầu với đường đi rỗng
2. lấy người chơi tiếp theo $v$. Nếu đường đi rỗng hoặc $v$ thắng người chơi đầu tiên của nó, đặt $v$ ở đầu
3. nếu không, nếu người chơi cuối cùng của đường đi thắng $v$, đặt $v$ ở cuối
4. nếu không, đặt $lo$ là vị trí đầu tiên và $hi$ là vị trí cuối cùng. Khi $hi - lo > 1$, gọi $mid$ là vị trí ở giữa; nếu người chơi tại $mid$ thắng $v$ thì đặt $lo = mid$, còn nếu không thì đặt $hi = mid$. Đặt $v$ ngay trước người chơi tại $hi$
5. nếu còn người chơi, quay lại bước 2; nếu không, trả về đường đi
:::

Chương trình examples/D11/tournament giữ các ván trong một bảng, trong đó `Beats[u][v]` đúng khi $u$ thắng $v$. Bước của vòng lặp chèn một người chơi vào đường đi như sau.

```go file=examples/D11/tournament/tournament.go region=insert
k := len(p)
switch {
case k == 0 || t.Beats[v][p[0]]:
    p = append([]int{v}, p...)
case t.Beats[p[k-1]][v]:
    p = append(p, v)
default:
    lo, hi := 0, k-1 // p[lo] beats v, and v beats p[hi]
    for hi-lo > 1 {
        mid := (lo + hi) / 2
        if t.Beats[p[mid]][v] {
            lo = mid
        } else {
            hi = mid
        }
    }
    p = append(p[:hi], append([]int{v}, p[hi:]...)...)
}
```

Vòng lặp giữ cho chú thích luôn đúng: người chơi tại `lo` thắng $v$, và $v$ thắng người chơi tại `hi`. Vậy phép tìm kiếm kết thúc tại một chỗ mà các mũi tên đổi chiều. Toàn bộ bảng xếp hạng dùng nhiều nhất khoảng $n \log_2 n$ ván, cùng bậc với một phương pháp sắp xếp tốt. Các bài kiểm thử của chương trình kiểm tra đường đi trên 2000 giải đấu ngẫu nhiên.

L. Rédei chứng minh @thm:ogr-redei năm 1934, và ông chứng minh nhiều hơn thế [@redei1934]: số đường đi qua mọi người chơi luôn là số lẻ. Các bài kiểm thử cũng kiểm tra điều này với mọi giải đấu có nhiều nhất năm người chơi. Chứng minh khó hơn, và ta không trình bày nó. Trong giải đấu mở đầu của @fig:ogr-opening, đường đi $4, 0, 1, 2, 3, 5$ là một trong một số lẻ đường đi như vậy.

## Vua

Một bảng xếp hạng không chỉ ra người chơi giỏi nhất: trong một chu trình $u \to v \to w \to u$, mỗi người trong ba người chơi đứng đầu một bảng xếp hạng. Một khẳng định yếu hơn về sức mạnh xét hai bước. Một người chơi $x$ là một vua nếu với mỗi người chơi khác $y$, hoặc $x \to y$, hoặc $x \to z \to y$ với một người chơi $z$ nào đó. Vậy một vua thắng mỗi người chơi khác trực tiếp hoặc qua một người trung gian.

::: proposition prop:ogr-king (Landau)
Trong mọi giải đấu, một người chơi có điểm số lớn nhất là một vua.
:::

::: proof
Cho $x$ có điểm số lớn nhất, và giả sử có một người chơi $w$ không tới được từ $x$ trong nhiều nhất hai bước. Khi đó $w \to x$, vì nếu không thì $x \to w$. Cho $z$ là một người chơi mà $x$ thắng. Nếu $z \to w$, thì $x \to z \to w$, một lộ trình hai bước. Vậy $w \to z$ với mỗi người trong $s(x)$ người chơi $z$ mà $x$ thắng. Cùng với $w \to x$, điều này cho $s(w) \ge s(x) + 1$. Điều này mâu thuẫn với cách chọn $x$.
:::

::: lean prop:ogr-king
:::

H. G. Landau tìm ra sự kiện này năm 1953, trong một nghiên cứu về việc con vật nào lấn át con vật nào trong một bầy [@landau1953]. Chứng minh là [[extremal-principle|nguyên lý cực hạn]] của Chương 4 đang vận hành: ta chọn người chơi có điểm số lớn nhất, và một phản ví dụ sẽ cho một điểm số lớn hơn. @fig:ogr-king cho thấy một vua và chứng minh.

::: figure fig:ogr-king {fig=d11-ogr-king}
Trái: giải đấu của @fig:ogr-opening. Người chơi 0 có điểm số lớn nhất, 3, và thắng các người chơi 1, 2 và 3 (các mũi tên tô màu). Người đó tới được người chơi 4 qua người chơi 2 và người chơi 5 qua người chơi 3 (các mũi tên đậm). Phải: chứng minh. Nếu một người chơi $w$ thắng $x$ và mọi người chơi mà $x$ thắng, điểm số của $w$ sẽ lớn hơn điểm số của $x$.
:::

Một giải đấu có thể có nhiều vua, và trong @fig:ogr-opening mỗi người chơi có điểm số 3 là một vua. Nếu không có người chơi nào thắng mọi người chơi khác, thì có ít nhất ba vua (@exr:ogr-king-source). Một phép tìm kiếm trên mọi giải đấu nhỏ cho thấy số vua không bao giờ đúng bằng 2.

Các điểm số cho biết thêm về một giải đấu. @exr:dbc-tournament đã đếm các chu trình ba người chơi bằng phép đếm hai lần: một giải đấu có $n$ người chơi có $\binom{n}{3} - \sum_v \binom{s(v)}{2}$ chu trình như vậy. Landau cũng tìm ra những danh sách số nào là các điểm số của một giải đấu nào đó; một nửa điều kiện của ông là @exr:ogr-landau-necessary.

::: check chk:ogr-tournaments
1. Năm người chơi có các điểm số $4, 3, 2, 1, 0$. Chứng minh rằng giải đấu là bắc cầu.
2. Chèn người chơi $v$ vào đường đi $a \to b \to c$, trong đó $a \to v$, $b \to v$ và $v \to c$.
3. Trong chu trình $u \to v \to w \to u$, những người chơi nào là vua?
4. Vì sao một người chơi thua mọi ván không thể là vua, nếu $n \ge 2$?
:::

---
title: "Băm với nối chuỗi"
source: content/D12-algorithms/04-data-structures/06-dst-chaining.md
source_hash: "aafe457c"
translator: agent
reviewed_by: ""
---

Nếu các khóa là các số $0, \dots, u - 1$ với một $u$ nhỏ, một mảng gồm $u$ ô là một từ điển với $O(1)$ bước cho mỗi thao tác. Cặp có khóa $k$ nằm ở ô $k$. Các khóa như tên hoặc các số 64 bit lấy từ một tập $U$ quá lớn cho cách này. Băm ánh xạ các khóa vào một bảng nhỏ và xử lý các khóa gặp nhau ở một ô.

## Bảng băm

Giả sử các khóa lấy từ $U = \{0, \dots, u - 1\}$, và bảng có $m$ ô, đánh số $0, \dots, m - 1$. Một **hàm băm** là một hàm $h \colon U \to \{0, \dots, m - 1\}$, và cặp có khóa $k$ được lưu ở ô $h(k)$. Một **bảng băm** là một mảng gồm $m$ ô cùng với một hàm băm. Hai khóa $x \ne y$ với $h(x) = h(y)$ tạo thành một [xung đột]{.idx}. Với nối chuỗi, ô $s$ chứa một danh sách, gọi là chuỗi của $s$, gồm các cặp có khóa được băm vào $s$.

::: algorithm alg:dst-chain-table (Bảng băm với nối chuỗi)
Đầu vào: một bảng $T[0..m-1]$ gồm các chuỗi, một hàm băm $h$, và số $n$ các cặp đã lưu.

1. Search($k$): duyệt chuỗi $T[h(k)]$ tìm một cặp có khóa $k$; trả về giá trị của nó, hoặc “không có”
2. Insert($k, v$): nếu chuỗi $T[h(k)]$ chứa một cặp có khóa $k$, đặt giá trị của nó bằng $v$ và dừng
3. $\quad$ nếu $n + 1 > m$: làm một bảng gồm $2m$ ô, chọn một $h$ mới, và chuyển mỗi cặp vào chuỗi mới của nó
4. $\quad$ thêm $(k, v)$ vào chuỗi $T[h(k)]$, và cộng 1 vào $n$
5. Delete($k$): bỏ cặp có khóa $k$ khỏi chuỗi $T[h(k)]$, nếu có
:::

**Hệ số tải** của bảng là $\alpha = n/m$, độ dài trung bình của một chuỗi. Dòng 3 giữ $\alpha \le 1$. Nó gấp đôi bảng như mảng động của @thm:amz-dynamic-array, nên các lần chuyển tốn $O(1)$ bước khấu hao cho mỗi lần chèn. @fig:dst-chaining cho thấy một bảng gồm 8 ô và 10 khóa, với $\alpha = 1.25$ và không gấp đôi.

::: figure fig:dst-chaining {fig=d12-dst-chaining width=0.7}
Một bảng băm gồm $m = 8$ ô với nối chuỗi. Các khóa 37, 52, 18, 91, 64, 23, 75, 40, 11, 86 được chèn theo thứ tự này với $h(x) = ((3x + 5) \bmod 101) \bmod 8$. Ô 1 rỗng, và chuỗi dài nhất, ở ô 4, chứa 3 khóa. Một phép tìm kiếm 75 so sánh 3 khóa, và một phép tìm kiếm một khóa không có được băm vào 4 cũng so sánh 3 khóa.
:::

Chi phí của một phép tìm kiếm là độ dài của một chuỗi. Với một hàm băm cố định, chi phí này có thể tệ. Vì $u > m$, có một ô là giá trị của $h$ tại $\lceil u/m \rceil$ khóa trở lên. Nếu cả $n$ khóa của bảng nằm trong số đó, mỗi phép tìm kiếm duyệt một chuỗi có độ dài $n$. Một $h$ cố định chỉ chạy tốt trên các khóa không đi theo nó, và chương trình không chọn các khóa của nó.

## Họ phổ quát

Cách chữa là chọn $h$ một cách ngẫu nhiên khi dựng bảng, để không tập khóa nào là tệ với phần lớn các lựa chọn.

::: definition def:dst-universal-family (Họ phổ quát)
Một họ $\mathcal H$ các hàm băm $U \to \{0, \dots, m - 1\}$ là phổ quát nếu với mọi khóa $x \ne y$ trong $U$, có nhiều nhất $|\mathcal H|/m$ hàm $h \in \mathcal H$ thỏa $h(x) = h(y)$. Vậy với $h$ rút ngẫu nhiên từ $\mathcal H$,
$$
\Pr[h(x) = h(y)] \le \frac1m \quad \text{với mọi } x \ne y .
$$
**Băm phổ quát** rút hàm băm một cách ngẫu nhiên từ một họ phổ quát.
:::

::: lean def:dst-universal-family
:::

Nếu $h(x)$ phân phối đều trên các ô và độc lập với các khóa khác nhau, xác suất xung đột đúng bằng $1/m$. Giả thiết này được gọi là [băm đều đơn giản]{.idx}. Nó là một mô hình của hàm băm chứ không phải một phương pháp: một bảng các giá trị ngẫu nhiên độc lập cho cả $U$ sẽ quá lớn. Một họ phổ quát cho cùng cận về xung đột với một mô tả nhỏ của $h$.

::: theorem thm:dst-chaining (Chi phí kỳ vọng với nối chuỗi)
Giả sử một bảng với nối chuỗi chứa $n$ khóa trong $m$ ô, với $\alpha = n/m$, và $h$ được rút ngẫu nhiên từ một họ phổ quát. Với một khóa $k$ không có trong bảng, chuỗi $T[h(k)]$ có độ dài kỳ vọng nhiều nhất $\alpha$. Với một khóa $k$ có trong bảng, chuỗi của $k$ chứa nhiều nhất $1 + \alpha$ khóa theo kỳ vọng. Vậy mỗi thao tác của @alg:dst-chain-table tốn $O(1 + \alpha)$ bước theo kỳ vọng, với mọi tập khóa.
:::

::: proof
Gọi $k_1, \dots, k_n$ là các khóa trong bảng, và $I_j$ là [[indicator-variable|biến chỉ thị]] của biến cố $h(k_j) = h(k)$. Nếu $k$ không có trong bảng, thì $k_j \ne k$ với mỗi $j$, nên $\mathbb{E}[I_j] \le 1/m$. Độ dài của chuỗi là $\sum_j I_j$, và theo tính tuyến tính của kỳ vọng, trung bình của nó nhiều nhất bằng $n/m = \alpha$. Nếu $k = k_i$, thì $I_i = 1$, và $n - 1$ số hạng còn lại có trung bình nhiều nhất $1/m$, nên trung bình nhiều nhất bằng $1 + (n - 1)/m < 1 + \alpha$. Mỗi thao tác tính $h(k)$ và duyệt một chuỗi.
:::

::: lean thm:dst-chaining
:::

Kỳ vọng lấy trên lựa chọn của $h$, và các khóa được cố định trước khi rút $h$. Không có đầu vào nào là tệ, nhưng mỗi bảng có thể gặp không may. Với giả thiết băm đều đơn giản, các cận của @thm:dst-chaining đúng với cùng chứng minh. Carter và Wegman [@carter1979] đã đưa ra họ sau đây.

::: theorem thm:dst-universal (Một họ phổ quát)
Cho $p$ là một số nguyên tố, $U = \{0, \dots, p - 1\}$, và $2 \le m < p$. Với $a \in \{1, \dots, p - 1\}$ và $b \in \{0, \dots, p - 1\}$, đặt
$$
h_{a,b}(x) = ((ax + b) \bmod p) \bmod m .
$$
Họ gồm $p(p - 1)$ hàm $h_{a,b}$ là phổ quát.
:::

::: proof
Cố định $x \ne y$ trong $U$, và đặt $r = (ax + b) \bmod p$ và $s = (ay + b) \bmod p$. Khi đó $r - s \equiv a(x - y) \pmod p$, và $p$ không chia hết cả $a$ lẫn $x - y$. Vì $p$ là số nguyên tố, nó không chia hết tích của chúng, nên $r \ne s$. Ánh xạ $(a, b) \mapsto (r, s)$ là một song ánh từ $p(p - 1)$ cặp $(a, b)$ tới $p(p - 1)$ cặp $(r, s)$ với $r \ne s$. Ánh xạ ngược của nó là $a = (r - s)(x - y)^{-1} \bmod p$ và $b = (r - ax) \bmod p$, dùng nghịch đảo của $x - y$ theo môđun số nguyên tố $p$. Vậy với $(a, b)$ ngẫu nhiên, cặp $(r, s)$ phân phối đều trên các cặp có $r \ne s$.

Các khóa xung đột đúng khi $r \equiv s \pmod m$. Với một $r$ cố định, số giá trị $s \ne r$ trong $\{0, \dots, p - 1\}$ với $s \equiv r \pmod m$ nhiều nhất là $\lceil p/m \rceil - 1 \le (p + m - 1)/m - 1 = (p - 1)/m$. Mỗi $r$ đi với $p - 1$ giá trị của $s$, tất cả đồng khả năng, nên xác suất xung đột nhiều nhất là $((p - 1)/m)/(p - 1) = 1/m$.
:::

::: lean thm:dst-universal
:::

Kiểu Go `Universal` dùng số nguyên tố $P = 2^{61} - 1$, nên các khóa là các số nguyên nhỏ hơn $2^{61}$. Nó tính tích 128 bit $ax$ bằng `math/bits` và rút gọn nó theo môđun $P$ bằng các phép dịch và vài phép trừ, vì $2^{61} \equiv 1 \pmod P$. Bảng rút một cặp $(a, b)$ mới mỗi lần nó gấp đôi. Phép thử của nó chạy 300000 thao tác ngẫu nhiên đối chiếu với một map của Go, và một phép thử thứ hai kiểm tra cận của @thm:dst-universal bằng cách đếm cả $p(p - 1)$ hàm với $p = 13$ và $m = 4$.

```go file=examples/D12/dict/hash.go region=chain-table
// find returns the slot of k and the place of k in its chain, or -1.
func (t *ChainTable) find(k uint64) (int, int) {
    s := t.h.Hash(k)
    for i, e := range t.slots[s] {
        t.Probes++
        if e.key == k {
            return s, i
        }
    }
    return s, -1
}

// Search returns the value of k, and false if k is not in the table.
func (t *ChainTable) Search(k uint64) (int, bool) {
    s, i := t.find(k)
    if i < 0 {
        return 0, false
    }
    return t.slots[s][i].val, true
}

// Insert sets the value of k to v.
func (t *ChainTable) Insert(k uint64, v int) {
    s, i := t.find(k)
    if i >= 0 {
        t.slots[s][i].val = v
        return
    }
    if t.n+1 > len(t.slots) { // the load factor would pass 1
        t.grow()
        s = t.h.Hash(k)
    }
    t.slots[s] = append(t.slots[s], entry{k, v})
    t.n++
}
```

::: pitfall pit:dst-fixed-hash (Một hàm băm cố định gặp các khóa có quy luật)
Lấy $h(x) = x \bmod m$ với $m = 1024$, một lựa chọn phổ biến vì nó lấy 10 bit thấp của $x$. Địa chỉ bộ nhớ của các khối căn theo 1024 byte là bội của 1024, và tất cả chúng được băm vào ô 0. Khi đó mỗi phép tìm kiếm duyệt cả bảng. Một $m$ nguyên tố giúp chống lại mẫu này nhưng không chống được các mẫu khác. Một $h$ ngẫu nhiên từ một họ phổ quát cho cận của @thm:dst-chaining với mọi tập khóa.
:::

::: check chk:dst-chaining
1. Trong @fig:dst-chaining, khóa 50 đi vào ô nào? Một phép tìm kiếm 50 so sánh bao nhiêu khóa trước khi nó được chèn?
2. Chứng minh của @thm:dst-universal dùng việc $p$ là số nguyên tố ở đâu?
3. Một bảng với nối chuỗi chứa $n = 3000$ khóa trong $m = 1000$ ô, với $h$ từ một họ phổ quát. Chặn số khóa trung bình mà một phép tìm kiếm so sánh, với một khóa không có và với một khóa có trong bảng.
:::

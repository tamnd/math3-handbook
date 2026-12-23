---
title: "Địa chỉ mở"
source: content/D12-algorithms/04-data-structures/07-dst-open-addressing.md
source_hash: "ef3d3eb8"
translator: agent
reviewed_by: ""
---

Nối chuỗi cần một danh sách cho mỗi ô và một con trỏ cho mỗi cặp. Địa chỉ mở lưu các cặp trong chính các ô. Một khóa thấy ô của nó đã đầy thì thử các ô khác theo một thứ tự cố định cho tới khi nó tìm thấy một ô trống.

## Dãy dò

Xung đột đến sớm. Nếu $n$ khóa được băm ngẫu nhiên vào $m$ ô, xác suất không có hai khóa nào xung đột nhiều nhất là $\exp(-n(n-1)/(2m))$, theo bài toán ngày sinh (@prop:birthday). Với $m = 10^6$, xác suất này nhỏ hơn $\frac12$ ngay khi $n \ge 1178$, lúc bảng mới đầy khoảng 0.1 phần trăm. Vậy mọi bảng băm đều phải xử lý xung đột, kể cả một bảng gần như rỗng.

Trong **địa chỉ mở**, mỗi khóa $k$ có một dãy dò $h(k, 0), h(k, 1), \dots, h(k, m - 1)$, là một hoán vị của các ô. Một lần chèn đặt $k$ vào ô trống đầu tiên trong dãy của nó, và một phép tìm kiếm đi theo cùng dãy đó cho tới khi nó tìm thấy $k$ hoặc một ô rỗng. Hai dãy thường dùng là:

- [dò tuyến tính]{.idx}: $h(k, i) = (h(k) + i) \bmod m$;
- [băm kép]{.idx}: $h(k, i) = (h_1(k) + i \, h_2(k)) \bmod m$, trong đó $h_2(k)$ không có ước chung với $m$, ví dụ một $m$ nguyên tố và $1 \le h_2(k) < m$.

Một lần xóa không thể làm rỗng ô của nó. Một phép tìm kiếm về sau cho một khóa có dãy đi qua ô này sẽ dừng ở đó và báo rằng khóa không có. Vậy ô đó nhận một dấu “đã xóa”. Một phép tìm kiếm đi qua một dấu, và một lần chèn có thể dùng lại nó.

::: algorithm alg:dst-linear-probing (Bảng băm với dò tuyến tính)
Đầu vào: một bảng $T[0..m-1]$ có các ô rỗng, đầy hoặc đã xóa, và một hàm băm $h$.

1. Search($k$): với $s = h(k), h(k) + 1, \dots$ theo môđun $m$, nhiều nhất $m$ ô:
2. $\quad$ nếu $T[s]$ rỗng, trả về “không có”; nếu $T[s]$ đầy và chứa khóa $k$, trả về giá trị của nó
3. Insert($k, v$): tìm kiếm $k$; nếu tìm thấy, đặt giá trị của nó bằng $v$ và dừng
4. $\quad$ ngược lại, đặt $(k, v)$ vào ô đầu tiên của phép tìm kiếm đã bị xóa hoặc rỗng
5. Delete($k$): tìm kiếm $k$; nếu tìm thấy, đánh dấu ô của nó là đã xóa
:::

Kiểu Go `ProbeTable` đếm các ô đã dùng, đầy hoặc đã xóa. Khi một lần chèn sẽ làm hơn một nửa số ô được dùng, nó dựng một bảng mới gồm ít nhất $4(n + 1)$ ô, với một hàm băm mới và không có các dấu. Lập luận gấp đôi của @thm:amz-dynamic-array lại áp dụng được, nên các lần dựng lại tốn $O(1)$ bước khấu hao cho mỗi lần chèn.

```go file=examples/D12/dict/probe.go region=linear-probing
// find returns the slot of k, or -1 and the first slot on the probe
// path of k that a new key can take.
func (t *ProbeTable) find(k uint64) (int, int) {
    m := len(t.keys)
    free := -1
    for i, s := 0, t.h.Hash(k); i < m; i, s = i+1, (s+1)%m {
        t.Probes++
        switch t.state[s] {
        case empty:
            if free < 0 {
                free = s
            }
            return -1, free
        case deleted:
            if free < 0 {
                free = s
            }
        case full:
            if t.keys[s] == k {
                return s, free
            }
        }
    }
    return -1, free
}

// Insert sets the value of k to v.
func (t *ProbeTable) Insert(k uint64, v int) {
    s, free := t.find(k)
    if s >= 0 {
        t.vals[s] = v
        return
    }
    if t.state[free] == empty {
        if 2*(t.used+1) > len(t.keys) { // more than half would be used
            t.rebuild()
            _, free = t.find(k)
        }
        t.used++
    }
    t.keys[free], t.vals[free], t.state[free] = k, v, full
    t.n++
}

// Delete removes k and leaves a marker in its slot.
func (t *ProbeTable) Delete(k uint64) bool {
    s, _ := t.find(k)
    if s < 0 {
        return false
    }
    t.state[s] = deleted
    t.n--
    return true
}
```

## Số lần dò kỳ vọng

Phép phân tích dùng một mô hình, như nối chuỗi đã có băm đều đơn giản. Với [băm đều]{.idx}, dãy dò của mỗi khóa là một hoán vị ngẫu nhiên đều của các ô, độc lập với các dãy của các khóa khác. Trong các mô phỏng của @fig:dst-probes, băm kép theo mô hình này, còn dò tuyến tính thì không.

::: theorem thm:dst-open-addressing (Số lần dò kỳ vọng với địa chỉ mở) {lean="none: phát biểu dùng giả thiết băm đều trên các dãy dò, mà thư viện này chưa phát biểu"}
Với băm đều, giả sử một bảng gồm $m$ ô chứa $n$ khóa, với $\alpha = n/m < 1$ và không có dấu nào. Một phép tìm kiếm một khóa không có trong bảng làm nhiều nhất $1/(1 - \alpha)$ lần dò theo kỳ vọng, và lần chèn một khóa mới cũng vậy.
:::

::: proof
Gọi $X$ là số lần dò. Phép tìm kiếm làm lần dò thứ $i$ đúng khi $i - 1$ lần dò đầu tiên của nó đều trúng các ô đầy. Lần dò đầu tiên phân phối đều trên $m$ ô và trúng một ô đầy với xác suất $n/m$. Khi đã biết điều đó, lần dò thứ hai phân phối đều trên $m - 1$ ô kia, trong đó $n - 1$ ô đầy, và cứ thế. Vậy
$$
\Pr[X \ge i] = \frac{n}{m} \cdot \frac{n-1}{m-1} \cdots \frac{n-i+2}{m-i+2} \le \alpha^{i-1} ,
$$
vì $(n - j)/(m - j) \le n/m$ với $0 \le j < n$. Khi đó $\mathbb{E}[X] = \sum_{i \ge 1} \Pr[X \ge i] \le \sum_{i \ge 1} \alpha^{i-1} = 1/(1 - \alpha)$. Một lần chèn một khóa mới làm các lần dò của một phép tìm kiếm không thành công.
:::

Tại $\alpha = \frac12$, cận là 2 lần dò, và tại $\alpha = 0.9$ nó là 10. Một phép tìm kiếm một khóa có trong bảng lặp lại các lần dò của lần chèn nó, lần chèn đã diễn ra ở một mức tải thấp hơn. Knuth chứng tỏ rằng nó làm khoảng $\frac1\alpha \ln \frac{1}{1 - \alpha}$ lần dò theo kỳ vọng [@knuth1998, Section 6.4]. Dò tuyến tính tạo thành các cụm: một đoạn các ô đầy dài thêm một mỗi khi một khóa được băm vào nó hoặc vào ô ngay sau nó, và các đoạn dài hơn bắt được nhiều khóa hơn. Phép phân tích của Knuth cho khoảng $\frac12 (1 + 1/(1 - \alpha)^2)$ lần dò với một phép tìm kiếm không thành công và $\frac12 (1 + 1/(1 - \alpha))$ với một phép tìm kiếm thành công [@knuth1998, Section 6.4]. @fig:dst-probes so sánh ba phương pháp. Dò tuyến tính vẫn thường dùng ở các mức tải một nửa hoặc ít hơn, vì các lần dò của nó đọc các ô nằm cạnh nhau trong bộ nhớ, và những lần đọc như vậy nhanh.

::: figure fig:dst-probes {fig=d12-dst-probes width=0.85}
Số lần dò kỳ vọng của một phép tìm kiếm không thành công theo hệ số tải $\alpha$. Đường nét đứt $1 + \alpha$ là nối chuỗi, đếm ô và các khóa trong chuỗi của nó. Đường cong mảnh $1/(1 - \alpha)$ là băm đều, và đường cong đậm $\frac12 (1 + 1/(1 - \alpha)^2)$ là dò tuyến tính. Các điểm là các mô phỏng trong một bảng gồm 4093 ô với các giá trị băm ngẫu nhiên, cho dò tuyến tính và cho băm kép.
:::

@thm:dst-open-addressing giả thiết băm đều, một giả thiết mạnh hơn một họ phổ quát. Bảng Go dùng họ của @thm:dst-universal, và phép thử của nó kiểm tra rằng các thao tác đúng khi đối chiếu với một map của Go, chứ không kiểm tra số lần dò.

::: pitfall pit:dst-markers (Các dấu lấp đầy bảng)
Các ô đã xóa không rỗng. Sau nhiều lần chèn và xóa, một bảng có thể chứa ít khóa nhưng không có ô rỗng nào, và khi đó mỗi phép tìm kiếm không thành công dò cả $m$ ô. Mức tải quan trọng với số lần dò là tỉ lệ các ô đã dùng, đầy hoặc đã xóa, chứ không phải $n/m$. Một bảng có dấu phải đếm chúng và tự dựng lại khi chúng dồn lại, như `ProbeTable` làm.
:::

::: check chk:dst-open-addressing
1. Chèn 5, 16, 27, 6 vào một bảng gồm $m = 11$ ô với $h(k) = k \bmod 11$ và dò tuyến tính. Mỗi khóa đi vào đâu, và mỗi lần chèn làm bao nhiêu lần dò?
2. Xóa 16 khỏi bảng này và tìm kiếm 27. Tại sao phép tìm kiếm thất bại nếu ô của 16 được làm rỗng?
3. Với băm đều, một bảng có thể đầy tới mức nào nếu một phép tìm kiếm không thành công phải làm nhiều nhất 4 lần dò theo kỳ vọng?
:::

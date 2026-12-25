---
title: "Tính toán với các hệ tập"
source: content/D7-extremal-combinatorics/06-set-systems/09-sset-computing.md
source_hash: "33b99858"
translator: agent
reviewed_by: ""
---

Một tập con của $[n]$ với $n \le 63$ nằm vừa trong một từ máy: bit thứ $x - 1$ bằng 1 nếu $x$ thuộc tập đó. Khi đó phép giao, phép hợp và phép hiệu là những phép toán đơn lẻ, và thứ tự colex là thứ tự của các số. Mã của mục này nằm trong gói `setsystems`.

## Tập kế tiếp

Làm sao liệt kê mọi tập $k$ phần tử theo thứ tự colex mà không phải kiểm tra cả $2^n$ từ? Đứng sau một tập là tập thay đổi ít nhất có thể ở các phần tử lớn.

::: algorithm alg:sset-colex (Tập kế tiếp theo thứ tự colex)
*Đầu vào:* một tập hữu hạn khác rỗng $A$ gồm các số nguyên dương.

1. Gọi $x$ là phần tử nhỏ nhất của $A$, và gọi $y \ge x$ là số lớn nhất sao cho $x, x + 1, \dots, y$ đều thuộc $A$.
2. Bỏ $x, \dots, y$ khỏi $A$, và thêm $y + 1$.
3. Thêm $y - x$ số nguyên dương nhỏ nhất.

*Đầu ra:* tập đứng ngay sau $A$ trong số các tập có $\lvert A \rvert$ phần tử.
:::

*Vì sao thuật toán đúng.* Gọi $B$ là đầu ra. Nó có cùng kích thước với $A$, và $A < B$, vì phần tử lớn nhất mà tại đó hai tập này khác nhau là $y + 1 \in B$. Giả sử $A < C < B$ với một tập $C$ có kích thước này. Ở các phần tử lớn hơn $y + 1$, hai tập $A$ và $B$ trùng nhau, nên $C$ cũng có đúng các phần tử đó. Nếu $y + 1 \notin C$, thì $C$ phải lấy các phần tử còn lại từ $[y]$. Nhưng ở đó $A$ đã có $y - x + 1$ số lớn nhất của $[y]$, nên $C \le A$. Nếu $y + 1 \in C$, thì $C$ có $y - x$ phần tử trong $[y]$. Tập $B$ có các phần tử nhỏ nhất, nên $B \le C$. Cả hai điều đều không thể xảy ra.

Trên các từ, ba bước này chỉ là một vài phép toán. Khi cộng bit thấp nhất `low` vào từ, một số nhớ chạy qua khối $x, \dots, y$, và đây là bước 2. Các bit thay đổi `s ^ up` là $y - x + 2$ vị trí từ $x$ đến $y + 1$. Một phép dịch bit đi hai vị trí và một phép chia cho `low` để lại $y - x$ bit 1 ở phía thấp nhất, và đây là bước 3.

```go file=examples/D7/setsystems/setsystems.go region=next
low := s & -s               // the smallest member x
up := s + low               // the block x, ..., y goes away, and y+1 comes in
rest := (s ^ up) >> 2 / low // as many ones as the block has, less one, at the bottom
next := up | rest
```

::: example ex:sset-next (Ba bước)
Để tìm tập đứng sau $345$, ta xét khối $3, 4, 5$, nên $x = 3$ và $y = 5$. Ta bỏ khối này, thêm 6 và thêm hai số $1, 2$. Kết quả là $126$. Khối tiếp theo là $1, 2$: ta được $3$ và một số nhỏ, tức là $136$. Với $136$, khối chỉ gồm $1$, và tập kế tiếp là $236$.
:::

Vị trí của một tập là tổng trong @eq:sset-place. Hàm này đếm các vị trí từ 0, nên giá trị của nó là số các tập đứng trước.

```go file=examples/D7/setsystems/setsystems.go region=place
place := 0
for i, b := range s.Elems() {
    place += Binom(b-1, i+1)
}
```

## Bóng, phép dịch và xích

Để tính bóng, chương trình lần lượt bỏ từng phần tử của mỗi thành viên. Sau đó nó sắp xếp danh sách và bỏ các tập bị lặp. Với $m$ tập có kích thước $k$, việc này cần $O(km)$ bước và một lần sắp xếp $km$ từ.

```go file=examples/D7/setsystems/setsystems.go region=shadow
var out []Set
for _, s := range family {
    for t := s; t != 0; t &= t - 1 {
        out = append(out, s&^(t&-t))
    }
}
slices.Sort(out)
out = slices.Compact(out)
```

Phép dịch $S_{ij}$ cần một bảng `in` gồm các thành viên. Quy tắc cho một thành viên `s` là một dòng của @def:sset-shift.

```go file=examples/D7/setsystems/setsystems.go region=shift
if t := s&^Of(j) | Of(i); s&Of(j) != 0 && s&Of(i) == 0 && !in[t] {
    s = t
}
```

::: pitfall pit:sset-shift-code (Kiểm tra với họ cũ)
Bảng `in` chứa họ trước khi dịch. Bạn cũng có thể thay đổi nó trong vòng lặp qua các thành viên. Với một phép dịch, điều này không tạo ra khác biệt, vì hai thành viên không bao giờ chuyển đến cùng một tập. Nhưng với một vòng lặp qua nhiều cặp $(i, j)$, phải lập lại bảng sau mỗi phép dịch. Nếu dùng một bảng cũ, hai thành viên có thể trở nên bằng nhau, và họ này mất một tập.
:::

Phép quy nạp của @thm:sset-symmetric-chains là một vòng lặp qua các phần tử. Với $n = 12$, nó tạo ra 924 xích của 4096 tập con.

## Tất cả các họ giao nhau

Với $n$ nhỏ, máy tính có thể tìm ra mọi họ giao nhau tối đại gồm các tập $k$ phần tử. Ở đây *tối đại* có nghĩa là không thể thêm một tập $k$ phần tử nào khác. Ta nối hai tập $k$ phần tử nếu chúng có giao khác rỗng. Khi đó ta cần mọi đồ thị con đầy đủ tối đại của đồ thị này. Hàm `MaximalIntersecting` dùng thuật toán Bron-Kerbosch cho việc này. Nó mở rộng dần một danh sách các tập đã chọn. Nó lưu các tập còn có thể thêm vào và các tập đã được thử. Bảng dưới đây cho biết, với mỗi $n$ và $k$, kích thước lớn nhất của một họ giao nhau gồm các tập $k$ phần tử trong $[n]$.

| $n$ | $k$ | kích thước lớn nhất | số họ có kích thước này | số hình sao trong đó |
|---|---|---|---|---|
| 4 | 2 | 3 | 8 | 4 |
| 5 | 2 | 4 | 5 | 5 |
| 6 | 2 | 5 | 6 | 6 |
| 6 | 3 | 10 | 1024 | 6 |
| 7 | 3 | 15 | 7 | 7 |

Các hàng với $n > 2k$ phù hợp với trường hợp đẳng thức trong @thm:sset-ekr. Với $n = 7$ và $k = 3$, chương trình còn liệt kê các họ tối đại không có phần tử chung. Các họ lớn nhất trong số này có 13 thành viên, như @thm:sset-hilton-milner nói, và có 175 họ như vậy. Trong đó 140 họ có dạng $\mathcal{M}$, và 35 họ có dạng thứ hai trong @ex:sset-hm-numbers. Các họ tối đại nhỏ nhất có 7 thành viên. Có 30 họ như vậy, và mỗi họ gồm các đường thẳng của một mặt phẳng Fano.

::: check chk:sset-computing
1. Áp dụng @alg:sset-colex cho tập $\{1, 2, 5, 6\}$.
2. Vì sao chương trình không cần cận $n$ nào để liệt kê $m$ tập đầu tiên, nhưng một từ 64 bit lại đặt ra một giới hạn?
3. Vì sao có $7 \cdot \binom{6}{3} = 140$ họ có dạng $\mathcal{M}$ với $n = 7$ và $k = 3$?
:::

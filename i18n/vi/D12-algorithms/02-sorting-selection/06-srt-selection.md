---
title: "Bài toán chọn"
source: content/D12-algorithms/02-sorting-selection/06-srt-selection.md
source_hash: "dec5b06c"
translator: agent
reviewed_by: ""
---

Để tìm trung vị của $n$ khóa, ta có thể sắp xếp chúng và lấy khóa ở giữa, trong $O(n \log n)$ bước. Bài toán chọn đòi hỏi ít hơn một danh sách đã sắp xếp, và nó tốn ít hơn. Nó cần trung bình $O(n)$ bước với một phần tử chốt ngẫu nhiên, và $O(n)$ bước trong trường hợp xấu nhất với một phần tử chốt được chọn cẩn thận.

::: definition def:srt-order-statistic (Thống kê thứ tự)
Cho $a_1, \dots, a_n$ là các khóa và cho $b_1 \le b_2 \le \dots \le b_n$ là cùng các khóa đó theo thứ tự đã sắp xếp. Với $1 \le k \le n$, khóa $b_k$ là **thống kê thứ tự** hạng $k$, hay khóa nhỏ thứ $k$. Giá trị nhỏ nhất có hạng 1, giá trị lớn nhất có hạng $n$, và trung vị dưới có hạng $\lceil n/2 \rceil$. Bài toán chọn yêu cầu tìm $b_k$, khi cho các khóa và $k$.
:::

::: lean def:srt-order-statistic
:::

## Giá trị nhỏ nhất và giá trị lớn nhất

Một lần duyệt giữ khóa nhỏ nhất cho tới lúc đó tìm được giá trị nhỏ nhất với $n - 1$ phép so sánh. Không phương pháp so sánh nào làm tốt hơn được. Mỗi khóa trừ giá trị nhỏ nhất phải thua một phép so sánh, vì nếu không, phương pháp không phân biệt được nó với giá trị nhỏ nhất, và mỗi phép so sánh chỉ có một bên thua. Để tìm cả giá trị nhỏ nhất và giá trị lớn nhất, hai lần duyệt thực hiện $2n - 3$ phép so sánh. Lấy các khóa theo từng cặp thì tốt hơn: so sánh hai khóa của một cặp, rồi so sánh khóa nhỏ hơn với giá trị nhỏ nhất cho tới lúc đó và khóa lớn hơn với giá trị lớn nhất cho tới lúc đó.

```go file=examples/D12/sorting/sorting.go region=min-max
func MinMax(a []int) (lo, hi, c int) {
    n, i := len(a), 0
    if n%2 == 1 {
        lo, hi, i = a[0], a[0], 1
    } else {
        c++
        lo, hi, i = min(a[0], a[1]), max(a[0], a[1]), 2
    }
    for ; i+1 < n; i += 2 {
        x, y := a[i], a[i+1]
        c += 3
        if x > y {
            x, y = y, x
        }
        lo, hi = min(lo, x), max(hi, y)
    }
    return lo, hi, c
}
```

::: proposition prop:srt-min-max (Giá trị nhỏ nhất và giá trị lớn nhất) {lean="none: cận dưới là một lập luận đối thủ trên các phép so sánh của một thuật toán, mà thư viện này chưa có mô hình cho các thuật toán như vậy"}
Có thể tìm cùng lúc giá trị nhỏ nhất và giá trị lớn nhất của $n \ge 2$ khóa với $\lceil 3n/2 \rceil - 2$ phép so sánh, và không phương pháp so sánh nào làm được việc đó với ít phép so sánh hơn trong trường hợp xấu nhất.
:::

::: proof
Phương pháp theo cặp ở trên thực hiện đúng số phép so sánh này, và đó là @exr:srt-min-max. Với cận dưới, gán cho mỗi khóa một trạng thái. Trạng thái là N nếu khóa chưa được so sánh lần nào, W nếu nó đã thắng mọi phép so sánh của nó, L nếu nó đã thua mọi phép so sánh của nó, và WL nếu nó đã thắng và đã thua. Lúc kết thúc, mọi khóa trừ giá trị lớn nhất đã thua và mọi khóa trừ giá trị nhỏ nhất đã thắng. Vậy mọi khóa trừ hai khóa đều ở trạng thái WL.

Tính 2 đơn vị cho một khóa ở trạng thái N, 1 đơn vị cho W hoặc L và 0 đơn vị cho WL. Tổng bắt đầu bằng $2n$ và kết thúc nhiều nhất bằng 2, nên các phép so sánh phải xóa ít nhất $2n - 2$ đơn vị. Một đối thủ trả lời sao cho mỗi phép so sánh xóa nhiều nhất một đơn vị, trừ khi cả hai khóa ở trạng thái N. Một khóa chưa bao giờ thua có thể nhận một giá trị lớn hơn mọi khóa khác, và các câu trả lời trước vẫn đúng. Tương tự, một khóa chưa bao giờ thắng có thể nhận một giá trị nhỏ hơn. Vậy khi một khóa chưa bao giờ thua và khóa kia chưa bao giờ thắng, đối thủ nói rằng khóa thứ nhất thắng. Khi đó một khóa ở trạng thái N chuyển sang W hoặc L, một khóa ở W vẫn ở W và một khóa ở L vẫn ở L. Trong các trường hợp còn lại, cả hai khóa ở trạng thái W, hoặc cả hai ở L, hoặc một trong hai ở WL. Khi đó đối thủ trước hết chuyển giá trị của một khóa ở trạng thái N, W hoặc L, nếu có, lên trên hoặc xuống dưới mọi giá trị khác như được phép, và trả lời theo các giá trị. Một phép so sánh như vậy xóa nhiều nhất một đơn vị. Mỗi phép so sánh hai khóa ở trạng thái N xóa 2 đơn vị, và có nhiều nhất $\lfloor n/2 \rfloor$ phép như vậy, vì mỗi phép dùng hết hai khóa ở trạng thái N. Vậy số phép so sánh ít nhất là
$$
\lfloor n/2 \rfloor + (2n - 2 - 2 \lfloor n/2 \rfloor) = 2n - 2 - \lfloor n/2 \rfloor = \lceil 3n/2 \rceil - 2 .
$$
:::

Chứng minh này là của Pohl [@pohl1972]. Nó là một lập luận đối thủ giống @prop:srt-merge-lower-bound, và nó đếm các đơn vị thông tin mà mỗi câu trả lời có thể cho.

## Chọn ngẫu nhiên hóa

Sắp xếp nhanh phân hoạch quanh một phần tử chốt và sắp xếp cả hai phần. Để chọn, chỉ cần đi vào phần chứa hạng $k$. Phương pháp này là thuật toán Find của Hoare [@hoare1961], và nó cũng được gọi là quickselect.

::: algorithm alg:srt-randomized-select (Chọn ngẫu nhiên hóa)
1. cho $a_{lo}, \dots, a_{hi}$ và một hạng $k$ với $1 \le k \le hi - lo + 1$
2. chừng nào $lo < hi$
3. | chọn $r$ ngẫu nhiên đều trong $\{lo, \dots, hi\}$; đổi chỗ $a_r$ và $a_{hi}$
4. | phân hoạch bằng @alg:srt-partition; gọi $q$ là vị trí của phần tử chốt và $m = q - lo + 1$
5. | nếu $k = m$, trả về $a_q$
6. | nếu $k < m$, đặt $hi = q - 1$; ngược lại đặt $lo = q + 1$ và $k = k - m$
7. trả về $a_{lo}$
:::

Vòng lặp giữ bất biến rằng khóa cần tìm là khóa hạng $k$ trong $a_{lo}, \dots, a_{hi}$. Theo @lem:srt-partition, $m - 1$ khóa bên trái phần tử chốt không lớn hơn phần tử chốt, và các khóa bên phải nó lớn hơn. Vậy dòng 5 hoặc dòng 6 giữ bất biến, và $hi - lo$ giảm, nên đó là một biến thiên (@def:amz-variant).

```go file=examples/D12/sorting/sorting.go region=randomized-select
func RandomizedSelect(a []int, k int, rnd *rand.Rand) (int, int) {
    lo, hi, c := 0, len(a)-1, 0
    for {
        if lo == hi {
            return a[lo], c
        }
        r := lo + rnd.Intn(hi-lo+1)
        a[r], a[hi] = a[hi], a[r]
        q, d := Partition(a, lo, hi)
        c += d
        switch rank := q - lo + 1; {
        case k == rank:
            return a[q], c
        case k < rank:
            hi = q - 1
        default:
            lo, k = q+1, k-rank
        }
    }
}
```

::: theorem thm:srt-randomized-select (Chọn ngẫu nhiên hóa là tuyến tính khi lấy trung bình) {lean="none: chứng minh cần một cận cho chi phí kỳ vọng của một phép đệ quy với chốt ngẫu nhiên, và chứng minh này dài"}
Với mọi đầu vào gồm $n$ khóa và mọi hạng $k$, @alg:srt-randomized-select thực hiện ít hơn $8n$ phép so sánh theo kỳ vọng.
:::

::: proof
Nói rằng thuật toán ở giai đoạn $j$ khi phần hiện thời có $m$ khóa với $n (3/4)^{j+1} < m \le n (3/4)^j$. Một phép phân hoạch $m$ khóa thực hiện $m - 1 < n (3/4)^j$ phép so sánh trong giai đoạn $j$. Gọi một phần tử chốt là tốt nếu cả hai phần có nhiều nhất $3m/4$ khóa. Một phần tử chốt hạng $r$ là tốt khi $m/4 \le r \le 3m/4 + 1$, và có ít nhất $m/2$ hạng trong khoảng này. Vậy mỗi phần tử chốt là tốt với xác suất ít nhất $1/2$, bất kể điều gì đã xảy ra trước đó. Sau một phần tử chốt tốt, phần có nhiều nhất $3m/4$ khóa, và giai đoạn kết thúc. Vậy số phép phân hoạch trong giai đoạn $j$ không vượt quá một số phép thử có phân phối hình học với xác suất thành công $1/2$, và kỳ vọng của nó nhiều nhất là 2. Theo tính tuyến tính của kỳ vọng, số phép so sánh kỳ vọng nhỏ hơn
$$
\sum_{j \ge 0} 2 \cdot n \left(\tfrac34\right)^j = 8n .
$$
:::

Một phép đếm cẩn thận hơn, ở @exr:srt-quickselect-4n, cho nhiều nhất $4n$ theo kỳ vọng. Trường hợp xấu nhất vẫn là $n(n-1)/2$, như với sắp xếp nhanh, nếu mọi phần tử chốt là khóa lớn nhất của phần của nó.

## Chọn trong thời gian tuyến tính trong trường hợp xấu nhất

Blum, Floyd, Pratt, Rivest và Tarjan tìm ra một phần tử chốt luôn đủ tốt [@blum1973]. Phương pháp của họ lấy **trung vị của các trung vị** của các nhóm năm phần tử.

::: algorithm alg:srt-select (Chọn bằng trung vị của các trung vị)
1. cho $n$ khóa và một hạng $k$; nếu $n \le 5$, sắp xếp chúng bằng sắp xếp chèn và trả về khóa hạng $k$
2. chia các khóa thành $\lceil n/5 \rceil$ nhóm năm phần tử, nhóm cuối có ít khóa hơn nếu 5 không chia hết $n$
3. sắp xếp mỗi nhóm bằng sắp xếp chèn và lấy trung vị của nhóm
4. tìm trung vị $x$ của $\lceil n/5 \rceil$ trung vị này bằng chính thuật toán này, gọi trên các trung vị
5. chia các khóa thành các khóa nhỏ hơn $x$, các khóa bằng $x$ và các khóa lớn hơn $x$, với $\ell$, $e$ và $g$ khóa
6. nếu $k \le \ell$, chọn khóa hạng $k$ trong các khóa nhỏ hơn bằng chính thuật toán này
7. ngược lại, nếu $k \le \ell + e$, trả về $x$
8. ngược lại, chọn khóa hạng $k - \ell - e$ trong các khóa lớn hơn bằng chính thuật toán này
:::

Dòng 5 so sánh mỗi khóa với $x$, và việc chia thành ba phần giữ cho phương pháp đúng khi các khóa lặp lại. Mã Go đếm một phép kiểm tra ba hướng như vậy là một phép so sánh.

```go file=examples/D12/sorting/sorting.go region=select
func Select(a []int, k int) (int, int) {
    n := len(a)
    if n <= 5 {
        b := append([]int(nil), a...)
        c := insertion(b)
        return b[k-1], c
    }
    var meds []int
    c := 0
    for i := 0; i < n; i += 5 {
        g := append([]int(nil), a[i:min(i+5, n)]...)
        c += insertion(g)
        meds = append(meds, g[(len(g)-1)/2])
    }
    x, d := Select(meds, (len(meds)+1)/2)
    c += d
    var less, more []int
    eq := 0
    for _, y := range a {
        c++
        switch {
        case y < x:
            less = append(less, y)
        case y > x:
            more = append(more, y)
        default:
            eq++
        }
    }
    switch {
    case k <= len(less):
        v, d := Select(less, k)
        return v, c + d
    case k <= len(less)+eq:
        return x, c
    default:
        v, d := Select(more, k-len(less)-eq)
        return v, c + d
    }
}
```

Trong @fig:srt-median-of-medians, các nhóm đứng thành cột, mỗi cột được sắp xếp với khóa nhỏ nhất ở dưới cùng. Các cột được xếp theo thứ tự các trung vị của chúng. Mọi khóa ở dưới và bên trái $x$ đều không lớn hơn $x$, và mọi khóa ở trên và bên phải $x$ đều không nhỏ hơn $x$. Hai khối này là điều làm cho phần tử chốt tốt.

::: figure fig:srt-median-of-medians {fig=d12-srt-median-of-medians width=0.8}
Bốn mươi lăm khóa trong chín nhóm năm khóa. Mỗi cột là một nhóm đã sắp xếp, và các cột theo thứ tự các trung vị của chúng, tạo thành hàng giữa. Trung vị của các trung vị $x$ nằm ở chính giữa. Các khóa của khối dưới bên trái không lớn hơn $x$, và các khóa của khối trên bên phải không nhỏ hơn $x$.
:::

::: theorem thm:srt-linear-select (Chọn trong thời gian tuyến tính) {lean="none: thư viện này chưa phát biểu thuật toán trung vị của các trung vị như một chương trình có đếm số phép so sánh"}
@alg:srt-select trả về khóa hạng $k$, và nó thực hiện $O(n)$ phép so sánh trong trường hợp xấu nhất.
:::

::: proof
Phương pháp là đúng, vì các khóa có hạng nhiều nhất $\ell$ nhỏ hơn $x$, các khóa có hạng từ $\ell + 1$ đến $\ell + e$ bằng $x$, và các khóa còn lại lớn hơn.

Đặt $m = \lceil n/5 \rceil$. Có ít nhất $\lceil m/2 \rceil$ trung vị không lớn hơn $x$. Bỏ ra nhóm của $x$ và nhóm cuối nếu nhóm đó thiếu. Mỗi nhóm khác có trung vị không lớn hơn $x$ có ba khóa không lớn hơn $x$: trung vị và hai khóa dưới nó. Vậy có ít nhất $3(\lceil m/2 \rceil - 2) \ge 3n/10 - 6$ khóa không lớn hơn $x$, và $g \le 7n/10 + 6$. Tương tự, $\ell \le 7n/10 + 6$.

Gọi $T(n)$ là số phép so sánh lớn nhất trên mọi đầu vào có nhiều nhất $n$ khóa. Các dòng 3 và 5 thực hiện nhiều nhất $an$ phép so sánh với một hằng số $a$, vì một nhóm năm khóa cần nhiều nhất 10 phép so sánh. Vậy
$$
T(n) \le T(\lceil n/5 \rceil) + T(\lfloor 7n/10 \rfloor + 6) + an .
$$
Ta chứng minh $T(n) \le cn$ với $c = \max(20a, \max_{n < 140} T(n)/n)$ bằng quy nạp theo $n$. Với $n < 140$, điều này đúng do cách chọn $c$. Với $n \ge 140$, cả $\lceil n/5 \rceil$ và $\lfloor 7n/10 \rfloor + 6$ đều nhỏ hơn $n$, nên theo quy nạp
$$
T(n) \le c\left(\frac n5 + 1\right) + c\left(\frac{7n}{10} + 6\right) + an = cn - \left(c\left(\frac{n}{10} - 7\right) - an\right).
$$
Với $n \ge 140$ ta có $n/10 - 7 \ge n/20$, nên biểu thức trong ngoặc cuối ít nhất là $(c/20 - a)n \ge 0$. Vậy $T(n) \le cn$.
:::

Hai phần của hệ thức truy hồi có kích thước $n/5$ và $7n/10$, và $1/5 + 7/10 < 1$. Đó là lý do tổng là tuyến tính. Chương 3 giải các hệ thức truy hồi như vậy một cách tổng quát bằng phương pháp của Akra và Bazzi. Các nhóm ba phần tử không qua được phép thử này và các nhóm bảy phần tử thì qua được, và đó là @exr:srt-groups. Hằng số của chứng minh là lớn. Với nhiều công sức hơn, Blum và các đồng tác giả chỉ ra rằng nhiều nhất $5.4305n$ phép so sánh là đủ [@blum1973]. Trong thực tế, chọn ngẫu nhiên hóa thường nhanh hơn.

::: check chk:srt-selection
1. Tìm giá trị nhỏ nhất và giá trị lớn nhất của $3, 8, 1, 9, 4, 7$ bằng phương pháp theo cặp. Nó thực hiện bao nhiêu phép so sánh?
2. Chạy @alg:srt-randomized-select với $k = 2$ trên $5, 1, 4, 2, 3$, với các phần tử chốt là 3 rồi 2.
3. Với các nhóm năm phần tử và $n = 25$, có bao nhiêu khóa chắc chắn không lớn hơn trung vị của các trung vị?
:::

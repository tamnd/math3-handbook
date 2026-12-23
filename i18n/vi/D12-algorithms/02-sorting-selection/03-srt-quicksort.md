---
title: "Sắp xếp nhanh"
source: content/D12-algorithms/02-sorting-selection/03-srt-quicksort.md
source_hash: "d24860a6"
translator: agent
reviewed_by: ""
---

Sắp xếp trộn chia mảng ở giữa mà không nhìn vào các khóa, sắp xếp hai nửa, và làm công việc chính trong phép trộn. Sắp xếp nhanh làm công việc trước. Nó chọn một khóa $x$, gọi là [phần tử chốt]{.idx}, và chuyển các khóa không lớn hơn $x$ sang phần bên trái của mảng và các khóa lớn hơn sang phần bên phải. Sau đó nó sắp xếp hai phần, và không cần phép trộn. Hoare công bố phương pháp này năm 1961 và phân tích nó trong một bài báo dài hơn năm 1962 [@hoare1962].

## Phân hoạch

::: algorithm alg:srt-partition (Phân hoạch quanh khóa cuối)
1. cho $lo \le hi$, đặt $x = a_{hi}$ và $i = lo - 1$
2. với $j = lo$ tới $hi - 1$
3. | nếu $a_j \le x$
4. | | đặt $i = i + 1$, và đổi chỗ $a_i$ và $a_j$
5. đổi chỗ $a_{i+1}$ và $a_{hi}$, và trả về $q = i + 1$
:::

::: lemma lem:srt-partition (Phân hoạch) {lean="none: thư viện này chưa phát biểu bước phân hoạch như một chương trình trên mảng có đếm số phép so sánh"}
@alg:srt-partition hoán vị $a_{lo}, \dots, a_{hi}$ với đúng $hi - lo$ phép so sánh, và nó trả về một vị trí $q$ với
$$
a_k \le a_q \text{ for } lo \le k < q, \qquad a_q = x, \qquad a_k > a_q \text{ for } q < k \le hi .
$$
:::

::: proof
Thuật toán chỉ thay đổi mảng bằng các phép đổi chỗ, nên nó hoán vị mảng. Dòng 3 chạy một lần cho mỗi $j$, nên có $hi - lo$ phép so sánh. Bất biến lúc bắt đầu lượt với $j$ là: các khóa $a_{lo}, \dots, a_i$ không lớn hơn $x$, các khóa $a_{i+1}, \dots, a_{j-1}$ lớn hơn $x$, và $a_{hi} = x$. Nó đúng lúc bắt đầu, khi cả hai khoảng đều rỗng. Nếu $a_j > x$, khoảng thứ hai được thêm $a_j$. Nếu $a_j \le x$, dòng 4 đổi chỗ $a_j$ với $a_{i+1}$, khóa đầu tiên của khoảng thứ hai, hoặc với chính nó nếu khoảng đó rỗng. Vậy khoảng thứ nhất được thêm một khóa không lớn hơn $x$, và khoảng thứ hai dịch sang phải một vị trí. Lúc kết thúc $j = hi$, và dòng 5 đặt $x$ giữa hai khoảng. Khóa lớn ở vị trí $i + 1$, nếu có, chuyển xuống cuối.
:::

@fig:srt-partition cho thấy bốn vùng trong một lần chạy. Các khóa $a_j, \dots, a_{hi-1}$ chưa được xem tới.

::: figure fig:srt-partition {fig=d12-srt-partition width=0.75}
Phân hoạch $3, 9, 6, 1, 8, 2, 7, 5$ quanh $x = 5$. Phía trên là mảng trước lượt $j = 5$: các khóa tới $i$ không lớn hơn $x$, các khóa từ $i + 1$ đến $j - 1$ lớn hơn, và phần còn lại chưa biết. Phía dưới là kết quả: phần tử chốt nằm ở vị trí cuối cùng của nó, $q = 3$.
:::

```go file=examples/D12/sorting/sorting.go region=partition
func Partition(a []int, lo, hi int) (int, int) {
    x, i := a[hi], lo-1
    for j := lo; j < hi; j++ {
        // a[lo..i] <= x < a[i+1..j-1]
        if a[j] <= x {
            i++
            a[i], a[j] = a[j], a[i]
        }
    }
    a[i+1], a[hi] = a[hi], a[i+1]
    return i + 1, hi - lo
}
```

## Sắp xếp nhanh và trường hợp xấu nhất của nó

::: algorithm alg:srt-quicksort (Sắp xếp nhanh ngẫu nhiên hóa)
1. để sắp xếp $a_{lo}, \dots, a_{hi}$: nếu $lo \ge hi$, trả về
2. chọn $k$ ngẫu nhiên đều từ $lo, \dots, hi$, và đổi chỗ $a_k$ và $a_{hi}$
3. gọi $q$ là kết quả của @alg:srt-partition trên $a_{lo}, \dots, a_{hi}$
4. sắp xếp $a_{lo}, \dots, a_{q-1}$ và $a_{q+1}, \dots, a_{hi}$ bằng cùng phương pháp
:::

```go file=examples/D12/sorting/sorting.go region=quicksort
func Quicksort(a []int, rnd *rand.Rand) int {
    return quicksort(a, 0, len(a)-1, rnd)
}

func quicksort(a []int, lo, hi int, rnd *rand.Rand) int {
    if lo >= hi {
        return 0
    }
    k := lo + rnd.Intn(hi-lo+1)
    a[k], a[hi] = a[hi], a[k]
    q, c := Partition(a, lo, hi)
    return c + quicksort(a, lo, q-1, rnd) + quicksort(a, q+1, hi, rnd)
}
```

Phương pháp đúng theo quy nạp mạnh trên độ dài. Một phần có độ dài 0 hoặc 1 đã được sắp xếp. Ngược lại, theo @lem:srt-partition, mọi khóa bên trái $q$ không lớn hơn $a_q$ và mọi khóa bên phải $q$ lớn hơn. Hai phần ngắn hơn, nên theo quy nạp, dòng 4 sắp xếp chúng, và khi đó cả khoảng đã được sắp xếp. Thuật toán không dùng mảng thứ hai, chỉ dùng một ngăn xếp cho các lời gọi đệ quy. Nếu nó sắp xếp phần ngắn hơn trước bằng đệ quy và phần dài hơn bằng một vòng lặp, ngăn xếp giữ nhiều nhất $\log_2 n$ lời gọi. Vậy **sắp xếp nhanh** là tại chỗ.

Mỗi phép so sánh là giữa phần tử chốt và một khóa khác của cùng lời gọi, và sau lời gọi, phần tử chốt không nằm trong lời gọi nào về sau. Vậy mỗi cặp khóa được so sánh nhiều nhất một lần, và sắp xếp nhanh thực hiện nhiều nhất $\binom{n}{2} = n(n-1)/2$ phép so sánh. Cận này đạt được khi mỗi phần tử chốt là khóa lớn nhất hoặc nhỏ nhất của lời gọi của nó: khi đó một phần rỗng và phần kia có mọi khóa còn lại. Nếu không có dòng 2, phần tử chốt là khóa cuối. Khi đó một đầu vào đã sắp xếp đạt trường hợp xấu nhất, và một đầu vào sắp xếp ngược cũng vậy.

## Sắp xếp nhanh ngẫu nhiên hóa

Dòng 2 chọn phần tử chốt một cách ngẫu nhiên. Điều này thay đổi câu hỏi mà ta đặt ra về chi phí. Với một đầu vào cố định, số phép so sánh giờ là một biến ngẫu nhiên, và ta chặn kỳ vọng của nó với đầu vào xấu nhất. Một **thuật toán ngẫu nhiên hóa** là một thuật toán có các lựa chọn ngẫu nhiên, như thể nó tung đồng xu, và chi phí kỳ vọng của nó trên một đầu vào là giá trị trung bình trên các lựa chọn này (@sec:amz-expected). Không có đầu vào nào xấu đối với sắp xếp nhanh ngẫu nhiên hóa, nhưng mỗi đầu vào có một khả năng nhỏ cho một lần chạy xấu.

::: theorem thm:srt-quicksort-expected (Chi phí kỳ vọng của sắp xếp nhanh)
Trên mỗi đầu vào gồm $n$ khóa phân biệt, sắp xếp nhanh ngẫu nhiên hóa thực hiện trung bình
$$
2(n + 1) H_n - 4n \le 2 n \ln n
$$
phép so sánh, trong đó $H_n = 1 + \frac12 + \cdots + \frac1n$.
:::

::: proof
Gọi $z_1 < z_2 < \dots < z_n$ là các khóa theo thứ tự đã sắp xếp. Với $i < j$, gọi $X_{ij}$ là biến chỉ thị của biến cố $z_i$ và $z_j$ được so sánh. Mỗi cặp được so sánh nhiều nhất một lần, nên số phép so sánh là $X = \sum_{i < j} X_{ij}$.

Cố định $i < j$ và đặt $Z_{ij} = \{z_i, z_{i+1}, \dots, z_j\}$. Cho đến khi một khóa của $Z_{ij}$ là phần tử chốt, các khóa của $Z_{ij}$ ở trong cùng một lời gọi. Mỗi phần tử chốt nằm ngoài $Z_{ij}$ lớn hơn mọi phần tử của $Z_{ij}$ hoặc nhỏ hơn mọi phần tử của nó. Xét lời gọi đầu tiên có phần tử chốt nằm trong $Z_{ij}$. Lời gọi đó chứa cả $j - i + 1$ khóa của $Z_{ij}$ và chọn mỗi khóa của nó với cùng xác suất. Vậy với điều kiện phần tử chốt nằm trong $Z_{ij}$, mỗi khóa của $Z_{ij}$ là phần tử chốt đó với xác suất $1/(j - i + 1)$. Nếu nó là $z_i$ hoặc $z_j$, hai khóa được so sánh trong lời gọi này. Nếu nó là một khóa nằm giữa hai khóa đó, chúng đi vào hai phần khác nhau và không bao giờ được so sánh. Vậy
$$
\mathbb{P}(X_{ij} = 1) = \frac{2}{j - i + 1} .
$$
Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite), với $k = j - i + 1$,
$$
\mathbb{E}[X] = \sum_{i < j} \frac{2}{j - i + 1} = \sum_{k=2}^{n} (n - k + 1) \frac{2}{k} = 2(n + 1) \sum_{k=2}^{n} \frac1k - 2(n - 1) = 2(n + 1) H_n - 4n ,
$$
vì với mỗi $k$ có $n - k + 1$ cặp với $j - i + 1 = k$. Theo @prop:harmonic-log, $H_n \le 1 + \ln n$, nên $\mathbb{E}[X] \le 2n \ln n + 2 \ln n + 2 - 2n \le 2n \ln n$ với $n \ge 1$.
:::

::: lean thm:srt-quicksort-expected
:::

Chứng minh không hề dùng thứ tự của đầu vào, chỉ dùng các phần tử chốt ngẫu nhiên, nên cận đúng với mỗi đầu vào. @fig:srt-quicksort-pairs cho thấy các xác suất với $n = 10$. Các phần tử kề nhau trong thứ tự đã sắp xếp luôn được so sánh, còn $z_1$ và $z_{10}$ chỉ được so sánh nếu một trong hai là phần tử chốt đầu tiên trong cả mười khóa.

::: figure fig:srt-quicksort-pairs {fig=d12-srt-quicksort-pairs width=0.6}
Xác suất $2/(j - i + 1)$ mà sắp xếp nhanh ngẫu nhiên hóa so sánh khóa nhỏ thứ $i$ và khóa nhỏ thứ $j$ trong mười khóa, thể hiện bằng độ đậm của ô ở hàng $i$ và cột $j$. Các ô cạnh đường chéo chứa 1, và xác suất không đổi dọc theo mỗi đường chéo. Tổng của 45 xác suất là $2 \cdot 11 \cdot H_{10} - 40 \approx 24.44$.
:::

Vì $\ln n = \ln 2 \cdot \log_2 n$, giá trị trung bình khoảng $2 \ln 2 \cdot n \log_2 n \approx 1.39 \, n \log_2 n$. Với $n$ lớn, con số này cao hơn cận dưới của mục sau 39 phần trăm. Số hạng $-4n$ làm khoảng cách nhỏ hơn với các kích thước của @fig:srt-opening. Các biến thể của sắp xếp nhanh vẫn được dùng trong thực tế, ví dụ trong hàm sắp xếp của thư viện Go. Vòng lặp trong của phép phân hoạch ngắn, và nó đọc mảng theo thứ tự, điều này hợp với bộ nhớ đệm của máy.

Cùng con số đó là chi phí trung bình (@def:amz-average-case) của sắp xếp nhanh với khóa cuối làm phần tử chốt, trên một hoán vị ngẫu nhiên đều của đầu vào. Khi đó phần tử chốt là một khóa ngẫu nhiên đều. Hai phần lại theo thứ tự ngẫu nhiên đều, vì phép phân hoạch chỉ xử lý các khóa theo thứ tự của chúng so với $x$. Một đầu vào ngẫu nhiên và một phần tử chốt ngẫu nhiên cho cùng giá trị trung bình. Nhưng chỉ phần tử chốt ngẫu nhiên mới cho cận với mỗi đầu vào, như @pit:srt-random-input cảnh báo.

::: pitfall pit:srt-equal-keys (Nhiều khóa bằng nhau)
@thm:srt-quicksort-expected giả thiết các khóa phân biệt. Nếu cả $n$ khóa bằng nhau, @alg:srt-partition đặt mọi khóa vào phần bên trái, với mọi phần tử chốt, và sắp xếp nhanh thực hiện $n(n-1)/2$ phép so sánh dù nó chọn phần tử chốt nào. Cách khắc phục là một phép phân hoạch thành ba phần: các khóa nhỏ hơn $x$, bằng $x$ và lớn hơn $x$, như trong bài toán lá cờ Hà Lan của @alg:amz-dutch-flag. Khi đó các khóa bằng nhau xong sau một lần phân hoạch.
:::

::: check chk:srt-quicksort
1. Phân hoạch $4, 8, 1, 6, 3, 7, 2, 5$ quanh khóa cuối của nó. $q$ bằng bao nhiêu?
2. Tính $2(n + 1) H_n - 4n$ với $n = 2$ và $n = 3$, và kiểm tra các giá trị này với mọi thứ tự của các phần tử chốt.
3. Xác suất mà sắp xếp nhanh ngẫu nhiên hóa so sánh khóa nhỏ nhất và khóa lớn nhất trong $n$ khóa là bao nhiêu?
:::

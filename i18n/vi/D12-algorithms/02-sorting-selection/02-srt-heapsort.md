---
title: "Đống và sắp xếp vun đống"
source: content/D12-algorithms/02-sorting-selection/02-srt-heapsort.md
source_hash: "c894e800"
translator: agent
reviewed_by: ""
---

Sắp xếp chọn tìm khóa lớn nhất, đặt nó ở cuối, và lặp lại trên phần còn lại. Mỗi lần tìm khóa lớn nhất tốn nhiều nhất $n - 1$ phép so sánh, nên phương pháp này thực hiện $\Theta(n^2)$ phép so sánh. Sắp xếp vun đống lặp lại cùng các bước đó, nhưng nó giữ các khóa trong một cây có khóa lớn nhất nằm ở gốc. Khi đó mỗi bước chỉ tốn $O(\log n)$ phép so sánh. Cây không cần con trỏ: nó được lưu ngay trong mảng.

## Đống

Đánh số các vị trí của một [[rooted-tree|cây có gốc]] mà mỗi nút có nhiều nhất hai con, theo từng mức và từ trái sang phải, bắt đầu với 0 ở gốc. Nếu các mức đều đầy trừ mức cuối, và mức cuối được lấp từ bên trái, thì các con của vị trí $i$ là các vị trí $2i + 1$ và $2i + 2$. Vậy một mảng $a_0, \dots, a_{n-1}$ là một cây như vậy: cha của $i \ge 1$ là $\lfloor (i - 1)/2 \rfloor$, và $i$ có con đúng khi $2i + 1 < n$.

::: definition def:srt-heap (Đống nhị phân)
Một **đống nhị phân** là một mảng các khóa $a_0, \dots, a_{n-1}$, xem như cây ở trên, trong đó mọi khóa đều lớn hơn hoặc bằng các khóa của các con của nó:
$$
a_{\lfloor (i-1)/2 \rfloor} \ge a_i \quad \text{với } 1 \le i < n .
$$
[Chiều cao của một nút]{.idx} là số cạnh trên đường đi dài nhất từ nút đó xuống một lá, và chiều cao của đống là chiều cao của gốc.
:::

::: lean def:srt-heap
:::

Đây là một đống max. Một đống min có thứ tự ngược lại, và mọi điều dưới đây đúng với nó khi đảo ngược thứ tự. @fig:srt-heap cho thấy một đống gồm mười khóa dưới dạng một cây và dưới dạng một mảng. Dọc theo mỗi đường đi từ gốc xuống, các khóa giảm hoặc giữ nguyên, nên gốc $a_0$ giữ khóa lớn nhất. Ngoài điều này, thứ tự khá lỏng: 90 ở vị trí 2 và 85 ở vị trí 6, trong khi 80 ở vị trí 1.

::: figure fig:srt-heap {fig=d12-srt-heap width=0.8}
Một đống nhị phân gồm mười khóa. Trong cây, mỗi khóa lớn hơn hoặc bằng các con của nó, và số nhỏ dưới một nút là chỉ số của nút đó trong mảng ở dưới. Nút có chỉ số 1, khóa 80, có các con ở các vị trí $2 \cdot 1 + 1 = 3$ và $2 \cdot 1 + 2 = 4$, là các khóa 40 và 75.
:::

Con trái của $i$ là $2i + 1 = 2(i + 1) - 1$, và theo quy nạp, hậu duệ trái nhất ở $h$ mức dưới $i$ là $2^h(i + 1) - 1$. Mức cuối của cây được lấp từ bên trái, nên $i$ có một hậu duệ ở $h$ mức dưới đúng khi $2^h(i + 1) \le n$. Vậy chiều cao của nút $i$ là số $h$ lớn nhất với $2^h(i + 1) \le n$, và đống có chiều cao $\lfloor \log_2 n \rfloor$.

## Sàng xuống

Giả sử rằng hai cây con dưới một nút $i$ là các đống nhưng khóa $a_i$ có thể quá nhỏ. Phép sàng xuống sửa điều này: nó đổi chỗ $a_i$ với con lớn hơn của nó cho đến khi khóa lớn hơn hoặc bằng các con của nó, hoặc nó tới một lá.

::: algorithm alg:srt-sift-down (Sàng xuống)
1. cho một kích thước đống $m \le n$ và một vị trí $i < m$ mà các con của nó là gốc của các đống trong $a_0, \dots, a_{m-1}$
2. lặp
3. | đặt $b = i$
4. | nếu $2i + 1 < m$ và $a_{2i+1} > a_b$, đặt $b = 2i + 1$
5. | nếu $2i + 2 < m$ và $a_{2i+2} > a_b$, đặt $b = 2i + 2$
6. | nếu $b = i$, dừng
7. | đổi chỗ $a_i$ và $a_b$, và đặt $i = b$
:::

Gọi $i_0$ là vị trí nơi lời gọi bắt đầu. [[loop-invariant|Bất biến vòng lặp]] có hai phần. Mọi nút của cây con của $i_0$ khác với $i$ hiện thời đều lớn hơn hoặc bằng các con của nó. Nếu $i \ne i_0$ thì cha $p$ của $i$ lớn hơn hoặc bằng các con của $i$. Lúc bắt đầu, phần thứ nhất đúng vì các cây con của các con là các đống, và phần thứ hai không có nội dung.

Giả sử dòng 7 đổi chỗ $a_i$ với con lớn hơn $a_b$. Khóa mới tại $i$ là $a_b$ cũ, lớn hơn $a_i$ cũ và lớn hơn hoặc bằng con kia, nên giờ $i$ đúng thứ tự. Cha $p$ của nó vẫn đúng thứ tự, vì theo phần thứ hai, $a_p$ lớn hơn hoặc bằng $a_b$ cũ. $a_i$ cũ chuyển xuống $b$, nơi nó có thể quá nhỏ. Nhưng cha mới $i$ của nó giữ $a_b$ cũ, lớn hơn hoặc bằng các con của $b$, vì cây con của $b$ đã là một đống. Vậy cả hai phần lại đúng với $b$ là $i$ mới. Khi vòng lặp dừng ở dòng 6, $a_i$ lớn hơn hoặc bằng các con của nó, và cây con của $i_0$ là một đống. Mỗi lượt chuyển $i$ xuống một mức, nên vòng lặp dừng, và nó thực hiện nhiều nhất 2 phép so sánh ở mỗi mức. Một lời gọi tại một nút có chiều cao $h$ thực hiện nhiều nhất $2h$ phép so sánh.

Hàm Go `SiftDown` của `examples/D12/sorting` làm theo thuật toán và trả về số phép so sánh:

```go file=examples/D12/sorting/sorting.go region=sift-down
func SiftDown(a []int, i, n int) int {
    c := 0
    for {
        l, r, big := 2*i+1, 2*i+2, i
        if l < n {
            c++
            if a[l] > a[big] {
                big = l
            }
        }
        if r < n {
            c++
            if a[r] > a[big] {
                big = r
            }
        }
        if big == i {
            return c
        }
        a[i], a[big] = a[big], a[i]
        i = big
    }
}
```

## Dựng một đống

Một lá tự nó là một đống, và các vị trí $\lfloor n/2 \rfloor, \dots, n - 1$ là các lá, vì ở đó $2i + 1 \ge n$. Phép sàng xuống tại các vị trí $\lfloor n/2 \rfloor - 1, \dots, 1, 0$, theo thứ tự này, biến một mảng bất kỳ thành một đống. Trước lời gọi tại $i$, các cây con của mọi vị trí lớn hơn $i$ đều là các đống, và trong số đó có các con của $i$. Sau lời gọi tại 0, cả mảng là một đống. Phương pháp từ dưới lên này là của Floyd [@floyd1964], và nó nhanh hơn $n$ phép chèn vào một đống đang lớn lên.

::: proposition prop:srt-build-heap (Dựng một đống trong thời gian tuyến tính) {lean="none: thư viện này có đống như một tính chất của mảng, nhưng không có chương trình dựng một đống cùng với số phép so sánh của nó"}
Cách dựng từ dưới lên biến một mảng $n$ khóa thành một đống nhị phân với nhiều nhất $2(n - 1)$ phép so sánh.
:::

::: proof
Theo cận ở trên, chi phí nhiều nhất là $2 \sum_i h(i)$, trong đó $h(i)$ là chiều cao của nút $i$. Ta đếm các nút theo chiều cao. Nút $i$ có chiều cao ít nhất $h$ đúng khi $2^h(i + 1) \le n$, tức là khi $i \le \lfloor n/2^h \rfloor - 1$. Vậy có đúng $\lfloor n/2^h \rfloor$ nút có chiều cao ít nhất $h$. Một nút có chiều cao $h$ được đếm một lần cho mỗi giá trị $1, \dots, h$, nên
$$
\sum_{i=0}^{n-1} h(i) = \sum_{h \ge 1} \left\lfloor \frac{n}{2^h} \right\rfloor < n \left( \frac12 + \frac14 + \frac18 + \cdots \right) = n .
$$
Vế trái là một số nguyên nhỏ hơn $n$, nên nó nhiều nhất là $n - 1$, và chi phí nhiều nhất là $2(n - 1)$.
:::

Chứng minh cho thấy phần lớn các nút nằm thấp trong cây. Khoảng $n/2$ nút là lá, khoảng $n/4$ nút có chiều cao 1, và tổng quát khoảng $n/2^{h+1}$ nút có chiều cao $h$. Một phép sàng xuống từ chiều cao $h$ tốn $O(h)$, nên tổng là khoảng $\sum_h h \cdot n/2^{h+1} = \frac{n}{2} \sum_h h/2^h = n$, theo tổng $\sum_{h \ge 1} h/2^h = 2$. @fig:srt-build-heap cho thấy phép đếm với $n = 20$. Cách dựng từ trên xuống bằng $n$ phép chèn tốn $\Theta(n \log n)$ trong trường hợp xấu nhất, vì khi đó phần lớn các nút ở xa gốc, nơi mỗi phép chèn bắt đầu.

::: figure fig:srt-build-heap {fig=d12-srt-build-heap width=1.0}
Một đống gồm $n = 20$ nút, mỗi nút được đánh dấu bằng chiều cao của nó. Mười nút là lá, năm nút có chiều cao 1, ba nút có chiều cao 2, một nút có chiều cao 3, và gốc có chiều cao 4. Tổng các chiều cao là 18. Bảng chặn số phép so sánh của cách dựng từ dưới lên bằng $2h$ cho mỗi nút, tổng cộng là 36, không vượt quá $2(n - 1) = 38$.
:::

## Sắp xếp vun đống

Khi mảng đã là một đống, khóa lớn nhất là $a_0$. Đổi chỗ nó với khóa cuối $a_{n-1}$, là vị trí của nó trong đầu ra đã sắp xếp. Mảng $a_0, \dots, a_{n-2}$ giờ là một đống trừ ở gốc, và một phép sàng xuống sửa được nó.

::: algorithm alg:srt-heapsort (Sắp xếp vun đống)
1. với $i = \lfloor n/2 \rfloor - 1$ giảm dần tới 0, sàng xuống $i$ trong đống có kích thước $n$
2. với $m = n - 1$ giảm dần tới 1
3. | đổi chỗ $a_0$ và $a_m$
4. | sàng xuống 0 trong đống có kích thước $m$
:::

```go file=examples/D12/sorting/sorting.go region=heapsort
func BuildHeap(a []int) int {
    c := 0
    for i := len(a)/2 - 1; i >= 0; i-- {
        c += SiftDown(a, i, len(a))
    }
    return c
}

// Heapsort sorts a in place: it builds a heap, then moves the maximum
// to the end of the heap and shrinks the heap by one, n - 1 times.
func Heapsort(a []int) int {
    c := BuildHeap(a)
    for n := len(a) - 1; n > 0; n-- {
        a[0], a[n] = a[n], a[0]
        c += SiftDown(a, 0, n)
    }
    return c
}
```

::: theorem thm:srt-heapsort (Sắp xếp vun đống) {lean="none: thư viện này chưa phát biểu sắp xếp vun đống như một chương trình có đếm số phép so sánh"}
Sắp xếp vun đống sắp xếp $n$ khóa tại chỗ với nhiều nhất $2(n - 1)(\lfloor \log_2 n \rfloor + 1)$ phép so sánh. Vậy nó chạy trong $O(n \log n)$ bước trong trường hợp xấu nhất.
:::

::: proof
Sau dòng 1, mảng là một đống, theo @prop:srt-build-heap và phần thảo luận trước nó. Bất biến của vòng lặp ở dòng 2 là: $a_{m+1}, \dots, a_{n-1}$ giữ $n - 1 - m$ khóa lớn nhất theo thứ tự đã sắp xếp, và $a_0, \dots, a_m$ là một đống gồm các khóa còn lại. Nó đúng trước lượt đầu tiên, với $m = n - 1$. Trong một lượt, $a_0$ là khóa lớn nhất trong các khóa $a_0, \dots, a_m$, nên dòng 3 đặt khóa lớn nhất tiếp theo vào vị trí $m$. Các con của gốc vẫn là gốc của các đống trong $a_0, \dots, a_{m-1}$, nên dòng 4 biến $a_0, \dots, a_{m-1}$ thành một đống. Khi vòng lặp kết thúc với $m = 0$, mảng đã được sắp xếp.

Dòng 1 thực hiện nhiều nhất $2(n - 1)$ phép so sánh. Mỗi lời gọi trong $n - 1$ lời gọi ở dòng 4 bắt đầu tại gốc của một đống có $m < n$ khóa, có chiều cao $\lfloor \log_2 m \rfloor \le \lfloor \log_2 n \rfloor$, nên nó thực hiện nhiều nhất $2 \lfloor \log_2 n \rfloor$ phép so sánh. Tổng cộng nhiều nhất là $2(n - 1) + 2(n - 1)\lfloor \log_2 n \rfloor$. Phương pháp dùng mảng và một số hằng từ thêm, nên nó là tại chỗ.
:::

Trong @fig:srt-opening, sắp xếp vun đống thực hiện khoảng $1.7 \, n \log_2 n$ phép so sánh tại $n = 2000$, gần với cận $2 n \log_2 n$. Một phép sàng xuống từ gốc thường đi hết đường xuống, vì khóa mà dòng 3 đưa lên từ cuối mảng là nhỏ. Sắp xếp vun đống không ổn định. Hai khóa bằng nhau $1$ và $1'$ theo thứ tự $1, 1'$ tạo thành một đống, và dòng 3 đổi chỗ chúng, nên đầu ra là $1', 1$.

Các từ **sắp xếp vun đống** (heapsort) và đống nhị phân (binary heap) đến từ Williams [@williams1964], người cũng dùng đống cho một mục đích thứ hai. Một đống hỗ trợ hai thao tác trong $O(\log n)$ bước. Để chèn một khóa, thêm nó vào cuối và đưa nó lên chừng nào nó còn lớn hơn cha của nó. Để lấy ra khóa lớn nhất, dùng các dòng 3 và 4. Một cấu trúc có các thao tác này là một [hàng đợi ưu tiên]{.idx}. Chương 4 mở rộng đống bằng một thao tác giảm một khóa, mà thuật toán Dijkstra cần.

::: check chk:srt-heapsort
1. Mảng $9, 7, 8, 3, 7, 8, 1, 2$ có phải là một đống không? Nếu không, những vị trí nào vi phạm quy tắc?
2. Dựng một đống từ $2, 9, 4, 7, 5, 8$ bằng phương pháp từ dưới lên. Đếm số phép so sánh.
3. Khóa nhỏ nhất của một đống gồm $n$ khóa phân biệt có thể nằm ở đâu?
:::

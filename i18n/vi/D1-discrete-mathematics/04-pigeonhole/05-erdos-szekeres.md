---
title: Định lý Erdős-Szekeres
source: content/D1-discrete-mathematics/04-pigeonhole/05-erdos-szekeres.md
source_hash: "5b377183"
translator: agent
reviewed_by: ""
---

Xét dãy $4, 7, 2, 9, 5, 1, 8, 3, 10, 6$. Nó có dãy con tăng $4, 7, 9, 10$ độ dài 4: các số hạng giữ nguyên thứ tự trong dãy, nhưng ta được bỏ qua một số số hạng. Nó cũng có dãy con giảm $7, 5, 3$ độ dài 3. Định lý của mục này nói rằng mọi dãy gồm 10 số đôi một khác nhau đều có một dãy con tăng độ dài 4 hoặc một dãy con giảm độ dài 4. Nói chung, một dãy đủ dài buộc phải có trật tự.

Dãy $a_1, \dots, a_N$ là *tăng* nếu $a_1 < a_2 < \dots < a_N$ và là *giảm* nếu $a_1 > a_2 > \dots > a_N$. Một dãy con là một dãy $a_{i_1}, a_{i_2}, \dots, a_{i_k}$ với $i_1 < i_2 < \dots < i_k$; độ dài của nó là $k$.

::: theorem thm:erdos-szekeres (Định lý Erdős-Szekeres)
Cho $r, s \ge 1$ là các số nguyên. Mọi dãy gồm $rs + 1$ số thực đôi một khác nhau đều có một dãy con tăng độ dài $r + 1$ hoặc một dãy con giảm độ dài $s + 1$.
:::

::: lean thm:erdos-szekeres
:::

Đây là **định lý Erdős-Szekeres**. Chứng minh ngắn dưới đây là của Seidenberg [@seidenberg1959]. Nó gán cho mỗi số hạng một nhãn, và các nhãn đóng vai trò bồ câu.

::: proof
Gọi $a_1, \dots, a_N$ là dãy đã cho, với $N = rs + 1$. Với mỗi vị trí $i$, gọi $u_i$ là độ dài của một dãy con tăng dài nhất kết thúc tại $a_i$, và $d_i$ là độ dài của một dãy con giảm dài nhất kết thúc tại $a_i$. Gán cho vị trí $i$ nhãn $(u_i, d_i)$.

Không có hai vị trí nào cùng nhãn. Xét hai vị trí $i < j$. Nếu $a_i < a_j$, ta đặt $a_j$ vào sau một dãy con tăng dài nhất kết thúc tại $a_i$; ta được một dãy con tăng độ dài $u_i + 1$ kết thúc tại $a_j$, nên $u_j > u_i$. Nếu $a_i > a_j$, lập luận tương tự với một dãy con giảm cho $d_j > d_i$. Vì các số đôi một khác nhau nên một trong hai trường hợp phải xảy ra, và hai nhãn khác nhau.

Bây giờ giả sử không có dãy con tăng nào độ dài $r + 1$ và không có dãy con giảm nào độ dài $s + 1$. Khi đó $1 \le u_i \le r$ và $1 \le d_i \le s$ với mọi $i$, nên các nhãn nằm trong một tập gồm $rs$ cặp. Có $rs + 1$ vị trí với các nhãn đôi một khác nhau, mâu thuẫn với @thm:pigeonhole.
:::

@fig:erdos-szekeres-labels cho thấy các nhãn của dãy ở trên, với $r = s = 3$. Chứng minh cho ta nhiều hơn định lý: nhãn $(u_i, d_i)$ của mỗi vị trí tính được từ các nhãn ở bên trái nó, nên chứng minh cũng là một thuật toán tìm ra dãy con.

::: figure fig:erdos-szekeres-labels {fig=d1-erdos-szekeres-labels width=0.85}
Dãy $4, 7, 2, 9, 5, 1, 8, 3, 10, 6$ biểu diễn bằng các điểm $(i, a_i)$, mỗi điểm kèm nhãn $(u_i, d_i)$ của nó. Mười nhãn đôi một khác nhau. Chín nhãn nằm trong $\{1, 2, 3\}^2$, nên nhãn thứ mười, $(4, 1)$ tại số hạng 10, phải nằm ngoài. Dãy con tăng được đánh dấu $4, 7, 9, 10$ có độ dài $u = 4$.
:::

Cận $rs + 1$ là chặt. Viết $rs$ số thành $r$ khối, mỗi khối $s$ số, sao cho mỗi khối giảm và mỗi khối nằm cao hơn khối đứng trước. Với $r = 3$ và $s = 2$, ta được
$$ 2, 1, \ 4, 3, \ 6, 5 . $$
Một dãy con tăng lấy nhiều nhất một số hạng từ mỗi khối, nên độ dài của nó không quá $r$. Một dãy con giảm nằm gọn trong một khối, nên độ dài của nó không quá $s$. Hàm `Extremal` trong `examples/D1/lis` dựng dãy này, và phép kiểm thử kiểm tra nó với mọi $r, s \le 3$.

::: corollary cor:pig-monotone-sqrt (Dãy con đơn điệu có độ dài cỡ căn bậc hai)
Mọi dãy gồm $N$ số thực đôi một khác nhau đều có một dãy con đơn điệu độ dài ít nhất $\lceil \sqrt{N} \rceil$.
:::

::: proof
Đặt $r = \lceil \sqrt{N} \rceil - 1$. Khi đó $r < \sqrt{N}$, nên $r^2 + 1 \le N$. Áp dụng @thm:erdos-szekeres với $s = r$ cho $r^2 + 1$ số hạng đầu tiên: có một dãy con đơn điệu độ dài $r + 1 = \lceil \sqrt{N} \rceil$.
:::

::: lean cor:pig-monotone-sqrt
:::

## Sắp xếp patience

**Dãy con tăng dài nhất** của một dãy là một dãy con tăng có độ dài lớn nhất có thể. Có thể có nhiều dãy con như vậy, nhưng chúng đều có cùng độ dài. Các nhãn của Seidenberg tìm ra một dãy con như thế trong thời gian $O(N^2)$: mỗi $u_i$ đòi hỏi xem xét mọi vị trí ở bên trái nó. Một trò chơi bài làm tốt hơn.

Chia lần lượt các số hạng từ trái sang phải vào các chồng bài xếp thành một hàng. Mỗi số hạng được đặt lên chồng ngoài cùng bên trái có lá trên cùng lớn hơn hoặc bằng số hạng đó. Nếu không có chồng nào như vậy, số hạng đó mở một chồng mới ở bên phải. Khi số hạng $x$ được đặt lên chồng $j > 0$, nó cũng ghi lại lá trên cùng hiện tại của chồng $j - 1$ làm *liên kết ngược* của mình.

::: algorithm alg:patience-sorting (Sắp xếp patience)
Đầu vào: một dãy số $a_1, \dots, a_N$.

1. ban đầu chưa có chồng nào
2. với $i$ từ 1 đến $N$:
3. $\quad$ tìm chồng $j$ ngoài cùng bên trái có lá trên cùng lớn hơn hoặc bằng $a_i$, bằng tìm kiếm nhị phân trên các lá trên cùng
4. $\quad$ nếu không có, mở một chồng mới $j$ ở bên phải
5. $\quad$ đặt $a_i$ lên chồng $j$; nếu $j > 0$, cho $a_i$ liên kết ngược tới lá trên cùng của chồng $j - 1$
6. từ lá trên cùng của chồng cuối, đi theo các liên kết ngược, và xuất các số hạng theo thứ tự đảo lại
:::

::: lean alg:patience-sorting
:::

Với dãy $3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7$, trò chơi kết thúc với sáu chồng, các lá trên cùng từ trái sang phải là $1, 2, 3, 5, 7, 9$, và các liên kết ngược cho $1, 2, 3, 5, 8, 9$.

::: proposition prop:patience-sorting (Sắp xếp patience là đúng)
@alg:patience-sorting xuất ra một dãy con tăng, và độ dài của nó, tức số chồng, bằng độ dài của dãy con tăng dài nhất. Thuật toán chạy trong thời gian $O(N \log N)$.
:::

::: proof
Trước hết, ở mỗi bước, các lá trên cùng tăng dần từ trái sang phải, nên được phép dùng tìm kiếm nhị phân. Điều này đúng lúc bắt đầu. Nếu $a_i$ được đặt lên chồng $j$, thì lá trên cùng của chồng $j - 1$ nhỏ hơn $a_i$ và lá trên cùng cũ của chồng $j$ lớn hơn hoặc bằng $a_i$, nên thứ tự được giữ nguyên. Một chồng mới ở bên phải nhận một số hạng lớn hơn mọi lá trên cùng.

Gọi $L$ là số chồng lúc kết thúc. Mỗi chồng, đọc từ dưới lên, là một dãy con không tăng, vì mỗi số hạng mới đặt lên một chồng không lớn hơn lá trên cùng cũ. Vậy một dãy con tăng có nhiều nhất một số hạng trong mỗi chồng, và độ dài của nó không quá $L$.

Khi $a_i$ được đặt lên chồng $j > 0$, liên kết ngược của nó trỏ tới một số hạng đứng trước trên chồng $j - 1$ và nhỏ hơn $a_i$. Bắt đầu từ lá trên cùng của chồng cuối và đi theo các liên kết. Chúng lần lượt qua các chồng $L - 1, L - 2, \dots, 0$, và mỗi bước đi tới một số hạng đứng trước và nhỏ hơn. Vậy các số hạng này, đọc theo thứ tự ngược lại, tạo thành một dãy con tăng độ dài $L$.

Mỗi bước trong $N$ bước là một lần tìm kiếm nhị phân trong không quá $N$ lá trên cùng, tốn thời gian $O(\log N)$.
:::

::: lean prop:patience-sorting
:::

Chương trình chia các chồng theo đúng cách đó. Lát cắt `tops` giữ vị trí của các lá trên cùng, và `sort.Search` là phép tìm kiếm nhị phân.

```go file=examples/D1/lis/lis.go region=patience
tops := []int{}             // tops[j] is the index of the top entry of pile j
back := make([]int, len(a)) // back[i] is the top of the pile to the left when a[i] was placed
for i, x := range a {
    j := sort.Search(len(tops), func(j int) bool { return a[tops[j]] >= x })
    if j == len(tops) {
        tops = append(tops, i) // x is larger than every top: a new pile
    } else {
        tops[j] = i // x goes on pile j
    }
    back[i] = -1
    if j > 0 {
        back[i] = tops[j-1]
    }
}
out := make([]int, len(tops))
if len(tops) == 0 {
    return out
}
i := tops[len(tops)-1] // the top of the last pile ends a longest subsequence
for k := len(tops) - 1; k >= 0; k-- {
    out[k] = a[i]
    i = back[i]
}
return out
```

Các chồng bài cho một chứng minh thứ hai của @thm:erdos-szekeres. Lấy $rs + 1$ số đôi một khác nhau và chia chúng thành các chồng. Nếu có ít nhất $r + 1$ chồng, thì có một dãy con tăng độ dài $r + 1$. Nếu không, $rs + 1$ số hạng nằm trong nhiều nhất $r$ chồng, và theo @thm:pigeonhole-general, có một chồng chứa ít nhất $\lceil (rs + 1)/r \rceil = s + 1$ số hạng. Đọc từ dưới lên, chồng đó là một dãy con giảm độ dài $s + 1$, vì các số hạng đôi một khác nhau.

## Hoán vị ngẫu nhiên

@cor:pig-monotone-sqrt bảo đảm có một dãy con đơn điệu độ dài $\sqrt{N}$, và ví dụ các khối cho thấy không có cận nào tốt hơn đúng cho mọi dãy. Vậy một dãy điển hình thì sao? Ulam đặt câu hỏi này năm 1961 cho một hoán vị ngẫu nhiên của $1, \dots, N$, trong đó mọi thứ tự trong $N!$ thứ tự đều đồng khả năng. Gọi $L_N$ là độ dài dãy con tăng dài nhất của nó.

@fig:monotone-subsequence vẽ một hoán vị ngẫu nhiên của 60 số. Dãy con tăng dài nhất của nó có độ dài 15, gần gấp đôi con số 8 mà định lý bảo đảm. Điều này là điển hình. Năm 1977, Logan và Shepp [@logan1977] cùng Vershik và Kerov [@vershik1977] chứng minh rằng giá trị trung bình của $L_N$ xấp xỉ $2\sqrt{N}$: tỉ số giữa giá trị trung bình và $\sqrt{N}$ dần tới 2 khi $N$ tăng. Hàm `MeanLongest` trong `examples/D1/lis` chia các hoán vị ngẫu nhiên thành các chồng; phép kiểm thử của nó tìm được tỉ số nằm giữa 1.5 và 2 với $N = 100$, $1000$ và $10\,000$, vì tỉ số tiến tới 2 từ phía dưới và tiến chậm. @exr:pig-random-lis chứng minh nửa dễ của kết quả này, một cận dạng $c\sqrt{N}$ ở mỗi phía.

::: figure fig:monotone-subsequence {fig=d1-monotone-subsequence width=0.75}
Một hoán vị ngẫu nhiên của $1, \dots, 60$, vẽ thành các điểm $(i, \pi(i))$. Một dãy con tăng dài nhất, độ dài 15, được nối bằng đường liền, và một dãy con giảm dài nhất, độ dài 13, được nối bằng đường nét đứt. @cor:pig-monotone-sqrt chỉ bảo đảm 8, trong khi $2\sqrt{60} \approx 15.5$.
:::

::: check chk:pig-monotone
1. Tính các nhãn $(u_i, d_i)$ của dãy $3, 1, 4, 5, 9, 2, 6$, rồi từ đó tìm một dãy con tăng dài nhất.
2. Chia cùng dãy đó thành các chồng. Lúc kết thúc, các chồng là gì?
3. Viết một dãy gồm 9 số đôi một khác nhau không có dãy con đơn điệu nào độ dài 4.
:::

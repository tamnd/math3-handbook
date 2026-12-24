---
title: "Lại là những chiếc hộp"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/01-php-boxes.md
source_hash: "278a67e6"
translator: agent
reviewed_by: ""
---

D1 Chương 4 phát biểu nguyên lý như một sự thật về hàm số. Nếu $f \colon A \to B$ là một hàm giữa các tập hữu hạn và $\lvert A \rvert > \lvert B \rvert$, thì có hai phần tử khác nhau của $A$ có cùng ảnh (@thm:pigeonhole). Ở dạng tổng quát, $m$ đối tượng trong $n$ hộp đặt ít nhất $\lceil m/n \rceil$ đối tượng vào một hộp nào đó (@thm:pigeonhole-general). Ở đây các phần tử của $A$ là các đối tượng, các phần tử của $B$ là các hộp, và $f$ cho biết mỗi đối tượng đi vào hộp nào.

Một chứng minh bằng nguyên lý trả lời ba câu hỏi.

1. Các đối tượng là gì? Chúng là những thứ mà ta muốn có hai cái: hai số, hai tập con, hai điểm.
2. Các hộp là gì? Hai đối tượng trong cùng một hộp phải cho điều bài toán yêu cầu. Đây là phần khó.
3. Vì sao có nhiều đối tượng hơn số hộp? Đây là một phép đếm, thường là của cả hai bên.

## Những hộp chứa các cặp

Các hộp không nhất thiết là các giá trị đơn lẻ. Một hộp có thể chứa hai giá trị phối hợp với nhau, như trong ví dụ tiếp theo.

::: example ex:php-sum-difference (Tổng hoặc hiệu)
Trong bảy số nguyên bất kỳ, có hai số mà tổng hoặc hiệu của chúng chia hết cho 10. Các đối tượng là bảy số nguyên. Phân loại chúng theo số dư theo môđun 10 vào sáu hộp:
$$ \{0\}, \quad \{5\}, \quad \{1, 9\}, \quad \{2, 8\}, \quad \{3, 7\}, \quad \{4, 6\} . $$
Bảy số nguyên trong sáu hộp đặt hai số nguyên $a$ và $b$ vào cùng một hộp. Nếu $a$ và $b$ có cùng số dư, thì $10$ chia hết $a - b$. Nếu chúng có các số dư $r$ và $10 - r$, thì $10$ chia hết $a + b$. Sáu số nguyên là không đủ: trong $0, 1, 2, 3, 4, 5$ mọi tổng của hai số đều nằm giữa 1 và 9, và mọi hiệu cũng vậy.
:::

Với mười hộp, mỗi hộp cho một số dư, lập luận cần mười một số nguyên. Các cặp $\{r, 10 - r\}$ mỗi cặp làm việc của hai hộp, vì một tổng cũng tốt như một hiệu. Một bộ hộp tốt dùng mọi thứ mà bài toán cho phép.

## Các tập con có tổng bằng nhau

Bài toán tiếp theo là bài toán đầu tiên của kỳ thi Olympic năm 1972, và D1 Chương 4 đã giải một phiên bản của nó với các số từ 1 tới 100 (@ex:pig-equal-sums).

::: proposition prop:php-equal-sums (IMO 1972, Bài 1)
Từ một tập bất kỳ gồm mười số có hai chữ số khác nhau, có thể chọn ra hai tập con khác rỗng rời nhau có cùng tổng [@imo1972].
:::

::: proof
Các đối tượng là $2^{10} - 1 = 1023$ tập con khác rỗng của mười số. Hộp của một tập con là tổng của nó. Một số có hai chữ số ít nhất là 10, và mười số nhiều nhất là $90, 91, \dots, 99$, nên mọi tổng nằm giữa 10 và
$$ 90 + 91 + \dots + 99 = 945 . $$
Như vậy có $945 - 10 + 1 = 936$ hộp cho 1023 đối tượng. Vậy có hai tập con khác nhau $S$ và $T$ có cùng tổng. Bỏ đi các phần tử chung: các tập $S \setminus T$ và $T \setminus S$ rời nhau, và tổng của chúng bằng nhau, vì ta đã lấy đi cùng các số khỏi cả hai tổng. Nếu $S \setminus T$ rỗng, thì $S$ là một phần của $T$, và $T \setminus S$ sẽ là một tập khác rỗng các số dương có tổng 0, vì $S \ne T$. Điều đó là không thể, nên $S \setminus T$ khác rỗng, và tương tự $T \setminus S$ khác rỗng.
:::

::: lean prop:php-equal-sums
:::

Bước cuối cùng là quan trọng. Hai tập con có tổng bằng nhau có thể giao nhau, và bài toán đòi hỏi hai tập rời nhau. Bỏ đi phần chung giữ cho các tổng bằng nhau và giữ cho cả hai tập khác rỗng.

## Chứng minh dưới dạng một chương trình

Chứng minh là một phép tìm kiếm. Đi qua các tập con khác rỗng từng tập một, và giữ một bảng các tổng đã gặp. Vì có nhiều nhất 936 tổng, một tổng phải lặp lại muộn nhất ở tập con thứ 937. Chương trình examples/D11/subsetsum mã hóa mỗi tập con thành một mặt nạ: bit $i$ của mặt nạ là 1 khi số thứ $i$ nằm trong tập con.

```go file=examples/D11/subsetsum/subsetsum.go region=equalsums
seen := map[int]uint{} // a sum, and the first subset with that sum
for mask := uint(1); mask < 1<<len(nums); mask++ {
    looked++
    s := Sum(nums, mask)
    if old, found := seen[s]; found {
        common := old & mask
        return old &^ common, mask &^ common, looked, true
    }
    seen[s] = mask
}
return 0, 0, looked, false
```

Phép toán `old & mask` cho các phần tử chung, và `&^` bỏ chúng đi. Trên các số của @fig:php-opening, chương trình dừng ở tập con thứ 32, tập $\{57\}$, vì tập con thứ 17 là $\{12, 45\}$ có cùng tổng 57. Chứng minh hứa hẹn một lần lặp lại trong vòng 937 tập con. Các phép kiểm thử chạy chương trình trên 5000 tập ngẫu nhiên gồm mười số có hai chữ số, và số tập con lớn nhất mà nó cần là 144. Phép đếm của chứng minh còn xa mới chặt, và các cột của @fig:php-opening cho thấy vì sao: hầu hết các tổng được lấy nhiều lần.

## Khi phép đếm thất bại

Với chín số có hai chữ số có $2^9 - 1 = 511$ tập con khác rỗng. Tổng của chúng có thể đạt tới $91 + 92 + \dots + 99 = 855$, nên có thể có nhiều hộp hơn số đối tượng, và chứng minh không nói gì. Phép đếm không phải là sự thật, chỉ là một công cụ. Với tám số, bài toán thất bại. Các số
$$ 55, \ 75, \ 86, \ 92, \ 95, \ 97, \ 98, \ 99 $$
có 255 tập con khác rỗng với 255 tổng khác nhau, và chương trình xác nhận điều đó: nó xét cả 255 tập con và không trả về cặp nào. Các tập có mọi tổng tập con khác nhau là hiếm và khó tìm, và @exr:php-distinct-sums hỏi vì sao các số của một tập như vậy không thể quá nhỏ.

Bài học cho các bài toán là hãy đếm trước khi chứng minh. Nếu số đối tượng vượt số hộp một khoảng rộng, một lựa chọn hộp thô hơn vẫn có thể dùng được. Nếu phép đếm sát nút, các hộp phải được chọn cẩn thận, như trong các mục tiếp theo.

::: check chk:php-boxes
1. Tìm bảy số nguyên mà với chúng cặp duy nhất trong @ex:php-sum-difference đến từ hộp $\{5\}$.
2. Trong chứng minh của @prop:php-equal-sums, vì sao một tổng ít nhất là 10, và vì sao nhiều nhất là 945?
3. Viết 17 và 32 trong cơ số 2, và kiểm tra rằng các mặt nạ 17 và 32 ứng với các tập con $\{12, 45\}$ và $\{57\}$ của các số của @fig:php-opening.
:::

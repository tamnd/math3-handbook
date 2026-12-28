---
title: "Trường hợp nhỏ và bảng"
source: content/D11-olympiad-combinatorics/01-attack/02-atk-small-cases.md
source_hash: "0ff1bf18"
translator: agent
reviewed_by: ""
---

Khi một bài toán có một tham số $n$, việc rẻ nhất có thể làm là giải nó với $n = 1, 2, 3, \dots$ và ghi các đáp số vào một bảng. Các trường hợp nhỏ dạy bạn về bài toán: các đối tượng trông như thế nào, những bước nào là bắt buộc, cái khó nằm ở đâu. Bảng có thể cho thấy một quy luật, và một quy luật là một dự đoán cho đáp số tổng quát. Mục này cho thấy phương pháp trên hai bài toán. Trong bài thứ nhất, quy luật là đúng. Trong bài thứ hai, nó sai, và cách nó sai dạy ta nhiều hơn sự thành công.

## Vòng tròn Josephus

::: example ex:atk-josephus (Vòng tròn Josephus)
Những người được đánh số $1, 2, \dots, n$ đứng thành một vòng tròn theo thứ tự này. Đi vòng quanh vòng tròn, ta bỏ qua người 1, loại người 2, bỏ qua người 3, loại người 4, và cứ thế. Cứ hai người còn đứng thì một người rời đi, và việc đếm tiếp tục quanh vòng tròn cho tới khi còn lại một người. Gọi số của người đó là $J(n)$, người sống sót. Tìm $J(n)$.
:::

Câu chuyện đằng sau bài toán bắt nguồn từ nhà sử học Flavius Josephus, vào thế kỷ thứ nhất; phần ghi chú kể lại nó. Trước hết hãy đọc bài toán. Cái đã cho: $n$ người và một quy tắc cố định. Cái được hỏi: một số cho mỗi $n$, nên đáp số là một công thức hay một quy tắc tính $J(n)$ từ $n$, nhanh hơn việc chơi trò chơi.

Với $n = 10$, những người rời đi theo thứ tự $2, 4, 6, 8, 10$ trong vòng đầu tiên quanh vòng tròn. Người tiếp theo còn đứng sau 10 là 1, người này được bỏ qua, và 3 rời đi. Rồi 5 được bỏ qua và 7 rời đi, 9 được bỏ qua và 1 rời đi, 5 được bỏ qua và 9 rời đi. Người 5 còn lại, nên $J(10) = 5$. Nửa trái của @fig:atk-josephus cho thấy thứ tự này.

::: figure fig:atk-josephus {fig=d11-atk-josephus}
Trái: vòng tròn mười người, với lượt mà mỗi người rời đi được viết bên trong vòng tròn; người sống sót là 5. Phải: người sống sót $J(n)$ với $n$ từ 1 tới 40. Các giá trị tăng dần thêm 2 và rơi về 1 tại $n = 1, 2, 4, 8, 16, 32$.
:::

Chơi trò chơi với mỗi $n$ tới 16 cho bảng sau.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $J(n)$ | 1 | 1 | 3 | 1 | 3 | 5 | 7 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 1 |

Bây giờ hãy nhìn vào bảng, và ghi lại mọi thứ bạn thấy, kể cả những điều nhỏ.

- Mọi giá trị đều lẻ. Điều này có lý do: trong vòng đầu tiên quanh vòng tròn, mọi người mang số chẵn rời đi trước bất kỳ người mang số lẻ nào.
- Giá trị 1 trở lại tại $n = 1, 2, 4, 8, 16$, các lũy thừa của 2.
- Giữa hai lũy thừa của 2, các giá trị tăng 2 ở mỗi bước: $1, 3, 5, 7$ từ $n = 4$ tới $n = 7$, và $1, 3, \dots, 15$ từ $n = 8$ tới $n = 15$.

Ba nhận xét này gộp lại cho một dự đoán. Viết $n = 2^m + l$, trong đó $2^m$ là lũy thừa lớn nhất của 2 không vượt quá $n$, sao cho $0 \le l < 2^m$. Giá trị bắt đầu từ 1 khi $l = 0$ và tăng 2 mỗi lần $l$ tăng 1. Vậy dự đoán là
$$ J(2^m + l) = 2l + 1 \qquad (m \ge 0, \ 0 \le l < 2^m). $$

Hãy thử dự đoán trên một giá trị mà bạn không dùng để đưa ra nó. Với $n = 100 = 64 + 36$, dự đoán cho $J(100) = 73$. Một chương trình chơi trò chơi đồng ý, và nó đồng ý với mọi $n$ tới 2000. Đây là vòng lặp chính của nó, từ `examples/D11/smallcases`.

```go file=examples/D11/smallcases/smallcases.go region=josephus
next := make([]int, n+1) // next[p] is the person to the left of p in the circle
for p := 1; p < n; p++ {
    next[p] = p + 1
}
next[n] = 1
p := 1 // the person who is safe this turn
for k := 1; k < n; k++ {
    gone := next[p]
    next[p] = next[gone] // the person after p leaves the circle
    p = next[p]          // the next safe person
}
return p
```

Chương trình lưu, với mỗi người, người tiếp theo còn đứng ở bên trái, và loại một người bằng cách nhảy qua người đó. Thời gian chạy của nó tăng như $n$, nên nó có thể kiểm tra dự đoán vượt xa bảng. Nó không thể chứng minh dự đoán, vì có vô hạn giá trị $n$. Mục 3 chứng minh nó.

## Cách lập một bảng

Một bảng chỉ tốt bằng các mục của nó. Năm thói quen giúp ích.

1. **Tính mỗi mục hai lần,** bằng tay và bằng một chương trình, hay bằng hai lần đếm tay. Một mục sai có thể che giấu một quy luật hay tạo ra một quy luật giả.
2. **Đi đủ xa.** Bốn mục hiếm khi cho thấy một quy luật; tám tới mười mục thường cho thấy.
3. **Nhìn bảng theo nhiều cách:** hiệu, tỉ số, những chỗ giá trị trở về ban đầu, thừa số, số dư theo modulo 2 hay 3.
4. **Ghi lại các nhận xét,** kể cả những nhận xét nhỏ. Dự đoán thường kết hợp hai hay ba nhận xét.
5. **Thử dự đoán trên một mục mới**{.noidx} không được dùng để đưa ra nó.

## Một quy luật sai

Bây giờ hãy quay lại hình tròn của hình mở đầu. Đặt $n$ điểm trên một đường tròn và vẽ mọi dây cung giữa chúng. Ta đòi hỏi không có ba dây cung nào đi qua một điểm bên trong hình tròn; khi đó ta nói các điểm ở vị trí tổng quát. Cho $R(n)$ là số miền của hình tròn.

Hình mở đầu cho bảng $R(1), \dots, R(5) = 1, 2, 4, 8, 16$. Mỗi giá trị gấp đôi giá trị trước, và có vẻ như có một lý do: người ta có thể tưởng tượng rằng mỗi điểm mới chia mỗi miền cũ thành hai. Dự đoán là $R(n) = 2^{n-1}$. Hãy thử nó trên một mục mới, $n = 6$. Nửa trái của @fig:atk-circle-six cho thấy sáu điểm ở vị trí tổng quát, và một lần đếm cẩn thận cho 31 miền, không phải 32.

::: figure fig:atk-circle-six {fig=d11-atk-circle-six}
Trái: sáu điểm ở vị trí tổng quát, với 15 điểm nơi hai dây cung cắt nhau được đánh dấu; các dây cung cắt hình tròn thành 31 miền. Phải: các đỉnh của một lục giác đều. Ba đường chéo dài đi qua tâm, nên lục giác không ở vị trí tổng quát, và nó có 30 miền.
:::

Đếm 31 miền bằng tay rất dễ sai, nên hãy đếm chúng một cách có tổ chức. Mục 5 chứng minh một quy tắc làm việc này: số miền bằng 1, cộng số dây cung, cộng số giao điểm. Với sáu điểm ở vị trí tổng quát, quy tắc cho $1 + 15 + 15 = 31$. Dự đoán $2^{n-1}$ đã chết. Nó chết nhanh hơn người ta nghĩ: với 10 điểm nó sẽ cho $512$, nhưng quy tắc của Mục 5 cho $R(10) = 256$.

::: example ex:atk-euler-primes (Số nguyên tố từ một đa thức)
Tính $p(n) = n^2 + n + 41$ với $n = 0, 1, 2, \dots$: các giá trị là $41, 43, 47, 53, 61, 71, 83, \dots$, và mỗi giá trị đều là số nguyên tố. Euler đã để ý tới đa thức này. Bảng giữ nguyên là số nguyên tố trong bốn mươi giá trị liên tiếp, tới $p(39) = 1601$. Nhưng $p(40) = 40 \cdot 41 + 41 = 41^2$, không phải số nguyên tố. Ở đây sự thất bại không có gì ngạc nhiên khi bạn nhìn vào công thức: cũng có $p(41) = 41 \cdot 43$. Một đa thức hệ số nguyên khác hằng không thể chỉ cho các số nguyên tố, như một bài tập cho thấy.
:::

Những thất bại như vậy phổ biến tới mức R. Guy đã gom nhiều thất bại trong một bài báo có tên “Luật mạnh của các số nhỏ” [@guy1988]. Ý của ông là: các số nhỏ thì ít, và mỗi số tham gia vào nhiều quy luật, nên chúng tình cờ phù hợp với nhiều quy luật. Danh sách của ông cũng chứa những quy luật thật sự đúng, và người đọc được yêu cầu phân biệt chúng. Hình tròn nằm trong số các ví dụ của ông.

::: pitfall pit:atk-trust-table
Một bảng không bao giờ chứng minh được điều gì về mọi $n$. Năm giá trị phù hợp với nhiều quy tắc: $1, 2, 4, 8, 16$ phù hợp với $2^{n-1}$, và nó cũng phù hợp với $1 + \binom{n}{2} + \binom{n}{4}$, là đáp số đúng cho hình tròn. Dự đoán chỉ trở thành một kết quả khi có chứng minh. Cho tới lúc đó, hãy gọi nó là một dự đoán, kể cả trong ghi chép của chính bạn.
:::

## Các điều kiện là quan trọng

Nửa phải của @fig:atk-circle-six cho thấy một bài học khác. Tại các đỉnh của một lục giác đều, ba đường chéo dài gặp nhau tại tâm, và các dây cung cắt hình tròn thành 30 miền, không phải 31. Vậy số miền phụ thuộc vào vị trí của các điểm, và điều kiện “không có ba dây cung nào đi qua một điểm bên trong” là điều làm cho đáp số chỉ là một hàm của $n$. Khi một bài toán cho một điều kiện, hãy hỏi nó dùng để làm gì.

::: check chk:atk-small-cases
1. Tính $J(16)$, $J(17)$, $J(31)$ và $J(32)$ từ dự đoán, và kiểm tra hai trong số đó bằng cách chơi trò chơi.
2. Hình tròn với 3 điểm có 4 miền. Vẽ 4 điểm và đếm được 8 miền. Vẽ 5 điểm ở vị trí tổng quát và đếm được 16.
3. Đếm số ước của $n!$ với $n = 1, 2, 3, 4, 5$. Đoán số đếm tiếp theo, rồi tính số ước của $6! = 720$.
:::

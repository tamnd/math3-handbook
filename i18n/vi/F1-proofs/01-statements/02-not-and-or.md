---
title: Không, và, hoặc
source: content/F1-proofs/01-statements/02-not-and-or.md
source_hash: "1dad186e"
translator: agent
reviewed_by: ""
---

Một bóng đèn được mắc vào một dây điện có hai công tắc $A$ và $B$. Trong mạch thứ nhất của @fig:stmt-switches, hai công tắc nằm nối tiếp nhau trên dây. Dòng điện đến được bóng đèn chỉ khi $A$ đóng và $B$ đóng. Trong mạch thứ hai, dây tách thành hai nhánh, mỗi nhánh đi qua một công tắc. Dòng điện đến được bóng đèn khi $A$ đóng hoặc $B$ đóng, hoặc cả hai cùng đóng. Gọi $p$ là mệnh đề “công tắc $A$ đóng” và $q$ là mệnh đề “công tắc $B$ đóng”. Bóng đèn thứ nhất sáng đúng khi “$p$ và $q$” đúng, bóng thứ hai sáng đúng khi “$p$ hoặc $q$” đúng. Trong mỗi mạch, trạng thái của bóng đèn chỉ phụ thuộc vào trạng thái của hai công tắc, và bốn hàng dưới mỗi mạch liệt kê mọi trường hợp.

::: figure fig:stmt-switches {fig=f1-switches width=1}
Hai công tắc và một bóng đèn. (a) Khi mắc nối tiếp, bóng đèn chỉ sáng khi cả hai công tắc đều đóng: đó là “và”. (b) Khi mắc song song, bóng đèn sáng khi có ít nhất một công tắc đóng: đó là “hoặc”. Các hàng dưới mỗi mạch liệt kê bốn trạng thái của các công tắc, với 1 nghĩa là đóng và sáng.
:::

Các từ “không”, “và” và “hoặc” tác động lên mệnh đề theo cùng cách đó. Từ hai mệnh đề “6 là số chẵn” và “6 chia hết cho 4”, ta lập mệnh đề “6 là số chẵn và 6 chia hết cho 4”. Mệnh đề mới này sai, và ta biết điều đó chỉ từ giá trị chân lý của hai phần của nó (T và F), không cần nhìn lại số 6.

::: definition def:connective (Phép nối)
Một **phép nối** là một quy tắc lập một mệnh đề mới từ một hay nhiều mệnh đề cho trước, sao cho giá trị chân lý của mệnh đề mới chỉ phụ thuộc vào giá trị chân lý của các mệnh đề cho trước. Cho $p$ và $q$ là các mệnh đề.

1. **Phủ định** của $p$ là mệnh đề $\neg p$, đọc là “không $p$”. Nó đúng khi $p$ sai, và sai khi $p$ đúng.
2. **Hội** của $p$ và $q$ là mệnh đề $p \wedge q$, đọc là “$p$ và $q$”. Nó đúng khi cả $p$ và $q$ đều đúng, và sai trong các trường hợp còn lại.
3. **Tuyển** của $p$ và $q$ là mệnh đề $p \vee q$, đọc là “$p$ hoặc $q$”. Nó đúng khi ít nhất một trong hai mệnh đề $p$ và $q$ đúng, và sai khi cả hai đều sai.
:::

::: lean def:connective
:::

Một **bảng chân trị** liệt kê giá trị chân lý của một mệnh đề ứng với mỗi cách chọn giá trị chân lý của các phần của nó, mỗi hàng một cách chọn. Bảng của ba phép nối là dạng rõ ràng nhất của định nghĩa:

| $p$ | $\neg p$ |
| --- | --- |
| T | F |
| F | T |

| $p$ | $q$ | $p \wedge q$ | $p \vee q$ |
| --- | --- | --- | --- |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | F |

Cột của $p \wedge q$ chính là mạch nối tiếp ở @fig:stmt-switches, và cột của $p \vee q$ là mạch song song, với T ứng với 1 và F ứng với 0. Ký hiệu $\wedge$ trông giống chữ A của “and” (và) bỏ đi gạch ngang; ký hiệu $\vee$ đến từ chữ Latin *vel*, nghĩa là “hoặc”.

::: example ex:stmt-connectives-numbers (Phép nối với các số)
Gọi $p$ là “6 là số chẵn”, $q$ là “6 chia hết cho 4”, và $r$ là “6 chia hết cho 3”. Giá trị chân lý của chúng là T, F, T.

1. $\neg q$ là “6 không chia hết cho 4”. Mệnh đề này đúng.
2. $p \wedge q$ là “6 là số chẵn và 6 chia hết cho 4”. Mệnh đề này sai, theo hàng T, F của bảng.
3. $p \wedge r$ là “6 là số chẵn và chia hết cho 3”. Mệnh đề này đúng.
4. $q \vee r$ là “6 chia hết cho 4 hoặc cho 3”. Mệnh đề này đúng, theo hàng F, T.
5. $q \vee \neg p$ là “6 chia hết cho 4 hoặc 6 là số lẻ”. Cả hai phần đều sai, nên mệnh đề này sai.
:::

## Công thức và bảng chân trị của chúng

Một biểu thức như $\neg p \vee (q \wedge r)$, được dựng từ các chữ bằng các phép nối và dấu ngoặc, là một công thức. Nó trở thành một mệnh đề ngay khi mỗi chữ đại diện cho một mệnh đề, và khi đó giá trị chân lý của nó chỉ phụ thuộc vào giá trị chân lý của các chữ. Để bớt dấu ngoặc, ta quy ước $\neg$ tác động lên phần nhỏ nhất đứng sau nó: $\neg p \wedge q$ nghĩa là $(\neg p) \wedge q$, còn “không phải cả hai” được viết là $\neg(p \wedge q)$. Ta luôn viết dấu ngoặc trong một công thức có cả $\wedge$ và $\vee$, vì $p \wedge q \vee r$ có thể mang hai nghĩa khác nhau.

Một công thức có $n$ chữ có bảng chân trị gồm $2^n$ hàng. Mỗi chữ có thể là T hoặc F, và mỗi chữ mới làm số cách chọn tăng gấp đôi, như cây ở @fig:stmt-truth-rows cho thấy với ba chữ. Ta viết các hàng theo một thứ tự cố định. Chữ thứ nhất là T ở nửa đầu các hàng và là F ở nửa sau. Chữ tiếp theo đổi giá trị theo từng khối dài bằng một nửa, và chữ cuối cùng đổi giá trị ở mỗi hàng. Khi đó mỗi hàng xuất hiện đúng một lần, và hai bảng có cùng các chữ có các hàng theo cùng một thứ tự.

::: figure fig:stmt-truth-rows {fig=f1-truth-rows width=1}
Vì sao một công thức có ba chữ có $2^3 = 8$ hàng. Mỗi tầng của cây chọn T hoặc F cho thêm một chữ, và mỗi đường đi từ đỉnh xuống đáy là một hàng của bảng chân trị. Đường đi được tô màu nhấn là hàng $p$ = T, $q$ = F, $r$ = T.
:::

Để điền bảng của một công thức, hãy cho mỗi phần của nó một cột, đi từ trong ra ngoài. Mỗi cột mới có được từ các cột trước nhờ bảng của một phép nối.

::: example ex:stmt-xor-table (Hoặc, nhưng không phải cả hai)
Công thức $(p \vee q) \wedge \neg(p \wedge q)$ nói rằng “$p$ hoặc $q$, nhưng không phải cả hai”. Bảng của nó có một cột cho $p \vee q$, một cột cho $p \wedge q$, một cột cho $\neg(p \wedge q)$, và cột cuối cho cả công thức:

| $p$ | $q$ | $p \vee q$ | $p \wedge q$ | $\neg(p \wedge q)$ | $(p \vee q) \wedge \neg(p \wedge q)$ |
| --- | --- | --- | --- | --- | --- |
| T | T | T | T | F | F |
| T | F | T | F | T | T |
| F | T | T | F | T | T |
| F | F | F | F | T | F |

Công thức đúng khi và chỉ khi $p$ và $q$ có giá trị chân lý khác nhau. Phép nối này có tên riêng là phép tuyển loại trừ, và @exr:stmt-xor nghiên cứu nó.
:::

Phương pháp của ví dụ trên là máy móc, nên một chương trình có thể thực hiện nó. Chương trình cần các chữ của công thức và một cách tìm giá trị chân lý của công thức ở một hàng.

::: algorithm alg:truth-table (Bảng chân trị của một công thức)
1. gọi $p_1, \dots, p_n$ là các chữ của công thức $A$, theo thứ tự
2. với $r = 0, 1, \dots, 2^n - 1$
3. | với $i = 1, \dots, n$: gán cho $p_i$ giá trị T nếu bit thứ $i$ của $r$, đếm từ trái sang trong $n$ bit, bằng 0, và giá trị F nếu bit đó bằng 1
4. | tính giá trị chân lý của $A$ từ giá trị của các chữ, đi từ trong ra ngoài
5. | in ra hàng đó
:::

Hàm Go trong các ví dụ của tập sách này tạo các hàng ở bước 3 theo thứ tự của sách. Bit 0 ứng với T, nên hàng đầu tiên $r = 0$ có mọi chữ đều đúng.

```go file=examples/F1/truthtable/truthtable.go region=rows
n := len(letters)
v := make(map[string]bool, n)
for r := 0; r < 1<<n; r++ { // the rows 0, 1, ..., 2^n - 1
    for i, name := range letters {
        bit := (r >> (n - 1 - i)) & 1 // bit i of r, from the left
        v[name] = bit == 0            // 0 stands for T, 1 for F
    }
    visit(v)
}
```

Giá trị chân lý của một công thức ở một hàng có được từ bảng của các phép nối, áp dụng cho các phần của nó. Chương trình lưu một công thức dưới dạng một cây, với một phép nối ở mỗi nhánh và một chữ ở mỗi lá, và nó đọc cây từ các lá đi lên:

```go file=examples/F1/truthtable/truthtable.go region=eval
switch f.Op {
case "var":
    return v[f.Name]
case "~":
    return !f.Left.Eval(v)
case "&":
    return f.Left.Eval(v) && f.Right.Eval(v)
case "|":
    return f.Left.Eval(v) || f.Right.Eval(v)
case "->":
    return !f.Left.Eval(v) || f.Right.Eval(v) // false only for T -> F
default: // "<->"
    return f.Left.Eval(v) == f.Right.Eval(v)
}
```

Gói này cũng đọc được một công thức viết dưới dạng văn bản, như `(p | q) & ~(p & q)`, và in ra bảng của nó. Các bài kiểm thử của gói kiểm tra các bảng và các luật của chương này.

## Từ ngữ thường ngày và ký hiệu của chúng

Tiếng Việt có nhiều từ cho ba phép nối. “Nhưng”, “mặc dù” và “trong khi” có nghĩa là “và” trong toán học: chúng thêm một sắc thái tương phản, và sự tương phản đó không ảnh hưởng đến giá trị chân lý. “Không $p$ và cũng không $q$” nghĩa là $\neg p \wedge \neg q$.

::: example ex:stmt-translate (Từ lời nói sang ký hiệu)
Gọi $p$ là “trời lạnh” và $q$ là “trời mưa”.

1. “Trời lạnh nhưng không mưa” là $p \wedge \neg q$.
2. “Trời không lạnh và cũng không mưa” là $\neg p \wedge \neg q$.
3. “Trời không vừa lạnh vừa mưa” là $\neg(p \wedge q)$.
4. “Trời lạnh hoặc mưa, nhưng không phải cả hai” là công thức của @ex:stmt-xor-table.

Câu thứ hai và câu thứ ba khác nhau. Vào một ngày lạnh và khô, câu thứ ba đúng còn câu thứ hai sai.
:::

::: pitfall pit:stmt-inclusive-or
Trong lời nói hằng ngày, “hoặc” thường có nghĩa là “một trong hai, nhưng không phải cả hai”: “bạn có thể uống trà hoặc cà phê”. Trong toán học, “hoặc” luôn bao gồm cả trường hợp cả hai cùng đúng. Mệnh đề “$6$ là số chẵn hoặc $6$ chia hết cho 3” đúng, và nó đúng vì cả hai phần đều đúng. Người viết nào muốn nói phép tuyển loại trừ thì thêm cụm “nhưng không phải cả hai”.
:::

::: pitfall pit:stmt-negate-inequality
Phủ định của “$a > b$” là “$a \le b$”, không phải “$a < b$”. Với hai số thực, đúng một trong ba mệnh đề $a < b$, $a = b$, $a > b$ là đúng, và phủ định phải bao gồm cả hai trường hợp còn lại. Tương tự, với một số nguyên $n$, phủ định của “$n$ là số dương” là “$n$ bằng 0 hoặc là số âm”, không phải “$n$ là số âm”.
:::

::: check chk:stmt-not-and-or
1. Gọi $p$ là “$5 < 3$” và $q$ là “$5$ là số lẻ”. Tìm giá trị chân lý của $\neg p$, $p \wedge q$, $p \vee q$ và $\neg p \wedge \neg q$.
2. Bảng chân trị của một công thức có các chữ $p$, $q$, $r$, $s$ có bao nhiêu hàng? Hãy viết ba hàng đầu và hàng cuối của nó.
3. Hãy viết bảng của $\neg p \vee q$.
4. Với một số thực $x$, hãy viết “$1 \le x \le 2$” bằng các phép nối và hai mệnh đề $x < 1$ và $x > 2$. Sau đó viết phủ định của nó theo cùng cách đó.
:::

---
title: "Các đối tượng Catalan"
source: content/D11-olympiad-combinatorics/07-bijections/02-bij-catalan.md
source_hash: "4a08ce94"
translator: agent
reviewed_by: ""
---

D1 Chương 7 định nghĩa [[catalan-number|số Catalan]] $C_n$ là số cây nhị phân có $n$ nút (@def:catalan-number). Chương đó chỉ ra rằng $C_n$ cũng đếm các đường Dyck độ dài $2n$ (@prop:gf-dyck-count), các cách đặt dấu ngoặc của một tích $n + 1$ thừa số, và các phép tam giác phân của một đa giác lồi có $n + 2$ đỉnh (@prop:gf-triangulations). Mỗi chứng minh cắt một đối tượng thành hai đối tượng nhỏ hơn của cùng họ và tìm ra hệ thức truy hồi @eq:gf-catalan-rule. Hệ thức truy hồi chứng minh rằng các số đếm bằng nhau, nhưng nó không cho biết đường đi nào ứng với phép tam giác phân nào. Mục này đưa ra các ánh xạ trực tiếp, rồi đếm các đường Dyck mà hoàn toàn không cần hệ thức truy hồi.

## Bốn họ, một đối tượng

Lấy một đa giác lồi với các đỉnh $0, 1, \dots, n + 1$ theo thứ tự quanh nó, và gọi cạnh từ $0$ đến $n + 1$ là cạnh đáy. Trong một phép tam giác phân, cạnh đáy nằm trong đúng một tam giác. Gọi $k$ là đỉnh thứ ba của nó. Tam giác cắt ra đa giác $0, 1, \dots, k$ ở cạnh trái và đa giác $k, \dots, n + 1$ ở cạnh phải, và các tam giác khác tam giác phân hai đa giác nhỏ hơn này. Một đa giác có hai đỉnh là một cạnh đơn, không có tam giác nào.

Gửi tam giác nằm trên cạnh đáy đến gốc của một cây nhị phân. Cây con trái của nó là cây của đa giác bên trái, và cây con phải là cây của đa giác bên phải. Đây là cây đối ngẫu của hình mở đầu. Mỗi tam giác cho một nút, nên một phép tam giác phân của một đa giác có $n + 2$ đỉnh cho một cây có $n$ nút. Ánh xạ ngược đọc gốc trước. Nếu cây con trái có $\ell$ nút, đỉnh thứ ba của tam giác nằm trên cạnh đáy là $k = \ell + 1$, và hai cây con cho các phép tam giác phân của các đa giác $0, \dots, k$ và $k, \dots, n + 1$. Cả hai ánh xạ đều hoạt động bằng quy nạp theo $n$, và mỗi ánh xạ hoàn tác ánh xạ kia.

Các cách đặt dấu ngoặc khớp vào cùng bức tranh. Viết các chữ cái $a, b, c, \dots$ trên các cạnh từ $0$ đến $1$, từ $1$ đến $2$, và cứ thế, đến cạnh từ $n$ đến $n + 1$. Rồi đi lên từ các tam giác nhỏ đến cạnh đáy: khi một tam giác có các tích $X$ và $Y$ trên cạnh trái và cạnh phải, viết $(XY)$ lên cạnh thứ ba của nó. Mỗi đường chéo nhận tích của các chữ cái trên các cạnh mà nó cắt ra, và cạnh đáy nhận một cách đặt dấu ngoặc của toàn bộ tích. Đây là ánh xạ từ cây sang cách đặt dấu ngoặc của D1 Chương 7, với các lá của cây nằm trên các cạnh của đa giác. @fig:bij-catalan-family cho thấy cả bốn họ với $n = 3$, trong các cột khớp nhau qua các ánh xạ.

::: figure fig:bij-catalan-family {fig=d11-bij-catalan-family}
Năm đối tượng Catalan của mỗi loại với $n = 3$. Mỗi cột chứa một đường Dyck độ dài 6, cây nhị phân của nó, cách đặt dấu ngoặc của $abcd$ của nó, và phép tam giác phân của một ngũ giác của nó. Các đỉnh của mỗi ngũ giác là $0, 1, 2, 3, 4$ tính từ góc dưới bên trái, theo chiều kim đồng hồ, và cạnh đáy là cạnh dưới.
:::

Một song ánh cũng là một thuật toán, và một chương trình có thể kiểm tra nó trên mọi trường hợp nhỏ. Chương trình `examples/D11/catalan` dựng cây của một từ Dyck, phép tam giác phân của một cây và cây của một phép tam giác phân. Bước trung tâm của nó cắt một từ Dyck tại lần trở về trục đầu tiên, như trong chứng minh của @prop:gf-dyck-count:

```go file=examples/D11/catalan/catalan.go region=parse
if w == "" {
    return nil
}
h := 0
for i, c := range w {
    if c == 'U' {
        h++
    } else {
        h--
    }
    if h == 0 { // the first return: w = U w[1:i] D w[i+1:]
        return &Tree{L: Parse(w[1:i]), R: Parse(w[i+1:])}
    }
}
```

Các phép thử chạy qua cả 16796 từ Dyck độ dài 20. Với mỗi từ, chúng kiểm tra rằng cây cho lại từ đó và rằng phép tam giác phân có $n$ tam giác với các đường chéo không cắt nhau. Chúng cũng kiểm tra rằng không phép tam giác phân nào xuất hiện hai lần, và rằng phép tam giác phân cho lại cùng cây.

## Bổ đề vòng

Chương 5 đã chứng minh một bổ đề vòng cho các số nguyên có tổng 1 quanh một vòng tròn: đúng một điểm xuất phát cho các tổng riêng đều dương (@lem:php-cycle). Khi mọi số đều nhiều nhất là 1, cùng lập luận đếm được các điểm xuất phát tốt với mọi tổng dương.

Cho $x_0, x_1, \dots, x_{m-1}$ là các số nguyên quanh một vòng tròn, với các chỉ số lấy theo môđun $m$. Một điểm xuất phát $s$ là tốt khi $m$ tổng riêng $x_s$, $x_s + x_{s+1}$, ..., $x_s + \dots + x_{s+m-1}$ đều dương. Đặt $P_0 = 0$ và $P_j = x_0 + \dots + x_{j-1}$, và mở rộng cho mọi số nguyên $j$ bằng $P_{j+m} = P_j + k$, trong đó $k$ là tổng của các $x_i$. Như trong Chương 5, các tổng riêng từ $s$ là $P_{s+j} - P_s$ với $j = 1, \dots, m$. @fig:bij-cycle-lemma vẽ bước đi $P_0, P_1, P_2, \dots$ cho một dãy với $m = 7$ và $k = 3$.

::: figure fig:bij-cycle-lemma {fig=d11-bij-cycle-lemma}
Bước đi của các tổng riêng của $1, -1, 1, 1, -1, 1, 1$, đi hai vòng quanh vòng tròn. Sau một vòng, bước đi cao hơn 3 đơn vị. Các điểm xuất phát tốt là $s = 2, 5, 6$, những vị trí trong vòng thứ nhất nơi bước đi ở mức của nó lần cuối cùng. Các đường nét đứt cho thấy bước đi ở trên mỗi điểm đó.
:::

::: theorem thm:bij-cycle-lemma (Bổ đề vòng)
Cho $x_0, \dots, x_{m-1}$ là các số nguyên quanh một vòng tròn, mỗi số nhiều nhất là 1, với tổng $k \ge 1$. Khi đó đúng $k$ trong $m$ điểm xuất phát là tốt [@dvoretzky1947].
:::

::: proof
Một điểm xuất phát $s$ là tốt khi và chỉ khi $P_t > P_s$ với mọi $t > s$. Điều kiện với $s < t \le s + m$ là định nghĩa. Với $t$ lớn hơn, nó suy ra bằng quy nạp theo $t$, vì $P_t = P_{t-m} + k > P_{t-m}$ và $t - m > s$. Vậy ta có thể coi mọi số nguyên $s$ là điểm xuất phát, và các điểm xuất phát $s$ và $s + m$ cùng tốt hoặc cùng không tốt.

Vì $P_{j+m} = P_j + k$ với $k \ge 1$, bước đi tiến tới $+\infty$ về bên phải và tới $-\infty$ về bên trái. Vậy với mỗi số nguyên $v$, tập các chỉ số $t$ với $P_t \le v$ khác rỗng và có phần tử lớn nhất. Gọi nó là $t(v)$. Khi đó $P_{t(v)+1} > v$, và một bước đi lên nhiều nhất 1, nên $P_{t(v)} \ge P_{t(v)+1} - 1 \ge v$. Do đó $P_{t(v)} = v$, và $P_t > v$ với mọi $t > t(v)$. Vậy $t(v)$ là một điểm xuất phát tốt. Ngược lại, nếu $s$ là một điểm xuất phát tốt, thì $s$ là chỉ số cuối cùng với $P_t \le P_s$, nên $s = t(P_s)$.

Vậy các điểm xuất phát tốt là các chỉ số $t(v)$, mỗi số nguyên $v$ một chỉ số. Các mức khác nhau cho các điểm xuất phát khác nhau, và $t(v) < t(v + 1)$, vì $P_t \le v$ kéo theo $P_t \le v + 1$. Ngoài ra $t(v + k) = t(v) + m$, vì bước đi sau $m$ bước là cùng bước đi đó được dời lên $k$. Gọi $t(v_0)$ là điểm xuất phát tốt nhỏ nhất với $t(v_0) \ge 0$. Khi đó $t(v_0 - 1) < 0$, nên $t(v_0 + k - 1) = t(v_0 - 1) + m < m$, trong khi $t(v_0 + k) = t(v_0) + m \ge m$. Vậy các điểm xuất phát tốt trong $0, 1, \dots, m - 1$ đúng là $t(v_0), \dots, t(v_0 + k - 1)$, và có $k$ điểm như vậy.
:::

Điều kiện mỗi $x_i$ nhiều nhất là 1 được dùng một lần, cho bước từ $P_{t(v)+1}$ xuống $P_{t(v)}$. Không thể bỏ nó: dãy $3, -1$ có tổng 2, nhưng chỉ điểm xuất phát 0 là tốt. Với tổng $k = 1$, điều kiện không cần thiết, và định lý trở thành @lem:php-cycle.

## Đếm các từ tốt

Bổ đề vòng đếm các điểm xuất phát tốt trên một vòng tròn. Để đếm các từ tốt, ta đếm các cặp, như trong Chương 6.

::: proposition prop:bij-good-words (Các từ có tổng riêng dương)
Cho $a > b \ge 0$. Trong $\binom{a+b}{a}$ từ gồm $a$ chữ $+1$ và $b$ chữ $-1$, có đúng
$$ \frac{a - b}{a + b} \binom{a + b}{a} $$
từ có mọi tổng riêng dương.
:::

::: proof
Đặt $m = a + b$, và gọi một từ là tốt khi mọi tổng riêng của nó dương, tức là khi điểm xuất phát 0 là tốt. Đếm các cặp $(x, s)$, trong đó $x$ là một từ gồm $a$ chữ $+1$ và $b$ chữ $-1$, và $s$ là một điểm xuất phát tốt của $x$ khi đọc quanh một vòng tròn. Mỗi từ có tổng $a - b \ge 1$, nên theo @thm:bij-cycle-lemma có $(a - b) \binom{a+b}{a}$ cặp.

Gửi cặp $(x, s)$ đến từ $y = x_s x_{s+1} \cdots x_{s+m-1}$, phép xoay của $x$ bắt đầu tại $s$. Khi đó $y$ là tốt. Với một từ tốt $y$ và mỗi $s$ trong $0, \dots, m - 1$, có đúng một từ $x$ mà phép xoay từ $s$ của nó là $y$, và $s$ là một điểm xuất phát tốt của $x$ đó. Vậy ánh xạ là $m$ đối 1 lên các từ tốt, và số từ tốt là $(a - b) \binom{a+b}{a} / m$.
:::

Chứng minh không bao giờ hỏi $m$ phép xoay của một từ có khác nhau hay không. Từ $+1, +1, -1, +1, +1, -1$ chỉ có ba phép xoay khác nhau, nhưng số cặp vẫn đúng, vì các cặp ghi lại điểm xuất phát $s$ chứ không chỉ từ đã xoay. Mệnh đề này là định lý lá phiếu của D1 Chương 3 (@thm:ballot): một cuộc kiểm phiếu trong đó $A$ luôn dẫn trước ngặt là một từ tốt, với $+1$ cho một phiếu bầu $A$. D1 chứng minh nó bằng nguyên lý phản xạ. Bổ đề vòng cho một chứng minh thứ hai, và nó mở rộng được cho các bước có độ lớn khác, nơi không có phép phản xạ nào dùng được.

::: example ex:bij-catalan-rotation (Các số Catalan bằng phép xoay)
Lấy $a = n + 1$ và $b = n$. Một từ tốt bắt đầu bằng $+1$, và phần còn lại của nó có các tổng riêng ít nhất là 0 và tổng 0. Vậy phần còn lại là một đường Dyck độ dài $2n$, với $+1$ cho $U$ và $-1$ cho $D$, và mỗi đường Dyck xuất hiện một lần. Theo @prop:bij-good-words,
$$ C_n = \frac{1}{2n + 1} \binom{2n + 1}{n} = \frac{1}{2n + 1} \cdot \frac{(2n + 1)!}{n! \, (n + 1)!} = \frac{1}{n + 1} \binom{2n}{n} . $$
Đây là chứng minh thứ ba của công thức Catalan @thm:catalan-formula, sau hàm sinh và phép phản xạ của D1. Với $n = 2$, $\binom{5}{2} = 10$ từ chia thành 2 lớp gồm 5 phép xoay, và các từ tốt là $+1 +1 -1 +1 -1$ và $+1 +1 +1 -1 -1$, các đường Dyck $UDUD$ và $UUDD$ với $+1$ ở đầu.
:::

Cùng phép đếm áp dụng cho các cây trong đó mỗi nút có $r$ con. Đọc cây theo một thứ tự cố định và viết $1$ cho mỗi lá và $1 - r$ cho mỗi nút trong. Tổng là 1, và một điểm xuất phát tốt chọn ra một cây từ mỗi lớp các phép xoay. @exr:bij-ternary thực hiện điều này với $r = 3$. G. N. Raney đã dùng bổ đề vòng theo cách này để tìm các hệ số của nghịch đảo của một chuỗi lũy thừa [@raney1960].

::: check chk:bij-catalan
1. Trong @fig:bij-catalan-family, tìm phép tam giác phân của đường đi $UUDDUD$ và kiểm tra rằng cạnh từ 0 đến 2 mang tích $(ab)$.
2. Tìm các điểm xuất phát tốt của $1, 1, -1, 1, -1, 1$ và kiểm tra @thm:bij-cycle-lemma.
3. Có bao nhiêu từ gồm bốn chữ $+1$ và hai chữ $-1$ có mọi tổng riêng dương? Liệt kê chúng.
:::

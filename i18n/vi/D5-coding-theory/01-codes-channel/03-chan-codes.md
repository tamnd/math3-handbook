---
title: "Mã và khả năng sửa lỗi của chúng"
source: content/D5-coding-theory/01-codes-channel/03-chan-codes.md
source_hash: "c08c6b7c"
translator: agent
reviewed_by: ""
---

::: definition def:chan-block-code (Mã khối)
Cho $A$ là một bảng chữ cái có $q \ge 2$ chữ cái và cho $n \ge 1$. Một **mã khối** độ dài $n$ trên $A$ là một tập con khác rỗng $C \subseteq A^n$. Các phần tử của nó là các **từ mã**. Ta gọi $C$ là mã nhị phân khi $q = 2$, và là mã $q$-phân trong trường hợp tổng quát.
:::

::: lean def:chan-block-code
:::

Bên gửi ánh xạ một-một $M$ thông điệp lên $M$ từ mã. Kênh giao một từ $y \in A^n$, và bên nhận phải đoán từ mã.

::: definition def:chan-min-distance (Khoảng cách tối thiểu)
**Khoảng cách tối thiểu** của một mã $C$ có ít nhất hai từ mã là
$$ d(C) = \min \{ d(c, c') : c, c' \in C, \ c \ne c' \} . $$
Một mã độ dài $n$ có $M$ từ mã và khoảng cách tối thiểu $d$ trên $q$ chữ cái là một mã $(n, M, d)_q$, hoặc một mã $(n, M, d)$ khi $q = 2$.
:::

::: lean def:chan-min-distance
:::

Mã lặp $\{000, 111\}$ là một mã $(3, 2, 3)$, và mã mà phép tìm kiếm tìm được ở độ dài 6 là một mã $(6, 8, 3)$. Mã Hamming của A1 là một mã $(7, 16, 3)$: phép thử của gói chương trình kiểm tra cả 120 cặp từ của nó. Mã chẵn lẻ của A1 (@ex:parity-code), gồm các từ độ dài 3 có một số chẵn chữ số 1, là một mã $(3, 4, 2)$.

::: definition def:chan-rate (Tốc độ và khoảng cách tương đối)
**Tốc độ của mã** $C$ độ dài $n$ có $M$ từ mã trên $q$ chữ cái là $R = (\log_q M)/n$. **Khoảng cách tương đối** của nó là $\delta = d(C)/n$.
:::

::: lean def:chan-rate
:::

Một mã có $M = q^k$ từ mã mang $k$ chữ cái của thông điệp trong $n$ chữ cái, nên $R = k/n$. Mã Hamming có tốc độ $4/7$ và khoảng cách tương đối $3/7$. Ta muốn cả $R$ và $\delta$ đều gần 1, và Chương 4 chỉ ra rằng điều đó không thể xảy ra.

## Giải mã theo từ mã gần nhất

::: definition def:chan-nearest (Giải mã theo từ mã gần nhất)
Cho $C \subseteq A^n$ là một mã. Phép **giải mã theo từ mã gần nhất** đưa một từ nhận được $y \in A^n$ về một từ mã $c \in C$ có $d(y, c)$ nhỏ nhất có thể. Khi nhiều từ mã cùng gần nhất, bộ giải mã có thể báo thất bại hoặc chọn một từ theo một quy tắc cố định.
:::

::: lean def:chan-nearest
:::

Quy tắc này giả sử rằng ít lỗi có khả năng xảy ra hơn nhiều lỗi, và @sec:chan-channel chỉ ra khi nào điều đó đúng.

::: algorithm alg:chan-nearest (Giải mã theo từ mã gần nhất bằng tìm kiếm)
1. đặt $b \leftarrow$ không có và $\mathit{best} \leftarrow \infty$
2. với mỗi từ mã $c_i$ của $C$, theo thứ tự
3. | tính $e = d(c_i, y)$
4. | nếu $e < \mathit{best}$, đặt $b \leftarrow i$, $\mathit{best} \leftarrow e$ và đánh dấu $b$ là duy nhất
5. | ngược lại, nếu $e = \mathit{best}$, đánh dấu $b$ là không duy nhất
6. trả về $b$ và dấu của nó
:::

::: lean alg:chan-nearest
:::

```go file=examples/D5/channel/channel.go region=nearest
bestDist := math.MaxInt
for i, c := range code {
    d := Dist(c, y)
    if d < bestDist {
        best, bestDist, unique = i, d, true
    } else if d == bestDist {
        unique = false
    }
}
return best, unique
```

## Phát hiện và sửa lỗi

Một mã $C$ phát hiện được $s$ lỗi nếu một từ mã bị thay đổi ở ít nhất 1 và nhiều nhất $s$ vị trí không bao giờ là một từ mã. Phép giải mã theo từ mã gần nhất sửa được $t$ lỗi nếu, mỗi khi $d(y, c) \le t$ với một $c \in C$ nào đó, từ mã $c$ là từ mã gần $y$ nhất duy nhất.

::: theorem thm:chan-correct-detect (Phát hiện và sửa lỗi)
Cho $C$ là một mã có khoảng cách tối thiểu $d$.

1. Nếu $d \ge s + 1$ thì $C$ phát hiện được $s$ lỗi.
2. Nếu $d \ge 2t + 1$ thì phép giải mã theo từ mã gần nhất sửa được $t$ lỗi.
:::

::: proof
Với phần 1, cho $y$ khác $c \in C$ ở $i$ vị trí, $1 \le i \le s$. Khi đó $y \ne c$ và $d(y, c) \le s < d$, nên $y \notin C$.

Với phần 2, cho $d(y, c) \le t$ và cho $c' \ne c$ là một từ mã khác. Bất đẳng thức tam giác cho
$$ 2t + 1 \le d(c, c') \le d(c, y) + d(y, c') \le t + d(y, c') , $$
nên $d(y, c') \ge t + 1 > d(y, c)$.
:::

::: lean thm:chan-correct-detect
:::

Vậy các quả cầu $B(c, t)$ với $c \in C$ không giao nhau, và bộ giải mã đưa mỗi quả cầu về tâm của nó, như trong @fig:chan-balls. Cả hai cận đều chặt: $d$ lỗi có thể biến một từ mã thành một từ mã khác, và $t$ lỗi với $2t \ge d$ có thể dừng ở giữa đường (@exr:chan-correct-sharp).

::: figure fig:chan-balls {fig=d5-chan-balls width=1}
Các từ mã (dấu chấm) cách nhau ít nhất $2t + 1$ có các quả cầu bán kính $t$ rời nhau. Một từ $y$ có nhiều nhất $t$ lỗi vẫn nằm trong quả cầu của từ mã đã gửi. Các từ trong vùng xám cách mọi từ mã hơn $t$.
:::

::: example ex:chan-no-six (Không mã nào độ dài 6 mang được 4 bit qua một lỗi)
Một mã nhị phân độ dài 6 có 16 từ mã và sửa được một lỗi thì có $d \ge 3$, như @sec:chan-opening đã chỉ ra. 16 quả cầu bán kính 1 của nó không giao nhau, và mỗi quả cầu chứa $V_2(6, 1) = 7$ từ. Như vậy cần 112 từ, nhưng chỉ có $2^6 = 64$ từ. Với độ dài 7, $16 \cdot 8 = 2^7$, nên các quả cầu của mã Hamming lấp đầy tất cả các từ độ dài 7. Chương 3 gọi các mã như vậy là mã hoàn hảo.
:::

::: example ex:chan-detect-correct (Mỗi mã làm được gì)
Mã chẵn lẻ có $d = 2$, nên nó phát hiện được một lỗi và không sửa được lỗi nào, như A1 đã thấy. Mã Hamming có $d = 3$, nên nó phát hiện được hai lỗi hoặc sửa được một lỗi, nhưng không làm được cả hai cùng lúc. Hai lỗi biến $0000000$ thành $1100000$, không phải là một từ mã, nên chúng bị phát hiện. Nhưng bộ giải mã đưa $1100000$ về từ mã $1110000$, và kết quả đó sai.
:::

## Ký hiệu bị xóa

Một số kênh làm mất một chữ cái, và bên nhận thấy một dấu $?$ ở chỗ của nó, tức là một ký hiệu bị xóa. Bên nhận biết các ký hiệu bị xóa nằm ở đâu, nên chúng chỉ tốn bằng một nửa so với các lỗi.

::: proposition prop:chan-erasures (Lỗi và ký hiệu bị xóa)
Cho $C$ có khoảng cách tối thiểu $d$. Giả sử một từ mã $c$ được gửi, $e$ vị trí của nó bị xóa, và nhiều nhất $t$ vị trí trong các vị trí còn lại bị sai, trong đó $2t + e \le d - 1$. Khi đó $c$ là từ mã duy nhất gần $y$ nhất trên các vị trí không bị xóa. Nói riêng, $C$ sửa được $e$ ký hiệu bị xóa khi $d \ge e + 1$.
:::

::: proof
Cho $d_S(u, v)$ đếm số vị trí mà ở đó $u$ và $v$ khác nhau trong tập $S$ gồm $n - e$ vị trí không bị xóa. Với các từ mã $c \ne c'$, có nhiều nhất $e$ vị trí mà chúng khác nhau nằm ngoài $S$, nên $d_S(c, c') \ge d - e \ge 2t + 1$. Khoảng cách $d_S$ thỏa mãn bất đẳng thức tam giác, nên chứng minh phần 2 của @thm:chan-correct-detect áp dụng được cho $d_S$.
:::

::: lean prop:chan-erasures
:::

Mã Hamming sửa được hai ký hiệu bị xóa, hoặc một lỗi, nhưng không phải lúc nào cũng sửa được một lỗi kèm một ký hiệu bị xóa. Gửi $0000000$, xóa bit 1 và lật bit 2. Trên các vị trí không bị xóa, từ nhận được $?100000$ khác $0000000$ ở một vị trí và khác $1110000$ ở một vị trí. Hàm `NearestErasures` của gói chương trình giải mã theo cách này.

::: check chk:chan-codes
1. Tìm tốc độ, khoảng cách tối thiểu và khoảng cách tương đối của mã $(6, 8, 3)$ trong @sec:chan-opening.
2. Một mã có khoảng cách tối thiểu 7. Liệt kê các cặp $(t, e)$ với $t \ge 1$ mà @prop:chan-erasures cho phép.
3. Vì sao không mã nào có hai từ mã ở khoảng cách 4 sửa được hai lỗi?
:::

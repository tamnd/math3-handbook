---
title: Hải ly bận rộn
source: content/F5-computability/02-turing-machines/07-turm-busy-beaver.md
source_hash: "1d610291"
translator: agent
reviewed_by: ""
---

Mọi máy Turing với $n$ trạng thái và hai ký hiệu đều viết ra được, và chúng chỉ có hữu hạn. Một số máy dừng trên băng trống và một số thì không. Trong các máy dừng, có một máy chạy lâu nhất, và có một máy để lại nhiều chữ số $1$ nhất. Radó hỏi lâu bao nhiêu và nhiều bao nhiêu, và các câu trả lời tăng nhanh hơn mọi hàm tính được [@rado1962]. Mục này định nghĩa hai hàm đó và tính chúng với $n \le 3$ bằng một phép tìm kiếm.

## Hai hàm của $n$

Các máy của Radó có các trạng thái $A, B, C, \dots$, tất cả là $n$ trạng thái, và một trạng thái dừng $H$, và bảng chữ cái băng $\{ \sqcup, 1 \}$. Mỗi hàng trong $2n$ hàng, một hàng cho mỗi trạng thái và ký hiệu, viết một ký hiệu, dịch sang trái hoặc sang phải, và đi tới một trong $n + 1$ trạng thái. Bước đi vào $H$ cũng được đếm, và nó viết và dịch như các bước khác. Vậy bảng là toàn phần, và máy dừng khi nó đi vào $H$. Mỗi hàng chọn được theo $2 \cdot 2 \cdot (n + 1)$ cách, nên có
$$ \bigl(4(n + 1)\bigr)^{2n} $$ {#eq:turm-beaver-count}
máy với $n$ trạng thái: $64$ với $n = 1$, $20\,736$ với $n = 2$ và $16\,777\,216$ với $n = 3$.

::: definition def:turm-busy-beaver (Các hàm hải ly bận rộn)
Cho $n \ge 1$. Xét các máy với $n$ trạng thái ở trên mà dừng khi được khởi động trong $A$ trên băng trống. Trong các máy đó, $\Sigma(n)$ là số lớn nhất các chữ số $1$ còn lại trên băng lúc dừng, và $S(n)$ là số bước lớn nhất trước khi dừng. Hàm $n \mapsto \Sigma(n)$ là **hàm hải ly bận rộn**. Chữ $\Sigma$ ở đây là một hàm của $n$, không phải bảng chữ cái đầu vào $\Sigma$ của @def:turm-machine.
:::

::: lean def:turm-busy-beaver
:::

Cả hai đều xác định với mọi $n$: máy có hàng đầu tiên đi tới $H$ dừng sau $1$ bước, và có hữu hạn máy, nên mỗi giá trị lớn nhất được lấy trên một tập hữu hạn khác rỗng. Một máy để lại $\Sigma(n)$ chữ số một thì viết mỗi chữ số đó trong một bước riêng, nên $\Sigma(n) \le S(n)$. Với một trạng thái, máy $A, \sqcup \mapsto 1, \mathrm{R}, H$ cho $\Sigma(1) = S(1) = 1$; một máy với một trạng thái mà hàng đầu tiên không đi tới $H$ thì quay lại $A$ mãi mãi, vì nó chỉ gặp các ký hiệu trống.

## Một phép tìm kiếm

Để tìm $\Sigma(n)$ và $S(n)$, ta chạy mọi máy. Khó khăn là các máy không dừng: phép tìm kiếm không thể chờ chúng mãi mãi. Vậy nó chạy mỗi máy nhiều nhất $N$ bước.

::: algorithm alg:turm-busy-beaver (Tìm kiếm trong các máy với $n$ trạng thái)
1. đầu vào: $n \ge 1$ và một cận $N$ cho số bước
2. $\sigma \leftarrow 0$, $s \leftarrow 0$
3. với mỗi bảng trong $\bigl(4(n + 1)\bigr)^{2n}$ bảng: chạy máy từ $A$ trên băng trống nhiều nhất $N$ bước. Nếu nó đi vào $H$ sau $t$ bước với $k$ chữ số một trên băng thì đặt $\sigma \leftarrow \max(\sigma, k)$ và $s \leftarrow \max(s, t)$
4. trả về $\sigma$ và $s$, với một máy cho mỗi giá trị
:::

Đầu ra là một cận dưới: $\sigma \le \Sigma(n)$ và $s \le S(n)$. Nó đúng bằng giá trị khi mỗi máy chưa dừng sau $N$ bước không bao giờ dừng, và phép tìm kiếm không kiểm tra điều đó. Hàm Go `Search` thực hiện @alg:turm-busy-beaver. Vòng lặp trong của nó giữ băng như một mảng $2N + 3$ ô và đếm các chữ số $1$ khi nó viết chúng:

```go file=examples/F5/tm/beaver.go region=beaver
// run runs the machine on the blank tape for at most limit steps, and returns
// the steps, the ones on the tape at the end, and whether it halted.
func (b BB) run(limit int, tape []uint8) (steps, ones int, halted bool) {
    clear(tape)
    pos, q := len(tape)/2, 0
    for steps < limit {
        i := 2*q + int(tape[pos])
        ones += int(b.W[i]) - int(tape[pos])
        tape[pos] = b.W[i]
        pos += int(b.M[i])
        q = int(b.N2[i])
        steps++
        if q == b.N {
            return steps, ones, true
        }
    }
    return steps, ones, false
}
```

Với $N = 50$, phép tìm kiếm tìm được $\Sigma(2) \ge 4$ và $S(2) \ge 6$ trong $9784$ máy dừng, và $\Sigma(3) \ge 6$ và $S(3) \ge 21$ trong $7\,571\,840$ máy, trong vài giây. @fig:turm-busy-beaver chạy hai máy vô địch với ba trạng thái.

::: figure fig:turm-busy-beaver {fig=f5-turm-busy-beaver width=1.0}
Các máy vô địch với ba trạng thái dưới dạng biểu đồ không-thời gian, thời gian đi xuống. Một ô được tô chứa $1$, và ô có khung ở dưới đầu đọc. Bên trái, một máy chạy lâu nhất, $21$ bước, nên $S(3) = 21$; nó để lại $4$ chữ số một. Bên phải, một máy để lại $6$ chữ số một, nên $\Sigma(3) = 6$, sau $14$ bước. Các bảng ở bên phải các biểu đồ.
:::

Để chứng minh rằng các cận là các giá trị, ta phải chỉ ra rằng mọi máy chạy quá $50$ bước đều chạy mãi mãi. Lin làm điều này với $n = 3$, bằng một chương trình xếp các máy còn lại theo các mẫu của lần chạy của chúng và kiểm tra bằng tay vài máy còn sót lại [@lin1965]. Brady làm điều đó với $n = 4$ [@brady1983]. Các giá trị đã biết là

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $\Sigma(n)$ | $1$ | $4$ | $6$ | $13$ | $4098$ |
| $S(n)$ | $1$ | $6$ | $21$ | $107$ | $47\,176\,870$ |

Các giá trị $\Sigma(5)$ và $S(5)$ được xác định năm 2024 bởi một dự án cộng tác, bbchallenge, dự án này chứng minh rằng mọi máy còn lại với năm trạng thái đều không bao giờ dừng, với chứng minh được kiểm tra trong Coq [@bbchallenge2026]. Máy chạy lâu nhất, do Marxen và Buntrock tìm ra năm 1989, để lại $4098$ chữ số một. Với $n = 6$ có những máy có số bước là một tháp lũy thừa của $2$ cao đến mức không thể viết ra trong hệ thập phân, và không ai biết $\Sigma(6)$ hay $S(6)$.

## Vì sao không chương trình nào tính được $\Sigma$

Phép tìm kiếm hoạt động với mỗi $n$, vậy vì sao nó không thể chạy với mọi $n$? Vì không biết trước một cận $N$ nào. Với mỗi $N$ có những $n$ sao cho một máy nào đó với $n$ trạng thái dừng sau hơn $N$ bước, và phép tìm kiếm không thể phân biệt một máy dừng muộn với một máy không bao giờ dừng. Chương 6 chứng minh rằng điều này không thể khắc phục. $\Sigma(n)$ tăng nhanh hơn mọi hàm tính được, nên $\Sigma$ không tính được, và $S$ cũng vậy. Nếu nó tính được, một chương trình có thể chạy mỗi máy với $n$ trạng thái trong $S(n)$ bước và quyết định máy nào dừng, điều mà bài toán dừng của Chương 6 không cho phép. Bảng ở trên đã cho thấy sự tăng trưởng: từ $107$ lên $47\,176\,870$ chỉ trong một bước của $n$.

::: check chk:turm-busy-beaver
1. Đếm các máy với $2$ trạng thái theo @eq:turm-beaver-count. Vì sao $\Sigma(n) \le S(n)$?
2. Chạy máy $A, \sqcup \mapsto 1, \mathrm{R}, B$; $A, 1 \mapsto 1, \mathrm{L}, B$; $B, \sqcup \mapsto 1, \mathrm{L}, A$; $B, 1 \mapsto 1, \mathrm{R}, H$ trên băng trống. Nó mất bao nhiêu bước, và nó để lại bao nhiêu chữ số $1$?
3. Chứng minh rằng $\Sigma(n + 1) \ge \Sigma(n) + 1$: từ một máy với $n$ trạng thái để lại $\Sigma(n)$ chữ số một, dựng một máy với $n + 1$ trạng thái để lại thêm một chữ số một.
:::

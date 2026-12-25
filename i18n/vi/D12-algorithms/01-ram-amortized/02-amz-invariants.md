---
title: "Tính đúng: bất biến và biến thiên"
source: content/D12-algorithms/01-ram-amortized/02-amz-invariants.md
source_hash: "8c6d7cd9"
translator: agent
reviewed_by: ""
---

Hãy sắp xếp một hàng mười hai lá cờ theo màu: trước hết các lá đỏ, rồi các lá trắng, rồi các lá xanh. Bạn được nhìn mỗi lần một lá cờ và đổi chỗ hai lá cờ, và bạn muốn đi dọc theo hàng một lần. Hãy thử trên hàng R B W W R B W R B W R W trước khi đọc tiếp. Những sự kiện nào về hàng cờ vẫn đúng trong khi bạn làm? Và vì sao bạn phải xong?

Hai câu hỏi này là hai nửa của một chứng minh cho một vòng lặp. Một bất biến trả lời câu thứ nhất và cho câu trả lời đúng. Một biến thiên trả lời câu thứ hai và chứng minh rằng vòng lặp dừng.

## Bất biến

Một bất biến vòng lặp (@def:loop-invariant) là một phát biểu đúng trước lượt đầu tiên và được mỗi lượt giữ cho đúng. Một chứng minh bằng bất biến có ba phần:

1. khởi tạo: bất biến đúng trước lượt đầu tiên;
2. duy trì: nếu bất biến và điều kiện của vòng lặp đúng trước một lượt thì bất biến đúng sau lượt đó;
3. kết thúc: khi vòng lặp dừng, bất biến và phủ định của điều kiện cho kết quả.

Theo quy nạp trên số lượt, bất biến đúng sau mọi lượt. Nhưng phần thứ ba không nói gì về việc vòng lặp có dừng hay không. Một vòng lặp `while true: do nothing` giữ mọi bất biến và không cho kết quả nào.

## Biến thiên

::: definition def:amz-variant (Biến thiên vòng lặp)
Một **biến thiên vòng lặp** của một vòng lặp là một hàm $V$ của các biến của thuật toán, nhận giá trị trong $\mathbb{N}$, sao cho mỗi lượt qua vòng lặp làm giá trị của $V$ nhỏ đi.
:::

::: lean def:amz-variant
:::

Nếu $V$ có giá trị $V_0$ trước lượt đầu tiên thì sau $k$ lượt nó nhiều nhất là $V_0 - k$. Vì $V \geq 0$, vòng lặp thực hiện nhiều nhất $V_0$ lượt. Một số tự nhiên không thể giảm mãi, và đó là toàn bộ lập luận. Một biến thiên cũng thường cho một cận về chi phí. Nếu $V$ giảm ít nhất một nửa ở mỗi lượt thì vòng lặp thực hiện nhiều nhất $\lfloor \log_2 V_0 \rfloor + 1$ lượt khi $V \geq 1$.

Thuật toán Euclid (@alg:euclid) thay $(a, b)$ bằng $(b, a \bmod b)$ chừng nào $b \neq 0$. Bất biến của nó là $\gcd(a, b) = \gcd(a_0, b_0)$ với đầu vào $(a_0, b_0)$, và F1 đã chứng minh điều này ở @thm:euclid-algorithm. Biến thiên của nó là $b$.

::: proposition prop:amz-euclid-variant (Một biến thiên cho thuật toán Euclid)
Cho $a, b \in \mathbb{N}$. Trong @alg:euclid, số thứ hai $b$ là một biến thiên vòng lặp, nên vòng lặp dừng sau nhiều nhất $b$ lượt. Nếu $b \geq 1$ thì nó dừng sau nhiều nhất $2 \lfloor \log_2 b \rfloor + 2$ lượt.
:::

::: proof
Một lượt thay $b$ bằng $a \bmod b$, và $a \bmod b < b$ khi $b \geq 1$. Vậy $b$ là một biến thiên. Giờ hãy xét hai lượt, từ $(a, b)$ sang $(b, r)$ rồi sang $(r, b \bmod r)$, với $r = a \bmod b \geq 1$. Vì $b \geq r \geq 1$, @prop:div-euclid-halving cho $b \bmod r < b/2$. Vậy sau $2k$ lượt, số thứ hai nhỏ hơn $b/2^k$, nếu vòng lặp chưa dừng. Lấy $k = \lfloor \log_2 b \rfloor + 1$. Khi đó $b < 2^k$, nên số thứ hai nhỏ hơn 1, tức là bằng 0. Vòng lặp đã dừng sau nhiều nhất $2k$ lượt.
:::

::: lean prop:amz-euclid-variant
:::

Với $(89, 55)$ vòng lặp thực hiện 9 lượt, và cận là $2 \cdot 5 + 2 = 12$. @sec:amz-lean đếm các lượt này trong Lean.

Tìm kiếm nhị phân (@alg:binary-search) có bất biến “nếu $x$ có trong danh sách thì nó nằm trong số $a_{\mathit{lo}}, \dots, a_{\mathit{hi}-1}$”. Biến thiên của nó là $\mathit{hi} - \mathit{lo}$, độ dài của khoảng còn lại. Mỗi lượt hoặc trả về, hoặc thay khoảng đó bằng nhiều nhất một nửa của nó, và @prop:asy-binary-search đã biến điều này thành cận $\lfloor \log_2 n \rfloor + 1$.

::: pitfall pit:amz-no-progress (Một lượt không tiến lên)
Hãy sửa tìm kiếm nhị phân để đặt $\mathit{lo} = \mathit{mid}$ thay vì $\mathit{mid} + 1$. Bất biến vẫn đúng, nhưng $\mathit{hi} - \mathit{lo}$ không còn là một biến thiên. Với $\mathit{lo} = 0$, $\mathit{hi} = 1$ và $a_0 < x$, ta có $\mathit{mid} = 0$, và vòng lặp lại đặt $\mathit{lo} = 0$ mãi mãi. Hãy kiểm tra rằng mọi nhánh của vòng lặp đều làm biến thiên nhỏ đi, kể cả tại các giá trị nhỏ nhất.
:::

## Lá cờ Hà Lan

Bài toán ở đoạn đầu tiên là bài toán lá cờ Hà Lan. Thuật toán giữ hàng cờ thành bốn vùng: các lá cờ đỏ, các lá cờ trắng, các lá cờ mà nó chưa nhìn tới, và các lá cờ xanh. @fig:amz-dutch-flag cho thấy các vùng và ba vị trí $\mathit{lo}$, $\mathit{mid}$ và $\mathit{hi}$ giữa chúng.

::: algorithm alg:amz-dutch-flag (Phân hoạch ba phần)
Đầu vào: một mảng $a[1..n]$ gồm các màu đỏ, trắng và xanh.

1. đặt $\mathit{lo} = 1$, $\mathit{mid} = 1$ và $\mathit{hi} = n$
2. chừng nào $\mathit{mid} \le \mathit{hi}$:
3. $\quad$ nếu $a[\mathit{mid}]$ màu đỏ: đổi chỗ $a[\mathit{lo}]$ và $a[\mathit{mid}]$, và cộng 1 vào $\mathit{lo}$ và vào $\mathit{mid}$
4. $\quad$ ngược lại nếu $a[\mathit{mid}]$ màu trắng: cộng 1 vào $\mathit{mid}$
5. $\quad$ ngược lại: đổi chỗ $a[\mathit{mid}]$ và $a[\mathit{hi}]$, và trừ 1 khỏi $\mathit{hi}$
:::

::: figure fig:amz-dutch-flag {fig=d12-amz-dutch-flag width=0.9}
Bất biến của @alg:amz-dutch-flag trên hàng R B W W R B W R B W R W, sau 5 trong 12 lượt của nó. Các ô trước $\mathit{lo}$ màu đỏ, các ô từ $\mathit{lo}$ đến $\mathit{mid} - 1$ màu trắng, các ô từ $\mathit{mid}$ đến $\mathit{hi}$ chưa biết (màu xám), và các ô sau $\mathit{hi}$ màu xanh.
:::

::: example ex:amz-flag (Thuật toán lá cờ là đúng)
Bất biến là: $a[1..\mathit{lo}-1]$ màu đỏ, $a[\mathit{lo}..\mathit{mid}-1]$ màu trắng, $a[\mathit{hi}+1..n]$ màu xanh, và mảng chứa các lá cờ của đầu vào. Lúc bắt đầu, ba vùng đều rỗng, nên bất biến đúng. Giả sử bất biến đúng và $\mathit{mid} \le \mathit{hi}$. Nếu $a[\mathit{mid}]$ màu đỏ thì $a[\mathit{lo}]$ là lá cờ trắng đầu tiên, hoặc là cùng lá cờ đó khi $\mathit{lo} = \mathit{mid}$. Phép đổi chỗ đặt lá cờ đỏ tại $\mathit{lo}$ và một lá cờ trắng tại $\mathit{mid}$, nên cả hai vùng dịch sang phải một chỗ. Nếu $a[\mathit{mid}]$ màu trắng thì vùng trắng lớn thêm một. Nếu nó màu xanh thì phép đổi chỗ đặt nó tại $\mathit{hi}$, và vùng xanh lớn thêm một. Các phép đổi chỗ không làm thay đổi tập các lá cờ.

Biến thiên là $\mathit{hi} - \mathit{mid} + 1$, kích thước của vùng chưa biết. Mỗi lượt cộng 1 vào $\mathit{mid}$ hoặc trừ 1 khỏi $\mathit{hi}$, nên biến thiên giảm đúng 1. Do đó vòng lặp thực hiện đúng $n$ lượt. Khi nó dừng, $\mathit{mid} = \mathit{hi} + 1$, vùng chưa biết rỗng, và bất biến nói rằng hàng cờ đã được sắp xếp.
:::

Hàm Go `Flag` của gói `amortized` làm điều tương tự với các chỉ số từ 0. Biến `hi` của nó chỉ tới vị trí ngay sau vùng chưa biết, nên biến thiên là `hi - mid`:

```go file=examples/D12/amortized/flag.go region=flag
// Invariant: a[:lo] is red, a[lo:mid] is white, a[mid:hi] is unknown, a[hi:] is blue.
lo, mid, hi := 0, 0, len(a)
for mid < hi { // variant: hi - mid, the size of the unknown region
    steps++
    switch a[mid] {
    case 0:
        a[lo], a[mid] = a[mid], a[lo]
        lo++
        mid++
    case 1:
        mid++
    default:
        hi--
        a[mid], a[hi] = a[hi], a[mid]
    }
}
```

## Thuật toán đệ quy

Một thuật toán đệ quy gọi chính nó trên các đầu vào nhỏ hơn. Chứng minh cho nó là quy nạp mạnh (@thm:strong-induction) theo kích thước của đầu vào. Giả sử các lời gọi trên các đầu vào nhỏ hơn là đúng, và chứng minh rằng lời gọi trên đầu vào có kích thước $n$ là đúng. Kích thước đóng vai trò của biến thiên. Nó phải giảm ở mỗi lời gọi, để chuỗi các lời gọi kết thúc tại một trường hợp mà thuật toán trả lời trực tiếp.

::: example ex:amz-power (Lũy thừa bằng cách chia đôi)
Để tính $x^n$, trả về 1 nếu $n = 0$. Ngược lại, tính $y = x^{\lfloor n/2 \rfloor}$ bằng một lời gọi đệ quy, và trả về $y^2$ nếu $n$ chẵn và $y^2 x$ nếu $n$ lẻ. Tính đúng: trường hợp $n = 0$ là đúng. Với $n \geq 1$, $\lfloor n/2 \rfloor < n$, nên lời gọi trả về $x^{\lfloor n/2 \rfloor}$ theo giả thiết quy nạp mạnh. Khi đó $y^2 = x^{2 \lfloor n/2 \rfloor}$, bằng $x^n$ khi $n$ chẵn và bằng $x^{n-1}$ khi $n$ lẻ. Chi phí: số mũ của các lời gọi là $n$, $\lfloor n/2 \rfloor$, $\lfloor n/4 \rfloor$, v.v., nên có $\lfloor \log_2 n \rfloor + 2$ lời gọi khi $n \geq 1$, mỗi lời gọi có $O(1)$ phép nhân.
:::

::: check chk:amz-invariants
1. Chạy @alg:amz-dutch-flag trên R B W W R B W R B W R W đến hết. Thuật toán thực hiện bao nhiêu phép đổi chỗ?
2. Một vòng lặp bắt đầu với $i = 0$ và $j = n$ và, chừng nào $i < j$, cộng 2 vào $i$ hoặc trừ 1 khỏi $j$. Hãy cho một biến thiên.
3. Vì sao cần $\lfloor n/2 \rfloor < n$ trong @ex:amz-power, và với $n$ nào thì điều đó sai?
:::

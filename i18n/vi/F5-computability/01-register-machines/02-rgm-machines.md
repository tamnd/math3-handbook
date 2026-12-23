---
title: Máy thanh ghi
source: content/F5-computability/01-register-machines/02-rgm-machines.md
source_hash: "d8ef4e91"
translator: agent
reviewed_by: ""
---

Máy thanh ghi có bộ nhớ đơn giản nhất mà ta có thể hình dung: một hàng các ô, mỗi ô chứa một số tự nhiên. Nó có ba loại lệnh, và một chương trình là một danh sách được đánh số các lệnh đó. Mục này định nghĩa máy, các chương trình của nó và các lần chạy của nó, và chạy hai chương trình, một chương trình cộng và một chương trình không bao giờ dừng.

## Thanh ghi và lệnh

::: definition def:rgm-machine (Máy thanh ghi)
Một **máy thanh ghi** có vô hạn thanh ghi $R_0, R_1, R_2, \dots$. Mỗi thanh ghi chứa một số tự nhiên, và tại mỗi thời điểm, mọi thanh ghi trừ hữu hạn thanh ghi đều chứa $0$. Máy chạy một chương trình, và nó giữ số thứ tự của lệnh tiếp theo của chương trình, mà ta gọi là $\ell$.
:::

::: lean def:rgm-machine
:::

Ta viết $R_r$ cho cả thanh ghi và số chứa trong nó. Các thanh ghi không bị chặn: một thanh ghi có thể chứa $10^{100}$ cũng như $3$, và một chương trình có thể dùng bao nhiêu thanh ghi tùy theo số thanh ghi mà nó nêu tên. Đây là việc không có cận cố định trước mà @sec:rgm-algorithms đòi hỏi ở một thuật toán. Một chương trình chỉ nêu tên hữu hạn thanh ghi, nên mỗi lần chạy dùng hữu hạn thanh ghi.

::: definition def:rgm-program (Chương trình)
Một lệnh là một trong các lệnh sau, trong đó $r$ và $k$ là các số tự nhiên:

1. $\mathrm{inc}(r)$: cộng $1$ vào $R_r$, và đi tiếp tới lệnh tiếp theo;
2. $\mathrm{dec}(r, k)$: nếu $R_r > 0$ thì trừ $1$ khỏi $R_r$ và đi tiếp tới lệnh tiếp theo; nếu $R_r = 0$ thì đi tới lệnh $k$;
3. $\mathrm{halt}$: dừng.

Một **chương trình** là một danh sách hữu hạn $I_1, I_2, \dots, I_n$ các lệnh, với $n \ge 0$. Số $j$ của $I_j$ là vị trí của nó trong danh sách, và lệnh tiếp theo sau $I_j$ là $I_{j + 1}$.
:::

::: lean def:rgm-program
:::

@fig:rgm-instructions vẽ ba lệnh thành các hộp. Một lệnh tăng có một lối ra và một lệnh giảm có hai lối ra: phép thử “$R_r$ có bằng không không?” chọn giữa hai lối ra đó. Một chương trình theo nghĩa này cũng được gọi là một chương trình thanh ghi, khi ngữ cảnh có các loại chương trình khác.

::: figure fig:rgm-instructions {fig=f5-rgm-instructions width=1.0}
Ba lệnh, tại vị trí $j$ của một chương trình. (a) $\mathrm{inc}(r)$ cộng $1$ vào $R_r$ và đi tiếp tới $j + 1$. (b) $\mathrm{dec}(r, k)$ trừ $1$ khỏi $R_r$ và đi tiếp tới $j + 1$ khi $R_r > 0$, và nhảy tới $k$ khi $R_r = 0$. (c) $\mathrm{halt}$ không có lối ra.
:::

Không có lệnh “đi tới $k$”. Một thanh ghi $z$ mà không lệnh nào của chương trình làm tăng thì chứa $0$ trong suốt lần chạy, nếu nó chứa $0$ lúc bắt đầu, và khi đó $\mathrm{dec}(z, k)$ luôn nhảy tới $k$. Các chương trình của chương này dùng một thanh ghi như vậy cho các bước nhảy của chúng, và ta nói “đi tới $k$” thay cho $\mathrm{dec}(z, k)$.

## Cấu hình, bước và lần chạy

::: definition def:rgm-configuration (Cấu hình, bước, lần chạy)
Cho $P = I_1, \dots, I_n$ là một chương trình.

1. Một **cấu hình của máy** là một bộ $(\ell; r_0, r_1, \dots, r_m)$: số $\ell$ của lệnh tiếp theo và các số trong các thanh ghi $R_0, \dots, R_m$. Ở đây $m$ ít nhất bằng số các đầu vào và ít nhất bằng chỉ số của mọi thanh ghi mà $P$ nêu tên, và mọi thanh ghi sau $R_m$ chứa $0$.
2. Cấu hình là *cấu hình dừng* nếu $\ell$ không là một trong các số $1, \dots, n$, hoặc nếu $I_\ell$ là $\mathrm{halt}$.
3. Nếu cấu hình $c$ không là cấu hình dừng thì một *bước* thực hiện $I_\ell$ như trong @def:rgm-program và cho cấu hình tiếp theo $c'$. Một cấu hình dừng không có cấu hình tiếp theo.
4. *Lần chạy* của $P$ trên đầu vào $x_1, \dots, x_k$ bắt đầu từ cấu hình $c_0 = (1; 0, x_1, \dots, x_k, 0, \dots, 0)$, với đầu vào trong $R_1, \dots, R_k$ và $0$ trong mọi thanh ghi khác, và đi các bước $c_0, c_1, c_2, \dots$ chừng nào còn đi được. Lần chạy *dừng* sau $t$ bước nếu $c_t$ là cấu hình dừng. Nếu không, lần chạy là vô hạn.
5. **Vết của một tính toán** là danh sách $c_0, c_1, \dots$ các cấu hình của một lần chạy, hữu hạn khi lần chạy dừng và vô hạn khi nó không dừng.
:::

::: lean def:rgm-configuration
:::

Một lần chạy được xác định bởi chương trình và đầu vào: mỗi cấu hình không dừng có đúng một cấu hình tiếp theo. Đây là đòi hỏi của @sec:rgm-algorithms rằng mỗi bước được xác định bởi các lệnh và dữ liệu hiện tại. Một bước nhảy tới một số không phải là số thứ tự của một lệnh là được phép, và nó làm lần chạy dừng, giống như $\mathrm{halt}$. Nói riêng, chương trình rỗng, với $n = 0$, dừng ngay trên mọi đầu vào.

Lần chạy là một thuật toán trên các cấu hình, và gói Go `examples/F5/regm` thực hiện nó.

::: algorithm alg:rgm-run (Chạy một chương trình)
1. đầu vào: một chương trình $P = I_1, \dots, I_n$, một đầu vào $x_1, \dots, x_k$ và một cận $N$ cho số bước
2. $c \leftarrow (1; 0, x_1, \dots, x_k, 0, \dots, 0)$, $t \leftarrow 0$
3. trong khi $c$ không là cấu hình dừng: nếu $t = N$ thì dừng và báo rằng lần chạy chưa dừng sau $N$ bước; ngược lại $c \leftarrow c'$ và $t \leftarrow t + 1$
4. trả về $t$ và $R_0$ của $c$
:::

Cận $N$ có mặt vì một lần chạy không nhất thiết dừng; với $N$ ta có thể quan sát phần đầu của mọi lần chạy. Hàm `Step` của gói thực hiện một lệnh ngay tại chỗ. Một thanh ghi nằm sau cuối lát cắt các thanh ghi chứa $0$, và lát cắt lớn lên khi chương trình nêu tên thanh ghi đó lần đầu.

```go file=examples/F5/regm/regm.go region=step
in := p[c.L-1]
for in.R >= len(c.R) {
    c.R = append(c.R, 0)
}
switch in.Op {
case Inc:
    c.R[in.R]++
    c.L++
case Dec:
    if c.R[in.R] > 0 {
        c.R[in.R]--
        c.L++
    } else {
        c.L = in.K
    }
}
```

## Một chương trình cộng

Chương trình Add của @fig:rgm-opening có bảy lệnh:

$$ \begin{array}{ll} 1 & \mathrm{dec}(1, 4) \\ 2 & \mathrm{inc}(0) \\ 3 & \mathrm{dec}(3, 1) \\ 4 & \mathrm{dec}(2, 7) \\ 5 & \mathrm{inc}(0) \\ 6 & \mathrm{dec}(3, 4) \\ 7 & \mathrm{halt} \end{array} $$ {#eq:rgm-add}

Không lệnh nào làm tăng $R_3$, nên các lệnh 3 và 6 là “đi tới 1” và “đi tới 4”. Các lệnh 1 đến 3 chuyển từng đơn vị của $R_1$ sang $R_0$, và các lệnh 4 đến 6 làm như vậy với $R_2$.

::: proposition prop:rgm-add (Phép cộng)
Trên mọi đầu vào $x, y$, chương trình Add của @eq:rgm-add dừng sau $3x + 3y + 2$ bước, với $x + y$ trong $R_0$.
:::

::: proof
Ta đếm các bước của vòng lặp thứ nhất bằng quy nạp. Nếu cấu hình là $(1; a, b, y, 0)$ với $b > 0$ thì ba bước dẫn tới $(1; a + 1, b - 1, y, 0)$: lệnh 1 trừ, lệnh 2 cộng và lệnh 3 nhảy trở lại. Từ $(1; 0, x, y, 0)$, sau $3x$ bước cấu hình là $(1; x, 0, y, 0)$, và một bước nữa nhảy tới $(4; x, 0, y, 0)$. Tương tự, $3y$ bước dẫn từ đó tới $(4; x + y, 0, 0, 0)$, và một bước nữa nhảy tới $(7; x + y, 0, 0, 0)$, là một cấu hình dừng. Lần chạy mất $3x + 1 + 3y + 1$ bước.
:::

::: lean prop:rgm-add
:::

Trên đầu vào $3, 2$, lần chạy mất $3 \cdot 3 + 3 \cdot 2 + 2 = 17$ bước, như @fig:rgm-opening cho thấy. Phép thử `ExampleWriteTrace` của gói in ra cùng vết chạy đó, từng hàng một, và kiểm tra nó.

## Một chương trình không bao giờ dừng

Chương trình chỉ có một lệnh $\mathrm{dec}(0, 1)$ không bao giờ dừng. Lúc bắt đầu $R_0 = 0$, nên lệnh nhảy tới chính nó, và cấu hình $(1; 0, x)$ trở lại sau một bước. Ta gọi chương trình này là Loop.

Một lần chạy trở lại một cấu hình thì không bao giờ dừng, theo lập luận sau. Nếu $c_s = c_{s + q}$ với $q \ge 1$ thì các cấu hình tiếp theo cũng trùng nhau, vì một cấu hình xác định cấu hình tiếp theo. Vậy $c_{s + i} = c_{s + q + i}$ với mọi $i \ge 0$, và lần chạy lặp lại các cấu hình $c_s, \dots, c_{s + q - 1}$ mãi mãi. Không cấu hình nào trong số đó là cấu hình dừng, vì mỗi cấu hình có một cấu hình tiếp theo. @fig:rgm-never-halts cho thấy một lần chạy như vậy với $q = 8$.

::: figure fig:rgm-never-halts {fig=f5-rgm-never-halts width=1.0}
Chương trình PingPong, và lần chạy của nó trên đầu vào $1$. Các lệnh 1 đến 3 chuyển $R_1$ sang $R_2$, và các lệnh 4 đến 6 chuyển nó trở lại, với “đi tới” bằng $\mathrm{dec}(3, \cdot)$. Tám cấu hình $c_0, \dots, c_7$ đều khác nhau, và $c_8 = c_0$, nên lần chạy đi vòng quanh vòng tròn mãi mãi.
:::

Hàm `Cycle` của gói tìm cấu hình lặp lại đầu tiên của một lần chạy, nếu có một cấu hình như vậy trong một cận cho số bước. Trên PingPong với đầu vào $1$, nó trả về $s = 0$ và $q = 8$. Chiều ngược lại của lập luận không đúng: một lần chạy có thể tiếp tục mãi mà không lặp lại, khi một thanh ghi tăng không bị chặn. @sec:rgm-computable có một ví dụ.

::: check chk:rgm-machines
1. Chạy Add trên đầu vào $1, 1$, và viết vết chạy như trong @fig:rgm-opening. Lần chạy mất bao nhiêu bước?
2. Chương trình $\mathrm{inc}(1), \mathrm{dec}(1, 1), \mathrm{halt}$ làm gì trên đầu vào $0$? Còn chương trình $\mathrm{inc}(0), \mathrm{dec}(0, 5)$ thì sao?
3. Viết các cấu hình đầu tiên của lần chạy của Loop trên đầu vào $5$. Cấu hình nào trở lại đầu tiên, và sau bao nhiêu bước?
:::

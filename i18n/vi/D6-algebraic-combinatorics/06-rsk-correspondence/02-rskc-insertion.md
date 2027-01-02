---
title: "Phép chèn theo hàng"
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/02-rskc-insertion.md
source_hash: "b3e47809"
translator: agent
reviewed_by: ""
---

Mục này phát biểu chính xác quy tắc của trò chơi và chứng minh hai tính chất cơ bản của nó. Các lá bài trở thành các chữ, tức là các số nguyên dương, và bảng trở thành một bảng Young nửa chuẩn (@def:lgv-semistandard-tableau). Ta viết $(i, j)$ cho ô ở hàng $i$ và cột $j$, và $T(i, j)$ cho số của $T$ trong ô này. Một *góc* của một bảng Young là một ô sao cho bảng không có ô nào ở bên phải nó và không có ô nào ở bên dưới nó. Nếu ta bỏ một góc khỏi biểu đồ của một phân hoạch, phần còn lại vẫn là biểu đồ của một phân hoạch.

## Quy tắc

::: definition def:rskc-row-insertion (Phép chèn theo hàng) {lean="none: Mathlib có SemistandardYoungTableau nhưng không có phép chèn vào nó"}
Cho $T$ là một bảng Young nửa chuẩn có các số trong ô là số nguyên dương, và cho $x$ là một số nguyên dương. **Phép chèn theo hàng** $x$ vào $T$ tạo ra một bảng Young mới $T \leftarrow x$ qua các bước $r = 1, 2, \dots$. Bước $r$ bắt đầu với một chữ $x_r$, trong đó $x_1 = x$.

1. Nếu không có số nào của hàng $r$ lớn hơn $x_r$, đặt $x_r$ vào một ô mới ở cuối hàng $r$ và dừng. Nếu hàng $r$ rỗng, ô mới này là $(r, 1)$.
2. Nếu có, gọi $T(r, c_r)$ là số ngoài cùng bên trái trong các số của hàng $r$ lớn hơn $x_r$. Đặt $x_r$ vào ô $(r, c_r)$ thay cho số đó, đặt $x_{r+1} = T(r, c_r)$, và chuyển sang bước $r + 1$.

Các ô $(r, c_r)$ của các bước, với ô mới ở cuối, tạo thành *đường đẩy* của $x$. Ô mới là ô cuối cùng của đường đẩy. Ta nói rằng $x_r$ *đẩy* $x_{r+1}$ *ra* khỏi hàng $r$.
:::

Quá trình này dừng, vì mỗi bước đi xuống một hàng và một hàng mới ở dưới cùng thì rỗng. Vậy $T \leftarrow x$ có nhiều hơn $T$ một ô, và các số của nó là các số của $T$ cùng với $x$. Trong trò chơi của @sec:rskc-opening, các hàng sau lá bài thứ $k$ là $(\cdots((\varnothing \leftarrow w_1) \leftarrow w_2) \cdots) \leftarrow w_k$, trong đó $w_1 w_2 \cdots$ là dãy các lá bài.

Lấy bảng Young $T$ có các hàng $1\,1\,3\,3\,5 \mid 2\,4\,4\,6 \mid 5\,6$ và chèn $x = 2$. Ở hàng $1$, số ngoài cùng bên trái lớn hơn $2$ là số $3$ ở cột $3$. Số $2$ chiếm chỗ của nó, và $3$ xuống hàng $2$. Ở đó, số ngoài cùng bên trái lớn hơn $3$ là số $4$ ở cột $2$, nên $3$ chiếm chỗ của nó và $4$ xuống hàng $3$. Ở hàng $3$, số $5$ ở cột $1$ lớn hơn $4$, nên $4$ chiếm chỗ của nó. Sau đó $5$ mở một hàng mới, hàng $4$. Vậy $T \leftarrow 2$ có các hàng $1\,1\,2\,3\,5 \mid 2\,3\,4\,6 \mid 4\,6 \mid 5$. Đường đẩy là $(1, 3), (2, 2), (3, 1), (4, 1)$, và khi đi xuống, nó sang trái hoặc giữ nguyên cột.

Trong một hàng không giảm, các số lớn hơn $x$ tạo thành một đoạn cuối của hàng. Vì vậy có thể tìm số ngoài cùng bên trái trong chúng bằng tìm kiếm nhị phân. Chương trình của chúng tôi trong `examples/D6/rsk` làm điều đó bằng `sort.Search`. Cùng vòng lặp này cũng thực hiện phép chèn đối ngẫu của @sec:rskc-dual, trong đó phép thử là $\ge$ thay cho $>$.

```go file=examples/D6/rsk/rsk.go region=row-insert
for r := 0; ; r++ {
    if r == len(u) {
        return append(u, []int{x}), r, 0
    }
    row := u[r]
    c := sort.Search(len(row), func(k int) bool {
        if dual {
            return row[k] >= x
        }
        return row[k] > x
    })
    if c == len(row) {
        u[r] = append(row, x)
        return u, r, c
    }
    row[c], x = x, row[c]
}
```

## Kết quả là một bảng Young, và bước chèn đảo ngược được

Phép ngược của một bước như sau. Giả sử một chữ $z$ đi lên từ hàng $r + 1$ vào hàng $r$. Khi đó $z$ chiếm chỗ của số ngoài cùng bên phải trong các số của hàng $r$ nhỏ hơn $z$. Số bị thay đó đi lên hàng $r - 1$. Chữ rời khỏi hàng $1$ là kết quả. Để chứng minh, ta định nghĩa *phép đẩy ngược* từ một góc $c = (s, d)$ của một bảng Young nửa chuẩn $U$ như sau. Bỏ ô $c$ và đặt $y_s = U(s, d)$. Với $r = s - 1, s - 2, \dots, 1$, gọi $y_r$ là số ngoài cùng bên phải trong các số của hàng $r$ nhỏ hơn $y_{r+1}$, và đặt $y_{r+1}$ vào chỗ của nó. Đầu ra là bảng Young mới và chữ $y_1$.

::: proposition prop:rskc-insertion (Phép chèn theo hàng cho một bảng Young và đảo ngược được) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $T$ là một bảng Young nửa chuẩn có hình dạng $\lambda$, và cho $x$ là một số nguyên dương.

1. Đường đẩy $(1, c_1), (2, c_2), \dots, (s, c_s)$ của $x$ đi sang trái hoặc giữ nguyên cột: $c_1 \ge c_2 \ge \dots \ge c_s$.
2. $T \leftarrow x$ là một bảng Young nửa chuẩn. Hình dạng của nó là $\lambda$ thêm một ô, và ô mới $(s, c_s)$ là một góc của $T \leftarrow x$.
3. Ánh xạ $(T, x) \mapsto (T \leftarrow x, c)$, trong đó $c$ là ô mới, là một song ánh. Miền xác định của nó là tập các cặp gồm một bảng Young nửa chuẩn và một số nguyên dương. Ảnh của nó là tập các cặp gồm một bảng Young nửa chuẩn có ít nhất một ô và một góc của bảng đó. Ánh xạ ngược là phép đẩy ngược.
:::

::: proof
Phần 1. Cho $1 \le r < s$. Bước $r$ đẩy $x_{r+1} = T(r, c_r)$ xuống hàng $r + 1$. Nếu $T$ có ô $(r + 1, c_r)$, số trong ô đó lớn hơn $T(r, c_r) = x_{r+1}$, vì các cột của $T$ tăng ngặt. Vậy số ngoài cùng bên trái trong các số của hàng $r + 1$ lớn hơn $x_{r+1}$ nằm ở một cột $c_{r+1} \le c_r$. Nếu $T$ không có ô $(r + 1, c_r)$, hàng $r + 1$ có ít hơn $c_r$ ô. Khi đó $c_{r+1} \le c_r$ trong cả hai trường hợp của bước $r + 1$.

Phần 2. Mỗi hàng vẫn không giảm sau bước của nó. Nếu $x_r$ được đặt vào cuối hàng, không có số nào của hàng lớn hơn $x_r$. Nếu không, $T(r, c_r)$ là số ngoài cùng bên trái trong các số lớn hơn $x_r$. Vậy số ở bên trái ô $(r, c_r)$ không quá $x_r$, và các số ở bên phải ô đó ít nhất bằng $T(r, c_r) > x_r$.

Hình dạng là một phân hoạch. Ô mới $(s, c_s)$ kết thúc hàng $s$. Nếu $s > 1$, phần 1 cho $c_s \le c_{s-1}$, và $c_{s-1}$ không quá độ dài của hàng $s - 1$. Vậy ô $(s - 1, c_s)$ tồn tại. Hàng $s + 1$ của $T$ ngắn hơn $c_s$, vì hàng $s$ của $T$ có $c_s - 1$ ô. Vậy ô mới là một góc.

Các cột tăng ngặt. Chỉ các ô của đường đẩy thay đổi, và mỗi số mới hoặc nhỏ hơn số cũ, hoặc điền vào một ô mới. Cố định $r \le s$ và xét ô $(r, c_r)$, ô bây giờ chứa $x_r$. Trước hết xét phía trên nó, ở hàng $r - 1$ với $r \ge 2$. Nếu $c_{r-1} = c_r$, số ở phía trên bây giờ là $x_{r-1}$, và $x_{r-1} < T(r - 1, c_{r-1}) = x_r$. Nếu $c_{r-1} > c_r$, số ở phía trên vẫn là $T(r - 1, c_r)$. Nó nằm bên trái số ngoài cùng bên trái trong các số lớn hơn $x_{r-1}$, nên $T(r - 1, c_r) \le x_{r-1} < x_r$. Bây giờ cho $r < s$ và xét phía dưới, ở ô $(r + 1, c_r)$ nếu ô này tồn tại. Số cũ của nó lớn hơn $T(r, c_r) = x_{r+1} > x_r$. Nếu đường đẩy đi qua ô này, số mới của nó là $x_{r+1} > x_r$. Vậy trong cả hai trường hợp, số ở phía dưới lớn hơn $x_r$. Với $r = s$, không có ô nào ở phía dưới.

Phần 3. Trước hết, phép đẩy ngược được xác định trên mỗi cặp $(U, c)$. Giả sử $y_{r+1}$ đến từ ô $(r + 1, d_{r+1})$. Khi đó $U(r, d_{r+1}) < y_{r+1}$, vì các cột của $U$ tăng ngặt. Vậy hàng $r$ có một số nhỏ hơn $y_{r+1}$, và số ngoài cùng bên phải trong các số đó nằm ở một cột $d_r \ge d_{r+1}$. Khi đi lên, đường ngược sang phải hoặc giữ nguyên cột.

Tiếp theo, phép đẩy ngược hoàn tác phép chèn. Cho $U = T \leftarrow x$ và $1 \le r < s$. Trong hàng $r$ của $U$, các số ở bên trái cột $c_r$ không quá $x_r$, và $U(r, c_r) = x_r$. Cả hai đều nhỏ hơn $x_{r+1}$. Các số ở bên phải cột $c_r$ là các số của $T$ ít nhất bằng $T(r, c_r) = x_{r+1}$. Vậy số ngoài cùng bên phải trong các số của hàng $r$ nhỏ hơn $x_{r+1}$ là $x_r$ ở ô $(r, c_r)$. Phép đẩy ngược từ $(s, c_s)$ bắt đầu với $y_s = x_s$. Bằng quy nạp từ $r = s - 1$ xuống $r = 1$, nó tìm được $y_r = x_r$ và đặt lại $T(r, c_r)$ vào chỗ cũ. Vậy nó kết thúc với chữ $x_1 = x$ và bảng Young $T$.

Cuối cùng, phép chèn hoàn tác phép đẩy ngược. Cho cặp $(U, c)$ với $c = (s, d_s)$, và gọi $T$ và $y_1$ là đầu ra. Hình dạng của $T$ là một phân hoạch, vì $c$ là một góc. Các hàng của $T$ không giảm. Ở đây $y_{r+1}$ thay cho $y_r$. Số ở bên trái nó không quá $y_r < y_{r+1}$, và số ở bên phải nó ít nhất bằng $y_{r+1}$ theo cách chọn $y_r$. Các cột của $T$ tăng ngặt. Phía dưới ô $(r, d_r)$, ô bây giờ chứa $y_{r+1}$, có hai trường hợp. Nếu $d_{r+1} = d_r$, số ở phía dưới bây giờ là $y_{r+2}$, hoặc ô đó đã bị bỏ khi $r + 1 = s$, và $y_{r+2} > y_{r+1}$. Nếu $d_{r+1} < d_r$, số ở phía dưới là số cũ $U(r + 1, d_r)$, nằm bên phải cột $d_{r+1}$, nên nó ít nhất bằng $y_{r+2} > y_{r+1}$. Với $r + 1 = s$, không có ô $(s, d_r)$ nào với $d_r > d_s$, vì $c$ kết thúc hàng của nó. Phía trên ô $(r, d_r)$ cũng có hai trường hợp. Nếu $d_{r-1} = d_r$, số ở phía trên bây giờ là $y_r < y_{r+1}$. Nếu $d_{r-1} > d_r$, số đó là $U(r - 1, d_r) < U(r, d_r) = y_r < y_{r+1}$. Vậy $T$ là bảng Young nửa chuẩn. Bây giờ chèn $y_1$ vào $T$. Cho $r < s$. Trong hàng $r$ của $T$, các số ở bên trái cột $d_r$ không quá $y_r$, và số ở cột $d_r$ là $y_{r+1} > y_r$. Các số ở bên phải cột $d_r$ ít nhất bằng $y_{r+1}$. Vậy $y_r$ đẩy $y_{r+1}$ ra khỏi ô $(r, d_r)$, và hàng $r$ của $U$ trở lại. Không có số nào của hàng $s$ của $T$ lớn hơn $y_s$. Vậy $y_s$ được đặt vào cuối hàng $s$, vào ô $c$. Do đó $T \leftarrow y_1 = U$ với ô mới $c$.
:::

Trong trò chơi mở đầu, các hàng sau lá bài cuối cùng là $1\,1\,2\,6 \mid 3\,4\,5\,9$, và lá cuối cùng đã tạo ra góc $(2, 4)$. Phép đẩy ngược lấy $9$ ra khỏi ô này. Trong các số của hàng $1$ nhỏ hơn $9$, số ngoài cùng bên phải là $6$. Vậy $9$ chiếm chỗ của nó, và $6$ rời khỏi bảng Young. Đây là phép tính ở cuối @sec:rskc-opening.

## Chèn liền hai chữ

Điều gì xảy ra khi ta chèn hai chữ, chữ này sau chữ kia? Hai ô mới của chúng nằm ở một vị trí cố định so với nhau, và vị trí đó chỉ phụ thuộc vào thứ tự của hai chữ. @fig:rskc-bumping cho cả hai trường hợp với bảng Young $T$ của ví dụ ở trên.

::: figure fig:rskc-bumping {fig=d6-rskc-bumping width=0.97}
Hai đường đẩy trong bảng Young có các hàng $1\,1\,3\,3\,5 \mid 2\,4\,4\,6 \mid 5\,6$. Bên trái, với tiêu đề $x = 2,\ y = 3$: các ô sẫm là đường đẩy của $x$, và nó kết thúc ở ô mới $c$ ở hàng $4$. Các ô nhạt là đường đẩy của $y$. Nó luôn nằm hẳn về bên phải và kết thúc ở ô mới $c'$ ở hàng $3$. Bên phải, với tiêu đề $x = 3,\ y = 2$: đường đẩy của $x$ kết thúc ở $c$ ở hàng $3$. Đường đẩy của $y$ luôn nằm bên trái hoặc cùng cột và kết thúc ở $c'$ ở hàng $4$. Cả hai trường hợp cho cùng một bảng Young cuối cùng.
:::

::: lemma lem:rskc-row-bumping (Bổ đề đẩy theo hàng) {lean="none: Mathlib không có phép chèn theo hàng"}
Cho $T$ là một bảng Young nửa chuẩn và cho $x$ và $y$ là các số nguyên dương. Gọi $c = (r, j)$ là ô mới của $T \leftarrow x$, và gọi $c' = (r', j')$ là ô mới của $(T \leftarrow x) \leftarrow y$.

1. Nếu $x \le y$, thì $j' > j$ và $r' \le r$: ô $c'$ nằm hẳn về bên phải $c$, và cao hơn $c$ hoặc cùng hàng với $c$.
2. Nếu $x > y$, thì $r' > r$ và $j' \le j$: ô $c'$ nằm thấp hơn hẳn $c$, và bên trái $c$ hoặc cùng cột với $c$.
:::

::: proof
Gọi $x_1 = x, x_2, \dots$ là các chữ của phép chèn $x$, và gọi $(k, c_k)$ là đường đẩy của nó, sao cho $c_r = j$. Đặt $U = T \leftarrow x$. Gọi $y_1 = y, y_2, \dots$ là các chữ của phép chèn $y$ vào $U$, và gọi $(k, e_k)$ là đường đẩy của nó. Trong hàng $k \le r$ của $U$, các số ở các cột $1, \dots, c_k$ không quá $x_k$. Các số ở bên trái cột $c_k$ không quá $x_k$ theo cách chọn $c_k$, và $U(k, c_k) = x_k$.

Phần 1. Ta chỉ ra rằng $y_k \ge x_k$ và $e_k > c_k$ với mỗi hàng $k \le r$ mà đường đẩy của $y$ đi tới. Với $k = 1$, $y_1 \ge x_1$. Giả sử $y_k \ge x_k$ với $k \le r$. Các số của hàng $k$ của $U$ ở các cột đến $c_k$ đều không quá $x_k \le y_k$, nên $e_k > c_k$. Nếu $k = r$, ô $(r, c_r)$ kết thúc hàng $r$ của $U$. Khi đó $y_r$ được đặt vào cuối hàng $r$, và đường đẩy của $y$ dừng ở đó. Nếu $k < r$ và $y_k$ đẩy ra một chữ, chữ này là $y_{k+1} = U(k, e_k) = T(k, e_k)$. Nó ít nhất bằng $T(k, c_k) = x_{k+1}$, vì $e_k > c_k$. Vậy đường đẩy của $y$ dừng ở một hàng $r' \le r$, và $j' = e_{r'} > c_{r'} \ge c_r = j$ theo phần 1 của @prop:rskc-insertion.

Phần 2. Ta chỉ ra rằng với mỗi $k \le r$, ta có $y_k < x_k$, $e_k \le c_k$, và $y_k$ đẩy một chữ ra khỏi hàng $k$. Với $k = 1$, $y_1 < x_1$. Giả sử $y_k < x_k$ với $k \le r$. Số $U(k, c_k) = x_k$ lớn hơn $y_k$. Vậy số ngoài cùng bên trái trong các số lớn hơn $y_k$ nằm ở một cột $e_k \le c_k$, và $y_k$ đẩy ra chữ $y_{k+1} = U(k, e_k)$. Nếu $k < r$, thì $y_{k+1} \le U(k, c_k) = x_k < T(k, c_k) = x_{k+1}$. Vậy đường đẩy của $y$ đi qua mọi hàng $1, \dots, r$ và đẩy một chữ ra khỏi hàng $r$. Nó kết thúc ở một hàng $r' > r$. Các cột của nó không tăng, nên $j' \le e_r \le c_r = j$.
:::

Phần 1 có một hệ quả mà @sec:rskc-rsk cần đến. Chèn một dãy không giảm $x_1 \le x_2 \le \dots \le x_m$, lần lượt từng chữ. Mỗi ô mới nằm hẳn về bên phải ô mới trước nó. Vậy không có hai ô mới nào nằm trong cùng một cột, và các ô mới tạo thành một dải ngang (@def:ptab-skew-diagram). Tương tự, theo phần 2, một dãy giảm ngặt cho các ô mới, mỗi ô nằm thấp hơn hẳn ô mới trước nó, và các ô này tạo thành một dải dọc.

::: check chk:rskc-insertion
1. Chèn $2$ vào bảng Young có các hàng $1\,2\,2\,4 \mid 3\,3 \mid 4$. Cho kết quả và đường đẩy.
2. Dùng phép đẩy ngược từ góc $(3, 1)$ của kết quả ở câu 1. Bạn được bảng Young nào và chữ nào?
3. Chèn $3$ rồi $1$ vào bảng Young chỉ có một hàng $2\,4$. Kiểm tra phần 2 của @lem:rskc-row-bumping.
:::

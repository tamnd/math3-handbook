---
title: Xây dựng bằng quy nạp
source: content/D11-olympiad-combinatorics/11-construction-proofs/02-cons-induction.md
source_hash: "7a58f6ee"
translator: agent
reviewed_by: ""
---

Một phép xây dựng bằng quy nạp xây dựng đối tượng cho $n + 1$ từ đối tượng cho $n$. Chứng minh rằng đối tượng đúng đi theo cùng phép quy nạp đó. Mục này xây dựng hai danh sách các từ nhị phân theo cách này. Một từ nhị phân độ dài $d$ là một chuỗi $d$ bit, mỗi bit là 0 hoặc 1, và có $2^d$ từ như vậy.

## Mã Gray

Ta có thể liệt kê mọi từ nhị phân độ dài $d$ sao cho mỗi từ khác từ tiếp theo ở đúng một vị trí không? Trong D1 đây là một chu trình Hamilton của đồ thị siêu lập phương $Q_d$, và @exr:conn-gray-code yêu cầu tìm một chu trình như vậy. Sau đây là phép xây dựng bằng phản chiếu.

::: definition def:cons-gray (Mã Gray phản chiếu)
Mã Gray phản chiếu $G_d$ là một danh sách các từ nhị phân độ dài $d$. Danh sách $G_1$ là $0, 1$. Với $d \ge 1$, danh sách $G_{d+1}$ là danh sách $G_d$ với một chữ số 0 đặt trước mỗi từ, tiếp theo là danh sách $G_d$ theo thứ tự ngược lại với một chữ số 1 đặt trước mỗi từ.
:::

Vậy $G_2$ là $00, 01, 11, 10$, và $G_3$ là $000, 001, 011, 010, 110, 111, 101, 100$. @fig:cons-gray cho thấy các danh sách và chu trình mà $G_3$ tạo ra trên hình lập phương.

::: figure fig:cons-gray {fig=d11-cons-gray}
Trái: các mã $G_1$, $G_2$ và $G_3$. Mỗi mã là mã đứng trước nó, tiếp theo là ảnh phản chiếu của nó với một chữ số 1 ở đầu; các đường nét đứt đánh dấu tấm gương. Phải: hình lập phương $Q_3$ với một từ 3 bit tại mỗi đỉnh. Mã $G_3$ là một chu trình đi qua cả tám đỉnh, được vẽ bằng các cạnh đậm.
:::

::: proposition prop:cons-gray (Mã Gray hoạt động)
Với mọi $d \ge 1$, danh sách $G_d$ chứa mỗi từ nhị phân độ dài $d$ đúng một lần. Mỗi từ của $G_d$ khác từ tiếp theo ở đúng một vị trí, và từ cuối cùng khác từ đầu tiên ở đúng một vị trí.
:::

::: proof
Ta dùng [[proof-by-induction|quy nạp]] theo $d$. Với $d = 1$ danh sách là $0, 1$, và các khẳng định đúng. Giả sử chúng đúng với $G_d$. Nửa đầu của $G_{d+1}$ chứa mỗi từ bắt đầu bằng 0 một lần, và nửa sau chứa mỗi từ bắt đầu bằng 1 một lần. Trong mỗi nửa, hai từ kề nhau có cùng bit đầu tiên, và phần còn lại của các từ là hai từ kề nhau trong $G_d$, nên chúng khác nhau ở một vị trí. Ở chỗ hai nửa gặp nhau, các từ là $0w$ và $1w$, trong đó $w$ là từ cuối cùng của $G_d$. Chúng chỉ khác nhau ở vị trí đầu tiên. Từ cuối cùng của $G_{d+1}$ là $1u$ và từ đầu tiên là $0u$, trong đó $u$ là từ đầu tiên của $G_d$, và một lần nữa chúng chỉ khác nhau ở vị trí đầu tiên.
:::

::: lean prop:cons-gray
:::

Chương trình trong examples/D11/debruijn xây dựng mã với các bit được lưu dưới dạng một số nguyên. Bit mới là bit có giá trị $2^i$, và ảnh phản chiếu là danh sách đọc ngược.

```go file=examples/D11/debruijn/debruijn.go region=reflect
code := []uint64{0}
for i := 0; i < d; i++ {
    top := uint64(1) << i
    for j := len(code) - 1; j >= 0; j-- {
        code = append(code, code[j]|top)
    }
}
```

Mã có một công thức ngắn, mà @exr:cons-gray-formula chứng minh. Lấy dạng nhị phân của $t$ và cùng dạng đó dịch đi một vị trí, rồi kết hợp chúng từng bit một: hai bit bằng nhau cho 0, và hai bit khác nhau cho 1. Kết quả là từ ở vị trí $t$ của $G_d$, đếm từ 0. F. Gray ở Phòng thí nghiệm Bell Telephone xin cấp bằng sáng chế cho mã này năm 1947 cho truyền thông điều chế xung mã, và được cấp năm 1953. Ý tưởng này còn cũ hơn.

## Các từ trên một vòng tròn

Một danh sách thứ hai đòi hỏi nhiều hơn. Viết $2^k$ bit quanh một vòng tròn. Bắt đầu tại mỗi vị trí trong $2^k$ vị trí và đọc $k$ bit theo chiều kim đồng hồ cho $2^k$ từ độ dài $k$. Ta có thể chọn các bit sao cho các từ này đều khác nhau, tức là mỗi từ độ dài $k$ xuất hiện đúng một lần không? Với $k = 2$, vòng tròn $0011$ cho các từ $00, 01, 11, 10$. Với $k = 3$, vòng tròn $00010111$ dùng được, như phía bên phải của @fig:cons-de-bruijn cho thấy.

::: definition def:cons-de-bruijn (Dãy de Bruijn)
Cho $k \ge 1$. Một dãy de Bruijn bậc $k$ là một dãy bit $b_1, b_2, \dots, b_{2^k}$ sao cho $2^k$ từ $b_i b_{i+1} \dots b_{i+k-1}$, với $i = 1, \dots, 2^k$, đều khác nhau. Các chỉ số được lấy theo modulo $2^k$, nên dãy được đọc quanh một vòng tròn.
:::

Thử từng bit một thì chậm, và một lựa chọn sớm có thể chặn phần cuối. Phương pháp là biến câu hỏi thành một câu hỏi về đồ thị. Đồ thị có một mũi tên cho mỗi từ độ dài $k$, và một chu trình Euler dùng mỗi mũi tên một lần.

Ta cần đồ thị có mũi tên. Một đa đồ thị có hướng có các đỉnh và các mũi tên. Mỗi mũi tên đi từ một đỉnh đến một đỉnh, có thể là chính nó, và hai mũi tên có thể nối cùng một cặp. Bậc ra của một đỉnh là số mũi tên rời khỏi nó, và bậc vào của nó là số mũi tên đi vào nó. Một khuyên cộng thêm một vào mỗi bậc. Một chu trình Euler là một hành trình khép kín dọc theo các mũi tên, theo hướng của chúng, dùng mỗi mũi tên đúng một lần. Ta gọi đa đồ thị là liên thông khi nó liên thông sau khi ta bỏ qua các hướng.

::: lemma lem:cons-directed-euler (Định lý Euler với mũi tên)
Cho một đa đồ thị có hướng liên thông và có ít nhất một mũi tên. Nếu mỗi đỉnh có bậc vào bằng bậc ra, thì đa đồ thị có một chu trình Euler.
:::

::: proof
Chứng minh của @thm:euler-trail dùng được với một thay đổi. Ta dùng quy nạp mạnh theo số mũi tên. Bắt đầu tại một đỉnh $v$ có một mũi tên, và đi dọc theo các mũi tên chưa dùng, theo hướng của chúng, cho đến khi không còn mũi tên chưa dùng nào rời khỏi đỉnh hiện tại. Giả sử hành trình dừng tại một đỉnh $w \ne v$. Mỗi lần ghé $w$ trước đó dùng một mũi tên vào $w$ và một mũi tên ra khỏi nó, và lần đến cuối cùng dùng thêm một mũi tên vào $w$. Vậy hành trình dùng số mũi tên vào $w$ nhiều hơn số mũi tên ra khỏi nó một. Vì bậc vào bằng bậc ra, có một mũi tên chưa dùng rời khỏi $w$. Đây là một mâu thuẫn, nên hành trình dừng tại $v$ và là một hành trình khép kín $C$.

Bỏ các mũi tên của $C$. Tại mỗi đỉnh, $C$ dùng số mũi tên vào bằng số mũi tên ra, nên bậc vào vẫn bằng bậc ra. Mỗi thành phần có một mũi tên có một chu trình Euler theo quy nạp, và nó có một đỉnh chung với $C$, như trong chứng minh của @thm:euler-trail. Chèn mỗi chu trình này vào $C$ tại một đỉnh chung.
:::

Bây giờ là đồ thị cho các từ. Với $k \ge 2$, đồ thị de Bruijn $D_k$ có $2^{k-1}$ từ độ dài $k - 1$ làm đỉnh. Mỗi từ $x = x_1 x_2 \dots x_k$ độ dài $k$ là một mũi tên từ $x_1 \dots x_{k-1}$ đến $x_2 \dots x_k$. Nói cách khác: một mũi tên bỏ bit đầu tiên của một đỉnh và thêm một bit vào cuối. Phía bên trái của @fig:cons-de-bruijn cho thấy $D_3$.

::: figure fig:cons-de-bruijn {fig=d11-cons-de-bruijn}
Trái: đồ thị de Bruijn $D_3$. Các đỉnh của nó là bốn từ 2 bit, và mỗi từ 3 bit là một mũi tên từ hai bit đầu đến hai bit cuối của nó. Mỗi đỉnh có hai mũi tên ra và hai mũi tên vào. Phải: vòng tròn $00010111$. Các từ 3 bit bắt đầu tại tám vị trí, đọc theo chiều kim đồng hồ, được viết ở bên ngoài, và chúng là tám từ 3 bit.
:::

::: theorem thm:cons-de-bruijn (Dãy de Bruijn tồn tại)
Với mọi $k \ge 1$ có một dãy de Bruijn bậc $k$.
:::

::: proof
Với $k = 1$, dãy $0, 1$ dùng được. Cho $k \ge 2$. Trong $D_k$, các mũi tên ra khỏi một đỉnh $w$ là $w0$ và $w1$, và các mũi tên vào $w$ là $0w$ và $1w$. Vậy mỗi đỉnh có bậc ra 2 và bậc vào 2. Đồ thị liên thông: từ một đỉnh $u$ đến một đỉnh $v$, thêm lần lượt $k - 1$ bit của $v$, và sau $k - 1$ mũi tên hành trình ở tại $v$. Theo @lem:cons-directed-euler, $D_k$ có một chu trình Euler $e_1, e_2, \dots, e_N$ với $N = 2^k$. Cho $b_i$ là bit cuối cùng của từ $e_i$.

Ta khẳng định rằng từ $e_i$ là $b_{i-k+1} \dots b_{i-1} b_i$, với chỉ số lấy theo modulo $N$. Mũi tên $e_{i+1}$ bắt đầu tại nơi $e_i$ kết thúc, tại $k - 1$ bit cuối của $e_i$. Vậy $k - 1$ bit đầu của $e_{i+1}$ là $k - 1$ bit cuối của $e_i$. Nói cách khác, bit ở vị trí thứ $j$ tính từ cuối của $e_{i+1}$ là bit ở vị trí thứ $j - 1$ tính từ cuối của $e_i$. Lùi lại $j$ bước, bit ở vị trí thứ $j$ tính từ cuối của $e_i$ là bit cuối cùng của $e_{i-j}$, tức là $b_{i-j}$. Điều này chứng minh khẳng định.

Mỗi từ độ dài $k$ là đúng một mũi tên, và chu trình dùng mỗi mũi tên một lần. Vậy các từ $b_{i-k+1} \dots b_i$ với $i = 1, \dots, N$ là $2^k$ từ độ dài $k$, mỗi từ một lần, và $b_1, \dots, b_N$ là một dãy de Bruijn.
:::

Chứng minh là một thuật toán. Thuật toán Hierholzer (@alg:hierholzer) tìm chu trình Euler bằng một ngăn xếp, và các bit cuối của các mũi tên cho ta dãy.

::: algorithm alg:cons-de-bruijn (Một dãy de Bruijn)
1. nếu $k = 1$, trả về $0, 1$
2. xây dựng $D_k$: các đỉnh là các từ độ dài $k - 1$, và từ $w$ có các mũi tên $w0$ và $w1$
3. tìm một chu trình Euler $e_1, \dots, e_{2^k}$ của $D_k$ bằng @alg:hierholzer, với các mũi tên được đi theo hướng của chúng
4. trả về các bit cuối của $e_1, \dots, e_{2^k}$
:::

Trong chương trình, một đỉnh là một số nguyên nhỏ hơn $2^{k-1}$, và mũi tên của nó với bit $b$ đi đến đỉnh $2w + b$ với bit cao nhất bị bỏ đi. Mảng used đếm các mũi tên mà hành trình đã đi từ mỗi đỉnh, và một mũi tên được đi với bit 0 trước. Một đỉnh đã dùng cả hai mũi tên rời khỏi ngăn xếp, và bit của mũi tên dẫn đến nó được đưa ra đầu ra.

```go file=examples/D11/debruijn/debruijn.go region=circuit
used := make([]int, mask+1) // used[v] is the number of arrows out of v already walked: 0, 1 or 2
type step struct {
    v   uint64
    bit byte
}
stack := []step{{0, 0}}
var out []byte
for len(stack) > 0 {
    top := stack[len(stack)-1]
    if b := used[top.v]; b < 2 {
        used[top.v]++
        w := (top.v<<1 | uint64(b)) & mask
        stack = append(stack, step{w, byte(b)})
    } else {
        stack = stack[:len(stack)-1]
        if len(stack) > 0 {
            out = append(out, top.bit)
        }
    }
}
```

Đầu ra được sinh theo thứ tự ngược, như trong D1, và chương trình đảo ngược nó. Với $k = 3$ nó trả về $01011100$. Vòng tròn trong @fig:cons-de-bruijn đọc là $00010111$, chính là cùng vòng tròn đó bắt đầu từ một vị trí khác. Các kiểm thử kiểm tra rằng $2^k$ cửa sổ đều khác nhau với mỗi $k$ đến 16.

Đồ thị $D_k$ có nhiều chu trình Euler, nên có nhiều dãy de Bruijn. Với $k = 3$, có hai dãy bắt đầu bằng $000$, cụ thể là $00010111$ và $00011101$. N. G. de Bruijn đếm chúng năm 1946 [@debruijn1946], và @exr:cons-de-bruijn-count yêu cầu tìm số đếm của ông.

::: check chk:cons-induction
1. Viết ra $G_4$, và kiểm tra rằng từ đầu tiên và từ cuối cùng của nó khác nhau ở một vị trí.
2. Tìm vị trí của từ $110$ trong $G_3$, đếm từ 0.
3. Vẽ $D_2$. Nó có bao nhiêu đỉnh và bao nhiêu mũi tên, và những mũi tên nào là khuyên?
4. Kiểm tra rằng $0011$ là một dãy de Bruijn bậc 2 còn $0101$ thì không.
5. Trong chứng minh của @lem:cons-directed-euler, vì sao hành trình đầu tiên không thể dừng tại một đỉnh $w \ne v$?
:::

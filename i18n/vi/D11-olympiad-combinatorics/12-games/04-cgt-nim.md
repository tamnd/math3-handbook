---
title: Nim
source: content/D11-olympiad-combinatorics/12-games/04-cgt-nim.md
source_hash: "cf19fb0b"
translator: agent
reviewed_by: ""
---

Trong **trò chơi Nim** có nhiều đống sỏi. Một nước đi chọn một đống và lấy một số dương bất kỳ viên sỏi từ đống đó, tối đa cả đống. Người lấy viên sỏi cuối cùng thắng. Nim là một trò chơi vô tư theo luật chơi thông thường, và thế của nó là danh sách kích thước các đống. Với một đống, người đi trước lấy hết. Với hai đống, người đi sau thắng đúng khi hai đống bằng nhau, nhờ chiến lược bắt chước của Mục 2. Với ba đống, không thấy quy luật nào như vậy, và câu trả lời cần đến các chữ số nhị phân của các đống.

## Tổng Nim

::: definition def:cgt-nim-sum (Tổng Nim)
Cho $a$ và $b$ là các số tự nhiên, viết ở hệ nhị phân. **Tổng Nim** $a \oplus b$ của chúng là số mà chữ số nhị phân ở mỗi vị trí bằng 1 khi đúng một trong hai số $a$ và $b$ có chữ số 1 ở đó, và bằng 0 trong trường hợp còn lại.
:::

::: lean def:cgt-nim-sum
:::

Tổng Nim cộng các chữ số ở mỗi vị trí theo modulo 2 và không nhớ. Ví dụ, $7 = 0111$ và $9 = 1001$ ở hệ nhị phân, nên $7 \oplus 9 = 1110 = 14$. Ở mỗi vị trí, chữ số của $a \oplus b$ là tổng của hai chữ số theo modulo 2. Vậy các quy tắc của phép cộng modulo 2 được giữ nguyên, theo từng vị trí:

- $a \oplus b = b \oplus a$ và $(a \oplus b) \oplus c = a \oplus (b \oplus c)$;
- $a \oplus 0 = a$ và $a \oplus a = 0$;
- nếu $a \oplus b = c$, thì $b = a \oplus c$.

Quy tắc cuối suy ra từ các quy tắc khác: cộng $a$ vào cả hai vế. Theo quy tắc đầu tiên, ta có thể viết $a_1 \oplus a_2 \oplus \dots \oplus a_k$ không cần dấu ngoặc, và chữ số của nó ở một vị trí bằng 1 đúng khi có một số lẻ các $a_i$ có chữ số 1 ở đó. Các chương trình viết $a \oplus b$ là `a ^ b`, phép hoặc loại trừ.

## Định lý Bouton

::: theorem thm:cgt-bouton (Định lý Bouton)
Một thế của trò chơi Nim với các đống có kích thước $a_1, \dots, a_k$ là một thế P đúng khi
$$ a_1 \oplus a_2 \oplus \dots \oplus a_k = 0 . $$
:::

::: proof
Cho $P$ là tập các thế có tổng Nim bằng 0. Ta kiểm tra hai điều kiện của Mục 1.

*Không nước đi nào dẫn từ $P$ tới $P$.* Một nước đi thay đổi một đống, chẳng hạn từ $a_i$ thành $a_i' < a_i$. Tổng Nim mới là $s' = s \oplus a_i \oplus a_i'$, trong đó $s$ là tổng cũ. Nếu $s = 0$ và $s' = 0$, thì $a_i \oplus a_i' = 0$, nên $a_i = a_i'$, và nước đi không lấy gì. Vậy một nước đi từ $P$ rời khỏi $P$.

*Từ mỗi thế ngoài $P$, có một nước đi dẫn vào $P$.* Cho $s \ne 0$, và cho $2^d$ là vị trí của chữ số 1 đứng đầu của $s$. Có một số lẻ đống có chữ số 1 ở vị trí $2^d$, nên có ít nhất một đống $a_i$ có nó. Đặt $a_i' = a_i \oplus s$. Ở các vị trí cao hơn $2^d$, số $s$ có chữ số 0, nên $a_i'$ trùng với $a_i$ ở đó. Ở vị trí $2^d$, chữ số 1 của $a_i$ trở thành 0. Vậy $a_i' < a_i$, và nước đi từ $a_i$ thành $a_i'$ là hợp lệ. Tổng Nim mới là $s \oplus a_i \oplus a_i' = s \oplus s = 0$.

Thế cuối, với mọi đống đều rỗng, có tổng Nim bằng 0, và nó nằm trong $P$. Theo lập luận của Mục 1, $P$ là tập các thế P.
:::

::: lean thm:cgt-bouton
:::

C. L. Bouton chứng minh định lý này và đặt tên cho trò chơi năm 1901 [@bouton1901]. Chứng minh cũng là một thuật toán. Từ một thế N, tìm chữ số đứng đầu của tổng Nim $s$, chọn một đống có chữ số 1 ở vị trí đó, và giảm nó xuống $a_i \oplus s$.

::: example ex:cgt-nim-move (Các đống 7, 9 và 12)
Ở hệ nhị phân, các đống là $0111$, $1001$ và $1100$. Các chữ số ở vị trí 8 là $0, 1, 1$, ở vị trí 4 là $1, 0, 1$, ở vị trí 2 là $1, 0, 0$, và ở vị trí 1 là $1, 1, 0$. Vậy tổng Nim là $0010 = 2$, và thế là một thế N. Chữ số đứng đầu của 2 ở vị trí 2, và chỉ có đống 7 có chữ số 1 ở đó. Nước đi thắng giảm nó xuống $7 \oplus 2 = 5$, tức là lấy 2 viên sỏi. Khi đó $5 \oplus 9 \oplus 12 = 0$. @fig:cgt-nim cho thấy các đống và bảng các chữ số.
:::

::: figure fig:cgt-nim {fig=d11-cgt-nim}
Trái: trò chơi Nim với các đống 7, 9 và 12 viên sỏi. Hai viên sỏi rỗng của đống thứ nhất là những viên mà nước đi thắng lấy đi. Phải: các đống ở hệ nhị phân, trong các cột 8, 4, 2 và 1, và tổng Nim của chúng ở hàng cuối. Cột được tô đậm chứa chữ số đứng đầu của tổng Nim. Đống thứ nhất là đống duy nhất có chữ số 1 trong cột đó.
:::

Một thế có thể có nhiều nước đi thắng: mỗi nước cho một đống có chữ số 1 ở vị trí đứng đầu của $s$. Với các đống 1, 2 và 4, tổng Nim là 7, và chỉ đống 4 có chữ số ở vị trí 4. Vậy nước đi thắng duy nhất lấy 1 viên sỏi từ nó, còn 3, và để lại $1 \oplus 2 \oplus 3 = 0$.

Chương trình examples/D11/grundy tìm nước đi trong vài dòng. Vòng lặp kiểm tra $h \oplus s < h$, điều đúng khi và chỉ khi $h$ có chữ số 1 ở vị trí đứng đầu của $s$.

::: algorithm alg:cgt-nim-move (Một nước đi thắng trong Nim)
1. tính tổng Nim $s$ của các đống
2. nếu $s = 0$, báo rằng không nước đi nào thắng
3. tìm một đống $h$ với $h \oplus s < h$
4. giảm đống này xuống $h \oplus s$
:::

```go file=examples/D11/grundy/grundy.go region=nimmove
s := NimSum(heaps)
if s == 0 {
    return 0, 0, false // a P-position: every move loses
}
for i, h := range heaps {
    if h^s < h { // h has a 1 in the leading digit of s
        return i, h ^ s, true
    }
}
panic("unreachable: some heap has the leading digit of s")
```

Các kiểm thử so sánh định lý với một phép tìm kiếm trên cây trò chơi cho mọi thế có ba đống với nhiều nhất 12 viên sỏi, và kiểm tra rằng mỗi nước đi của chương trình để lại tổng Nim bằng 0.

## Những trò chơi là Nim trá hình

Nhiều trò chơi trở thành Nim khi ta tìm ra đúng các đống. Đây là một ví dụ. Một hàng ô vuông chứa một số đồng xu, nhiều nhất một đồng trên mỗi ô. Một nước đi lấy một đồng xu và trượt nó sang trái, đến một ô trống, mà không vượt qua đồng xu khác. Người chơi không thể đi là người thua. Đánh số các đồng xu từ bên phải, và cho $g_i$ là số ô trống giữa đồng xu $i$ và đồng xu, hoặc đầu bên trái, ở bên trái nó. Một nước đi chuyển đồng xu $i$ đi $t$ ô làm $g_i$ giảm $t$, và với $i \ge 2$ nó làm $g_{i-1}$ tăng $t$. Các đống là các khoảng trống $g_1, g_3, g_5, \dots$ ở các vị trí lẻ. Một nước đi của một đồng xu có số thứ tự lẻ là một nước đi Nim trên một đống. Một nước đi của một đồng xu $i$ có số thứ tự chẵn làm tăng khoảng trống lẻ $g_{i-1}$, và khi đó người kia có thể chuyển đồng xu $i - 1$ đi cùng $t$ ô và khôi phục mọi khoảng trống lẻ. Trò chơi này là một dạng của Nim bậc thang, và @exr:cgt-staircase yêu cầu các chi tiết.

::: check chk:cgt-nim
1. Tính $5 \oplus 6$, $12 \oplus 10$ và $1 \oplus 2 \oplus 3$.
2. Trò chơi Nim với các đống 3, 4 và 5 có phải là thế P không? Tìm mọi nước đi thắng.
3. Vì sao $a_i \oplus s < a_i$ khi $a_i$ có chữ số 1 ở vị trí của chữ số đứng đầu của $s$?
4. Chứng tỏ rằng người đi sau thắng trò chơi Nim với các đống $a$, $b$ và $a \oplus b$, với mọi $a$ và $b$.
:::

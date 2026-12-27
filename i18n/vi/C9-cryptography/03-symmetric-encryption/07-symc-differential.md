---
title: "Những hiệu sống sót"
source: content/C9-cryptography/03-symmetric-encryption/07-symc-differential.md
source_hash: "bf4aed54"
translator: agent
reviewed_by: ""
---

Vào khoảng năm 1990, Biham và Shamir công bố một cách mới để tấn công các hệ mã [@bihamshamir1991]. Cách này không nhìn vào một khối, mà nhìn vào hai khối có một hiệu cố định $x \oplus x' = a$. Khóa vòng biến mất khỏi hiệu, vì $(x \oplus k) \oplus (x' \oplus k) = a$. Vậy kẻ tấn công có thể theo dõi hiệu qua hệ mã mà không cần khóa. Đây là **thám mã vi sai**. Chỉ các hộp S cản đường, và ở @sec:symc-aes ta đã thấy AES chọn hộp S của mình như thế nào để chống lại tấn công này. Bây giờ ta xem xét chính tấn công đó.

::: definition def:symc-difference-table (Bảng hiệu)
Cho $S$ là một hoán vị của $\{0, 1\}^s$. Bảng hiệu của $S$ có các phần tử
$$ D_S(a, b) = \#\{x \in \{0, 1\}^s : S(x \oplus a) \oplus S(x) = b\} \qquad (a, b \in \{0, 1\}^s) . $$ {#eq:symc-difference-table}
Với một $x$ phân phối đều, hiệu đầu vào $a$ cho hiệu đầu ra $b$ với xác suất $D_S(a, b)/2^s$.
:::

Mỗi hàng có tổng $2^s$, và hàng $a = 0$ chỉ có phần tử $D_S(0, 0) = 2^s$. Mọi phần tử đều chẵn, vì $x$ và $x \oplus a$ được đếm cùng nhau. Một ánh xạ tuyến tính đặt thay cho các hộp S sẽ biến một hiệu thành một hiệu cố định duy nhất.

## Một hệ mã nhỏ

Hệ mã của ta có các khối 16 bit, viết thành bốn chữ số thập lục phân. Hộp S tác động lên từng chữ số:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | a | b | c | d | e | f |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $S(x)$ | e | 4 | d | 1 | 2 | f | b | 8 | 3 | a | 6 | c | 5 | 9 | 0 | 7 |

Đây là hàng đầu tiên của hộp S đầu tiên của DES. Một vòng cộng một khóa vòng, áp dụng $S$ cho bốn chữ số, và di chuyển các bit. Ta đánh số các chữ số và các bit của một chữ số từ phải sang trái, bắt đầu từ 0. Khi đó bit $i$ của chữ số $j$ đi đến bit $j$ của chữ số $i$. Có bốn vòng. Vòng cuối không di chuyển các bit, và vòng này kết thúc bằng một khóa vòng thứ năm. Năm khóa vòng độc lập và phân phối đều, tổng cộng 80 bit.

Những hiệu nào đi qua tốt? Hàng $a = \texttt{b}$ của bảng có phần tử $D_S(\texttt{b}, \texttt{2}) = 8$. Vậy hiệu $\texttt{b}$ trở thành $\texttt{2}$ với xác suất $1/2$. Các phần tử tốt khác là $D_S(\texttt{a}, \texttt{8}) = 6$ và $D_S(\texttt{2}, \texttt{5}) = 6$, với xác suất $3/8$. Ta ghép các bước như vậy lại với nhau.

Một vết là một cách chọn một hiệu trước mỗi vòng, sao cho mỗi bước có xác suất dương. Một hộp S là hoạt động trong một vết nếu hiệu đầu vào của nó khác 0. Các khóa vòng phân phối đều và độc lập, nên đầu vào của mọi hộp S hoạt động đều phân phối đều và độc lập. Do đó cặp khối đi theo vết với xác suất
$$ p = \prod_{\text{hộp S hoạt động}} \frac{D_S(a, b)}{2^s} . $$ {#eq:symc-trail}

::: example ex:symc-trail (Vết tốt nhất qua ba vòng)
Bắt đầu với hiệu $\texttt{b0b0}$ (@fig:symc-trail). Ở vòng 1, hai hộp S hoạt động. Với xác suất $\frac12 \cdot \frac12$, hiệu sau hai hộp S này là $\texttt{2020}$. Bit 1 của các chữ số 3 và 1 chuyển đến các bit 3 và 1 của chữ số 1, nên hiệu tiếp theo là $\texttt{00a0}$. Ở vòng 2, một hộp S hoạt động và cho $\texttt{0080}$ với xác suất $\frac38$. Bit này chuyển thành $\texttt{2000}$. Ở vòng 3, một hộp S cho $\texttt{5000}$ với xác suất $\frac38$, và các bit chuyển thành $\texttt{0808}$. Tổng cộng
$$ p = \frac12 \cdot \frac12 \cdot \frac38 \cdot \frac38 = \frac{9}{256} \approx 0.035 . $$
Một phép tìm qua mọi vết bằng chương trình cho thấy không có vết nào qua ba vòng có xác suất lớn hơn. Với một hoán vị ngẫu nhiên, một hiệu đầu ra cho trước có xác suất $1/65535$.
:::

::: figure fig:symc-trail {fig=c9-symc-trail width=0.95}
Vết tốt nhất qua ba vòng của hệ mã nhỏ. Các hộp S hoạt động được tô màu và mang xác suất của chúng. Các số ở bên phải là các hiệu trước mỗi vòng. Tấn công đoán các bit của khóa nằm sau hai hộp S hoạt động của vòng 4.
:::

## Từ một vết đến khóa

Vết kết thúc trước các hộp S cuối cùng. Kẻ tấn công biết các bản mã, và sau các hộp S cuối cùng chỉ có khóa vòng cuối. Nếu kẻ tấn công đoán đúng các chữ số thích hợp của khóa này, thì kẻ tấn công có thể đi ngược qua các hộp S cuối cùng và xem hiệu $\texttt{0808}$ có ở đó hay không.

::: algorithm alg:symc-differential (Tấn công vi sai)
1. đầu vào: một vết qua mọi vòng trừ vòng cuối, từ hiệu $a$ đến hiệu $d$, với xác suất $p$
2. chọn $M$ khối phân phối đều $x$ và lấy bản mã $c$ của $x$ và bản mã $c'$ của $x \oplus a$
3. bỏ mỗi cặp có $c \oplus c'$ khác 0 tại các hộp S mà ở đó $d$ bằng 0
4. với mỗi phỏng đoán $g$ của khóa vòng cuối tại các hộp S hoạt động, đếm các cặp mà việc đi ngược với $g$ cho hiệu $d$
5. trả về phỏng đoán có số đếm lớn nhất
:::

Phỏng đoán đúng đếm mọi cặp đi theo vết, nên số đếm của nó vào khoảng $pM$ hoặc hơn. Một phỏng đoán sai đi ngược về một hiệu ít nhiều ngẫu nhiên. Số cặp $M$ nên là một bội nhỏ của $1/p$. Vậy nghịch đảo của xác suất tốt nhất là cái giá của tấn công, tính bằng số bản rõ được chọn.

```go file=examples/C9/symmetric/differential.go region=recover
// Count returns, for each guess g of the last round key inside mask, the
// number of pairs whose difference before the last S-boxes is d.
func Count(pairs [][2]uint16, d, mask uint16) map[uint16]int {
    count := make(map[uint16]int)
    for _, c := range pairs {
        if (c[0]^c[1])&^mask != 0 {
            continue // the pair cannot have followed the trail
        }
        for g := mask; ; g = (g - 1) & mask {
            u := Sub(Box4Inv, c[0]^g) ^ Sub(Box4Inv, c[1]^g)
            if u&mask == d {
                count[g]++
            }
            if g == 0 {
                break
            }
        }
    }
    return count
}
```

::: example ex:symc-last-key (Tám bit của khóa vòng cuối)
Ta lấy 400 cặp với hiệu $\texttt{b0b0}$ và kỳ vọng có khoảng $400 \cdot 9/256 \approx 14$ cặp đi theo vết. Các chữ số hoạt động là 2 và 0, nên có 256 phỏng đoán. Với khóa vòng cuối $\texttt{5b2c}$, chương trình đếm được 10 cặp cho phỏng đoán đúng $\texttt{0b0c}$ và 7 cặp cho phỏng đoán xếp thứ hai, $\texttt{0d0c}$. Trong 200 lần chạy với các khóa ngẫu nhiên, phỏng đoán đúng đứng đầu trong cả 200 lần. Với 100 cặp, phỏng đoán đúng đứng đầu trong 128 trên 200 lần chạy.

Những vết khác đi đến các chữ số khác của khóa vòng cuối. Khi khóa vòng cuối đã biết, kẻ tấn công bóc vòng cuối đi và tấn công một hệ mã có ba vòng. Vậy 80 bit của khóa bị tìm ra theo từng phần nhỏ.
:::

Các hệ mã thật có nhiều vòng hơn, và mỗi vòng nhân $p$ với một số nhỏ. Với DES, tấn công dùng bản rõ được chọn chỉ thành công trên lý thuyết, vì tấn công cần một số cặp khổng lồ. Với một hệ mã mới, nhà thiết kế phải chỉ ra rằng mỗi vết có xác suất nhỏ hơn rất nhiều so với $2^{-n}$.

## Vì sao AES chống lại được

Theo @prop:symc-sbox, một hộp S hoạt động của AES có xác suất không vượt quá $4/256 = 2^{-6}$. Vậy câu hỏi là phải có bao nhiêu hộp S hoạt động. Ở đây MixColumns và ShiftRows làm việc cùng nhau.

::: proposition prop:symc-active-boxes (Bốn vòng của AES)
Mọi vết qua bốn vòng của AES bắt đầu bằng một hiệu khác 0 đều có ít nhất là 25 hộp S hoạt động.
:::

::: proof
Chỉ mẫu của các byte khác 0 là quan trọng. AddRoundKey không thay đổi hiệu, và SubBytes không thay đổi mẫu của hiệu. Gọi $A_r$ là mẫu trước vòng $r$, và gọi $B_r$ là mẫu sau ShiftRows ở vòng $r$. Ta viết $\lvert A \rvert$ cho số byte khác 0 và $c(A)$ cho số cột khác 0. ShiftRows cho $\lvert B_r \rvert = \lvert A_r \rvert$. Số hộp S hoạt động là $\lvert A_1 \rvert + \lvert A_2 \rvert + \lvert A_3 \rvert + \lvert A_4 \rvert$. MixColumns biến mỗi cột của $B_r$ thành cột cùng vị trí của $A_{r+1}$, và MixColumns khả nghịch, nên $c(B_r) = c(A_{r+1})$.

Trước hết, xét hai vòng. Theo @prop:symc-mixcolumns, mỗi cột khác 0 của $B_r$ và ảnh của nó trong $A_{r+1}$ có tổng cộng ít nhất là 5 byte khác 0. Lấy tổng trên các cột, ta được
$$ \lvert A_r \rvert + \lvert A_{r+1} \rvert \ge 5\, c(B_r) . $$ {#eq:symc-two-rounds}
Với $r = 1$ và $r = 3$, bất đẳng thức này cho thấy số hộp S hoạt động ít nhất là $5\,(c(B_1) + c(B_3)) = 5\,(c(A_2) + c(B_3))$. Còn phải chứng minh $c(A_2) + c(B_3) \ge 5$.

Lấy một cột khác 0 trong $B_2$, và giả sử cột này có $u$ byte khác 0 trong $B_2$ và $v$ byte khác 0 trong $A_3$. Khi đó $u + v \ge 5$. ShiftRows chuyển bốn byte của một cột vào bốn cột khác nhau. Do đó $u$ byte trong $B_2$ đến từ $u$ cột khác nhau của $A_2$, nên $c(A_2) \ge u$. Còn $v$ byte trong $A_3$ đi đến $v$ cột khác nhau của $B_3$, nên $c(B_3) \ge v$. Cộng lại, $c(A_2) + c(B_3) \ge 5$.
:::

Vậy một vết qua bốn vòng có xác suất không vượt quá $2^{-6 \cdot 25} = 2^{-150}$. Chỉ có $2^{128}$ khối, nên không vết nào qua bốn vòng có ích gì, và AES-128 có mười vòng. Daemen và Rijmen chọn các thành phần của AES sao cho chứng minh ngắn này đúng [@daemen2002]. @exr:symc-wide-trail tổng quát hóa chứng minh này.

::: pitfall pit:symc-trail-proof (Điều mà cận này không chứng minh)
Cận này nói về một vết. Kẻ tấn công chỉ thấy hiệu đầu tiên và hiệu cuối cùng, và nhiều vết có thể có cùng hai đầu mút. Xác suất của các vết đó cộng lại với nhau. Công thức @eq:symc-trail cũng dùng các khóa vòng độc lập, còn các khóa vòng của AES đến từ một khóa. Vậy mệnh đề là một bằng chứng mạnh, nhưng không phải là một chứng minh rằng AES là một hoán vị giả ngẫu nhiên.
:::

::: check chk:symc-differential
1. Hãy tính hàng $a = \texttt{f}$ của bảng hiệu với $x = \texttt{0}$ và $x = \texttt{1}$: hai giá trị nào của $b$ xuất hiện?
2. Kẻ tấn công dùng vết của @ex:symc-trail nhưng bỏ vòng đầu tiên, bắt đầu từ $\texttt{00a0}$. Xác suất của vết này là bao nhiêu?
3. Hãy tìm một mẫu có 25 hộp S hoạt động trong các số đếm $\lvert A_1 \rvert, \ldots, \lvert A_4 \rvert$ mà chứng minh cho phép.
:::

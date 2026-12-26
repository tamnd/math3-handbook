---
title: Các trường khác
source: content/A1-linear-algebra/04-spaces/07-other-fields.md
source_hash: "e6311158"
translator: agent
reviewed_by: ""
---

Cho đến giờ, vô hướng là các số thực. Định nghĩa không gian vectơ chỉ dùng vài tính chất của chúng: ta cộng và nhân được chúng, các quy tắc đại số thông thường đúng, và phép khử còn chia cho các phần tử trụ. Những hệ thống số khác cũng có các tính chất này, và không gian vectơ trên chúng hoạt động theo cùng một cách. Mục này gọi tên các tính chất đó, rồi dùng hệ thống nhỏ nhất như vậy, gồm hai số 0 và 1, để xây dựng một mã sửa lỗi.

::: definition def:field (Trường)
Một **trường** là một tập hợp $F$ cùng với phép cộng $a + b$ và phép nhân $ab$ các phần tử của nó, và hai phần tử $0$ và $1$ với $0 \neq 1$, sao cho với mọi $a$, $b$, $c$ thuộc $F$:

1. $a + b = b + a$ và $ab = ba$;
2. $(a + b) + c = a + (b + c)$ và $(ab)c = a(bc)$;
3. $a(b + c) = ab + ac$;
4. $a + 0 = a$ và $1a = a$;
5. mỗi $a$ có một phần tử đối $-a$ trong $F$ với $a + (-a) = 0$;
6. mỗi $a \neq 0$ có một nghịch đảo $a^{-1}$ trong $F$ với $aa^{-1} = 1$.
:::

::: lean def:field
:::

Trong một trường, ta trừ được, $a - b = a + (-b)$, và chia được cho mọi $b$ khác không, $a/b = ab^{-1}$. Các số thực $\mathbb{R}$ lập thành một trường, các số hữu tỉ $\mathbb{Q}$, tức là các phân số $p/q$ của các số nguyên với $q \neq 0$, cũng vậy. Các số phức $\mathbb{C}$ cũng lập thành một trường: nghịch đảo của $a + bi \neq 0$ là $(a - bi)/(a^2 + b^2)$. Các số nguyên $\mathbb{Z}$ không lập thành trường, vì $2$ không có nghịch đảo trong đó: phương trình $2b = 1$ không có nghiệm nguyên.

Trường nhỏ nhất có hai phần tử. Đặt $\mathbb{F}_2 = \{0, 1\}$, với các bảng
$$ \begin{array}{c|cc} + & 0 & 1 \\ \hline 0 & 0 & 1 \\ 1 & 1 & 0 \end{array} \qquad\qquad \begin{array}{c|cc} \cdot & 0 & 1 \\ \hline 0 & 0 & 0 \\ 1 & 0 & 1 \end{array} $$
Đây là tổng và tích của các số nguyên, trong đó chỉ giữ lại số dư khi chia cho 2: số chẵn thành 0 và số lẻ thành 1. Các quy tắc của trường đúng vì chúng đúng cho số nguyên, và số dư của một tổng hay một tích chỉ phụ thuộc vào số dư của các số hạng. Điểm mới là $1 + 1 = 0$, nên $-1 = 1$, và trong $\mathbb{F}_2$ phép trừ trùng với phép cộng. Phần tử khác không duy nhất là 1, và nghịch đảo của nó là 1.

Các số dư khi chia cho 4 không lập thành trường. Trong hệ thống đó, $2 \cdot 2 = 4$ có số dư 0, và $2b$ bằng 0 hoặc 2 với mọi $b$, nên 2 không có nghịch đảo. Tổng quát, các số dư khi chia cho $n$ lập thành một trường đúng khi $n$ là số nguyên tố (@exr:f2-arithmetic xét $n = 3$).

## Không gian vectơ trên một trường

Thay các số thực bằng một trường $F$ trong @def:vector-space: các vô hướng $c$ và $d$ giờ là phần tử của $F$, và tám quy tắc được hiểu trong $F$. Ta được một không gian vectơ trên $F$. Các ví dụ ở @sec:examples vẫn dùng được. Tập $F^n$ các danh sách $n$ phần tử của $F$ là một không gian vectơ trên $F$. Tập $F^{m \times n}$ các ma trận cỡ $m \times n$ có phần tử thuộc $F$ cũng vậy, và tập các hàm từ một tập $S$ vào $F$ cũng vậy.

Mọi điều trong chương này cho đến giờ chỉ dùng các quy tắc của trường. Điều đó cũng đúng với phép khử, hạng, các nghiệm đặc biệt và ma trận nghịch đảo ở Chương 2 và Chương 3: chúng chỉ cộng, trừ, nhân và chia cho các phần tử trụ khác không, ngoài ra không gì khác. Vì vậy @alg:gauss-jordan, @thm:rank-nullity và @alg:column-space-test dùng được trên mọi trường, với phép tính của trường đó. Độ dài, góc và tích vô hướng ở Chương 1 thì khác. Chúng dùng thứ tự của các số thực và căn bậc hai, nên bị bỏ lại khi ta đổi trường.

Trên $\mathbb{F}_2$, không gian vectơ $\mathbb{F}_2^n$ là hữu hạn: mỗi thành phần trong $n$ thành phần là 0 hoặc 1, nên nó có $2^n$ vectơ. Các vectơ của nó là các từ $n$ bit mà máy tính lưu trữ và truyền đi. Mỗi vectơ là vectơ đối của chính nó, vì $\mathbf{v} + \mathbf{v} = (1 + 1)\mathbf{v} = \mathbf{0}$. Các vô hướng chỉ có 0 và 1, nên điều kiện 3 của @thm:subspace-test đúng mỗi khi điều kiện 1 đúng: một tập con của $\mathbb{F}_2^n$ là không gian con đúng khi nó chứa $\mathbf{0}$ và đóng với phép cộng.

::: example ex:parity-code (Kiểm tra chẵn lẻ)
Không gian null của ma trận $\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$ cỡ $1 \times 3$ trên $\mathbb{F}_2$ là tập các từ $x_1x_2x_3$ có $x_1 + x_2 + x_3 = 0$:
$$ N\left(\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}\right) = \{000, 110, 101, 011\}. $$
Đó là các từ có một số chẵn chữ số 1. Để gửi hai bit $x_1x_2$, ta thêm bit kiểm tra $x_3 = x_1 + x_2$. Nếu đường truyền làm đổi một bit, từ nhận được có một số lẻ chữ số 1 và không qua được phép kiểm tra. Khi đó bên nhận biết đã có lỗi, nhưng không biết lỗi ở đâu.
:::

## Mã Hamming

Richard Hamming tìm ra một không gian con của $\mathbb{F}_2^7$ làm được nhiều hơn: nó định vị được một lỗi đơn, nên bên nhận có thể sửa lỗi đó [@hamming1950]. Xét ma trận cỡ $3 \times 7$ trên $\mathbb{F}_2$ có cột $j$ là số $j$ viết trong hệ cơ số hai, chữ số thấp nhất ở trên cùng:
$$ H = \begin{bmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{bmatrix}. $$ {#eq:hamming-matrix}
Chẳng hạn, cột 5 là $(1, 0, 1)$, vì $5 = 1 + 0 \cdot 2 + 1 \cdot 4$. Bảy cột là bảy vectơ khác không của $\mathbb{F}_2^3$, mỗi vectơ xuất hiện một lần. Mã Hamming là không gian null $N(H)$, một không gian con của $\mathbb{F}_2^7$ theo @thm:null-space-subspace. Các vectơ của nó là các từ mã.

Các cột 1, 2 và 4 của $H$ là các cột của ma trận đơn vị, nên $H$ đã ở dạng bậc thang rút gọn nếu không kể thứ tự các cột. Các biến trụ là $x_1$, $x_2$, $x_4$, còn các biến tự do là $x_3$, $x_5$, $x_6$, $x_7$. Hàng 1 của $H\mathbf{x} = \mathbf{0}$ là $x_1 + x_3 + x_5 + x_7 = 0$, tức là $x_1 = x_3 + x_5 + x_7$, vì trong $\mathbb{F}_2$ trừ cũng là cộng. Các biến tự do có thể nhận $2^4 = 16$ bộ giá trị bất kỳ, nên mã có 16 từ mã, và mỗi danh sách 4 bit dữ liệu điền vào các vị trí tự do của đúng một từ mã.

::: algorithm alg:hamming (Mã Hamming)
1. đặt các bit dữ liệu $d_1, d_2, d_3, d_4$ vào các vị trí 3, 5, 6, 7 của $\mathbf{c}$
2. đặt $c_1 = c_3 + c_5 + c_7$, $c_2 = c_3 + c_6 + c_7$ và $c_4 = c_5 + c_6 + c_7$, với các tổng tính trong $\mathbb{F}_2$
3. gửi $\mathbf{c}$, và gọi $\mathbf{r}$ là từ nhận được
4. tính hội chứng $\mathbf{s} = H\mathbf{r}$
5. nếu $\mathbf{s} \neq \mathbf{0}$
6. | đọc $\mathbf{s}$ như một số $j$ trong hệ cơ số hai, và đổi bit $j$ của $\mathbf{r}$
7. trả về các bit ở các vị trí 3, 5, 6, 7 của $\mathbf{r}$
:::

Các bước 1 và 2 giải $H\mathbf{c} = \mathbf{0}$, nên $\mathbf{c}$ là một từ mã. Giả sử đường truyền làm đổi nhiều nhất một bit. Nếu không bit nào bị đổi thì $\mathbf{r} = \mathbf{c}$ và $H\mathbf{r} = \mathbf{0}$. Nếu bit $j$ bị đổi thì $\mathbf{r} = \mathbf{c} + \mathbf{e}_j$, trong đó $\mathbf{e}_j$ có một chữ số 1 duy nhất ở vị trí $j$, và
$$ H\mathbf{r} = H\mathbf{c} + H\mathbf{e}_j = \mathbf{0} + (\text{cột } j \text{ của } H). $$
Cột $j$ là số $j$ trong hệ cơ số hai, nên bước 6 tìm ra vị trí của lỗi và đổi bit đó lại. Chứng minh chỉ dùng một tính chất của mã: nó là một không gian null, nên $H$ biến một từ mã cộng một lỗi thành cột ứng với lỗi đó.

::: example ex:hamming-run (Gửi 1011)
Các bit dữ liệu là $1011$. Bước 1 đặt chúng vào các vị trí 3, 5, 6, 7, và bước 2 cho $c_1 = 1 + 0 + 1 = 0$, $c_2 = 1 + 1 + 1 = 1$, $c_4 = 0 + 1 + 1 = 0$. Từ mã là $\mathbf{c} = 0110011$. Giả sử đường truyền làm đổi bit 5, nên $\mathbf{r} = 0110111$. Các chữ số 1 của $\mathbf{r}$ nằm ở các vị trí 2, 3, 5, 6, 7, và $H\mathbf{r}$ là tổng của các cột tương ứng của $H$:
$$ H\mathbf{r} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}. $$
Hội chứng là $1 + 0 \cdot 2 + 1 \cdot 4 = 5$, nên bước 6 đổi bit 5 lại và khôi phục $\mathbf{c}$. Bước 7 trả về $1011$.
:::

Đoạn mã Go lưu một từ dưới dạng một mảng 7 bit, vị trí $i$ trong văn bản ứng với chỉ số $i - 1$. Hàm `Encode` thực hiện các bước 1 và 2, dùng `% 2` để lấy số dư khi chia cho 2.

```go file=examples/A1/codes/hamming.go region=encode
w[2], w[4], w[5], w[6] = d[0], d[1], d[2], d[3]
w[0] = (w[2] + w[4] + w[6]) % 2 // row 1 of H: places 1, 3, 5, 7
w[1] = (w[2] + w[5] + w[6]) % 2 // row 2 of H: places 2, 3, 6, 7
w[3] = (w[4] + w[5] + w[6]) % 2 // row 3 of H: places 4, 5, 6, 7
```

Hàm `Syndrome` cộng các cột của $H$ ở những vị trí có chữ số 1. Mỗi cột của $H$ là một số trong hệ cơ số hai, và tổng của hai cột như vậy trong $\mathbb{F}_2^3$ cộng các chữ số mà không có nhớ. Đó chính là phép toán `^` của Go, phép hoặc loại trừ của hai số. Kết quả trực tiếp là số $j$ ở bước 6. Phần kiểm thử của gói mã hóa cả 16 từ dữ liệu, lần lượt đổi từng bit trong 7 bit, và kiểm tra rằng `Correct` trả lại đúng dữ liệu.

```go file=examples/A1/codes/hamming.go region=syndrome
s := 0
for i := 0; i < 7; i++ {
    if w[i] == 1 {
        s ^= i + 1 // column i+1 of H is the number i+1 in base two
    }
}
return s
```

Các từ mã có một cấu trúc riêng. Ngoài $0000000$ và $1111111$, có bảy từ mã có ba chữ số 1 và bảy từ mã có bốn chữ số 1. Một từ có chữ số 1 ở các vị trí $a$, $b$, $c$ là từ mã khi các cột $a$, $b$, $c$ của $H$ có tổng bằng $\mathbf{0}$. Điều này xảy ra khi cộng các chữ số cơ số hai của $a$ và $b$ mà không nhớ thì được $c$. @fig:hamming-cube vẽ bảy bộ ba này thành bảy đường của một hình có bảy điểm, mặt phẳng Fano. Mỗi hai điểm trong bảy điểm nằm trên đúng một đường. Vì vậy mỗi hai vị trí cùng mang chữ số 1 trong đúng một từ mã có ba chữ số 1.

::: figure fig:hamming-cube {fig=a1-hamming-cube width=0.5}
Bảy từ mã của mã Hamming có ba chữ số 1. Các điểm là các vị trí từ 1 đến 7, và mỗi đường, kể cả đường tròn, chứa ba vị trí của một từ mã. Cạnh được tô màu là từ mã $1110000$, có chữ số 1 ở các vị trí 1, 2 và 3.
:::

Hai từ mã khác nhau sai khác nhau ở ít nhất ba vị trí (@exr:hamming-distance). Một lỗi đưa một từ mã thành một từ sai khác với nó ở một vị trí và sai khác với mọi từ mã khác ở ít nhất hai vị trí. Vì vậy từ mã gần nhất là từ mã đúng, và hội chứng tìm ra nó. Hai lỗi là quá nhiều đối với mã này: khi đó hội chứng là tổng của hai cột khác nhau, khác không, và bước 6 đổi nhầm một bit thứ ba.

Thư viện Lean của cuốn sách phát biểu các quy tắc của trường thành một định nghĩa và chứng minh rằng mọi `Field` của Mathlib đều tuân theo chúng. Thư viện viết $\mathbb{F}_2$ thành `ZMod 2`, định nghĩa $H$ qua các chữ số cơ số hai của số thứ tự cột, và chứng minh các tính chất làm nền cho @alg:hamming. Mã là một không gian con. Một từ mã có lỗi ở vị trí $j$ có hội chứng là cột $j$. Bảy cột khác nhau và khác không. Lean kiểm tra hai tính chất cuối bằng cách tính mọi trường hợp.

::: lean alg:hamming
:::

::: pitfall pit:division-by-two
Các kết quả có chia cho 2 không còn đúng trên $\mathbb{F}_2$, nơi $2 = 1 + 1 = 0$. Các cách tách $A = \tfrac12(A + A^{\mathsf T}) + \tfrac12(A - A^{\mathsf T})$ và $f(x) = \tfrac12(f(x) + f(-x)) + \tfrac12(f(x) - f(-x))$ ở @sec:subspace-sums không có nghĩa ở đó. Thật vậy, trên $\mathbb{F}_2$ một ma trận phản đối xứng có $A^{\mathsf T} = -A = A$, nên nó đối xứng, và ma trận $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ vừa đối xứng vừa phản đối xứng. Tổng của hai không gian con này không phải là tổng trực tiếp. Tương tự, vectơ $(1, 1)$ của $\mathbb{F}_2^2$ có $(1, 1) \cdot (1, 1) = 1 + 1 = 0$, nên một vectơ khác không có thể trực giao với chính nó.
:::

::: check chk:fields
1. Trong $\mathbb{F}_2^3$, hãy tính $(1, 1, 0) + (0, 1, 1)$ và $(1, 0, 1) + (1, 0, 1)$.
2. $\{000, 111\}$ có là không gian con của $\mathbb{F}_2^3$ không? Còn $\{000, 100, 010\}$ thì sao?
3. Hãy mã hóa các bit dữ liệu $0001$ bằng @alg:hamming, và tìm hội chứng khi bit 2 của từ mã bị đổi.
:::

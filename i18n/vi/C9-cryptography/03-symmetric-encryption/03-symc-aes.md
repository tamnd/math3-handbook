---
title: "Mã khối và AES"
source: content/C9-cryptography/03-symmetric-encryption/03-symc-aes.md
source_hash: "c8cecdcb"
translator: agent
reviewed_by: ""
---

Hệ mã của @thm:symc-prf-encryption cần một hàm giả ngẫu nhiên. Trong thực tế, vị trí này do một cỗ máy đảm nhận. Cỗ máy này có kích thước cố định, và các nhà khoa học đã tấn công nó trong nhiều năm. Cỗ máy làm được nhiều hơn một hàm một chút, vì nó có thể chạy ngược.

::: definition def:symc-block-cipher (Mã khối)
Một **mã khối** với độ dài khối $n$ và độ dài khóa $\kappa$ là một hàm $E \colon \{0, 1\}^{\kappa} \times \{0, 1\}^n \to \{0, 1\}^n$ sao cho với mỗi khóa $k$, ánh xạ $E_k = E(k, \cdot)$ là một hoán vị của $\{0, 1\}^n$. Có các thuật toán nhanh để tính $E_k(x)$ và $E_k^{-1}(y)$.

Lợi thế của một bộ phân biệt $\mathcal{D}$ đối với $E$ là $\lvert \Pr[\mathcal{D}^{E_k} = 1] - \Pr[\mathcal{D}^{P} = 1] \rvert$, với một khóa phân phối đều $k$ và một hoán vị ngẫu nhiên phân phối đều $P$ của $\{0, 1\}^n$. Bộ phân biệt có thể hỏi giá trị tại những khối do nó chọn.
:::

Nếu các độ dài $n$ và $\kappa$ tăng theo tham số $\lambda$, thì $E$ được gọi là một hoán vị giả ngẫu nhiên nếu lợi thế này không đáng kể với mọi bộ phân biệt hiệu quả. Một mã khối thật có hai số cố định thay cho $\lambda$. Với các kích thước cố định, từ “không đáng kể” không nói lên điều gì. Thay vào đó, ta nói lợi thế có thể lớn đến đâu với thời gian và số truy vấn cho trước. Với một mã khối tốt, phương pháp tốt nhất đã biết không được nhanh hơn việc thử các khóa. Một mã khối là một thành phần cơ sở. Cách mã khối mã hóa một văn bản dài là chủ đề của @sec:symc-modes.

## Các vòng của AES

**AES**, Advanced Encryption Standard (chuẩn mã hóa tiên tiến), là một mã khối với các khối 128 bit. Daemen và Rijmen thiết kế AES [@daemen2002], và AES đã thắng một cuộc thi công khai. AES là một chuẩn của Hoa Kỳ từ năm 2001 [@fips197]. Khóa của AES có 128, 192 hoặc 256 bit, và AES có 10, 12 hoặc 14 vòng. Ta mô tả AES-128.

16 byte của một khối điền vào một hình vuông bốn hàng và bốn cột, gọi là trạng thái, theo từng cột một. Một byte với các bit $b_7 \ldots b_0$ biểu diễn đa thức $b_7 x^7 + \cdots + b_1 x + b_0$, một phần tử của [[finite-field|trường]] $\mathbb{F}_{256} = \mathbb{F}_2[x]/(x^8 + x^4 + x^3 + x + 1)$ (@def:ffld-finite-field). Ta viết các byte bằng hai chữ số thập lục phân, nên $\texttt{53} = 01010011$. Tổng của hai byte là phép xor của chúng, và @alg:ffld-arith tính các tích và các nghịch đảo. Một vòng có bốn bước (@fig:symc-aes-round).

- SubBytes thay mỗi byte $a$ bằng $S(a)$, trong đó $S$ là hộp S mô tả ở dưới.
- ShiftRows dịch hàng $i$ sang trái $i$ vị trí, với $i = 0, 1, 2, 3$. Các byte rời khỏi hàng quay lại ở bên phải.
- MixColumns nhân mỗi cột với ma trận
$$ M = \begin{bmatrix} \texttt{02} & \texttt{03} & \texttt{01} & \texttt{01} \\ \texttt{01} & \texttt{02} & \texttt{03} & \texttt{01} \\ \texttt{01} & \texttt{01} & \texttt{02} & \texttt{03} \\ \texttt{03} & \texttt{01} & \texttt{01} & \texttt{02} \end{bmatrix} . $$ {#eq:symc-mix}
- AddRoundKey cộng 16 byte của khóa vòng.

::: figure fig:symc-aes-round {fig=c9-symc-aes-round width=1.0}
Vòng 1 của ví dụ trong chuẩn [@fips197, Phụ lục B]. Bốn byte được tô màu bắt đầu trên một đường chéo. ShiftRows đưa bốn byte này vào một cột, và MixColumns tạo mỗi byte mới của cột từ cả bốn byte.
:::

::: algorithm alg:symc-aes (AES-128)
1. đầu vào: một khóa gồm 16 byte và một khối gồm 16 byte
2. tạo các khóa vòng $K_0, \ldots, K_{10}$ từ khóa theo @eq:symc-key-schedule
3. cộng $K_0$ vào trạng thái
4. với $r = 1, \ldots, 9$: SubBytes, ShiftRows, MixColumns, rồi cộng $K_r$
5. SubBytes, ShiftRows, rồi cộng $K_{10}$
6. trả về trạng thái
:::

Mỗi bước đều đảo ngược được, và hệ mã ngược thực hiện các bước ngược theo thứ tự đảo lại. Để có các khóa vòng, gọi $w_0, w_1, w_2, w_3$ là bốn cột của khóa, và với $4 \le i \le 43$, đặt
$$ w_i = \begin{cases} w_{i-4} \oplus w_{i-1} & \text{nếu } 4 \nmid i, \\ w_{i-4} \oplus S(w_{i-1} \uparrow) \oplus (x^{i/4 - 1}, 0, 0, 0) & \text{nếu } 4 \mid i . \end{cases} $$ {#eq:symc-key-schedule}
Ở đây $w \uparrow$ là cột $w$ sau khi byte trên cùng của nó đã chuyển xuống dưới cùng, và $S$ tác động lên từng byte. Các cột $w_{4r}, \ldots, w_{4r+3}$ tạo thành $K_r$.

::: example ex:symc-aes (Hai phần tử tính bằng tay)
Lấy byte đầu tiên sau MixColumns trong @fig:symc-aes-round. Byte này bằng $\texttt{02} \cdot \texttt{d4} \oplus \texttt{03} \cdot \texttt{bf} \oplus \texttt{5d} \oplus \texttt{30}$. Thừa số $\texttt{02}$ là $x$. Thừa số này dịch byte sang trái, và nếu một bit rơi ra ngoài thì ta cộng thêm $\texttt{1b}$. Vậy $\texttt{02} \cdot \texttt{d4} = \texttt{a8} \oplus \texttt{1b} = \texttt{b3}$. Tương tự, $\texttt{02} \cdot \texttt{bf} = \texttt{7e} \oplus \texttt{1b} = \texttt{65}$, nên $\texttt{03} \cdot \texttt{bf} = \texttt{65} \oplus \texttt{bf} = \texttt{da}$. Tổng là $\texttt{b3} \oplus \texttt{da} \oplus \texttt{5d} \oplus \texttt{30} = \texttt{04}$, như trong hình.
:::

Chương trình làm theo thuật toán. Với khóa $\texttt{000102} \ldots \texttt{0f}$ và khối $\texttt{00112233445566778899aabbccddeeff}$, chương trình cho $\texttt{69c4e0d86a7b0430d8cdb78070b4c55a}$, giống như chuẩn năm 2001 trong Phụ lục C.1 của nó. Chương trình cho cùng kết quả với thư viện Go trên 2000 cặp khóa và khối ngẫu nhiên.

```go file=examples/C9/symmetric/aes.go region=encrypt
// Encrypt sends one block through AES-128.
func Encrypt(key, block [16]byte) [16]byte {
    rk := ExpandKey(key)
    s := State(block)
    s.AddRoundKey(rk[0])
    for r := 1; r <= 10; r++ {
        s.SubBytes()
        s.ShiftRows()
        if r < 10 {
            s.MixColumns()
        }
        s.AddRoundKey(rk[r])
    }
    return s
}
```

## Hộp S

ShiftRows, MixColumns và AddRoundKey là các ánh xạ affine trên $\mathbb{F}_2$. Nếu SubBytes cũng affine thì toàn bộ hệ mã sẽ là $x \mapsto Ax + v_k$ với một ma trận cố định $A$, và một cặp đã biết gồm một khối và bản mã của nó sẽ giải mã được mọi khối khác. Vậy toàn bộ sức kháng cự bắt đầu từ một ánh xạ trên tập gồm 256 byte. Một **hộp S**, hay hộp thay thế, là một ánh xạ phi tuyến trên một tập nhỏ các xâu, cho bằng một bảng. Hộp S của AES lấy nghịch đảo $a^{-1}$ trong $\mathbb{F}_{256}$, với $0^{-1} = 0$, rồi áp dụng một ánh xạ affine. Nếu $b = a^{-1}$ có các bit $b_7 \ldots b_0$ thì $S(a)$ có các bit
$$ s_i = b_i \oplus b_{i+4} \oplus b_{i+5} \oplus b_{i+6} \oplus b_{i+7} \oplus c_i , $$ {#eq:symc-sbox}
với các chỉ số lấy modulo 8 và hằng số $c = \texttt{63}$.

Với $a = \texttt{00}$, mọi $b_i$ đều bằng 0, nên $S(\texttt{00}) = \texttt{63}$. Với $a = \texttt{53}$, nghịch đảo là $\texttt{ca}$, như A5 tính bằng thuật toán Euclid. Các bit của nghịch đảo này là $11001010$. Khi đó $s_0 = b_0 \oplus b_4 \oplus b_5 \oplus b_6 \oplus b_7 \oplus c_0 = 0 \oplus 0 \oplus 0 \oplus 1 \oplus 1 \oplus 1 = 1$, và cả tám bit cùng nhau cho $S(\texttt{53}) = \texttt{ed}$.

Vì sao lại là nghịch đảo? Một tấn công mà ta gặp ở @sec:symc-differential đi theo một hiệu. Tấn công này mã hóa $x$ và $x \oplus a$ rồi hỏi hai đầu ra có hiệu bằng $b$ thường xuyên đến mức nào. Một ánh xạ tuyến tính trả lời một cách chắc chắn. Điều tốt nhất mà một hộp S có thể làm là trải các câu trả lời ra trên nhiều giá trị $b$.

::: proposition prop:symc-sbox (Các hiệu qua hộp S)
Cho $a, b \in \mathbb{F}_{256}$ với $a \ne 0$. Số các $x \in \mathbb{F}_{256}$ với $S(x \oplus a) \oplus S(x) = b$ là 0, 2 hoặc 4. Với mỗi $a \ne 0$, đúng một giá trị $b$ cho số 4, và đúng 126 giá trị của $b$ cho số 2.
:::

Chứng minh là @exr:symc-sbox. Ánh xạ affine chỉ đặt lại tên cho các $b$, nên câu hỏi là về $x^{-1}$. Với $x \ne 0, a$, phương trình $(x + a)^{-1} + x^{-1} = c$ trở thành một phương trình bậc 2 theo $x$, và trong một trường, phương trình này có nhiều nhất là hai nghiệm. Hai điểm $x = 0$ và $x = a$ có thể thêm hai nghiệm nữa. @fig:symc-sbox so sánh hộp S với một hoán vị ngẫu nhiên của các byte. Phần tử lớn nhất trong bảng hiệu của hoán vị này là 12.

::: figure fig:symc-sbox {fig=c9-symc-sbox width=0.9}
Bảng hiệu với các hiệu đầu vào từ $\texttt{01}$ đến $\texttt{20}$ (hàng) và các hiệu đầu ra từ $\texttt{01}$ đến $\texttt{20}$ (cột). Màu trắng là 0, màu nhạt là 2, màu đậm là 4, và màu đen là 6 trở lên. Hộp S của AES không có giá trị nào lớn hơn 4. Hoán vị ngẫu nhiên có 19 ô đen trong góc này.
:::

## Ma trận

Một hộp S thay đổi một byte. Ma trận $M$ biến một byte thay đổi thành nhiều byte thay đổi. Để đo điều này, gọi $\operatorname{wt}(u)$ là số phần tử khác 0 của một cột $u$. **Số nhánh** của một ma trận khả nghịch $M$ là giá trị nhỏ nhất của $\operatorname{wt}(u) + \operatorname{wt}(Mu)$ trên mọi cột $u \ne 0$.

::: proposition prop:symc-mixcolumns (Số nhánh của MixColumns)
Ma trận $M$ của @eq:symc-mix có số nhánh bằng 5. Vậy nếu hai cột khác nhau ở $j \ge 1$ byte thì ảnh của chúng qua $M$ khác nhau ở ít nhất là $5 - j$ byte.
:::

Để có cận dưới, mọi ma trận con vuông của $M$ phải có định thức khác 0. Có 69 ma trận con như vậy, và @exr:symc-mixcolumns làm phần việc này và suy ra khẳng định. Nếu một cột có đúng một byte khác 0 là $u$ thì $M$ biến cột đó thành bốn byte khác 0 là $\texttt{02} u, u, u, \texttt{03} u$, nên giá trị 5 đạt được. Không ma trận cỡ 4 nào có thể có số nhánh lớn hơn, vì $Mu$ chỉ có bốn phần tử.

ShiftRows trải bốn byte thay đổi của một cột ra bốn cột. Vậy một byte thay đổi trở thành 4 byte thay đổi sau một vòng và 16 byte sau hai vòng (@fig:symc-diffusion).

::: figure fig:symc-diffusion {fig=c9-symc-diffusion width=1.0}
Hiệu của hai trạng thái của AES khi các đầu vào khác nhau ở một bit. Các ô rỗng là những byte trùng nhau. Sau vòng 1, một cột đã thay đổi. Ở vòng 2, ShiftRows chuyển bốn byte của cột đó vào bốn cột, rồi MixColumns làm thay đổi mọi byte.
:::

::: pitfall pit:symc-aes-code (Một chương trình đúng vẫn có thể làm lộ thông tin)
Chương trình ở trên tra một bảng tại một vị trí phụ thuộc vào khóa. Trên một bộ xử lý thật, thời gian của một lần tra như vậy phụ thuộc vào nội dung của bộ nhớ đệm (cache), và một kẻ tấn công đo thời gian sẽ biết được thông tin về khóa. Các thư viện đã được kiểm nghiệm dùng các lệnh AES của bộ xử lý, hoặc dùng mã không có những lần tra như vậy.
:::

AES tốt đến đâu? Chưa có chứng minh nào về độ an toàn của AES. Tấn công đầu tiên lên toàn bộ AES-128 mà nhanh hơn tìm vét cạn qua mọi khóa đã xuất hiện vào năm 2011. Tấn công này cần khoảng $2^{126.1}$ lần gọi hệ mã thay cho $2^{128}$ [@bogdanov2011], và điều này không gây nguy hiểm cho người dùng. Vậy giả thiết rằng AES là một hoán vị giả ngẫu nhiên đã sống sót qua một thử thách công khai lâu dài.

::: check chk:symc-aes
1. Hãy tính $S(\texttt{01})$ từ @eq:symc-sbox.
2. Một nhà thiết kế bỏ ShiftRows khỏi mọi vòng. Một byte của khối có thể ảnh hưởng đến bao nhiêu byte của bản mã?
3. Vì sao vòng cuối có thể bỏ MixColumns mà không mất độ an toàn? Hãy nghĩ đến một kẻ tấn công áp dụng $M^{-1}$ cho bản mã.
:::

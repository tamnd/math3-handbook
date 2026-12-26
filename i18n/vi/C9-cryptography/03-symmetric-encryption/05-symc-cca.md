---
title: "Kẻ tấn công sửa văn bản"
source: content/C9-cryptography/03-symmetric-encryption/05-symc-cca.md
source_hash: "522afe2c"
translator: agent
reviewed_by: ""
---

Một kẻ tấn công trên đường truyền có thể làm nhiều hơn là đọc. Kẻ tấn công có thể sửa một bản mã và quan sát bên nhận làm gì. Bên nhận trả lời, phàn nàn hay im lặng? Mỗi phản ứng cho biết điều gì đó về văn bản đã giải mã. Ta đưa điều này vào trò chơi ở dạng mạnh nhất: kẻ tấn công có thể yêu cầu những phép giải mã đầy đủ.

::: definition def:symc-cca (Độ an toàn trước tấn công chọn bản mã)
Trò chơi chọn bản mã là trò chơi của @def:symc-cpa với một bổ sung. Vào bất kỳ lúc nào, $\mathcal{A}$ có thể gửi một xâu $c'$ và nhận $\mathrm{Dec}(k, c')$. Kết quả này là một thông điệp, hoặc là ký hiệu $\bot$ nếu $c'$ không phải là một bản mã đúng. Sau khi bản mã thách đấu $c$ đã được gửi, truy vấn $c' = c$ không được phép.

Hệ mã có **độ an toàn trước tấn công chọn bản mã**, hay độ an toàn CCA, nếu với mọi kẻ tấn công hiệu quả, lợi thế $\lvert \Pr[b' = b] - \frac12 \rvert$ là không đáng kể.
:::

Cần cấm đúng một truy vấn này, vì truy vấn đó sẽ cho ngay câu trả lời. Không bên nhận nào phát ra các phép giải mã như vậy. Định nghĩa cố ý mạnh: một hệ mã vượt qua được trò chơi này thì an toàn, dù bên nhận để lộ ra điều gì. Các hệ mã của @sec:symc-modes không vượt qua được.

::: proposition prop:symc-malleable (Sửa một bit trong chế độ bộ đếm)
Cho $N \,\|\, y$ là một bản mã của $m$ trong chế độ bộ đếm. Khi đó với mỗi xâu $d$ có độ dài bằng độ dài của $m$, xâu $N \,\|\, (y \oplus d)$ được giải mã thành $m \oplus d$. Một kẻ tấn công với một truy vấn giải mã có lợi thế $\frac12$ trong trò chơi chọn bản mã.
:::

Chứng minh là @exr:symc-malleable. Điều tương tự đúng với các hệ mã @eq:symc-stream và @eq:symc-prf-encryption, vì các hệ mã này cũng cộng một dãy đệm.

::: example ex:symc-flip (Một bit, tám trăm đồng tiền)
Một lệnh ngân hàng trong chế độ bộ đếm bắt đầu bằng $\texttt{PAY 100}$. Trong ASCII, chữ số 1 là $\texttt{31}$ và chữ số 9 là $\texttt{39}$. Hai chữ số này khác nhau ở một bit. Một kẻ tấn công biết dạng của lệnh. Kẻ tấn công lật bit này của byte thứ năm sau số dùng một lần, và ngân hàng đọc được $\texttt{PAY 900}$. Kẻ tấn công không biết được khóa hay dãy đệm.
:::

Một hệ mã cho phép những thay đổi có chủ đích như vậy được gọi là dễ uốn. Phép mã hóa che giấu một văn bản, nhưng không bảo vệ văn bản khỏi bị sửa.

## Một bit câu trả lời

Trong chế độ CBC, việc sửa một khối $c_{i-1}$ thêm cùng thay đổi đó vào $m_i$ và biến $m_{i-1}$ thành nhiễu. Điều đó trông kém hữu ích hơn. Nhưng chế độ CBC cần các khối đầy đủ, nên một thông điệp gồm các byte phải được điền thêm cho đủ. Phần đệm thông dụng thêm $p$ byte có giá trị $p$, trong đó $p$, với $1 \le p \le 16$, là số làm cho độ dài trở thành một bội của 16. Một thông điệp đã có độ dài như vậy được thêm 16 byte nữa. Bên nhận giải mã, đọc byte cuối $p$, và kiểm tra rằng $p$ byte cuối đều bằng $p$. Nếu không, bên nhận báo lỗi.

Lỗi này là một câu trả lời một bit. Giả sử một kẻ tấn công có thể gửi các bản mã và thấy phần đệm có đúng hay không. Một bên nhận như vậy được gọi là một máy kiểm tra phần đệm. Năm 2002, Vaudenay chỉ ra rằng một máy kiểm tra như vậy là đủ để giải mã mọi thứ [@vaudenay2002]. Đây là **tấn công dùng máy kiểm tra phần đệm**.

Cho $c$ là một khối của một bản mã CBC, và cho $c^-$ là khối đứng trước nó. Khối của thông điệp là $x \oplus c^-$ với $x = E_k^{-1}(c)$. Vậy chỉ cần tìm $x$. Kẻ tấn công gửi hai khối $r \,\|\, c$ với một khối $r$ do nó chọn. Bên nhận tính $x \oplus r$ và cho biết xâu này có kết thúc bằng một phần đệm đúng hay không.

Trước hết, lấy mọi byte của $r$ bằng 0, trừ byte cuối là $g$. Nếu byte cuối của $x \oplus r$ là $\texttt{01}$ thì phần đệm đúng. Vậy kẻ tấn công thử $g = 0, 1, 2, \ldots$ cho đến khi câu trả lời là có (@fig:symc-padding). Khi đó byte cuối của $x$ là $g \oplus \texttt{01}$. Khi đã biết byte này, kẻ tấn công đặt byte cuối của $x \oplus r$ bằng $\texttt{02}$ và tìm byte đứng trước nó theo cùng cách.

::: figure fig:symc-padding {fig=c9-symc-padding width=0.95}
Việc tìm byte cuối trong @ex:symc-padding. Hình (b) có một ô cho mỗi giá trị $g$ của byte cuối của $r$, với chữ số thứ nhất ở bên trái và chữ số thứ hai ở bên trên. Các truy vấn từ $\texttt{00}$ đến $\texttt{36}$ nhận câu trả lời “không”, và $\texttt{37}$ nhận câu trả lời “có”.
:::

::: algorithm alg:symc-padding-oracle (Giải mã bằng một máy kiểm tra phần đệm)
1. đầu vào: một khối $c$ và quyền truy cập máy kiểm tra; đầu ra: $x = E_k^{-1}(c)$, với các byte $x_1, \ldots, x_{16}$
2. với $j = 16, 15, \ldots, 1$:
   1. đặt $p = 17 - j$, và cho $r_i = 0$ với $i < j$ và $r_i = x_i \oplus p$ với $i > j$
   2. với $g = 0, 1, \ldots, 255$: đặt $r_j = g$ và hỏi về $r \,\|\, c$
   3. khi câu trả lời là có, đặt $x_j = g \oplus p$ và tiếp tục với $j$ tiếp theo
3. trả về $x$
:::

Có một chi tiết cần cẩn thận. Với $j = 16$, câu trả lời cũng là có nếu $x \oplus r$ kết thúc bằng $\texttt{02}\,\texttt{02}$ hoặc một phần đệm dài hơn khác. Kẻ tấn công phân biệt các trường hợp này bằng một truy vấn nữa, trong đó byte 15 của $r$ bị thay đổi. Một phần đệm $\texttt{01}$ vẫn đúng, còn một phần đệm dài hơn thì không. Với $j < 16$, byte cuối chắc chắn là $p$, nên câu trả lời “có” nghĩa là byte $j$ cũng bằng $p$.

```go file=examples/C9/symmetric/padding.go region=oracle
// Preimage finds x = D_k(c) from the answers of valid(r, c), which tells
// whether the block x + r ends in a correct padding.
func Preimage(valid func(r, c [16]byte) bool, c [16]byte) (x [16]byte) {
    for j := 15; j >= 0; j-- {
        p := byte(16 - j)
        var r [16]byte
        for i := j + 1; i < 16; i++ {
            r[i] = x[i] ^ p
        }
        for g := 0; g < 256; g++ {
            r[j] = byte(g)
            if !valid(r, c) {
                continue
            }
            if j == 15 { // is the padding really one byte 01?
                s := r
                s[14] ^= 1
                if !valid(s, c) {
                    continue
                }
            }
            x[j] = byte(g) ^ p
            break
        }
    }
    return x
}
```

Việc này cần bao nhiêu truy vấn? Một byte cần nhiều nhất là 256 truy vấn. Nếu $x_j$ phân phối đều thì giá trị $g$ đúng cũng phân phối đều, và trung bình là $(1 + 2 + \cdots + 256)/256 = 128.5$. Như vậy cần khoảng $16 \cdot 128.5 = 2056$ truy vấn cho một khối, trong khi việc tìm vét cạn khóa của AES cần $2^{128}$ bước. Trong một phép thử với 20000 khối ngẫu nhiên, giá trị trung bình là 2055.2.

::: example ex:symc-padding (Đọc một khối)
Lấy khóa AES $\texttt{000102} \ldots \texttt{0f}$, giá trị khởi đầu $c_0 = \texttt{3243f6a8885a308d313198a2e0370734}$ và thông điệp $\texttt{MEET AT PIER 9}$. Thông điệp có 14 byte, nên phần đệm là $\texttt{02}\,\texttt{02}$. Khối của bản mã là $c_1 = \texttt{daf0a9a137384e79bb7d05a75394f3d6}$. Chương trình không nhận được khóa. Chương trình thấy $c_0$ và $c_1$ và hỏi máy kiểm tra.

Câu trả lời “có” đầu tiên đến với $g = \texttt{37}$, giá trị thứ 56. Vậy $x_{16} = \texttt{37} \oplus \texttt{01} = \texttt{36}$, và byte cuối của thông điệp là $\texttt{36} \oplus \texttt{34} = \texttt{02}$. Với byte 15, byte cuối của $r$ là $\texttt{36} \oplus \texttt{02} = \texttt{34}$. Câu trả lời “có” đến với $g = \texttt{07}$, nên $x_{15} = \texttt{05}$ và byte của thông điệp là $\texttt{05} \oplus \texttt{07} = \texttt{02}$. Sau 1988 truy vấn, chương trình có cả 16 byte và in ra thông điệp cùng với phần đệm của nó.
:::

AES không đóng vai trò gì ở đây, và bất kỳ mã khối nào ở vị trí của AES cũng sẽ thất bại theo cùng cách. @thm:symc-cbc cũng không sai. Định lý đó nói về những kẻ tấn công chỉ chọn bản rõ, còn ở đây bên nhận làm nhiều hơn thế.

::: pitfall pit:symc-padding-cure (Che giấu lỗi không phải là cách chữa)
Ta có thể gửi cùng một thông báo lỗi trong mọi trường hợp. Khi đó thời gian cho đến lúc trả lời vẫn có thể khác nhau, vì một bên nhận gặp phần đệm sai sẽ dừng sớm hơn. Cách chữa là loại bỏ mỗi bản mã bị sửa trước khi xem nội dung của nó. Để làm việc này, bên gửi thêm một thẻ xác thực mà chỉ những người giữ khóa mới tính được. Phép xác thực như vậy là chủ đề của Chương 4, và phép xác thực đó cho độ an toàn CCA.
:::

Độ an toàn CCA đòi hỏi nhiều hơn độ an toàn CPA, và khoảng cách giữa hai loại có thể rộng hết mức. @exr:symc-key-leak dựng một hệ mã có độ an toàn CPA nhưng để lộ khóa của nó sau một truy vấn giải mã.

::: check chk:symc-cca
1. Trong trò chơi chọn bản mã, vì sao $\mathcal{A}$ được phép yêu cầu giải mã một xâu khác bản mã thách đấu ở một bit?
2. Sau khi thêm phần đệm, một thông điệp 32 byte có 48 byte. Vì sao không để nguyên thông điệp?
3. Kẻ tấn công sửa giá trị khởi đầu $c_0$ của một bản mã CBC bằng cách cộng thêm $d$. Bên nhận đọc được gì?
:::

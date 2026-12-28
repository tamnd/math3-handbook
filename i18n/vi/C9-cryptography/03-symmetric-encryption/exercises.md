---
title: "Bài tập"
source: content/C9-cryptography/03-symmetric-encryption/exercises.md
source_hash: "67db3ddb"
translator: agent
reviewed_by: ""
---

::: exercise exr:symc-two-texts {level=1}
Alice mã hóa hai văn bản, mỗi văn bản gồm 12 ký tự là chữ cái in hoa hoặc dấu cách, viết bằng ASCII, với cùng một dãy đệm. Các bản mã là
$$ \begin{aligned} c &= \texttt{a2 db ad fd 45 16 d0 01 c4 db ee 60}, \\ c' &= \texttt{a6 df aa ed 45 04 d7 16 c4 c2 e0 7d} . \end{aligned} $$

1. Hãy tính $c \oplus c'$. Hai văn bản trùng nhau ở những vị trí nào?
2. Kẻ tấn công đoán rằng một văn bản có từ THE ở các vị trí 6 đến 8. Trong ASCII, các chữ cái từ A đến Z là $\texttt{41}$ đến $\texttt{5a}$, và dấu cách là $\texttt{20}$. Văn bản kia có gì ở các vị trí đó?
3. Văn bản có THE bắt đầu bằng SEND. Văn bản kia bắt đầu như thế nào? Hãy đoán cả hai văn bản.
:::

::: exercise exr:symc-field {level=1}
Hãy làm việc bằng tay trong trường $\mathbb{F}_{256}$ của AES.

1. Hãy tính $\texttt{57} \cdot \texttt{02}$, $\texttt{57} \cdot \texttt{04}$, và cứ thế cho đến $\texttt{57} \cdot \texttt{80}$, rồi chỉ ra rằng $\texttt{57} \cdot \texttt{83} = \texttt{c1}$.
2. Hãy kiểm tra theo cùng cách rằng $\texttt{ca}$ là nghịch đảo của $\texttt{53}$.
:::

::: exercise exr:symc-ctr-inverse {level=1}
1. Hãy viết ra $\mathrm{Dec}(k, N \,\|\, c_1 \,\|\, \cdots \,\|\, c_\ell)$ cho chế độ bộ đếm, và kiểm tra rằng phép giải mã này trả về thông điệp. Vì sao bên nhận không bao giờ cần $E_k^{-1}$?
2. Bob chỉ muốn byte số 1000 của một thông điệp dài, trong đó byte đầu tiên có số thứ tự 0. Với $\nu = 96$ và $t = 32$, Bob cần đầu vào nào của AES, và byte nào của đầu ra?
3. Chế độ bộ đếm có an toàn không nếu $E_k$ là một hàm giả ngẫu nhiên nhưng không phải là một hoán vị? Số hạng nào của @eq:symc-ctr-bound thay đổi?
:::

::: exercise exr:symc-deterministic {level=2}
Hãy chứng minh @prop:symc-deterministic. Chứng minh dùng $\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m$ ở đâu? Sau đó, hãy đưa ra một hệ mã trong đó $\mathrm{Enc}$ thực hiện một lựa chọn ngẫu nhiên ở mỗi lần, nhưng không có độ an toàn CPA vì cùng lý do đó.
:::

::: exercise exr:symc-malleable {level=2}
Hãy chứng minh @prop:symc-malleable. Sau đó, hãy chỉ ra rằng chế độ CBC cũng không có độ an toàn CCA. Giả sử các thông điệp gồm các khối đầy đủ, không có phần đệm, và hãy tìm một kẻ tấn công với một truy vấn giải mã và lợi thế $\frac12$.
:::

::: exercise exr:symc-double {level=2}
1. Hãy chứng minh @prop:symc-double.
2. Cần bao nhiêu cặp $(m, c)$ của DES kép để kỳ vọng của số khóa sai nhỏ hơn $2^{-10}$?
3. Hãy mô tả tấn công lên $E_{k_3}(E_{k_2}^{-1}(E_{k_1}(m)))$ với một bảng gồm $2^\kappa$ mục. Tấn công này thực hiện bao nhiêu lần gọi hệ mã?
:::

::: exercise exr:symc-cbc-iv {level=2}
Một bên gửi dùng chế độ CBC với các giá trị khởi đầu $c_0 = 1, 2, 3, \ldots$, viết thành các khối, và không bao giờ lặp lại một giá trị nào.

1. Hãy đưa ra một kẻ tấn công với một truy vấn, một cặp và lợi thế $\frac12$ trong trò chơi chọn bản rõ.
2. Một bên gửi khác lấy khối cuối của bản mã trước đó làm giá trị khởi đầu mới. Kẻ tấn công của bạn có còn thắng không?
3. Một bên gửi thứ ba có một khóa thứ hai độc lập $k'$ và lấy $c_0 = E_{k'}(N)$ với một số dùng một lần $N \in \{0, 1\}^n$ không bao giờ lặp lại. Hãy chứng minh rằng cách này có độ an toàn CPA, và đưa ra một cận giống như @eq:symc-cbc-bound.
:::

::: exercise exr:symc-ctr-repeat {level=2}
Alice đã dùng cùng một khóa và cùng một số dùng một lần của chế độ bộ đếm cho hai thông điệp 14 byte. Không kể số dùng một lần, các bản mã là
$$ \begin{aligned} c &= \texttt{04 c6 d7 10 c3 ee 55 f2 c8 1a 41 4c a3 85}, \\ c' &= \texttt{04 cc c4 01 c3 fb 4e f2 c8 1a 41 4c a3 88} . \end{aligned} $$

1. Kẻ tấn công thấy ngay điều gì mà không cần đoán?
2. Về sau, thông điệp thứ nhất bị lộ. Đó là MEET AT PIER 9. Hãy tìm thông điệp thứ hai.
3. Trong một biến thể của chế độ bộ đếm, các đầu vào của $E_k$ là $r, r + 1, \ldots, r + \ell - 1$ modulo $2^n$, với một khối phân phối đều mới $r$ cho mỗi thông điệp. Hãy chỉ ra rằng trong $q$ thông điệp, mỗi thông điệp gồm $\ell$ khối, xác suất để một đầu vào nào đó lặp lại nhỏ hơn $q^2 \ell / 2^n$.
:::

::: exercise exr:symc-ctr-loss {level=2}
Số hạng thứ hai của @eq:symc-ctr-bound là có thật. Một kẻ tấn công gửi một cặp. Thông điệp $m_0$ có $\ell$ khối và toàn bằng 0, còn $m_1$ gồm $\ell \le 2^t$ khối phân phối đều do kẻ tấn công chọn. Kẻ tấn công trả lời 1 nếu hai khối của bản mã bằng nhau, và 0 nếu không.

1. Hãy chỉ ra rằng lợi thế của kẻ tấn công là $\frac12 \rho$, trong đó $\rho$ là xác suất để $\ell$ khối phân phối đều không đôi một khác nhau.
2. Hãy tính lợi thế với $n = 64$ và $\ell = 2^{32}$, và chặn lợi thế với $n = 128$ và $\ell = 2^{48}$.
3. Vì sao tấn công này không thành công với hệ mã @eq:symc-prf-encryption dùng một hàm phân phối đều?
:::

::: exercise exr:symc-small-trail {level=2}
Lấy hệ mã nhỏ của @sec:symc-differential.

1. Hãy tính phần tử $D_S(\texttt{4}, \texttt{6})$ của bảng hiệu từ danh sách các giá trị của $S$.
2. Bắt đầu với hiệu $\texttt{0b00}$. Hãy dùng $D_S(\texttt{b}, \texttt{2}) = 8$, rồi phần tử bạn vừa tính, rồi $D_S(\texttt{2}, \texttt{5}) = 6$, và đi theo vết qua ba vòng. Hiệu trước vòng 4 là gì?
3. Xác suất của vết này là bao nhiêu? Hãy so sánh số cặp đi theo vết này trong 400 cặp với số cặp đi theo vết của @ex:symc-trail.
:::

::: exercise exr:symc-many {level=3}
Hãy chứng minh @prop:symc-many. Với $0 \le i \le q$, gọi $H_i$ là trò chơi trong đó $i$ cặp đầu tiên được trả lời bằng $\mathrm{Enc}(k, m_1^j)$ và các cặp còn lại bằng $\mathrm{Enc}(k, m_0^j)$. Hãy nói $\mathcal{B}$ làm gì nếu $\mathcal{A}$ gửi ít hơn $q$ cặp.
:::

::: exercise exr:symc-sbox {level=3}
Hãy chứng minh @prop:symc-sbox theo các bước sau.

1. Hãy viết $S(a) = L(a^{-1}) \oplus \texttt{63}$ và chỉ ra rằng ánh xạ tuyến tính $L$ là song ánh. Có thể đọc các byte như các phần tử của $\mathbb{F}_2[z]/(z^8 + 1)$.
2. Với $a \ne 0$ và $c \ne 0$, hãy chỉ ra rằng phương trình $(x + a)^{-1} + x^{-1} = c$ có đúng các nghiệm sau: các nghiệm của $x^2 + ax + a/c$, và thêm $0$ và $a$ nếu $c = a^{-1}$.
3. Hãy chỉ ra rằng $y^2 + y = 1$ có một nghiệm trong $\mathbb{F}_{256}$, và đếm các giá trị của $y^2 + y$. Sau đó, hãy hoàn thành chứng minh.
:::

::: exercise exr:symc-mixcolumns {level=3}
1. Cho $A$ là một ma trận cỡ $r$ trên một trường, và giả sử mọi ma trận con vuông của $A$ đều khả nghịch. Hãy chỉ ra rằng $\operatorname{wt}(u) + \operatorname{wt}(Au) \ge r + 1$ với mỗi $u \ne 0$.
2. Ma trận $M$ của @eq:symc-mix là một đa thức theo ma trận $P$ của một phép dịch vòng. Hãy tính $M^2$ và $M^4$, rồi suy ra $\det M = 1$ và $M^{-1} = M^3$.
3. Một ma trận con vuông của $M$ có cỡ 1, 2, 3 hoặc 4. Hãy chỉ ra rằng 69 định thức đều khác 0. Hãy dùng phần 2 cho cỡ 3, và dùng phép dịch vòng cho cỡ 2.
4. Hãy hoàn thành chứng minh của @prop:symc-mixcolumns.
:::

::: exercise exr:symc-key-leak {level=3}
Cho $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ là một hệ mã có độ an toàn CPA, có các khóa là các xâu $\kappa$ bit, và giả sử các xâu $\kappa$ bit nằm trong số các thông điệp của hệ mã.

1. Đặt $\mathrm{Enc}'(k, m) = 0 \,\|\, \mathrm{Enc}(k, m)$, và cho $\mathrm{Dec}'(k, 0 \,\|\, c) = \mathrm{Dec}(k, c)$ và $\mathrm{Dec}'(k, 1 \,\|\, w) = k$ với mọi $w$. Hãy chứng minh rằng hệ mã mới có độ an toàn CPA, với cùng các lợi thế.
2. Hãy đưa ra một kẻ tấn công với một truy vấn giải mã tìm được khóa, và tính lợi thế của kẻ tấn công đó trong trò chơi chọn bản mã.
3. Hãy sửa $\mathrm{Dec}'$ sao cho một kẻ tấn công vẫn tìm được khóa với $\kappa$ truy vấn, dù kẻ tấn công chỉ thấy câu trả lời có phải là $\bot$ hay không.
:::

::: exercise exr:symc-vaudenay {level=4 source=vaudenay2002}
Tấn công phần đệm ở dạng của Vaudenay [@vaudenay2002]. Giả sử một khối có $b$ byte, trong đó một byte là một xâu $s$ bit với $W = 2^s > b$ giá trị. Một phần đệm đúng gồm $p$ byte có giá trị $p$ ở cuối khối, với một số $p$ nào đó thỏa mãn $1 \le p \le b$. Kẻ tấn công biết một khối $c$, và $x = E_k^{-1}(c)$ có các byte $x_1, \ldots, x_b$. Máy kiểm tra cho biết $x \oplus r$ có kết thúc bằng một phần đệm đúng hay không.

1. Giả sử $r$ phân phối đều. Hãy chỉ ra rằng câu trả lời là “có” với xác suất $W^{-1} + W^{-2} + \cdots + W^{-b}$. Hãy chỉ ra rằng sau một câu trả lời “có”, phần đệm có độ dài 1 với xác suất lớn hơn $1 - 1/W$.
2. Câu trả lời cho $r$ là “có”. Kẻ tấn công thay đổi byte 1 của $r$ và hỏi. Sau đó kẻ tấn công thay đổi thêm byte 2 và hỏi, và cứ thế cho đến byte $b - 1$. Hãy chỉ ra cách các câu trả lời cho biết độ dài $p$ của phần đệm, và do đó cho biết $p$ byte cuối của $x$.
3. Giả sử $x$ phân phối đều. Hãy đưa ra một tấn công đầy đủ tìm được $x$ với trung bình không quá $b(W+1)/2 + b - 1$ truy vấn. Số này bằng bao nhiêu với $b = 16$ và $W = 256$?
4. Trong một loại phần đệm khác, chỉ byte cuối có giá trị $p$, với $1 \le p \le b$, còn các byte trước nó tùy ý và không được kiểm tra. Cho $b = 16$ và $W = 256$. Hãy chỉ ra rằng máy kiểm tra cho biết byte cuối của $x$ và không cho biết gì về các byte khác.
:::

::: exercise exr:symc-wide-trail {level=4 source=daemen2002}
Thiết kế vết rộng của Daemen và Rijmen [@daemen2002]. Một trạng thái có $r$ hàng và $C$ cột gồm các byte, và $r \ge 2$. Một vòng áp dụng một hộp S song ánh cho mỗi byte và di chuyển các byte theo một hoán vị cố định $\pi$ của $rC$ vị trí. Sau đó vòng nhân mỗi cột với một ma trận khả nghịch $A$ có số nhánh $B$ và cộng một khóa vòng. Giả sử $\pi$ đưa $r$ byte của mỗi cột đến $r$ cột khác nhau.

1. Vì sao phải có $C \ge r$? Hãy chỉ ra rằng $\pi^{-1}$ cũng đưa các byte của mỗi cột đến các cột khác nhau.
2. Hãy chứng minh rằng mọi vết qua bốn vòng với một hiệu khác 0 đều có ít nhất là $B^2$ hộp S hoạt động.
3. Giả sử $A$ có số nhánh $r + 1$. Hãy chỉ ra rằng có một vết qua bốn vòng với đúng $(r+1)^2$ hộp S hoạt động và có xác suất dương. Vậy 25 là giá trị nhỏ nhất chính xác với AES.
4. Một nhà thiết kế bỏ bước $\pi$. Hãy chỉ ra rằng có một vết với nhiều nhất là $4r$ hộp S hoạt động qua bốn vòng, và so sánh với AES.
:::

::: exercise exr:symc-compute {level=2 compute=true}
Các hàm `Toy`, `ToyInverse` và `MeetMiddle` của gói `symmetric` thuộc về @ex:symc-meet. Hai khóa mới $k_1$ và $k_2$ gồm 16 bit đã được chọn. Hệ mã kép biến khối $\texttt{00000002}$ thành $\texttt{8ab0000b}$ và khối $\texttt{00000003}$ thành $\texttt{45e7076f}$. Hãy tìm 32 bit của khóa. Chương trình của bạn thực hiện bao nhiêu lần gọi hệ mã, và phải thử bao nhiêu ứng viên?
:::

::: exercise exr:symc-lean {level=2 lean=true}
Cộng một dãy đệm hai lần trả lại thông điệp, nên $\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m$ với mọi hệ mã cộng một dãy đệm. Trong Lean, một xâu $n$ bit là một hàm từ `Fin n` vào `Bool`, và `xor` là tổng của hai bit. Hãy chứng minh khẳng định này bằng `Bool.xor_assoc`, `Bool.xor_self` và `Bool.xor_false`.

```lean
example {n : ℕ} (m pad : Fin n → Bool) :
    (fun i => xor (xor (m i) (pad i)) (pad i)) = m := by
  sorry
```
:::

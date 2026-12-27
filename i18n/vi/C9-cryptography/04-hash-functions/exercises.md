---
title: "Bài tập"
source: content/C9-cryptography/04-hash-functions/exercises.md
source_hash: "319bb7e9"
translator: agent
reviewed_by: ""
---

::: exercise exr:hmsg-poly-compute {level=1}
Lấy mã xác thực đa thức của @ex:hmsg-poly-code trên $\mathbb{F}_{1019}$, với điểm $k = 345$ và phần tử đệm $r = 712$.

1. Tính thẻ của $m = (1, 2, 3)$ bằng quy tắc Horner. Viết ra từng bước.
2. Tính các thẻ của $(3, 141, 0)$ và của $(0, 3, 141)$, rồi so sánh với thẻ $886$ của $(3, 141)$.
3. Bỏ khối độ dài, để một thông điệp $(m_1, \ldots, m_s)$ cho đa thức $m_1 x^s + \cdots + m_s x$. Khi đó, trong ba thông điệp của phần 2, những thông điệp nào có cùng đa thức?
:::

::: exercise exr:hmsg-proof-size {level=1}
Một máy chủ giữ $n = 2^{16}$ bản ghi trong một cây Merkle với SHA-256, như trong @def:hmsg-merkle-tree.

1. Một bằng chứng có bao nhiêu giá trị, và bao nhiêu byte?
2. Máy khách gọi SHA-256 bao nhiêu lần để kiểm tra một bằng chứng, và máy chủ gọi bao nhiêu lần để xây dựng cây?
3. Máy chủ thêm bản ghi cho đến khi có $2^{17}$ bản ghi. Các câu trả lời của phần 1 và phần 2 thay đổi thế nào?
:::

::: exercise exr:hmsg-birthday-160 {level=1}
SHA-1 có đầu ra 160 bit.

1. Dùng các số đứng sau @prop:hmsg-birthday-attack để tính số trung bình các lần tính giá trị của tấn công ngày sinh trên một hàm ngẫu nhiên 160 bit, và số lần tính giá trị mà sau chừng ấy lần, tấn công thành công với xác suất $1/2$.
2. Một máy tính $2^{40}$ giá trị mỗi giây. Máy cần khoảng bao nhiêu năm cho con số của phần 1?
3. Va chạm của SHA-1 trong Mục 4.5 cần khoảng $2^{63.1}$ lần gọi hàm nén. Cách tìm va chạm đó nhanh gấp bao nhiêu lần so với tấn công ngày sinh?
:::

::: exercise exr:hmsg-cbc-fails {level=2}
Cho $E$ là một mã khối trên các khối $n$ bit, và cho $\mathrm{CBC}_k$ là chuỗi của @eq:hmsg-cbc-mac trên các thông điệp có số khối tùy ý.

1. Nêu một kẻ tấn công hỏi thẻ của một thông điệp gồm một khối, rồi giả mạo một thẻ của một thông điệp gồm hai khối.
2. Kẻ tấn công biết các thẻ $t$ và $t'$ của hai thông điệp $m = (m_1, \ldots, m_s)$ và $m' = (m'_1, \ldots, m'_r)$. Tìm một thông điệp gồm $s + r$ khối có thẻ $t'$.
3. Một mã xác thực được sửa lại bằng cách thêm vào cuối một khối chứa số khối: thẻ của $m = (m_1, \ldots, m_s)$ là $\mathrm{CBC}_k(m_1, \ldots, m_s, \langle s \rangle)$, trong đó $\langle s \rangle$ là khối của số $s$. Nêu một kẻ tấn công hỏi ba thẻ rồi giả mạo một thẻ. Gợi ý: hỏi thẻ của hai thông điệp gồm một khối, rồi hỏi thẻ của một thông điệp gồm ba khối có khối thứ hai là $\langle 1 \rangle$.
:::

::: exercise exr:hmsg-nonce-reuse {level=2}
Chứng minh @prop:hmsg-nonce-reuse. Trước hết, hãy chỉ ra rằng $D$ là một đa thức khác $0$, có bậc không vượt quá $l$ và có $D(k) = 0$. Sau đó cho kẻ tấn công chọn một nghiệm $x$ của $D$ theo phân phối đều, và hãy chỉ ra rằng phỏng đoán của kẻ tấn công về phần tử đệm và thẻ giả mạo của kẻ tấn công đều đúng khi $x = k$. Vì sao xác suất của biến cố này ít nhất là $1/l$, bất kể phân phối của $k$ khi đã biết hai thẻ?
:::

::: exercise exr:hmsg-length-extension {level=2}
Gói `examples/C9/hashing` có hàm `Compress`, là hàm thực hiện một bước của chuỗi SHA-256 trên một giá trị chuỗi gồm tám từ. Gói này cũng có hàm `Pad`, là hàm trả về phần đệm của một văn bản $n$ byte.

1. Viết một hàm nhận một giá trị $t = \mathrm{SHA256}(x)$, độ dài $n$ của $x$ tính bằng byte và một xâu $y$, rồi trả về $\mathrm{SHA256}(x \,\|\, \mathrm{Pad}(n) \,\|\, y)$ mà không dùng $x$. Làm theo chứng minh của @prop:hmsg-length-extension.
2. Thử hàm đó với một khóa mà bạn biết. Đặt $x = k \,\|\, m$, trong đó $k$ là 16 byte $\texttt{00}, \texttt{01}, \ldots, \texttt{0f}$ và $m$ là văn bản `colour=red`, và đặt $y$ là văn bản `&colour=blue`. So sánh kết quả của hàm với `Sum256` của toàn bộ xâu.
3. Vì sao cùng hàm đó thất bại với SHA-512/256, là hàm đưa ra 256 bit của một giá trị chuỗi 512 bit?
:::

::: exercise exr:hmsg-mac-then-encrypt {level=2}
Trong MAC-then-encrypt với chế độ CBC, bên gửi thêm thẻ $\mathrm{Mac}_{k_M}(m)$ vào cuối $m$, thêm phần đệm vào kết quả như trong Chương 3, với $p$ byte có giá trị $p$, rồi mã hóa. Bên nhận giải mã, kiểm tra phần đệm, bỏ phần đệm đi, rồi kiểm tra thẻ.

1. Bên nhận báo một phần đệm sai và một thẻ sai thành hai lỗi khác nhau. Hãy chỉ ra rằng tấn công dùng máy kiểm tra phần đệm của Chương 3 giải mã được mọi bản mã. Vì sao thẻ không ngăn được tấn công này?
2. Bây giờ bên nhận trả về cùng một $\bot$ trong cả hai trường hợp, nhưng chỉ tính thẻ khi phần đệm đúng. Kẻ tấn công vẫn có thể đo được gì?
3. Vì sao encrypt-then-MAC không gặp vấn đề này?
:::

::: exercise exr:hmsg-half-input {level=2}
Cho $(\mathrm{Gen}, H)$ là một hàm băm kháng va chạm với đầu ra $\ell$ bit.

1. Đặt $H'^s(x) = b \,\|\, H^s(x)$, trong đó $b$ là bit đầu tiên của $x$, và $b = 0$ với xâu rỗng. Hãy chỉ ra rằng $H'$ kháng va chạm.
2. Trên các đầu vào có đúng $2\ell$ bit, đặt $G^s(x) = u \,\|\, H^s(x)$, trong đó $u$ là nửa đầu của $x$. Hãy chỉ ra rằng $G$ kháng va chạm trên các đầu vào này.
3. Một khóa được dẫn xuất dưới dạng $G^s(x)$ từ một bí mật $x$ gồm $2\ell$ bit. Khóa này để lộ bao nhiêu phần của $x$? Điều này nói gì về tính kháng va chạm và tính bí mật?
:::

::: exercise exr:hmsg-strong {level=2}
Cho $(\mathrm{Mac}, \mathrm{Vrfy})$ là một mã xác thực không thể giả mạo theo nghĩa tồn tại, với phép kiểm tra thông thường. Một mã xác thực mới thêm một bit $\beta$ có phân phối đều vào cuối mỗi thẻ, $\mathrm{Mac}'_k(m) = \mathrm{Mac}_k(m) \,\|\, \beta$, và phép kiểm tra của mã xác thực mới bỏ qua bit cuối của thẻ.

1. Hãy chỉ ra rằng mã xác thực mới không thể giả mạo theo nghĩa tồn tại. Hãy biến một kẻ giả mạo chống lại mã xác thực mới thành một kẻ giả mạo chống lại mã xác thực cũ.
2. Hãy chỉ ra rằng mã xác thực mới không phải là không thể giả mạo theo nghĩa mạnh.
:::

::: exercise exr:hmsg-encrypt-and-mac {level=2}
Trong encrypt-and-MAC, bên gửi gửi $\mathrm{Enc}(k_E, m)$ và $\mathrm{Mac}_{k_M}(m)$.

1. Giả sử mã xác thực là tất định và không thể giả mạo theo nghĩa tồn tại, như HMAC. Nêu một kẻ tấn công trong trò chơi với bản rõ được chọn có lợi thế bằng $\frac12$ trừ đi một lượng không đáng kể, bất kể hệ mã là gì.
2. Cho $(\mathrm{Mac}, \mathrm{Vrfy})$ là một mã xác thực không thể giả mạo theo nghĩa tồn tại. Hãy chỉ ra rằng mã xác thực $\mathrm{Mac}'_k(m) = b \,\|\, \mathrm{Mac}_k(m)$, với $b$ là bit đầu tiên của $m$, cũng không thể giả mạo theo nghĩa tồn tại. Encrypt-and-MAC với mã xác thực này để lộ gì cho một kẻ nghe trộm?
:::

::: exercise exr:hmsg-compute {level=2 compute=true}
Hàm `Prefix32` của gói `examples/C9/hashing` trả về 32 bit đầu tiên của SHA-256 của xâu thập phân của một số. Băm các xâu `0`, `1`, `2`, và cứ thế tiếp tục, giữ một bảng các giá trị, và dừng ở giá trị đầu tiên xuất hiện lần thứ hai. Hai số nào cho giá trị đó, và giá trị chung là gì? Khi kết thúc, bảng chứa bao nhiêu mục? So sánh với giá trị trung bình của @prop:hmsg-birthday-attack với $N = 2^{32}$.
:::

::: exercise exr:hmsg-lean {level=2 lean=true}
Một hàm băm từ các từ 9 bit vào các từ 8 bit phải có một va chạm, theo nguyên lý chuồng bồ câu. Trong Lean, một từ $n$ bit là một hàm từ `Fin n` vào `Bool`. Chứng minh khẳng định này bằng `Fintype.exists_ne_map_eq_of_card_lt`.

```lean
example (f : (Fin 9 → Bool) → (Fin 8 → Bool)) :
    ∃ x y, x ≠ y ∧ f x = f y := by
  sorry
```
:::

::: exercise exr:hmsg-suffix-free {level=3}
Trong @def:hmsg-merkle-damgard, thay các bit 0 và khối độ dài bằng một quy tắc bất kỳ biến mỗi đầu vào $x$ thành một xâu đã thêm phần đệm $\mathrm{pad}(x)$ gồm các khối đầy đủ. Gọi quy tắc là không hậu tố nếu với $x \ne x'$, xâu khối $\mathrm{pad}(x)$ không bao giờ là phần cuối của $\mathrm{pad}(x')$, kể cả trường hợp hai xâu bằng nhau.

1. Chứng minh @thm:hmsg-merkle-damgard cho mọi quy tắc không hậu tố.
2. Hãy chỉ ra rằng phần đệm của SHA-256 là không hậu tố.
3. Giả sử quy tắc chỉ thêm bit 1 và các bit 0 cho đến hết một khối. Hãy chỉ ra rằng quy tắc này không phải là không hậu tố, và đưa ra va chạm của @eq:hmsg-chain cho một khối $u$ với $h^s(\mathrm{IV} \,\|\, u) = \mathrm{IV}$.
:::

::: exercise exr:hmsg-multicollision {level=3}
Một 3-va chạm là một tập gồm ba đầu vào khác nhau có cùng giá trị. Cho $y_1, \ldots, y_n$ độc lập và có phân phối đều trên một tập gồm $N$ phần tử.

1. Hãy chỉ ra rằng xác suất để có ba giá trị trong số đó bằng nhau không vượt quá $\binom{n}{3} / N^2$.
2. Với $N = 2^{32}$, tìm $n$ sao cho số kỳ vọng các bộ ba bằng nhau là 1. So sánh $n$ này với tấn công ngày sinh.
3. Mở rộng phần 1 cho $r$ giá trị bằng nhau, và kết luận rằng một hàm ngẫu nhiên $\ell$ bit cần khoảng $2^{(r-1)\ell/r}$ lần tính giá trị để cho một $r$-va chạm.
:::

::: exercise exr:hmsg-tree-domains {level=3}
Một bên kiểm tra chấp nhận các bằng chứng có độ dài bất kỳ cho một gốc $r$: bên kiểm tra chạy @alg:hmsg-merkle-tree với $D$ bằng độ dài của bằng chứng. Cây trung thực có độ sâu $D$ và gốc $r$.

1. Một kẻ tấn công đưa ra một chỉ số $i$, một xâu $d$ và một bằng chứng có độ dài $D' \ne D$ mà bên kiểm tra chấp nhận. Hãy chỉ ra rằng từ các dữ liệu này và cây trung thực suy ra được một va chạm của $H^s$. Gợi ý: đi xuống từ gốc dọc theo hai đường đi, và xem byte đầu tiên của các đầu vào tại chỗ đường đi ngắn hơn kết thúc.
2. Bỏ các byte $\mathtt{00}$ và $\mathtt{01}$. Hãy chỉ ra rằng tấn công của @pit:hmsg-leaf-node cho một bằng chứng được chấp nhận có độ dài $D - 1$, và không suy ra được va chạm nào.
3. So sánh với @pit:hmsg-domains. Hai byte này tách riêng hai tiên tri ngẫu nhiên nào?
:::

::: exercise exr:hmsg-hash-then-prf {level=3}
Cho $(\mathrm{Gen}, H)$ là một hàm băm kháng va chạm với đầu ra $\ell$ bit, và cho $F$ là một hàm giả ngẫu nhiên trên các đầu vào $\ell$ bit với đầu ra $\ell'$ bit. Mã xác thực băm trước: $\mathrm{Mac}_k(m) = F_k(H^s(m))$, trong đó $s$ được lấy một lần và được công khai.

1. Chứng minh rằng mã xác thực này không thể giả mạo theo nghĩa tồn tại. Chia trường hợp theo biến cố $H^s(m^*)$ bằng $H^s(m_i)$ với một truy vấn $m_i$ nào đó, và dùng @thm:hmsg-prf-mac cho trường hợp còn lại.
2. Viết cận dưới dạng của @eq:hmsg-prf-mac.
3. Một kẻ tấn công biết một va chạm $m \ne m'$ của $H^s$. Hãy giả mạo một thẻ bằng một truy vấn. Vì sao HMAC chỉ cần một dạng yếu của tính kháng va chạm, còn mã xác thực này cần dạng đầy đủ?
:::

::: exercise exr:hmsg-joux {level=4 source=joux2004b}
Cho $H$ là một hàm Merkle-Damgård được tạo từ một hàm nén $h$ với các giá trị chuỗi $n$ bit.

1. Hãy chỉ ra rằng $r$ tấn công ngày sinh trên $h$ cho $2^r$ đầu vào, mỗi đầu vào gồm $r$ khối, có cùng giá trị của $H$. Mỗi tấn công bắt đầu từ giá trị chuỗi mà tấn công trước đó đạt tới. Việc này cần khoảng bao nhiêu lần tính giá trị của $h$?
2. Cho $G$ là một hàm băm bất kỳ với đầu ra $n'$ bit, và cho $K(x) = H(x) \,\|\, G(x)$ có đầu ra $n + n'$ bit. Tìm một va chạm của $K$ với khoảng $(n'/2) \cdot 2^{n/2} + 2^{n'/2}$ lần tính giá trị. So sánh con số này với tấn công ngày sinh trên $n + n'$ bit.
:::

::: exercise exr:hmsg-cgh {level=4 source=canettigoldreichhalevi2004}
Bắt đầu từ một lược đồ chữ ký an toàn trong mô hình tiên tri ngẫu nhiên, với đầu ra $\ell$ bit cho máy tiên tri. Người ký mới trước hết đọc thông điệp $m$ như một chương trình $P$ có nhiều nhất là $\lvert m \rvert$ bit. Các chương trình này là chương trình thường: các chương trình này không thể truy vấn máy tiên tri. Người ký chạy $P$ trong một số bước cho bởi một đa thức cố định, trên $t = \lvert m \rvert + \lambda$ đầu vào $1, 2, \ldots, t$, được viết dưới dạng xâu. Nếu $P(j) = H(j)$ với tất cả các đầu vào đó, thì người ký đưa ra khóa bí mật của mình. Nếu không, người ký ký như trước.

1. Cố định một chương trình $P$. Hãy chỉ ra rằng xác suất để $P(j) = H(j)$ với mọi $j \le t$ là $2^{-\ell t}$. Lấy tổng trên mọi chương trình có nhiều nhất là $\lvert m \rvert$ bit, và kết luận rằng lược đồ mới vẫn an toàn trong mô hình.
2. Giả sử $H$ được thay bằng một họ hàm $H^s$ có một chương trình ngắn. Nêu một kẻ tấn công lấy được khóa bí mật.
3. Vì sao đây không phải là một tấn công vào các lược đồ đang được dùng?
:::

---
title: "Tìm khóa"
source: content/C9-cryptography/03-symmetric-encryption/06-symc-search.md
source_hash: "f32dc40a"
translator: agent
reviewed_by: ""
---

Có một tấn công dùng được với mọi hệ mã có khóa ngắn. Kẻ tấn công biết một khối $m$ của thông điệp và bản mã $c = E_k(m)$ của nó. Kẻ tấn công thử mọi khóa $k'$ và giữ lại những khóa có $E_{k'}(m) = c$. Với khóa $\kappa$ bit, việc này tốn nhiều nhất là $2^\kappa$ lần gọi hệ mã, và trung bình là $2^{\kappa - 1}$ lần. Số $\kappa$ phải lớn đến đâu?

Trước hết là một câu hỏi về kết quả. Khóa sống sót có phải là khóa đúng không? Nếu hệ mã hoạt động như $2^\kappa$ hoán vị ngẫu nhiên độc lập, thì xác suất để một khóa sai vượt qua phép thử trên một cặp là $2^{-n}$. Với $s$ cặp khác nhau, xác suất này khoảng $2^{-sn}$, nên kỳ vọng của số khóa sai vượt qua phép thử là khoảng
$$ 2^{\kappa} \cdot 2^{-sn} . $$ {#eq:symc-wrong-keys}
Với AES-128, một cặp để lại khoảng một khóa sai, và trong thực tế, hai cặp không để lại khóa sai nào.

## Vì sao DES kết thúc

Data Encryption Standard (chuẩn mã hóa dữ liệu), DES, là chuẩn của Hoa Kỳ từ năm 1977 đến năm 2005. DES là một mạng Feistel. Một hệ mã như vậy cắt một khối thành hai nửa $(L, R)$ có cùng độ dài. Một vòng Feistel với khóa vòng $k_i$ và hàm vòng $f$ là
$$ (L, R) \mapsto \bigl(R,\; L \oplus f(k_i, R)\bigr) . $$ {#eq:symc-feistel}
Nửa $R$ đi ra mà không thay đổi. Vậy ai biết $k_i$ đều có thể tính lại $f(k_i, R)$ và cộng giá trị này lần thứ hai, và kết quả trả lại $L$. Cách này dùng được với mọi hàm $f$, kể cả khi bản thân $f$ không đảo ngược được. Một mạng Feistel là nhiều vòng như vậy nối tiếp nhau, và mạng được giải mã bằng cách đảo ngược các vòng, bắt đầu từ vòng cuối.

DES có 16 vòng, các khối 64 bit và các khóa 56 bit. Các vòng của DES đã đứng vững tốt. Khóa của DES quá ngắn ngay từ ngày đầu. Năm 1977, Diffie và Hellman mô tả một cỗ máy gồm một triệu vi mạch có thể thử mọi khóa trong một ngày, và họ ước tính giá của cỗ máy là 20 triệu đô la [@diffiehellman1977]. Năm 1998, một cỗ máy có giá dưới 250000 đô la đã tìm ra một khóa trong 56 giờ [@eff1998].

::: example ex:symc-key-sizes (56 bit và 128 bit)
Giả sử một bộ xử lý thử $10^9$ khóa mỗi giây. Với DES, bộ xử lý này cần $2^{56}/10^9$ giây, tức là 2.3 năm. Việc tìm kiếm chia nhỏ được một cách hoàn hảo: 1000 bộ xử lý cần 20 giờ. Với AES-128, lấy $10^9$ bộ xử lý như vậy. Các bộ xử lý này cần $2^{128}/10^{18}$ giây, tức là khoảng $10^{13}$ năm, chừng 800 lần tuổi của vũ trụ.
:::

Mỗi bit thêm vào khóa làm công việc của kẻ tấn công tăng gấp đôi, trong khi người dùng gần như không tốn gì. Đó là lý do một khóa 128 bit được coi là đủ để chống lại việc tìm khóa trên các máy tính thông thường.

## Hai khóa không tốt gấp đôi

Khi DES trở nên yếu, đã có nhiều phần cứng cho DES. Liệu có thể mã hóa hai lần bằng hai khóa không? Hệ mã kép
$$ E^{(2)}_{k_1, k_2}(m) = E_{k_2}(E_{k_1}(m)) $$ {#eq:symc-double}
có khóa $2\kappa$ bit, nên tìm vét cạn tốn $2^{2\kappa}$ bước. Nhưng kẻ tấn công có thể làm việc từ cả hai đầu. Nếu $c = E_{k_2}(E_{k_1}(m))$ thì
$$ E_{k_1}(m) = E_{k_2}^{-1}(c) . $$ {#eq:symc-middle}
Vế trái không chứa $k_2$, và vế phải không chứa $k_1$. Kẻ tấn công tính cả hai danh sách và tìm một giá trị chung ở giữa. Đây là **tấn công gặp nhau ở giữa** [@diffiehellman1977].

::: algorithm alg:symc-meet-middle (Gặp nhau ở giữa)
1. đầu vào: một cặp $(m, c)$ với $c = E^{(2)}_{k_1, k_2}(m)$, và thêm một vài cặp
2. với mỗi khóa $k$, lưu $k$ vào một bảng ở mục $E_k(m)$
3. với mỗi khóa $k'$, tính $y = E_{k'}^{-1}(c)$; với mỗi $k$ được lưu ở mục $y$, ghi lại ứng viên $(k, k')$
4. thử các ứng viên với những cặp còn lại, và trả về những ứng viên vượt qua phép thử
:::

::: proposition prop:symc-double (Mã hóa kép chỉ thêm một bit)
Các bước 2 và 3 của @alg:symc-meet-middle thực hiện $2^{\kappa+1}$ lần gọi hệ mã và lưu $2^\kappa$ mục. Các ứng viên mà hai bước này tìm ra chính xác là các cặp $(k, k')$ có $E^{(2)}_{k, k'}(m) = c$, và cặp đúng nằm trong số đó. Nếu mỗi cặp sai là một ứng viên với xác suất $2^{-n}$, thì kỳ vọng của số ứng viên sai nhỏ hơn $2^{2\kappa - n}$.
:::

Chứng minh là @exr:symc-double. Với DES, tấn công này thực hiện $2^{57}$ lần gọi hệ mã, chứ không phải $2^{112}$. Tấn công cần bộ nhớ cho $2^{56}$ mục, và đây là một chi phí thật, nhưng không phải là chi phí mà ta có thể dựa vào. Khoảng $2^{112 - 64} = 2^{48}$ ứng viên sai còn lại sau một cặp, và một cặp thứ hai loại bỏ gần như tất cả.

::: example ex:symc-meet (Một hệ mã đồ chơi với khóa 16 bit)
Hệ mã `Toy` của chương trình là một mạng Feistel 8 vòng (@eq:symc-feistel) với một phép đổi chỗ hai nửa ở cuối. Hệ mã có các khối 32 bit và các khóa 16 bit. Ta lấy các khóa $k_1 = \texttt{1a2b}$ và $k_2 = \texttt{3c4d}$ và đưa cho chương trình hai cặp. Thông điệp $\texttt{00000000}$ có bản mã $\texttt{cc82fb7d}$, và $\texttt{00000001}$ có bản mã $\texttt{0365f5be}$.

Sau $2^{17} = 131072$ lần gọi hệ mã, có ba ứng viên: $(\texttt{95fd}, \texttt{307e})$, $(\texttt{1a2b}, \texttt{3c4d})$ và $(\texttt{18b4}, \texttt{eb59})$. Chỉ ứng viên thứ hai khớp với cặp còn lại. Tìm vét cạn phải đi qua $2^{32}$ cặp khóa, tức là hơn bốn tỷ cặp. Công thức $2^{2\kappa - n}$ dự đoán khoảng một ứng viên sai, và trên 60 cặp khóa ngẫu nhiên, chương trình tìm thấy trung bình 1.10 ứng viên sai.
:::

```go file=examples/C9/symmetric/search.go region=meet
// MeetMiddle returns all pairs with Toy(k2, Toy(k1, m)) = c.
func MeetMiddle(m, c uint32) (found []KeyPair) {
    table := make(map[uint32][]uint16)
    for k := 0; k < 1<<16; k++ {
        y := Toy(uint16(k), m)
        table[y] = append(table[y], uint16(k))
    }
    for k := 0; k < 1<<16; k++ {
        for _, k1 := range table[ToyInverse(uint16(k), c)] {
            found = append(found, KeyPair{k1, uint16(k)})
        }
    }
    return found
}
```

Ba lần mã hóa thì có ích. Triple DES tính $E_{k_3}(E_{k_2}^{-1}(E_{k_1}(m)))$. Phép ngược ở giữa có một lý do thực tế: với $k_1 = k_2 = k_3$, kết quả là DES thông thường, nên các máy mới có thể liên lạc với các máy cũ. Bây giờ việc gặp nhau ở giữa có một khóa ở một bên và hai khóa ở bên kia. Việc này tốn khoảng $2^{2\kappa} = 2^{112}$ lần gọi thay cho $2^{168}$, và không cỗ máy nào làm được như vậy. Triple DES kết thúc vì một lý do khác, đó là các khối 64 bit của nó (@ex:symc-sizes). Phiên bản cuối của chuẩn Triple DES cho phép nhiều nhất là $2^{20}$ khối, tức là 8 MiB, dưới một bộ khóa [@barkermouha2017]. Từ cuối năm 2023, Triple DES không còn được phép dùng để mã hóa trong các hệ thống của chính phủ Hoa Kỳ [@barkerroginsky2019].

## Tìm kiếm lượng tử

Một máy tính lượng tử tìm kiếm nhanh hơn. Thuật toán Grover tìm một phần tử được đánh dấu trong $M$ phần tử với khoảng $\frac{\pi}{4} \sqrt{M}$ lần tính phép thử [@grover1996]. Với một khóa $\kappa$ bit, số lần này khoảng $2^{\kappa/2}$ thay cho $2^\kappa$: số mũ giảm một nửa. AES-128 sẽ bị phá sau khoảng $2^{64}$ lần tính, và AES-256 sau khoảng $2^{128}$ lần.

Những lần tính này không giống các bước của một phép tìm thông thường. Mỗi lần tính là một lần chạy AES đầy đủ trên một máy tính lượng tử không có lỗi, và các lần tính phải chạy lần lượt từng lần một. Chia việc tìm kiếm cho $w$ máy chỉ làm việc tìm kiếm nhanh hơn $\sqrt{w}$ lần. Không máy nào ngày nay đến gần được mức này. Ai muốn an toàn trong nhiều thập kỷ sẽ lấy một khóa 256 bit, và cái giá là 14 vòng thay cho 10 vòng. Với các hệ mã khóa công khai của Chương 5 đến 7, máy tính lượng tử là một mối nguy lớn hơn nhiều.

::: pitfall pit:symc-key-length (Một khóa dài không làm nên một hệ mã tốt)
Độ dài của khóa chặn độ an toàn từ phía trên. Độ dài này không nói gì về phía dưới. Hệ mã của @exr:secd-two-time có thể có một khóa một triệu bit, nhưng hệ mã đó bị phá sau hai thông điệp. Mục tiếp theo cho thấy một hệ mã có thể bị phá từ lâu trước khi các khóa của nó được tìm hết.
:::

::: check chk:symc-search
1. Một khóa 80 bit được tìm bởi $10^6$ bộ xử lý, mỗi bộ thử $10^9$ khóa mỗi giây. Toàn bộ việc tìm kiếm mất khoảng bao nhiêu năm?
2. Một kẻ tấn công chỉ có bộ nhớ cho $2^{\kappa - 4}$ mục. Làm thế nào kẻ tấn công vẫn có thể gặp nhau ở giữa, và kẻ tấn công phải trả giá gì?
3. Với hệ mã đồ chơi, bạn kỳ vọng có bao nhiêu ứng viên sai cho $(k_1, k_2)$ nếu dùng hai cặp ngay từ đầu?
:::

---
title: Logarit rời rạc trên một đường cong
source: content/T4-elliptic-curves/07-cryptography/01-eccr-dlp.md
source_hash: "305a16a6"
translator: agent
reviewed_by: ""
---

T1 đã dựng [[diffie-hellman|trao đổi khóa Diffie-Hellman]] trên các lũy thừa của một căn nguyên thủy modulo một số nguyên tố $p$. Độ an toàn của nó dựa trên [[discrete-logarithm|logarit rời rạc]]: từ $g$ và $g^k$, tìm $k$. Mọi nhóm cyclic hữu hạn đều cho cùng bài toán đó. Mục này dùng nhóm các điểm của một đường cong eliptic trên một trường hữu hạn, viết theo lối cộng.

## Bài toán

Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$, và cho $G \in E(\mathbb{F}_q)$ có cấp $n$. Ánh xạ $k \mapsto kG$ là một song ánh từ $\{0, 1, \dots, n - 1\}$ lên nhóm con cyclic $\langle G \rangle$. Các lũy thừa $g^k$ trở thành các bội $kG$, và các tích trở thành các tổng.

::: definition def:eccr-dlp (Logarit rời rạc trên đường cong eliptic)
Cho $E$ là một đường cong eliptic trên một trường hữu hạn $\mathbb{F}_q$, cho $G \in E(\mathbb{F}_q)$ là một điểm cấp $n$, và cho $Q \in \langle G \rangle$. **Bài toán logarit rời rạc trên đường cong eliptic** là tìm số nguyên $k$ với $0 \leq k < n$ và $Q = kG$. Số $k$ này là logarit rời rạc của $Q$ theo cơ số $G$.
:::

Ánh xạ thuận thì nhanh: @sec:eccr-scalar tính $kG$ bằng khoảng $2 \log_2 k$ phép toán nhóm. Chưa có phương pháp nào được biết là đảo ngược được nó cho một đường cong tổng quát trong thời gian đa thức theo $\log n$. @sec:eccr-attacks mô tả các phương pháp hiện có.

::: example ex:eccr-f101 (Một đường cong trên $\mathbb{F}_{101}$)
Lấy $E : y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$ và $G = (8, 4)$, là một điểm vì $8^3 + 8 + 1 = 521 \equiv 16 = 4^2$. Với $2G$, tiếp tuyến có hệ số góc $\lambda = (3 \cdot 8^2 + 1)/(2 \cdot 4) = 193/8 \equiv 92/8$. Nghịch đảo của 8 là 38, vì $8 \cdot 38 = 304 = 3 \cdot 101 + 1$. Vậy $\lambda = 92 \cdot 38 \equiv 62$, và
$$ x(2G) = 62^2 - 2 \cdot 8 \equiv 91 , \qquad y(2G) = 62(8 - 91) - 4 \equiv 1 . $$
Dây cung qua $G$ và $2G$ có hệ số góc $(1 - 4)/(91 - 8) = -3/83 \equiv 17$, và cho $3G = (89, 33)$. Tiếp tuyến tại $3G$ có hệ số góc $29/66 \equiv 54$, và cho $6G = (11, 38)$.

Điểm $G$ có cấp 105. Thật vậy, $105G = O$, còn $35G$, $21G$ và $15G$ đều khác $O$. Vậy 105 chia hết $\#E(\mathbb{F}_{101})$. Chặn Hasse (@thm:ecff-hasse) cho $\#E(\mathbb{F}_{101}) \leq 102 + 2\sqrt{101} < 123$, nên $\#E(\mathbb{F}_{101}) = 105$ và $G$ sinh ra cả nhóm.
:::

Các bội của $G$ đi qua cả 105 điểm, theo một thứ tự trông như ngẫu nhiên (@fig:eccr-opening). Điểm $Q = (64, 66)$ là $47G$, nhưng không có gì trong các tọa độ cho biết điều đó.

## Phép trao đổi

Phép trao đổi của T1 chuyển sang nguyên văn.

::: definition def:eccr-ecdh (Trao đổi khóa Diffie-Hellman trên đường cong eliptic)
Alice và Bob thỏa thuận công khai một đường cong $E$ trên $\mathbb{F}_q$ và một điểm $G$ cấp $n$. Alice chọn một số nguyên bí mật $a$ với $1 \leq a < n$ và gửi $A = aG$. Bob chọn một số bí mật $b$ và gửi $B = bG$. Alice tính $aB$ và Bob tính $bA$. Đây là phép **trao đổi khóa Diffie-Hellman trên đường cong eliptic**, và điểm chung $K = abG$ là khóa dùng chung.
:::

Hai kết quả trùng nhau vì $aB = a(bG) = (ab)G = b(aG) = bA$, theo các quy tắc về bội trong một nhóm abel. Trong thực tế, khóa là tọa độ $x$ của $K$, đưa vào một hàm băm. @fig:eccr-exchange cho thấy ai biết những gì.

::: figure fig:eccr-exchange {fig=t4-eccr-exchange width=0.9}
Phép trao đổi trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$ với $G = (8, 4)$. Alice giữ $a = 6$ và gửi $A = (11, 38)$; Bob giữ $b = 11$ và gửi $B = (93, 84)$. Mỗi người nhân điểm nhận được với số bí mật của mình, và cả hai đều được $K = 66G = (32, 28)$. Dòng ở giữa liệt kê những gì kẻ nghe lén thấy: đường cong, $G$, $A$ và $B$.
:::

::: example ex:eccr-toy-exchange (Trao đổi bằng tay)
Trên đường cong của @ex:eccr-f101, Alice lấy $a = 6$ và gửi $A = 6G = (11, 38)$. Bob lấy $b = 11$ và gửi $B = 11G = (93, 84)$. Alice tính $6B$ theo $6 = 110_2$:

1. $2B$: hệ số góc là $(3 \cdot 93^2 + 1)/(2 \cdot 84) \equiv 92/67 \equiv 92 \cdot 98 \equiv 27$, và $2B = (38, 88)$.
2. $3B = 2B + B$: hệ số góc là $(84 - 88)/(93 - 38) \equiv 97/55 \equiv 97 \cdot 90 \equiv 44$, và $3B = (88, 35)$.
3. $6B = 2(3B)$: hệ số góc là $(3 \cdot 88^2 + 1)/70 \equiv 3/70 \equiv 3 \cdot 13 = 39$, và $6B = (32, 28)$.

Bob tính $11A$ và cũng được $(32, 28)$. Cả hai đều tìm ra $66G$, và không ai biết được số bí mật của người kia.
:::

Một kẻ nghe lén, Eve, thấy $E$, $G$, $A$ và $B$, và muốn có $abG$. Nếu giải được bài toán logarit rời rạc, cô tìm $a$ từ $A$ rồi tính $aB$. Trong trường hợp tổng quát, người ta chưa biết có cách nào nhanh hơn để lấy $abG$ từ $A$ và $B$ hay không.

Vì sao chuyển từ $(\mathbb{Z}/p\mathbb{Z})^\times$ sang các đường cong? Trong $(\mathbb{Z}/p\mathbb{Z})^\times$, các phương pháp sàng tìm logarit rời rạc trong thời gian dưới mũ, nên $p$ phải có hàng nghìn bit. Thời gian như vậy chậm hơn mọi lũy thừa của $\log p$ nhưng nhanh hơn mọi lũy thừa của $p$ (@eq:eccr-subexp). Miller nhận xét rằng sàng không có bản tương tự nào được biết trên một đường cong tổng quát [@miller1986]. Koblitz đưa ra cùng đề xuất một cách độc lập [@koblitz1987]. Vậy một nhóm đường cong có khoảng $2^{256}$ phần tử cho độ an toàn của một nhóm nhân lớn hơn nhiều (@sec:eccr-attacks).

Gói `examples/T4/ecc` có một phiên bản đồ chơi của phép trao đổi. Nhóm `Toy` của nó là một đường cong trên $\mathbb{F}_p$ với $p = 2^{61} - 1$, có cấp nhóm là một số nguyên tố $N$ gần $2^{61}$. Mỗi bên giữ một số bí mật $d$, công bố $dG$, và lấy tọa độ $x$ của $d$ nhân với khóa công khai của bên kia làm khóa dùng chung.

```go file=examples/T4/ecc/toy.go region=ecdh
// Public is the public key dG of the secret d.
func (g Group) Public(d *big.Int) Point { return g.Mul(d, g.G) }

// Shared is the x-coordinate of dQ, the key that the owner of d shares
// with the owner of the public key Q. It is not secure in the toy group.
func (g Group) Shared(d *big.Int, Q Point) *big.Int { return g.Mul(d, Q).X }
```

Phép trao đổi đồ chơi này không an toàn. Phương pháp rho của @sec:eccr-attacks tìm ra một số bí mật trong khoảng $2^{31}$ bước, và đoạn mã tốn nhiều thời gian hơn với một số số bí mật so với các số khác.

::: pitfall
Điểm cơ sở phải có cấp nguyên tố lớn, hoặc cấp của nó phải có một ước nguyên tố lớn. Trên đường cong của @ex:eccr-f101, điểm $(0, 1)$ là $55G$, có cấp $105/\gcd(55, 105) = 21$. Một phép trao đổi dựa trên $(0, 1)$ chỉ có 21 khóa có thể.
:::

::: check chk:eccr-dlp
1. Trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, tính $2(0, 1)$ bằng quy tắc tiếp tuyến.
2. Trong phép trao đổi, Eve thấy những gì trong số $E$, $G$, $a$, $b$, $A$, $B$, $K$?
3. Bob gửi $B = (93, 84)$ và số bí mật của Alice là $a = 6$. Nếu Eve biết được $b = 11$, cô sẽ lấy $K$ thế nào?
:::

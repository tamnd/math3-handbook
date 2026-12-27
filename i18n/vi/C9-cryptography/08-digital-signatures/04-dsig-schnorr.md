---
title: "Lược đồ định danh của Schnorr"
source: content/C9-cryptography/08-digital-signatures/04-dsig-schnorr.md
source_hash: "33fafc7c"
translator: agent
reviewed_by: ""
---

Trước khi ký, ta xét một việc đơn giản hơn. Một bên chứng minh giữ một giá trị bí mật $x$, và một bên kiểm tra giữ giá trị công khai $y = g^x$. Bên chứng minh phải thuyết phục bên kiểm tra rằng mình biết $x$. Một mật khẩu làm việc này không tốt: một kẻ nghe lén thấy mật khẩu một lần thì có thể dùng lại mật khẩu đó. Giao thức của Schnorr [@schnorr1991] dùng một cuộc trao đổi mới mỗi lần, và từ cuộc trao đổi đó một kẻ nghe lén không học được gì có ích về sau. Mục 8.5 biến giao thức này thành một chữ ký.

## Cam kết, thách đấu và câu trả lời

::: definition def:dsig-identification (Lược đồ định danh)
Một **lược đồ định danh** gồm một thuật toán $\mathrm{Gen}$, một bên chứng minh $\mathsf{P}$ và một bên kiểm tra $\mathsf{V}$. Thuật toán $\mathrm{Gen}(1^\lambda)$ trả về một cặp $(pk, sk)$; bên chứng minh nhận $sk$, và bên kiểm tra nhận $pk$. Một lần chạy có ba lượt.

1. Bên chứng minh thực hiện các lựa chọn ngẫu nhiên, tính một cam kết $R$ và gửi cam kết này đi. Bên chứng minh giữ lại một trạng thái.
2. Bên kiểm tra lấy một câu thách đấu $e$ theo phân phối đều từ một tập $\mathcal{C}$ có $h$ phần tử và gửi câu thách đấu này đi.
3. Bên chứng minh tính một câu trả lời $s$ từ $sk$, trạng thái của mình và $e$, và gửi câu trả lời này đi.

Sau đó bên kiểm tra trả về $\mathsf{V}(pk, R, e, s) \in \{0, 1\}$, trong đó $\mathsf{V}$ là một thuật toán tất định. Bộ ba $(R, e, s)$ là một bản ghi. Lược đồ là đúng nếu bên kiểm tra chấp nhận mọi lần chạy trung thực.
:::

Tấn công mà ta muốn ngăn chặn là tấn công của một kẻ nghe lén. Trong trò chơi, kẻ tấn công nhận $pk$ và các bản ghi của những lần chạy trung thực, với số lượng tùy theo yêu cầu của kẻ tấn công. Sau đó kẻ tấn công đóng vai bên chứng minh trước một bên kiểm tra trung thực: kẻ tấn công gửi một $R$ nào đó, nhận một $e \in \mathcal{C}$ phân phối đều, và gửi một $s$ nào đó. Kẻ tấn công thắng nếu bên kiểm tra chấp nhận. Lược đồ an toàn trước kẻ nghe lén nếu mọi kẻ tấn công hiệu quả chỉ thắng với xác suất không đáng kể (@def:secd-negligible).

Một kẻ tấn công đoán câu thách đấu trước khi gửi $R$ thì thắng với xác suất $1/h$, như ta chỉ ra dưới đây cho giao thức của Schnorr. Vì vậy tập các câu thách đấu phải lớn. Một tấn công mạnh hơn cho phép kẻ tấn công đóng vai bên kiểm tra trong một số lần chạy trước khi thử vượt qua phép kiểm tra. Ở đây ta không cần khái niệm đó.

## Giao thức của Schnorr

Cho $g$ sinh một nhóm có cấp nguyên tố $q$, như trong Chương 6. Trong nhóm mẫu của tập sách này, phần tử $g = 4$ có cấp $q = 1019$ trong nhóm các phần tử khả nghịch theo môđun $2039$. Khóa bí mật là một $x \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều, và khóa công khai là $y = g^x$. Các câu thách đấu là các số $0, 1, \dots, h - 1$ với một $h \le q$ nào đó, được hiểu là các phần tử của $\mathbb{Z}/q\mathbb{Z}$.

1. Bên chứng minh lấy một số dùng một lần $k \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều và gửi $R = g^k$.
2. Bên kiểm tra gửi một câu thách đấu $e$ phân phối đều.
3. Bên chứng minh gửi $s = k + e x \bmod q$.

Bên kiểm tra chấp nhận nếu
$$ g^s = R \, y^e . $$ {#eq:dsig-schnorr-check}
Lược đồ là đúng: ta có $g^q = 1$, nên $g^s = g^{k + e x} = g^k (g^x)^e = R \, y^e$. @fig:dsig-schnorr cho thấy một lần chạy với các con số của ví dụ tiếp theo.

::: figure fig:dsig-schnorr {fig=c9-dsig-schnorr width=0.86}
Một lần chạy giao thức của Schnorr trong nhóm mẫu, với $x = 123$ và số dùng một lần $k = 77$. Bên chứng minh cam kết $R = 4^{77} \bmod 2039 = 360$, bên kiểm tra gửi câu thách đấu $5$, và bên chứng minh trả lời $s = 77 + 5 \cdot 123 = 692$. Bên kiểm tra so sánh hai vế của đẳng thức $4^{692} = 360 \cdot 572^5$ theo môđun 2039; cả hai vế đều bằng $272$.
:::

::: example ex:dsig-two-runs (Hai lần chạy với cùng một cam kết)
Lấy $x = 123$. Khi đó $y = 4^{123} \bmod 2039 = 572$. Với số dùng một lần $k = 77$, cam kết là $R = 4^{77} \bmod 2039 = 360$.

Với câu thách đấu $e = 5$, câu trả lời là $s = 77 + 5 \cdot 123 = 692$. Bên kiểm tra tính $4^{692} \bmod 2039 = 272$ và $572^5 \bmod 2039 = 182$, và $360 \cdot 182 = 65520 = 32 \cdot 2039 + 272$. Bên kiểm tra chấp nhận.

Với câu thách đấu $e' = 9$, câu trả lời là $s' = 77 + 9 \cdot 123 = 1184 \equiv 165 \pmod{1019}$. Bên kiểm tra tính $4^{165} \bmod 2039 = 828$ và $572^9 \bmod 2039 = 614$, và $360 \cdot 614 = 221040 = 108 \cdot 2039 + 828$. Bên kiểm tra chấp nhận.

Bây giờ giả sử có người thấy cả hai lần chạy. Cam kết là như nhau, nên
$$ x \equiv \frac{s - s'}{e - e'} = \frac{692 - 165}{5 - 9} \equiv 527 \cdot (-4)^{-1} \equiv 527 \cdot 764 \equiv 123 \pmod{1019} , $$
vì $-4 \equiv 1015$ và $1015 \cdot 764 = 775460 = 761 \cdot 1019 + 1$. Hai lần chạy cho ra khóa.
:::

Ví dụ này là một trường hợp của một tính chất tổng quát. Giả sử $(R, e, s)$ và $(R, e', s')$ là hai bản ghi được chấp nhận với cùng một cam kết và $e \ne e'$. Chia hai đẳng thức kiểm tra cho nhau: $g^{s - s'} = y^{e - e'} = g^{x (e - e')}$. Vì $g$ có cấp nguyên tố $q$ và $e - e' \not\equiv 0 \pmod q$, ta có
$$ x = (s - s') (e - e')^{-1} \bmod q . $$ {#eq:dsig-extract}
Điều này đúng với hai câu trả lời được chấp nhận bất kỳ, kể cả hai câu trả lời của một kẻ gian lận, chứ không chỉ với các câu trả lời trung thực. Trong trường hợp trung thực, các câu trả lời nằm trên đường thẳng $s = k + x e$ trên $\mathbb{Z}/q\mathbb{Z}$, và khóa là hệ số góc của đường thẳng này. @fig:dsig-line trong phần mở đầu của chương cho thấy hai điểm của ví dụ trên đường thẳng này. Vì vậy một bên chứng minh không bao giờ được dùng một số dùng một lần cho hai câu thách đấu. Cùng sai lầm này phá các chữ ký của Mục 8.5 và 8.6.

Gói `signatures` thực hiện ba lượt và phép trích xuất khóa. Các phép thử của gói kiểm tra các con số của @ex:dsig-two-runs.

```go file=examples/C9/signatures/schnorr.go region=identify
// Commit returns the first message R = g^k for the nonce k.
func (gr Group) Commit(k *big.Int) *big.Int { return gr.Exp(gr.G, k) }

// Answer returns s = k + e x mod Q.
func (gr Group) Answer(x, k, e *big.Int) *big.Int {
    s := new(big.Int).Mul(e, x)
    s.Add(s, k)
    return s.Mod(s, gr.Q)
}

// Check reports whether g^s = R y^e mod P.
func (gr Group) Check(y, R, e, s *big.Int) bool {
    right := new(big.Int).Mul(R, gr.Exp(y, e))
    right.Mod(right, gr.P)
    return gr.Exp(gr.G, s).Cmp(right) == 0
}

// Extract returns x = (s1 - s2)/(e1 - e2) mod Q from two answers to one
// commitment. It needs e1 != e2 mod Q.
func (gr Group) Extract(e1, s1, e2, s2 *big.Int) *big.Int {
    num := new(big.Int).Sub(s1, s2)
    den := new(big.Int).Sub(e1, e2)
    den.Mod(den, gr.Q)
    num.Mul(num, new(big.Int).ModInverse(den, gr.Q))
    return num.Mod(num, gr.Q)
}
```

## Kẻ nghe lén thấy gì

Bất kỳ ai cũng có thể tạo ra các bản ghi vượt qua phép kiểm tra mà không cần $x$. Lấy $e \in \mathcal{C}$ và $s \in \mathbb{Z}/q\mathbb{Z}$ theo phân phối đều, và đặt
$$ R = g^s \, y^{-e} . $$ {#eq:dsig-simulate}
Khi đó $g^s = R \, y^e$, nên bên kiểm tra chấp nhận. Chẳng hạn, $e = 3$ và $s = 500$ cho $R = 1616$ trong nhóm mẫu, và $4^{500} \bmod 2039 = 277 = 1616 \cdot 572^3 \bmod 2039$.

Các bản ghi giả này có đúng phân phối của các bản ghi trung thực. Trong một lần chạy trung thực, $e$ phân phối đều, và $s = k + e x$ phân phối đều trên $\mathbb{Z}/q\mathbb{Z}$ và độc lập với $e$, vì $k$ phân phối đều và độc lập với $e$. Khi đó $R = g^s y^{-e}$ theo phép kiểm tra. Vậy trong cả hai trường hợp, cặp $(e, s)$ phân phối đều trên $\mathcal{C} \times \mathbb{Z}/q\mathbb{Z}$, và $R$ là cùng một hàm của $(e, s)$. Một kẻ nghe lén có thể tự mình tạo ra mọi bản ghi mà kẻ nghe lén thấy, chỉ từ $y$. Các bản ghi này không giúp gì cho kẻ nghe lén.

Các bản ghi giả cần $e$ trước $R$. Điều này cho thấy vì sao câu thách đấu phải đến sau cam kết. Một kẻ gian lận biết trước câu thách đấu sẽ tính $R$ theo @eq:dsig-simulate và vượt qua phép kiểm tra. Một kẻ gian lận chỉ đoán câu thách đấu thì vượt qua phép kiểm tra với xác suất $1/h$. Liệu một kẻ gian lận có thể làm tốt hơn nhiều không? Giả sử kẻ gian lận vượt qua với xác suất $\varepsilon$. Chạy kẻ gian lận, và nếu kẻ gian lận vượt qua, chạy lại kẻ gian lận từ thời điểm ngay sau khi kẻ gian lận gửi $R$, với một câu thách đấu mới. Nếu kẻ gian lận vượt qua lần thứ hai với một câu thách đấu khác, thì @eq:dsig-extract cho $x$. Mục 8.5 chỉ ra rằng xác suất để cả hai lần chạy đều vượt qua, với hai câu thách đấu khác nhau, ít nhất là $\varepsilon (\varepsilon - 1/h)$. Vậy từ một kẻ gian lận vượt qua với xác suất lớn hơn hẳn $1/h$, ta được một thuật toán tìm lôgarit rời rạc. Cùng với phép mô phỏng, điều này cho thấy giao thức của Schnorr an toàn trước kẻ nghe lén khi bài toán lôgarit rời rạc trong nhóm là khó (@exr:dsig-listener).

Phép mô phỏng là ý tưởng của tính không tiết lộ tri thức, và phép trích xuất từ hai câu trả lời là ý tưởng của một chứng minh tri thức. Chương 9 nghiên cứu cả hai ý tưởng này cho các giao thức có dạng này nói chung.

::: check chk:dsig-schnorr
1. Trong @ex:dsig-two-runs, câu trả lời cho câu thách đấu $e = 1$ là gì? Hãy kiểm tra câu trả lời này bằng $4^{200} \bmod 2039 = 2020$.
2. Một bên chứng minh bất cẩn trả lời hai câu thách đấu $2$ và $3$ với cùng một cam kết. Hãy biểu diễn $x$ theo hai câu trả lời.
3. Trong các bản ghi giả của @eq:dsig-simulate, câu thách đấu được chọn trước. Vì sao điều này không cho phép một kẻ gian lận vượt qua phép kiểm tra của một bên kiểm tra thật?
:::

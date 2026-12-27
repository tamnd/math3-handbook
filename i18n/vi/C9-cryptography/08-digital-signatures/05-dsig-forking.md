---
title: "Bổ đề rẽ nhánh"
source: content/C9-cryptography/08-digital-signatures/05-dsig-forking.md
source_hash: "a6cc24f4"
translator: agent
reviewed_by: ""
---

Fiat và Shamir đã thấy cách bỏ bên kiểm tra ra khỏi một giao thức như giao thức của Schnorr [@fiatshamir1987]. Bên chứng minh tự tính câu thách đấu, như một giá trị băm của cam kết và thông điệp. Khi đó một chữ ký là một bản ghi mà không ai có thể tạo ra nếu không có khóa. Để chứng minh điều này, ta chạy một kẻ giả mạo hai lần với cùng một cam kết và hai câu trả lời của hàm băm, và ta đọc ra khóa như trong @eq:dsig-extract. Một cận dưới của xác suất để cách làm này thành công đến từ **bổ đề rẽ nhánh**. Bổ đề này là của Pointcheval và Stern [@pointchevalstern2000]; ta chứng minh dạng tổng quát của Bellare và Neven [@bellareneven2006].

## Chữ ký Schnorr

Cho $H$ là một hàm băm với các giá trị trong $\mathbb{Z}/q\mathbb{Z}$. Một hàm băm với các giá trị trong $\{0,1\}^\ell$ được đọc như một số và được rút gọn theo môđun $q$. Với một xâu phân phối đều, cách làm này cho một giá trị có khoảng cách thống kê đến phân phối đều trên $\mathbb{Z}/q\mathbb{Z}$ không vượt quá $q/2^{\ell}$. Vậy ta có thể coi các giá trị là phân phối đều khi $\ell$ lớn hơn $\log_2 q + \lambda$, với cái giá là $q/2^\ell$ trong lợi thế cho mỗi truy vấn.

::: definition def:dsig-schnorr (Chữ ký Schnorr)
Cho $g$ sinh một nhóm có cấp nguyên tố $q$, và cho $H$ là một hàm từ các cặp $(R, m)$ vào $\mathbb{Z}/q\mathbb{Z}$. Lược đồ **chữ ký Schnorr** có các khóa của giao thức Schnorr, là một $x \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều và $y = g^x$. Để ký $m$, chạy giao thức với câu thách đấu $e = H(R, m)$; chữ ký là $(R, s)$. Để kiểm tra $(R, s)$ trên $m$, tính $e = H(R, m)$ và kiểm tra đẳng thức $g^s = R \, y^e$.
:::

::: algorithm alg:dsig-schnorr (Chữ ký Schnorr và phép trích xuất)
1. khóa: lấy $x \in \mathbb{Z}/q\mathbb{Z}$ theo phân phối đều; khóa công khai là $y = g^x$
2. ký $m$: lấy một số dùng một lần mới $k \in \mathbb{Z}/q\mathbb{Z}$ theo phân phối đều và đặt $R := g^k$
3. $\quad$ đặt $e := H(R, m)$ và $s := k + e x \bmod q$; trả về $(R, s)$
4. kiểm tra $(R, s)$ trên $m$: đặt $e := H(R, m)$; trả về 1 nếu $g^s = R \, y^e$
5. trích xuất: từ hai chữ ký hợp lệ $(R, s)$ và $(R, s')$ với các giá trị băm $e \ne e'$, trả về $x = (s - s') (e - e')^{-1} \bmod q$
:::

Phép kiểm tra không cần một phép thử riêng xem $R$ có nằm trong nhóm hay không: nếu $g^s = R y^e$, thì $R = g^s y^{-e}$ nằm trong nhóm. Gói `signatures` ký với hàm băm là SHA-256, được rút gọn theo môđun $q$. Các phép thử của gói ký 200 thông điệp trong nhóm mẫu và kiểm tra các chữ ký đó. Các phép thử này cũng kiểm tra rằng hai chữ ký với cùng một số dùng một lần cho ra khóa theo dòng cuối của thuật toán.

```go file=examples/C9/signatures/schnorr.go region=sign
// Challenge returns H(R, m): SHA-256 of R, written with as many bytes as P,
// and of the message, read as a number modulo Q.
func (gr Group) Challenge(R *big.Int, msg []byte) *big.Int {
    h := sha256.New()
    h.Write(R.FillBytes(make([]byte, (gr.P.BitLen()+7)/8)))
    h.Write(msg)
    e := new(big.Int).SetBytes(h.Sum(nil))
    return e.Mod(e, gr.Q)
}

// Sign returns a Schnorr signature (R, s) on msg with the key x. The nonce k
// comes from r and must never be used again.
func (gr Group) Sign(x *big.Int, msg []byte, r io.Reader) (R, s *big.Int, err error) {
    k, err := Uniform(r, gr.Q)
    if err != nil {
        return nil, nil, err
    }
    R = gr.Commit(k)
    return R, gr.Answer(x, k, gr.Challenge(R, msg)), nil
}

// Verify checks g^s = R y^H(R, m), with R a unit below P and s below Q.
func (gr Group) Verify(y *big.Int, msg []byte, R, s *big.Int) bool {
    if R.Sign() <= 0 || R.Cmp(gr.P) >= 0 || s.Sign() < 0 || s.Cmp(gr.Q) >= 0 {
        return false
    }
    return gr.Check(y, R, gr.Challenge(R, msg), s)
}
```

Thông điệp phải được đưa vào hàm băm cùng với $R$. Nếu câu thách đấu chỉ là $H(R)$, thì một chữ ký trên một thông điệp sẽ là một chữ ký trên mọi thông điệp. Nhiều lược đồ đang được dùng cũng đưa $y$ vào hàm băm, để mỗi chữ ký thuộc về đúng một khóa.

## Hai lần chạy tách nhau tại một truy vấn

Cho $\mathcal{A}$ là một thuật toán nhận một đầu vào $\mathit{in}$ và $Q$ giá trị $h_1, \dots, h_Q$ từ một tập $\mathcal{C}$ có $h$ phần tử. Thuật toán này cũng dùng các lựa chọn ngẫu nhiên $\rho$. Thuật toán trả về một cặp $(J, \mathit{out})$ với $J \in \{0, 1, \dots, Q\}$. Hãy hình dung các $h_i$ là các câu trả lời của hàm băm cho các truy vấn của một kẻ giả mạo, và $J \ge 1$ là số thứ tự của truy vấn mà chữ ký giả mạo dùng; giá trị $J = 0$ nghĩa là thất bại. Đặt
$$ \mathrm{acc} = \Pr[J \ge 1] , $$
trong đó $\mathit{in}$ có một phân phối nào đó, $\rho$ phân phối đều, và các $h_i$ phân phối đều và độc lập.

Thuật toán rẽ nhánh $F_{\mathcal{A}}$ nhận $\mathit{in}$. Thuật toán này lấy $\rho$ và $h_1, \dots, h_Q$, và chạy $\mathcal{A}(\mathit{in}, h_1, \dots, h_Q; \rho)$ để nhận $(J, \mathit{out})$. Nếu $J = 0$ thì $F_{\mathcal{A}}$ thất bại. Trong trường hợp ngược lại, $F_{\mathcal{A}}$ lấy các giá trị mới $h'_J, \dots, h'_Q$ và chạy
$$ \mathcal{A}(\mathit{in}, h_1, \dots, h_{J-1}, h'_J, \dots, h'_Q; \rho) $$
để nhận $(J', \mathit{out}')$. Thuật toán $F_{\mathcal{A}}$ thành công, với kết quả $(\mathit{out}, \mathit{out}')$, nếu $J' = J$ và $h'_J \ne h_J$. Hai lần chạy có cùng các lựa chọn ngẫu nhiên và cùng $J - 1$ câu trả lời đầu tiên, nên hai lần chạy trùng nhau cho đến thời điểm câu trả lời thứ $J$ đến (@fig:dsig-forking). Gọi $\mathrm{frk}$ là xác suất để $F_{\mathcal{A}}$ thành công.

::: figure fig:dsig-forking {fig=c9-dsig-forking width=0.86}
Hai lần chạy của thuật toán rẽ nhánh. Hai lần chạy có chung các lựa chọn ngẫu nhiên và các câu trả lời $h_1, \dots, h_{J-1}$, nên hai lần chạy trùng nhau cho đến truy vấn $J$, là truy vấn $(R, m)$ mà chữ ký giả mạo dùng. Tại truy vấn này hai lần chạy nhận các câu trả lời khác nhau, ở đây là $5$ và $9$, và từ đó trở đi hai lần chạy có thể khác nhau. Nếu cả hai lần chạy đều kết thúc với một chữ ký giả mạo hợp lệ trên truy vấn $J$, thì các câu trả lời $692$ và $165$ nằm trên một đường thẳng, và hệ số góc $x = 123$ của đường thẳng này là khóa.
:::

::: lemma lem:dsig-forking (Bổ đề rẽ nhánh)
Với các ký hiệu ở trên,
$$ \mathrm{frk} \ge \mathrm{acc} \left( \frac{\mathrm{acc}}{Q} - \frac{1}{h} \right) . $$ {#eq:dsig-forking}
:::

::: proof
Cố định $j \in \{1, \dots, Q\}$. Đặt $X = (\mathit{in}, \rho, h_1, \dots, h_{j-1})$, và gọi $a_j(X)$ là xác suất để $J = j$ khi biết $X$, lấy trên các giá trị còn lại $h_j, \dots, h_Q$. Đặt $a_j = \mathbb{E}[a_j(X)] = \Pr[J = j]$, khi đó $a_1 + \dots + a_Q = \mathrm{acc}$.

Khi biết $X$, hai lần chạy dùng các giá trị độc lập phân phối đều $(h_j, \dots, h_Q)$ và $(h'_j, \dots, h'_Q)$, có cùng phân phối. Vậy lần chạy thứ nhất cho $J = j$ và lần chạy thứ hai cho $J' = j$ với xác suất $a_j(X)^2$. Giá trị $h'_j$ phân phối đều và độc lập với lần chạy thứ nhất, nên xác suất để đồng thời có $J = j$ và $h'_j = h_j$ không vượt quá $a_j(X)/h$. Do đó
$$ \Pr[J = J' = j, \; h'_j \ne h_j \mid X] \ge a_j(X)^2 - \frac{a_j(X)}{h} . $$
Lấy kỳ vọng theo $X$. Theo bất đẳng thức Jensen cho hàm lồi $t \mapsto t^2$ (@thm:jensen), ta có $\mathbb{E}[a_j(X)^2] \ge a_j^2$. Các biến cố ứng với các $j$ khác nhau là rời nhau, nên
$$ \mathrm{frk} \ge \sum_{j=1}^{Q} a_j^2 - \frac{1}{h} \sum_{j=1}^{Q} a_j \ge \frac{1}{Q} \Big( \sum_{j=1}^{Q} a_j \Big)^2 - \frac{\mathrm{acc}}{h} = \frac{\mathrm{acc}^2}{Q} - \frac{\mathrm{acc}}{h} . $$
Bước ở giữa là bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz) cho các vectơ $(a_1, \dots, a_Q)$ và $(1, \dots, 1)$.
:::

Cận này là bình phương của $\mathrm{acc}$, chia cho $Q$. Bình phương là cái giá của việc chạy kẻ tấn công hai lần và đòi hỏi cả hai lần chạy đều thành công. Với $Q = 1$, bổ đề cho cận $\varepsilon (\varepsilon - 1/h)$ mà Mục 8.4 đã dùng cho một bên chứng minh gian lận (@exr:dsig-forking-one).

## Chữ ký Schnorr là không thể giả mạo

::: theorem thm:dsig-schnorr (Độ an toàn của chữ ký Schnorr)
Mô hình hóa $H$ như một tiên tri ngẫu nhiên với các giá trị phân phối đều trong $\mathbb{Z}/q\mathbb{Z}$. Cho $\mathcal{A}$ là một kẻ giả mạo chống lại chữ ký Schnorr, hỏi nhiều nhất là $q_H$ truy vấn tới $H$ và $q_S$ truy vấn ký, và thắng với xác suất $\varepsilon$. Đặt $Q = q_H + 1$ và
$$ \varepsilon' = \varepsilon - \frac{q_S (q_S + Q)}{q} . $$
Nếu $\varepsilon' \ge 0$, thì có một thuật toán $\mathcal{B}$ chạy $\mathcal{A}$ hai lần và tìm được $x$ từ $y = g^x$, với $x$ phân phối đều, với xác suất ít nhất là $\varepsilon' (\varepsilon'/Q - 1/q)$.
:::

::: proof
Trước hết ta trả lời các truy vấn ký mà không cần $x$, bằng phép mô phỏng của Mục 8.4. Giữ máy tiên tri dưới dạng một bảng. Với một truy vấn ký $m$, lấy $e$ và $s$ theo phân phối đều, đặt $R = g^s y^{-e}$, và ghi $H(R, m) = e$ vào bảng; trả về $(R, s)$. Đây đúng là phân phối của một chữ ký thật với $H(R, m) = e$, trừ khi bảng đã có một giá trị tại $(R, m)$. Mỗi $R$ phân phối đều trong nhóm, và bảng chứa ít hơn $q_S + Q$ mục, nên trường hợp bảng đã có một giá trị xảy ra với xác suất nhỏ hơn $(q_S + Q)/q$ cho mỗi truy vấn. Cận hợp (@thm:union-bound) trên $q_S$ truy vấn cho thấy trò chơi mô phỏng khác trò chơi thật với xác suất không vượt quá $q_S (q_S + Q)/q$.

Bây giờ ta dựng thuật toán $\mathcal{A}'$ của bổ đề. Đầu vào của thuật toán này là $\mathit{in} = y$. Thuật toán $\mathcal{A}'$ chạy $\mathcal{A}$ với người ký mô phỏng, và dùng các lựa chọn ngẫu nhiên $\rho$ của mình cho các lựa chọn ngẫu nhiên của $\mathcal{A}$ và cho các giá trị của phép mô phỏng. Truy vấn thứ $i$ tới $H$ tại một điểm chưa có trong bảng nhận câu trả lời $h_i$. Khi $\mathcal{A}$ trả về $(m, (R, s))$, thuật toán $\mathcal{A}'$ tự hỏi $H(R, m)$ nếu $\mathcal{A}$ chưa hỏi; đây là lý do $Q = q_H + 1$. Thuật toán $\mathcal{A}'$ trả về $J = 0$ nếu phép mô phỏng thất bại, nếu $m$ đã là một truy vấn ký, hoặc nếu chữ ký giả mạo không hợp lệ. Trong trường hợp ngược lại, giá trị $H(R, m)$ không do phép mô phỏng đặt ra, vì $m$ chưa bao giờ được ký, nên giá trị này là một $h_J$ nào đó. Khi đó $\mathcal{A}'$ trả về $J$ và $\mathit{out} = (R, s, h_J)$. Trong trò chơi mô phỏng, $\mathcal{A}$ thắng với xác suất ít nhất là $\varepsilon'$, nên $\mathrm{acc} \ge \varepsilon'$.

Thuật toán $\mathcal{B}$ chạy thuật toán rẽ nhánh $F_{\mathcal{A}'}$ trên $y$. Giả sử thuật toán rẽ nhánh thành công, với các kết quả $(R, s, h_J)$ và $(R', s', h'_J)$. Cho đến truy vấn $J$, hai lần chạy thấy cùng các giá trị, nên hai lần chạy hỏi cùng một truy vấn $J$, và $(R', m') = (R, m)$. Cả hai chữ ký giả mạo đều hợp lệ: $g^s = R \, y^{h_J}$ và $g^{s'} = R \, y^{h'_J}$, với $h_J \ne h'_J$. Theo @eq:dsig-extract, $\mathcal{B}$ tìm được $x$. Nếu $0 \le \varepsilon' < Q/q$, thì cận không vượt quá 0 và không có gì phải chứng minh. Trong trường hợp ngược lại, bổ đề với $h = q$ cho cận cần tìm, vì $t (t/Q - 1/q)$ tăng theo $t$ khi $t \ge Q/(2q)$.
:::

Phần mất mát là lớn. Một kẻ giả mạo với $q_H = 2^{60}$ truy vấn và $\varepsilon = 2^{-20}$ chỉ cho xác suất khoảng $\varepsilon^2/q_H = 2^{-100}$ để tìm được lôgarit. Vì vậy định lý là một phát biểu về hình dạng của lược đồ nhiều hơn là một chỉ dẫn cho các tham số của lược đồ. Trên một đường cong eliptic tốt với một nhóm có cấp khoảng $2^{256}$, các tấn công tốt nhất được biết là các tấn công tổng quát của Chương 6. Các tấn công này cần khoảng $2^{128}$ bước, và các tham số được chọn theo các tấn công này.

::: check chk:dsig-forking
1. Một người ký dùng $H(R)$ làm câu thách đấu, không có thông điệp. Từ một chữ ký, hãy giả mạo một chữ ký trên một thông điệp mới.
2. Trong @lem:dsig-forking, lấy $Q = 10$, $h = 1019$ và $\mathrm{acc} = 0.5$. Bổ đề cho cận dưới nào của $\mathrm{frk}$?
3. Trong chứng minh của @thm:dsig-schnorr, vì sao người ký mô phỏng cần đặt trước câu trả lời của máy tiên tri, mà không chỉ hỏi máy tiên tri?
:::

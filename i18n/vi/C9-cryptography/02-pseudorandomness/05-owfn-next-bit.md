---
title: "Bit kế tiếp"
source: content/C9-cryptography/02-pseudorandomness/05-owfn-next-bit.md
source_hash: "c1132b8e"
translator: agent
reviewed_by: ""
---

Thanh ghi của @sec:owfn-opening thất bại theo một cách đặc biệt: sau tám bit, kẻ tấn công biết bit thứ chín. Một người đánh bạc thấy những bit đầu tiên của một dãy đệm sẽ muốn đặt cược vào bit tiếp theo. Đây có phải là cách duy nhất để một bộ sinh thất bại không? Nó trông như một phép thử trong rất nhiều phép thử. Định lý của Yao nói rằng đó là phép thử duy nhất có ý nghĩa.

::: definition def:owfn-next-bit (Phép thử bit kế tiếp)
Cho $G$ là một thuật toán tất định chạy trong thời gian đa thức, gửi $\lambda$ bit tới $\ell(\lambda)$ bit. $\mathcal{C}$ rút $s \leftarrow \{0, 1\}^\lambda$ và tính $z = G(s)$. Kẻ tấn công $\mathcal{P}$, một bộ dự đoán, biết $G$ và nhận $1^\lambda$. Nó nêu một vị trí $i$ với $1 \le i \le \ell(\lambda)$ và thấy các bit $z_1, \ldots, z_{i-1}$. Nó trả về một bit, và nó thắng nếu bit này là $z_i$. Lợi thế của nó là
$$ \mathrm{Adv}(\mathcal{P}) = \lvert \Pr[\mathcal{P} \text{ thắng}] - \tfrac12 \rvert . $$
$G$ vượt qua **phép thử bit kế tiếp** nếu lợi thế này không đáng kể với mỗi bộ dự đoán hiệu quả $\mathcal{P}$.
:::

Bộ dự đoán chọn vị trí trước khi nó thấy bit nào, và nó có thể chọn một cách ngẫu nhiên. Một thanh ghi có độ dài $n$ không vượt qua phép thử tại vị trí $i = 2n + 1$: theo @prop:owfn-linear-fails, bộ dự đoán của nó luôn thắng.

::: theorem thm:owfn-next-bit (Định lý của Yao về bit kế tiếp)
Cho $G$ là một thuật toán tất định chạy trong thời gian đa thức, gửi $\lambda$ bit tới $\ell(\lambda) > \lambda$ bit. Khi đó $G$ là một bộ sinh giả ngẫu nhiên an toàn khi và chỉ khi $G$ vượt qua phép thử bit kế tiếp. Ở dạng chính xác:

1. Với mỗi bộ dự đoán $\mathcal{P}$ có một bộ phân biệt $\mathcal{D}$ chống lại $G$ với $\mathrm{Adv}(\mathcal{D}) = \mathrm{Adv}(\mathcal{P})$. Nó chạy $\mathcal{P}$ một lần.
2. Với mỗi bộ phân biệt $\mathcal{D}$ chống lại $G$ có một bộ dự đoán $\mathcal{P}$ với $\mathrm{Adv}(\mathcal{P}) = \mathrm{Adv}(\mathcal{D})/\ell(\lambda)$. Nó chạy $\mathcal{D}$ một lần và tung nhiều nhất là $\ell(\lambda)$ đồng xu, ngoài việc chọn một vị trí.
:::

::: proof
*Phần 1.* $\mathcal{D}$ nhận $w$ và chạy $\mathcal{P}$. Khi $\mathcal{P}$ nêu $i$, $\mathcal{D}$ gửi cho nó $w_1, \ldots, w_{i-1}$, và $\mathcal{D}$ trả về 1 nếu câu trả lời là $w_i$. Với $w = G(s)$, việc này có xác suất $\Pr[\mathcal{P} \text{ thắng}]$. Với một $w$ phân phối đều, bit $w_i$ độc lập với câu trả lời, và xác suất là $\frac12$.

*Phần 2.* Với $0 \le i \le \ell$, gọi $H_i$ là xâu có $i$ bit đầu tiên là $i$ bit đầu tiên của $z = G(s)$ và các bit còn lại là các đồng xu cân đối độc lập, như trong @fig:owfn-hybrids. Vậy $H_0$ phân phối đều và $H_\ell = G(s)$. Cho $\delta$ và $\delta_i$ như trong @thm:secd-hybrid, nên $\lvert \delta \rvert = \mathrm{Adv}(\mathcal{D})$.

Bộ dự đoán rút $I$ một cách đều từ $\{1, \ldots, \ell\}$, nêu nó, và thấy $z_1, \ldots, z_{I-1}$. Nó rút các bit cân đối $u_I, \ldots, u_\ell$ và chạy $\mathcal{D}$ trên
$$ w = z_1 \cdots z_{I-1} u_I \cdots u_\ell . $$
Nếu $\mathcal{D}$ trả về 1, bộ dự đoán trả về $u_I$, và trong trường hợp ngược lại nó trả về $u_I \oplus 1$.

Cố định $I = i$. Gọi $p$ là xác suất để $\mathcal{D}$ trả về 1 trên $z_1 \cdots z_{i-1} z_i u_{i+1} \cdots u_\ell$, tức là trên $H_i$, và $\bar p$ là xác suất tương tự với $z_i \oplus 1$ thay cho $z_i$. Như trong chứng minh của @thm:owfn-prg-permutation, bộ dự đoán thắng với xác suất $\frac12 + \frac12(p - \bar p)$. Và $w$ có phân phối của $H_{i-1}$, nên $\Pr[\mathcal{D}(H_{i-1}) = 1] = \frac12(p + \bar p)$. Do đó
$$ \Pr[\mathcal{P} \text{ thắng} \mid I = i] - \tfrac12 = \Pr[\mathcal{D}(H_i) = 1] - \Pr[\mathcal{D}(H_{i-1}) = 1] = \delta_i . $$ {#eq:owfn-next-bit}
Theo phần 2 của @thm:secd-hybrid, trung bình theo $I$ là $\delta/\ell$.

*Kết luận.* Nếu $G$ an toàn, phần 1 làm cho lợi thế của mỗi bộ dự đoán hiệu quả là không đáng kể. Nếu $G$ vượt qua phép thử và $\mathcal{D}$ hiệu quả, thì $\mathrm{Adv}(\mathcal{D}) = \ell(\lambda)\, \mathrm{Adv}(\mathcal{P})$ là tích của một đa thức với một hàm không đáng kể.
:::

::: figure fig:owfn-hybrids {fig=c9-owfn-hybrids width=0.86}
Các biến lai với $\ell = 5$. Các bit $z_i$ của bộ sinh được tô đậm, và các bit $u_i$ là các đồng xu cân đối. Hai hàng $H_2$ và $H_3$ khác nhau ở một bit. Một bộ phân biệt tách được chúng thì tách được $z_3$ khỏi một đồng xu khi đã biết $z_1$ và $z_2$, và vì vậy nó dự đoán được $z_3$.
:::

Bộ dự đoán nêu một vị trí ngẫu nhiên và không tìm vị trí tốt nhất. Đây lại là bước mà @pit:secd-common-bound đòi hỏi: một kẻ tấn công cho cả $\ell(\lambda)$ biến lai.

Blum và Micali định nghĩa các bộ sinh không dự đoán được [@blummicali1984], và họ dựng bộ sinh đầu tiên như trong @fig:owfn-stretch. Trạng thái là $x$, bước là $x \mapsto g^x \bmod p$, và đầu ra là bit cho biết $x$ có nằm ở nửa trên của miền giá trị của nó hay không (@exr:owfn-discrete-log). Blum, Blum và Shub thay phép lũy thừa bằng một phép nhân.

::: definition def:owfn-bbs (Bộ sinh Blum-Blum-Shub)
Cho $N = pq$ với các số nguyên tố khác nhau $p \equiv q \equiv 3 \pmod 4$. **Bộ sinh Blum-Blum-Shub** modulo $N$ nhận làm hạt giống một phần tử khả nghịch $x$ modulo $N$. Các trạng thái và các bit đầu ra của nó là
$$ s_0 = x^2 \bmod N, \qquad s_{i+1} = s_i^2 \bmod N, \qquad z_i = s_i \bmod 2 \quad (i \ge 0), $$ {#eq:owfn-bbs}
với $0 < s_i < N$. Số $N$ là công khai, còn hạt giống, các trạng thái và hai số nguyên tố là bí mật.
:::

::: algorithm alg:owfn-bbs (Các bit từ các bình phương)
Đầu vào: $N$, một hạt giống $x$ với $\gcd(x, N) = 1$, và một độ dài $\ell$.

1. $s \gets x^2 \bmod N$
2. với $i = 0, \ldots, \ell - 1$: đưa ra $s \bmod 2$, rồi $s \gets s^2 \bmod N$
:::

```go file=examples/C9/prng/prng.go region=bbs
// BBS returns the first count bits of the Blum-Blum-Shub generator
// modulo n: the low bits of s, s^2, s^4, ..., where s is the square of
// the seed.
func BBS(n, seed uint64, count int) []int {
    s := seed * seed % n
    out := make([]int, count)
    for i := range out {
        out[i] = int(s & 1)
        s = s * s % n
    }
    return out
}
```

Đây là chuỗi của @fig:owfn-stretch cho hoán vị $s \mapsto s^2$ của $Q_N$ (@prop:owfn-squares) và bit $s \bmod 2$. Bit thấp có phải là lõi cứng không? Gọi $J_N$ là tập các phần tử khả nghịch có [[jacobi-symbol|ký hiệu Jacobi]] bằng 1 modulo $N$. Một phần tử khả nghịch thuộc $J_N$ hoặc là bình phương modulo cả hai số nguyên tố, hoặc không là bình phương modulo số nào, nên một nửa của $J_N$ là $Q_N$. Tách hai nửa này mà không biết các thừa số của $N$ là một bài toán cũ của lý thuyết số. Ta giả thiết rằng bài toán này khó: cho một $N$ ngẫu nhiên và một $y \in J_N$ phân phối đều, không có kẻ tấn công hiệu quả nào quyết định được $y \in Q_N$ với một lợi thế so với $\frac12$ không phải là không đáng kể.

::: proposition prop:owfn-bbs (Dự đoán thì quyết định được bình phương)
Giả sử $\mathcal{A}$ đoán $s \bmod 2$ từ $N$ và $s^2 \bmod N$, với $s \in Q_N$ phân phối đều, với lợi thế $\varepsilon$. Khi đó một lần chạy $\mathcal{A}$ cho một thuật toán quyết định $y \in Q_N$ với $y \in J_N$ phân phối đều, với lợi thế $\varepsilon$. Vậy nếu việc quyết định bình phương trong $J_N$ là khó, thì xâu $z_0 z_1 \cdots z_{\ell - 1}$ không phân biệt được về mặt tính toán với phân phối đều với mỗi đa thức $\ell$, với độ hao hụt $\ell$, kể cả đối với một kẻ tấn công biết $N$.
:::

::: proof
Cho $y$ với $0 < y < N$, hỏi $\mathcal{A}$ bit thấp của căn $s \in Q_N$ của $y^2 \bmod N$. Nói rằng $y$ là một bình phương đúng khi câu trả lời là $y \bmod 2$. Vì $-1$ không là bình phương modulo số nguyên tố nào trong hai số, $-y$ thuộc $J_N$, và đúng một trong hai số $y$ và $N - y$ thuộc $Q_N$. Số đó là $s$. Mà $N$ lẻ, nên $y$ và $N - y$ có bit thấp khác nhau. Vậy $s \equiv y \pmod 2$ đúng khi $y \in Q_N$, và câu trả lời của ta đúng đúng khi câu trả lời của $\mathcal{A}$ đúng. Mỗi $s^2$ với $s \in Q_N$ đến từ hai phần tử $\pm s$ của $J_N$, nên $y^2$ có phân phối mà $\mathcal{A}$ chờ đợi.

Nếu $x$ là một phần tử khả nghịch phân phối đều, thì $s_0$ phân phối đều trên $Q_N$, vì mỗi bình phương có bốn căn. Các chứng minh của @thm:owfn-prg-permutation và @prop:owfn-stretch vẫn đúng với $Q_N$ thay cho $\{0, 1\}^\lambda$ và với $N$ được đưa cho mọi thuật toán. Chúng chỉ dùng việc bước là một song ánh và bit là lõi cứng. Cuối cùng ta bỏ trạng thái cuối.
:::

::: example ex:owfn-bbs (Một môđun đồ chơi)
Cho $N = 1019 \cdot 1031 = 1050589$. Cả hai số nguyên tố đều đồng dư 3 modulo 4. Hạt giống $2024$ cho $s_0 = 944809$, rồi $635550$, $697903$, $828763$, và 16 bit đầu tiên là
$$ 1011100100110000 . $$
Các trạng thái lặp lại lần đầu tiên sau $25908$ bước, và các bit cũng vậy. Con số này giải thích được. Vì $s_i = s_0^{2^i}$, trạng thái $s_i$ trở về $s_0$ đúng khi $2^i \equiv 1$ modulo cấp $d$ của $s_0$ (@prop:ord-divides). Ở đây $d = 5 \cdot 103 \cdot 509 = 262135$. Cấp của 2 modulo 5, 103 và 509 là 4, 51 và 508, và bội chung nhỏ nhất của chúng là $25908$. @fig:owfn-bbs cho thấy điều tương tự với một môđun nhỏ hơn.
:::

::: figure fig:owfn-bbs {fig=c9-owfn-bbs width=0.62}
Bộ sinh Blum-Blum-Shub modulo $209 = 11 \cdot 19$ với hạt giống 2. Các trạng thái trở lại sau 12 bước, và bit bên ngoài mỗi vòng tròn là bit thấp của trạng thái trong vòng. Cấp của $4$ modulo 209 là 45, và cấp của 2 modulo 45 là 12.
:::

Sự an toàn không nói gì về một môđun đồ chơi: ai phân tích được $1050589$ thì phá được nó. Với một môđun 2048 bit, bộ sinh tốn một phép nhân các số lớn cho mỗi bit đầu ra. Như vậy là quá chậm cho một luồng dữ liệu, và Chương 3 dùng các bộ sinh nhanh hơn mà không có chứng minh như vậy.

Có thể bắt đầu từ một hàm một chiều không phải là hoán vị không? Khi đó $f(s)$ không phân phối đều, và chứng minh của @thm:owfn-prg-permutation thất bại ở bước thứ hai. Câu trả lời vẫn là có.

::: proposition prop:owfn-hill (Một bộ sinh từ một hàm một chiều bất kỳ)
Nếu có một hàm một chiều, thì có một bộ sinh giả ngẫu nhiên an toàn.
:::

Định lý này của Håstad, Impagliazzo, Levin và Luby được phát biểu ở đây mà không chứng minh [@hill1999]. Chứng minh của họ dùng bit của Goldreich và Levin, và nó làm phẳng đầu ra không đều của $f$ bằng các hàm băm ngẫu nhiên.

::: check chk:owfn-next-bit
1. Mỗi đầu ra của $G$ kết thúc bằng phép xor của các bit còn lại của nó. Hãy cho một vị trí và một bộ dự đoán luôn thắng.
2. Một bộ phân biệt có lợi thế $2^{-10}$ chống lại một bộ sinh với $\ell = 2^{20}$. Bộ dự đoán của định lý có lợi thế bao nhiêu?
3. Tính $s_0, \ldots, s_4$ và bốn bit đầu tiên của bộ sinh modulo $77$ với hạt giống 3.
:::
